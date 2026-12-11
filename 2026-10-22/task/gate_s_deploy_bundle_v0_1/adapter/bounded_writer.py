"""Protocol adapter for bounded, recording-scoped, atomic cache publication.

The adapter is deliberately independent from nuPlan.  Upstream converters hand it
already-materialized bytes (or an in-memory HDF5 image).  No payload byte reaches
the destination filesystem until all frozen limits have been checked.
"""

from __future__ import annotations

import contextlib
import ctypes
import errno
import hashlib
import json
import os
import re
import shutil
import stat
import time
import uuid
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Mapping, Optional


class AdapterStop(RuntimeError):
    """Base class for fail-closed protocol stops."""


class BudgetBreachStop(AdapterStop):
    pass


class SpacePause(AdapterStop):
    pass


class HardLimitStop(AdapterStop):
    pass


class ImplementationMismatchStop(AdapterStop):
    pass


class NoClobberStop(AdapterStop):
    pass


class StateMismatchStop(AdapterStop):
    pass


SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,254}$")
MAX_RELATIVE_PATH_DEPTH = 2
MAX_PATH_COMPONENT_UTF8_BYTES = 255
MAX_RELATIVE_PATH_UTF8_BYTES = 511
MAX_STAGING_RECORDING_ID_UTF8_BYTES = 222  # 255 - '.' - 32 hex token bytes


def _minimum_artifact_record_canonical_bytes() -> int:
    row = {
        "relative_path": "x",
        "component": "x",
        "actual_file_bytes": 0,
        "actual_allocated_bytes": 0,
        "hard_limit_bytes": 1,
        "allocated_upper_bound_bytes": 0,
        "sha256": "0" * 64,
        "billing_units": {},
        "attributed_bytes": {"x": 0},
    }
    return len(json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8"))


MIN_ARTIFACT_RECORD_CANONICAL_BYTES = _minimum_artifact_record_canonical_bytes()
assert MIN_ARTIFACT_RECORD_CANONICAL_BYTES == 261


def _safe_id(value: str, label: str) -> str:
    if not SAFE_ID.fullmatch(value) or value in {".", ".."}:
        raise ValueError(f"unsafe {label}: {value!r}")
    return value


def _canonical_json(value: object) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _allocated_bytes(path: Path) -> int:
    st = path.stat()
    blocks = getattr(st, "st_blocks", None)
    return int(blocks * 512) if blocks is not None else int(st.st_size)


def _round_up(value: int, quantum: int) -> int:
    return ((value + quantum - 1) // quantum) * quantum


def _tree_allocated_bytes(root: Path) -> int:
    total = 0
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            raise StateMismatchStop(f"symlink in writer root: {path}")
        total += _allocated_bytes(path)
    return total


def _mkdir_chain_durable(root: Path, parent: Path, coordinator: "BudgetCoordinator") -> None:
    """Create missing parents one level at a time and persist each entry."""
    root = root.resolve()
    parent = parent.resolve()
    if root != parent and root not in parent.parents:
        raise ValueError("artifact parent escapes recording root")
    missing = []
    cursor = parent
    while cursor != root and not cursor.exists():
        missing.append(cursor)
        cursor = cursor.parent
    for directory in reversed(missing):
        coordinator._space_preflight(
            next_allocated_upper_bound=coordinator.limits.directory_entry_allocation_upper_bound_bytes
        )
        directory.mkdir()
        _fsync_dir(directory.parent)
        coordinator._assert_writer_allocation()


@contextlib.contextmanager
def _locked_file(path: Path) -> Iterator[None]:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a+b") as handle:
        if os.name == "nt":
            import msvcrt

            handle.seek(0)
            if handle.read(1) == b"":
                handle.write(b"0")
                handle.flush()
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
            try:
                yield
            finally:
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl

            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _fsync_dir(path: Path) -> None:
    if os.name == "nt":
        return
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _rename_noreplace(src: Path, dst: Path) -> None:
    """Same-filesystem atomic rename that must not replace an existing target."""
    if src.stat().st_dev != dst.parent.stat().st_dev:
        raise NoClobberStop("staging and publication roots are not on the same filesystem")
    if os.name == "nt":
        try:
            os.rename(src, dst)  # Windows rename fails when dst exists.
        except FileExistsError as exc:
            raise NoClobberStop(f"publication target exists: {dst}") from exc
        return

    libc = ctypes.CDLL(None, use_errno=True)
    renameat2 = getattr(libc, "renameat2", None)
    if renameat2 is None:
        raise NoClobberStop("renameat2(RENAME_NOREPLACE) unavailable; fail closed")
    renameat2.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]
    renameat2.restype = ctypes.c_int
    rc = renameat2(-100, os.fsencode(src), -100, os.fsencode(dst), 1)
    if rc != 0:
        err = ctypes.get_errno()
        if err in (errno.EEXIST, errno.ENOTEMPTY):
            raise NoClobberStop(f"publication target exists: {dst}")
        if err in (errno.ENOSYS, errno.EINVAL, errno.EOPNOTSUPP):
            raise NoClobberStop("filesystem lacks RENAME_NOREPLACE; fail closed")
        raise OSError(err, os.strerror(err), str(dst))


@dataclass(frozen=True)
class FrozenLimits:
    fixed_data_budget_bytes: int
    reserve_free_bytes: int
    filesystem_allocation_quantum: int
    manifest_hard_limit_bytes: int
    nonwriter_remaining_peak_bytes: int = 0
    writer_allocation_hard_limit_bytes: int = 0
    directory_entry_allocation_upper_bound_bytes: int = 8192
    budget_semantics: str = "strict_physical_prewrite"
    stage_planning_charge_bytes: int = 0

    def validate(self) -> None:
        if self.budget_semantics not in {
            "strict_physical_prewrite",
            "logical_hard_limit_with_observed_allocation",
        }:
            raise ValueError("unsupported budget_semantics")
        for name, value in asdict(self).items():
            if name == "budget_semantics":
                continue
            if not isinstance(value, int) or value < 0:
                raise ValueError(f"{name} must be a non-negative integer")
        for name in ("fixed_data_budget_bytes", "reserve_free_bytes", "filesystem_allocation_quantum", "manifest_hard_limit_bytes", "directory_entry_allocation_upper_bound_bytes"):
            if getattr(self, name) == 0:
                raise ValueError(f"{name} must be positive")


@dataclass(frozen=True)
class ArtifactRecord:
    relative_path: str
    component: str
    actual_file_bytes: int
    actual_allocated_bytes: int
    hard_limit_bytes: int
    allocated_upper_bound_bytes: int
    sha256: str
    billing_units: Mapping[str, int]
    attributed_bytes: Mapping[str, int]


class BudgetCoordinator:
    """Global reservation ledger. A whole recording cap is reserved up front."""

    STATE_VERSION = 1

    def __init__(self, root: Path, limits: FrozenLimits):
        limits.validate()
        self.root = Path(root).resolve()
        self.limits = limits
        self.staging_root = self.root / ".staging"
        self.published_root = self.root / "published"
        self.state_path = self.root / "budget_state.json"
        self.state_tmp_path = self.root / "budget_state.next.tmp"
        self.lock_path = self.root / ".budget.lock"
        self._last_observed_allocation = 0
        physical_cap = self._physical_cap()
        if not self.root.exists():
            existing_parent = self.root.parent
            if shutil.disk_usage(existing_parent).free < limits.reserve_free_bytes + physical_cap:
                raise SpacePause("insufficient free space before writer-root creation")
            if limits.directory_entry_allocation_upper_bound_bytes > physical_cap:
                raise HardLimitStop("writer-root directory allocation bound exceeds physical cap")
            self.root.mkdir(parents=True, exist_ok=False)
            _fsync_dir(existing_parent)
        for directory in (self.staging_root, self.published_root):
            if not directory.exists():
                self._space_preflight(
                    next_allocated_upper_bound=limits.directory_entry_allocation_upper_bound_bytes
                )
                directory.mkdir()
                _fsync_dir(self.root)
                self._assert_writer_allocation()
        self._space_preflight()
        self._initialize_or_validate_state()
        self._last_observed_allocation = _tree_allocated_bytes(self.root)

    def _physical_cap(self) -> int:
        if self.limits.budget_semantics == "logical_hard_limit_with_observed_allocation":
            return self.limits.stage_planning_charge_bytes
        return self.limits.writer_allocation_hard_limit_bytes or (
            self.limits.fixed_data_budget_bytes + self.limits.manifest_hard_limit_bytes
        )

    def _default_state(self) -> dict:
        return {
            "version": self.STATE_VERSION,
            "limits": asdict(self.limits),
            "published": {},
            "reservations": {},
        }

    def _read_state(self) -> dict:
        try:
            state = json.loads(self.state_path.read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            raise StateMismatchStop("budget state disappeared") from exc
        if state.get("version") != self.STATE_VERSION or state.get("limits") != asdict(self.limits):
            raise StateMismatchStop("budget state is not bound to the frozen limits")
        return state

    def _write_state(self, state: dict) -> None:
        data = _canonical_json(state)
        state_increment = _round_up(len(data), self.limits.filesystem_allocation_quantum)
        state_increment += self.limits.directory_entry_allocation_upper_bound_bytes
        self._space_preflight(next_allocated_upper_bound=state_increment)
        if self.state_tmp_path.exists() or self.state_tmp_path.is_symlink():
            raise StateMismatchStop("fixed state temp exists; explicit recovery required")
        with open(self.state_tmp_path, "xb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(self.state_tmp_path, self.state_path)
        _fsync_dir(self.root)
        if self.limits.budget_semantics == "logical_hard_limit_with_observed_allocation":
            self.observe_allocation_checkpoint()
        else:
            self._assert_writer_allocation()

    def _initialize_or_validate_state(self) -> None:
        with _locked_file(self.lock_path):
            allowed = {".staging", "published", "budget_state.json", ".budget.lock"}
            unknown = {p.name for p in self.root.iterdir()} - allowed
            if unknown:
                raise StateMismatchStop(f"unknown writer-root entries or recovery residue: {sorted(unknown)}")
            if not self.state_path.exists():
                self._write_state(self._default_state())
            state = self._read_state()
            disk_dirs = {p.name for p in self.published_root.iterdir() if p.is_dir()}
            if disk_dirs != set(state["published"]):
                raise StateMismatchStop("published directories and budget ledger differ")
            for recording_id, row in state["published"].items():
                manifest = self.published_root / recording_id / "recording_manifest.json"
                if not manifest.is_file():
                    raise StateMismatchStop(f"missing manifest for published recording {recording_id}")
                parsed = json.loads(manifest.read_text(encoding="utf-8"))
                if int(parsed["recording_actual_file_bytes"]) != int(row["actual_file_bytes"]):
                    raise StateMismatchStop(f"published byte mismatch for {recording_id}")

    def _space_preflight(
        self,
        *,
        staged_file_bytes: int = 0,
        next_file_upper_bound: int = 0,
        next_allocated_upper_bound: int = 0,
    ) -> None:
        """Reserve the complete remaining writer budget plus the external peak.

        Real-time free space can only pause execution; it never changes a stride
        or a scientific budget.  Allocation rounding beyond file length is added
        explicitly for the next artifact.
        """
        observed_mode = self.limits.budget_semantics == "logical_hard_limit_with_observed_allocation"
        current_allocation = (
            self._last_observed_allocation if observed_mode else _tree_allocated_bytes(self.root)
        )
        physical_cap = self._physical_cap()
        if not observed_mode and current_allocation + next_allocated_upper_bound > physical_cap:
            raise HardLimitStop(
                f"pre-write allocation would exceed cap: current={current_allocation}, "
                f"increment={next_allocated_upper_bound}, cap={physical_cap}"
            )
        if observed_mode:
            # The planning charge is an approved engineering reserve, not a claimed
            # ext4 worst-case bound.  remaining excludes this next action so the
            # formula below charges it exactly once.
            planning_cap = self.limits.stage_planning_charge_bytes
            next_charge = next_allocated_upper_bound
            remaining_writer = max(0, planning_cap - current_allocation - next_charge)
        else:
            next_charge = 0
            remaining_writer = max(0, physical_cap - current_allocation)
        required = (
            self.limits.reserve_free_bytes
            + self.limits.nonwriter_remaining_peak_bytes
            + next_charge
            + remaining_writer
        )
        free = shutil.disk_usage(self.root).free
        if free < required:
            raise SpacePause(
                f"free={free}, required={required}, remaining_writer={remaining_writer}, "
                f"nonwriter_peak={self.limits.nonwriter_remaining_peak_bytes}, "
                f"reserve={self.limits.reserve_free_bytes}, current_writer_allocation={current_allocation}"
            )

    def _assert_writer_allocation(self, *, force_observation: bool = False) -> int:
        if (
            self.limits.budget_semantics == "logical_hard_limit_with_observed_allocation"
            and not force_observation
        ):
            return self._last_observed_allocation
        actual = _tree_allocated_bytes(self.root)
        self._last_observed_allocation = actual
        physical_cap = self._physical_cap()
        if (
            self.limits.budget_semantics == "strict_physical_prewrite"
            and actual > physical_cap
        ):
            raise HardLimitStop(
                f"writer-root allocation {actual} exceeds hard limit "
                f"{physical_cap}"
            )
        return actual

    def observe_allocation_checkpoint(self) -> int:
        """Measure the writer tree at a bounded checkpoint.

        In observed-allocation mode this is a risk-control measurement, not a
        retroactive physical fail-closed guarantee.  An over-planning result stops
        the whole run and preserves evidence.
        """
        actual = self._assert_writer_allocation(force_observation=True)
        if (
            self.limits.budget_semantics == "logical_hard_limit_with_observed_allocation"
            and actual > self.limits.stage_planning_charge_bytes
        ):
            raise ImplementationMismatchStop(
                f"observed writer allocation {actual} exceeds approved planning charge "
                f"{self.limits.stage_planning_charge_bytes}"
            )
        free = shutil.disk_usage(self.root).free
        if free < self.limits.reserve_free_bytes:
            raise SpacePause("free space is below the checkpoint low-water mark")
        return actual

    def begin_recording(self, recording_id: str, recording_hard_limit_bytes: int) -> "RecordingTransaction":
        self.observe_allocation_checkpoint()
        recording_id = _safe_id(recording_id, "recording_id")
        if len(recording_id.encode("utf-8")) > MAX_STAGING_RECORDING_ID_UTF8_BYTES:
            raise ValueError("recording_id is too long for recording.token staging component")
        if recording_hard_limit_bytes <= self.limits.manifest_hard_limit_bytes:
            raise ValueError("recording limit must exceed manifest hard limit")
        token = uuid.uuid4().hex
        staging_dir = self.staging_root / f"{recording_id}.{token}"
        allocated_cap = _round_up(recording_hard_limit_bytes, self.limits.filesystem_allocation_quantum)
        with _locked_file(self.lock_path):
            state = self._read_state()
            if state["reservations"]:
                raise NoClobberStop("another recording transaction is active; publication is intentionally serialized")
            if recording_id in state["published"] or (self.published_root / recording_id).exists():
                raise NoClobberStop(f"recording already published: {recording_id}")
            if any(v["recording_id"] == recording_id for v in state["reservations"].values()):
                raise NoClobberStop(f"recording already reserved: {recording_id}")
            published = sum(int(v["actual_file_bytes"]) for v in state["published"].values())
            reserved = sum(int(v["hard_limit_bytes"]) for v in state["reservations"].values())
            if published + reserved + recording_hard_limit_bytes > self.limits.fixed_data_budget_bytes:
                raise BudgetBreachStop("recording reservation would cross the fixed data budget")
            self._space_preflight(
                staged_file_bytes=0,
                next_allocated_upper_bound=self.limits.directory_entry_allocation_upper_bound_bytes,
            )
            staging_dir.mkdir(mode=0o700)
            _fsync_dir(self.staging_root)
            self._assert_writer_allocation()
            state["reservations"][token] = {
                "recording_id": recording_id,
                "hard_limit_bytes": recording_hard_limit_bytes,
                "allocated_upper_bound_bytes": allocated_cap,
                "staging_name": staging_dir.name,
                "created_unix_ns": time.time_ns(),
                "pid": os.getpid(),
            }
            self._write_state(state)
        return RecordingTransaction(self, token, recording_id, staging_dir, recording_hard_limit_bytes)

    def _commit(self, tx: "RecordingTransaction", manifest: dict) -> Path:
        destination = self.published_root / tx.recording_id
        with _locked_file(self.lock_path):
            state = self._read_state()
            reservation = state["reservations"].get(tx.token)
            if reservation is None or reservation["recording_id"] != tx.recording_id:
                raise StateMismatchStop("recording reservation missing or changed")
            actual = int(manifest["recording_actual_file_bytes"])
            published_without = sum(int(v["actual_file_bytes"]) for v in state["published"].values())
            if published_without + actual > self.limits.fixed_data_budget_bytes:
                raise BudgetBreachStop("actual recording bytes would cross fixed data budget")
            self._space_preflight(staged_file_bytes=actual)
            _rename_noreplace(tx.staging_dir, destination)
            _fsync_dir(self.published_root)
            del state["reservations"][tx.token]
            state["published"][tx.recording_id] = {
                "actual_file_bytes": actual,
                "actual_allocated_bytes": int(manifest["recording_actual_allocated_bytes"]),
                "manifest_sha256": _sha256(_canonical_json(manifest)),
                "published_unix_ns": time.time_ns(),
            }
            self._write_state(state)
            self.observe_allocation_checkpoint()
        return destination


class RecordingTransaction:
    def __init__(self, coordinator: BudgetCoordinator, token: str, recording_id: str, staging_dir: Path, hard_limit: int):
        self.coordinator = coordinator
        self.token = token
        self.recording_id = recording_id
        self.staging_dir = staging_dir
        self.hard_limit = hard_limit
        self.records: List[ArtifactRecord] = []
        self.closed = False

    @property
    def staged_file_bytes(self) -> int:
        return sum(r.actual_file_bytes for r in self.records)

    @property
    def staged_allocated_bytes(self) -> int:
        return sum(r.actual_allocated_bytes for r in self.records)

    def write_bytes(
        self,
        relative_path: str,
        data: bytes,
        *,
        component: str,
        hard_limit_bytes: int,
        billing_units: Optional[Mapping[str, int]] = None,
        attributed_bytes: Optional[Mapping[str, int]] = None,
    ) -> ArtifactRecord:
        if self.closed:
            raise AdapterStop("transaction is closed")
        rel = Path(relative_path)
        if rel.is_absolute() or ".." in rel.parts or not rel.parts:
            raise ValueError(f"unsafe relative artifact path: {relative_path!r}")
        if len(rel.parts) > MAX_RELATIVE_PATH_DEPTH:
            raise ValueError("artifact path exceeds frozen relative depth")
        if len(rel.as_posix().encode("utf-8")) > MAX_RELATIVE_PATH_UTF8_BYTES:
            raise ValueError("artifact relative path exceeds UTF-8 byte cap")
        if any(len(part.encode("utf-8")) > MAX_PATH_COMPONENT_UTF8_BYTES for part in rel.parts):
            raise ValueError("artifact path component exceeds UTF-8 byte cap")
        manifest_half = self.coordinator.limits.manifest_hard_limit_bytes // 2
        max_records = max(0, (manifest_half - 2) // (MIN_ARTIFACT_RECORD_CANONICAL_BYTES + 1))
        if len(self.records) + 1 > max_records:
            raise HardLimitStop("artifact count would exceed manifest-derived hard ceiling")
        if hard_limit_bytes <= 0:
            raise ValueError("artifact hard limit must be positive")
        if len(data) > hard_limit_bytes:
            raise HardLimitStop(f"serialized image exceeds frozen limit for {relative_path}")
        alloc_bound = _round_up(hard_limit_bytes, self.coordinator.limits.filesystem_allocation_quantum)
        prospective = self.staged_file_bytes + hard_limit_bytes + self.coordinator.limits.manifest_hard_limit_bytes
        if prospective > self.hard_limit:
            raise HardLimitStop("next artifact hard limit would cross recording reservation")
        self.coordinator._space_preflight(
            staged_file_bytes=self.staged_file_bytes,
            next_file_upper_bound=hard_limit_bytes,
            next_allocated_upper_bound=(
                _round_up(len(data), self.coordinator.limits.filesystem_allocation_quantum)
                + self.coordinator.limits.directory_entry_allocation_upper_bound_bytes
            ),
        )
        target = self.staging_dir / rel
        _mkdir_chain_durable(self.staging_dir, target.parent, self.coordinator)
        self.coordinator._space_preflight(
            next_file_upper_bound=len(data),
            next_allocated_upper_bound=(
                _round_up(len(data), self.coordinator.limits.filesystem_allocation_quantum)
                + self.coordinator.limits.directory_entry_allocation_upper_bound_bytes
            ),
        )
        if target.exists() or target.is_symlink():
            raise NoClobberStop(f"staging artifact exists: {relative_path}")
        with open(target, "xb") as handle:
            view = memoryview(data)
            offset = 0
            while offset < len(view):
                next_offset = min(offset + 1024 * 1024, len(view))
                if next_offset > hard_limit_bytes:
                    raise ImplementationMismatchStop("chunk writer crossed hard limit")
                handle.write(view[offset:next_offset])
                offset = next_offset
            handle.flush()
            os.fsync(handle.fileno())
        _fsync_dir(target.parent)
        actual = target.stat().st_size
        if actual != len(data) or actual > hard_limit_bytes:
            raise ImplementationMismatchStop("published staging size differs from checked image")
        allocated = _allocated_bytes(target)
        if (
            self.coordinator.limits.budget_semantics == "strict_physical_prewrite"
            and allocated > alloc_bound
        ):
            raise ImplementationMismatchStop("filesystem allocation exceeded frozen rounded bound")
        if self.coordinator.limits.budget_semantics == "logical_hard_limit_with_observed_allocation":
            # No overwrite is allowed, so this file allocation is a monotone local
            # increment. Directory/extent overhead not exposed on the file is
            # reconciled by the recording-boundary tree checkpoint.
            self.coordinator._last_observed_allocation += allocated
            if self.coordinator._last_observed_allocation > self.coordinator.limits.stage_planning_charge_bytes:
                raise ImplementationMismatchStop("observed file allocation crossed stage planning charge")
        units = {str(k): int(v) for k, v in (billing_units or {}).items()}
        if any(v < 0 for v in units.values()):
            raise ValueError("billing units must be non-negative")
        attribution = {str(k): int(v) for k, v in (attributed_bytes or {component: actual}).items()}
        if any(v < 0 for v in attribution.values()) or sum(attribution.values()) != actual:
            raise ValueError("attributed bytes must be non-negative and close exactly to physical file bytes")
        record = ArtifactRecord(
            relative_path=rel.as_posix(),
            component=_safe_id(component, "component"),
            actual_file_bytes=actual,
            actual_allocated_bytes=allocated,
            hard_limit_bytes=hard_limit_bytes,
            allocated_upper_bound_bytes=alloc_bound,
            sha256=_sha256(data),
            billing_units=units,
            attributed_bytes=attribution,
        )
        self.records.append(record)
        self.coordinator._assert_writer_allocation()
        return record

    def commit(self, extra_manifest: Optional[Mapping[str, object]] = None) -> Path:
        if self.closed:
            raise AdapterStop("transaction is closed")
        manifest_without_self = {
            "schema": "bounded-writer-recording-manifest-v1",
            "recording_id": self.recording_id,
            "frozen_limits": asdict(self.coordinator.limits),
            "recording_hard_limit_bytes": self.hard_limit,
            "artifacts": [asdict(r) for r in self.records],
            "extra": dict(extra_manifest or {}),
        }
        manifest_bytes = _canonical_json(manifest_without_self)
        self.write_bytes(
            "recording_manifest.payload.json",
            manifest_bytes,
            component="manifest_payload",
            hard_limit_bytes=self.coordinator.limits.manifest_hard_limit_bytes // 2,
            billing_units={"artifact_count": 1, "logical_payload_bytes": len(manifest_bytes)},
        )
        # Final manifest includes every physical artifact except itself; its own exact
        # bytes are solved by a bounded fixed-point loop before any manifest write.
        final = dict(manifest_without_self)
        final["artifacts"] = [asdict(r) for r in self.records]
        for _ in range(8):
            probe = dict(final)
            probe["recording_actual_file_bytes"] = self.staged_file_bytes + len(_canonical_json(probe))
            probe["recording_actual_allocated_bytes"] = self.staged_allocated_bytes + _round_up(
                len(_canonical_json(probe)), self.coordinator.limits.filesystem_allocation_quantum
            )
            data = _canonical_json(probe)
            if probe == final:
                break
            final = probe
        data = _canonical_json(final)
        if len(data) > self.coordinator.limits.manifest_hard_limit_bytes // 2:
            raise HardLimitStop("final manifest exceeds reserved manifest limit")
        # The manifest is written last; no later flush/close can enlarge earlier artifacts.
        manifest_limit = self.coordinator.limits.manifest_hard_limit_bytes // 2
        self.coordinator._space_preflight(
            staged_file_bytes=self.staged_file_bytes,
            next_file_upper_bound=len(data),
            next_allocated_upper_bound=(
                _round_up(len(data), self.coordinator.limits.filesystem_allocation_quantum)
                + self.coordinator.limits.directory_entry_allocation_upper_bound_bytes
            ),
        )
        path = self.staging_dir / "recording_manifest.json"
        with open(path, "xb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        _fsync_dir(path.parent)
        actual_total = sum(p.stat().st_size for p in self.staging_dir.rglob("*") if p.is_file())
        allocated_total = sum(_allocated_bytes(p) for p in self.staging_dir.rglob("*") if p.is_file())
        if actual_total != int(final["recording_actual_file_bytes"]):
            raise ImplementationMismatchStop("final manifest fixed-point size mismatch")
        if actual_total > self.hard_limit:
            raise HardLimitStop("actual recording bytes exceed recording hard limit")
        final["recording_actual_allocated_bytes"] = allocated_total
        # Re-emit once with measured allocation; length must remain stable.
        rewritten = _canonical_json(final)
        if len(rewritten) != path.stat().st_size:
            raise ImplementationMismatchStop("allocation field changed final manifest extent")
        with open(path, "r+b") as handle:
            handle.write(rewritten)
            handle.flush()
            os.fsync(handle.fileno())
        _fsync_dir(path.parent)
        _fsync_dir(self.staging_dir)
        destination = self.coordinator._commit(self, final)
        self.closed = True
        return destination


def verify_published_recording(path: Path) -> dict:
    path = Path(path)
    manifest_path = path / "recording_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for row in manifest["artifacts"]:
        artifact = path / row["relative_path"]
        if not artifact.is_file() or artifact.is_symlink():
            raise StateMismatchStop(f"invalid published artifact: {artifact}")
        data = artifact.read_bytes()
        if len(data) != int(row["actual_file_bytes"]) or _sha256(data) != row["sha256"]:
            raise StateMismatchStop(f"artifact hash/size mismatch: {artifact}")
    actual_total = sum(p.stat().st_size for p in path.rglob("*") if p.is_file())
    if actual_total != int(manifest["recording_actual_file_bytes"]):
        raise StateMismatchStop("published recording total does not close")
    return manifest

