#!/usr/bin/env python3
"""Single-writer cross-stage reservation ledger and local RPC service.

Only :class:`LedgerScheduler` opens SQLite.  Workers use ledger_client.py over a
local socket, so reservation admission and registration occur in one SQLite
transaction owned by the scheduler process.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import socket
import socketserver
import sqlite3
import stat
import struct
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Mapping


SCHEMA_VERSION = 1
COUNTED_STATES = ("ACTIVE", "HELD")
SYNC_CONTROLLER_SHA256 = "e19b4b3c23453191797b2e751f1314d35ed1a1b491cc9ddb28d972faa100ad32"
SYNC_GATE_SHA256 = "ab0133e1d1dc487a39a464842b7b87f5006c11b80c069c2331049d9e403f2ccf"
SYNC_EVIDENCE_SCHEMA = "task-c-synchronous-exit-evidence-v1"


class LedgerError(RuntimeError):
    code = "LEDGER_ERROR"


class BudgetRejected(LedgerError):
    code = "PROJECT_BUDGET_REJECTED"


class DiskRejected(LedgerError):
    code = "DISK_GATE_REJECTED"


class ExtensionRequired(LedgerError):
    code = "EXTENSION_REQUIRED"


class StateRejected(LedgerError):
    code = "STATE_REJECTED"


class ConfigRejected(LedgerError):
    code = "CONFIG_REJECTED"


def _now_ns() -> int:
    return time.time_ns()


def _canonical_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _safe_resolve_under(root: Path, value: str | Path) -> Path:
    root = root.resolve()
    target = Path(value).resolve()
    if target != root and root not in target.parents:
        raise ConfigRejected(f"path escapes project root: {target}")
    return target


def _tree_allocated_bytes(root: Path) -> int:
    if not root.exists() or root.is_symlink():
        raise ConfigRejected(f"legacy committed path is missing or a symlink: {root}")
    total = 0
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            raise ConfigRejected(f"symlink in legacy committed tree: {path}")
        stat_result = path.stat()
        blocks = getattr(stat_result, "st_blocks", None)
        total += int(blocks * 512 if blocks is not None else stat_result.st_size)
    return total


def _tree_state(root: Path) -> dict[str, Any]:
    """Return a stable metadata snapshot without changing or opening files for write."""
    if not root.exists() or root.is_symlink():
        raise StateRejected(f"residual root is missing or a symlink: {root}")
    rows: list[tuple[str, str, int, int, int]] = []
    logical = allocated = files = 0
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            raise StateRejected(f"symlink in residual tree: {path}")
        st = path.stat()
        blocks = getattr(st, "st_blocks", None)
        alloc = int(blocks * 512 if blocks is not None else (st.st_size if path.is_file() else 0))
        relative = "." if path == root else path.relative_to(root).as_posix()
        kind = "f" if path.is_file() else "d" if path.is_dir() else "o"
        rows.append((relative, kind, int(st.st_size), alloc, int(st.st_mtime_ns)))
        allocated += alloc
        if path.is_file():
            files += 1
            logical += int(st.st_size)
    encoded = _canonical_json(rows).encode("utf-8")
    return {
        "actual_allocated_bytes": allocated,
        "logical_file_bytes": logical,
        "file_count": files,
        "entry_count": len(rows),
        "tree_state_sha256": hashlib.sha256(encoded).hexdigest(),
    }


def _path_is_under(root: Path, candidate: Path) -> bool:
    try:
        root = root.resolve()
        candidate = candidate.resolve()
    except (FileNotFoundError, OSError):
        return False
    return candidate == root or root in candidate.parents


def _proc_start_ticks(pid: int) -> int | None:
    try:
        raw = Path(f"/proc/{pid}/stat").read_text(encoding="utf-8")
        # Fields after the last ')' start at proc field 3; starttime is field 22.
        return int(raw[raw.rfind(")") + 2:].split()[19])
    except (FileNotFoundError, ProcessLookupError, PermissionError, OSError, ValueError, IndexError):
        return None


def _strict_process_identity(pid: int) -> dict[str, Any]:
    """Read one Linux PID identity without treating unreadable state as exit."""
    proc = Path("/proc")
    if not proc.is_dir():
        raise StateRejected("/proc is required for worker identity verification")
    entry = proc / str(pid)
    try:
        raw = (entry / "stat").read_text(encoding="utf-8")
    except (FileNotFoundError, ProcessLookupError):
        return {"pid": int(pid), "exists": False, "start_ticks": None}
    except (PermissionError, OSError) as exc:
        raise StateRejected(f"worker identity is unreadable for pid {pid}: {type(exc).__name__}") from exc
    try:
        start_ticks = int(raw[raw.rfind(")") + 2:].split()[19])
    except (ValueError, IndexError) as exc:
        raise StateRejected(f"worker identity stat is malformed for pid {pid}") from exc
    return {"pid": int(pid), "exists": True, "start_ticks": start_ticks}


def _processes_referencing(root: Path, ignore_pids: set[int]) -> list[dict[str, Any]]:
    """Conservative Linux quiescence check; any unreadable live process is harmless.

    The project writer contract passes its output root on the command line.  We also
    inspect cwd and open descriptors for same-user processes.  This is an engineering
    stop control, not an absolute filesystem proof.
    """
    proc = Path("/proc")
    if not proc.is_dir():
        raise StateRejected("/proc is required for held-reservation worker-exit verification")
    root_text = str(root.resolve())
    found: list[dict[str, Any]] = []
    for entry in proc.iterdir():
        if not entry.name.isdigit():
            continue
        pid = int(entry.name)
        if pid in ignore_pids:
            continue
        reasons: list[str] = []
        try:
            cmdline = (entry / "cmdline").read_bytes().replace(b"\0", b" ").decode("utf-8", "replace")
            if root_text in cmdline:
                reasons.append("cmdline")
        except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
            pass
        try:
            if _path_is_under(root, Path(os.readlink(entry / "cwd"))):
                reasons.append("cwd")
        except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
            pass
        try:
            for fd in (entry / "fd").iterdir():
                try:
                    target = os.readlink(fd)
                    if target.endswith(" (deleted)"):
                        target = target[:-10]
                    if target.startswith("/") and _path_is_under(root, Path(target)):
                        reasons.append(f"fd:{fd.name}")
                        break
                except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
                    continue
        except (FileNotFoundError, ProcessLookupError, PermissionError, OSError):
            pass
        if reasons:
            found.append({"pid": pid, "start_ticks": _proc_start_ticks(pid), "reasons": sorted(set(reasons))})
    return found


def _strict_same_user_process_scan(
    root: Path, ignore_pids: set[int], watched_command_paths: tuple[str, ...]
) -> dict[str, Any]:
    """Inspect every visible same-user process and report incomplete evidence."""
    proc = Path("/proc")
    if not proc.is_dir() or not hasattr(os, "geteuid"):
        raise StateRejected("complete same-user process scan requires Linux /proc and geteuid")
    expected_uid = int(os.geteuid())
    root_text = str(root.resolve())
    references: list[dict[str, Any]] = []
    unreadable: list[dict[str, Any]] = []
    scanned = 0
    for entry in proc.iterdir():
        if not entry.name.isdigit():
            continue
        pid = int(entry.name)
        if pid in ignore_pids:
            continue
        try:
            status = (entry / "status").read_text(encoding="utf-8")
        except (FileNotFoundError, ProcessLookupError):
            continue
        except (PermissionError, OSError) as exc:
            unreadable.append({"pid": pid, "surface": "status", "error": type(exc).__name__})
            continue
        uid_line = next((line for line in status.splitlines() if line.startswith("Uid:")), None)
        try:
            process_uids = [int(value) for value in uid_line.split()[1:]] if uid_line else []
        except ValueError:
            process_uids = []
        if not process_uids:
            unreadable.append({"pid": pid, "surface": "status_uid", "error": "MALFORMED"})
            continue
        if expected_uid not in process_uids:
            continue
        scanned += 1
        reasons: list[str] = []
        try:
            cmdline = (entry / "cmdline").read_bytes().replace(b"\0", b" ").decode("utf-8", "replace")
            if root_text in cmdline:
                reasons.append("cmdline")
            for watched in watched_command_paths:
                if watched in cmdline:
                    reasons.append(f"watched_cmdline:{watched}")
        except (FileNotFoundError, ProcessLookupError):
            continue
        except (PermissionError, OSError) as exc:
            unreadable.append({"pid": pid, "surface": "cmdline", "error": type(exc).__name__})
        try:
            if _path_is_under(root, Path(os.readlink(entry / "cwd"))):
                reasons.append("cwd")
        except (FileNotFoundError, ProcessLookupError):
            continue
        except (PermissionError, OSError) as exc:
            unreadable.append({"pid": pid, "surface": "cwd", "error": type(exc).__name__})
        try:
            descriptors = list((entry / "fd").iterdir())
        except (FileNotFoundError, ProcessLookupError):
            continue
        except (PermissionError, OSError) as exc:
            unreadable.append({"pid": pid, "surface": "fd_directory", "error": type(exc).__name__})
            descriptors = []
        for fd in descriptors:
            try:
                target = os.readlink(fd)
                if target.endswith(" (deleted)"):
                    target = target[:-10]
                if target.startswith("/") and _path_is_under(root, Path(target)):
                    reasons.append(f"fd:{fd.name}")
                    break
            except (FileNotFoundError, ProcessLookupError):
                continue
            except (PermissionError, OSError) as exc:
                unreadable.append({"pid": pid, "surface": f"fd:{fd.name}", "error": type(exc).__name__})
        if reasons:
            references.append({
                "pid": pid,
                "start_ticks": _proc_start_ticks(pid),
                "reasons": sorted(set(reasons)),
            })
    return {
        "complete": not unreadable,
        "scope": "all_visible_same_euid_processes",
        "euid": expected_uid,
        "scanned_process_count": scanned,
        "ignored_pids": sorted(ignore_pids),
        "watched_command_paths": list(watched_command_paths),
        "references": references,
        "unreadable": unreadable,
    }


@dataclass(frozen=True)
class Budget:
    name: str
    cap_bytes: int
    fixed_overhead_bytes: int


@dataclass(frozen=True)
class LedgerConfig:
    project_root: Path
    ledger_path: Path
    reserve_free_bytes: int
    budgets: Mapping[str, Budget]
    legacy_committed: tuple[Mapping[str, Any], ...]
    endpoint: Mapping[str, Any]
    allocation_quantum_bytes: int
    per_artifact_allocation_margin_bytes: int

    @classmethod
    def load(cls, path: Path) -> "LedgerConfig":
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        if raw.get("schema") != "cross-stage-budget-config-v1":
            raise ConfigRejected("unsupported config schema")
        project_root = Path(raw["project_root"]).resolve()
        ledger_path = _safe_resolve_under(project_root, raw["ledger_path"])
        reserve = int(raw["reserve_free_bytes"])
        if reserve != 4_000_000_000_000:
            raise ConfigRejected("the production reserve must be exactly decimal 4 TB")
        budgets: dict[str, Budget] = {}
        for name, row in raw["budgets"].items():
            cap = int(row["cap_bytes"])
            fixed = int(row["fixed_overhead_bytes"])
            if cap <= 0 or fixed < 0 or fixed >= cap:
                raise ConfigRejected(f"invalid budget {name}")
            budgets[name] = Budget(name, cap, fixed)
        expected_caps = {
            "scenes": 900_000_000_000,
            "wayformer_h5": 2_250_000_000_000,
            "autobot_h5": 1_100_000_000_000,
        }
        if {k: v.cap_bytes for k, v in budgets.items()} != expected_caps:
            raise ConfigRejected("production stage caps differ from registered values")
        legacy: list[Mapping[str, Any]] = []
        for row in raw.get("legacy_committed", []):
            stage = str(row["stage"])
            if stage not in budgets:
                raise ConfigRejected(f"legacy artifact has unknown stage {stage}")
            actual = int(row["actual_allocated_bytes"])
            if actual < 0:
                raise ConfigRejected("negative legacy committed bytes")
            legacy.append({**row, "stage": stage, "actual_allocated_bytes": actual})
        quantum = int(raw.get("allocation_quantum_bytes", 4096))
        margin = int(raw.get("per_artifact_allocation_margin_bytes", 65536))
        if quantum <= 0 or margin < 0:
            raise ConfigRejected("invalid allocation risk-control values")
        endpoint = dict(raw["endpoint"])
        if endpoint.get("kind") not in {"unix", "tcp"}:
            raise ConfigRejected("endpoint kind must be unix or tcp")
        if endpoint["kind"] == "unix":
            _safe_resolve_under(project_root, endpoint["path"])
        return cls(project_root, ledger_path, reserve, budgets, tuple(legacy), endpoint, quantum, margin)


class LedgerScheduler:
    """The only component allowed to open the ledger database."""

    def __init__(self, config: LedgerConfig, disk_free: Callable[[Path], int] | None = None,
                 process_refs: Callable[[Path, set[int]], list[dict[str, Any]]] | None = None,
                 sleeper: Callable[[float], None] | None = None,
                 process_identity: Callable[[int], Mapping[str, Any]] | None = None,
                 process_scan: Callable[[Path, set[int], tuple[str, ...]], Mapping[str, Any]] | None = None):
        self.config = config
        self._disk_free = disk_free or (lambda p: shutil.disk_usage(p).free)
        self._process_refs = process_refs or _processes_referencing
        self._sleep = sleeper or time.sleep
        self._process_identity = process_identity or _strict_process_identity
        self._process_scan = process_scan or _strict_same_user_process_scan
        config.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(config.ledger_path, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=FULL")
        self.db.execute("PRAGMA foreign_keys=ON")
        self._initialize()

    def close(self) -> None:
        self.db.close()

    def _initialize(self) -> None:
        self.db.executescript(
            """
            CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS budgets(
              stage TEXT PRIMARY KEY, cap_bytes INTEGER NOT NULL, fixed_overhead_bytes INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS reservations(
              token TEXT PRIMARY KEY, task_id TEXT NOT NULL UNIQUE, stage TEXT NOT NULL,
              component TEXT NOT NULL, output_root TEXT NOT NULL,
              reserved_bytes INTEGER NOT NULL, actual_written_bytes INTEGER NOT NULL DEFAULT 0,
              state TEXT NOT NULL, created_unix_ns INTEGER NOT NULL, updated_unix_ns INTEGER NOT NULL,
              FOREIGN KEY(stage) REFERENCES budgets(stage));
            CREATE TABLE IF NOT EXISTS artifacts(
              artifact_id TEXT PRIMARY KEY, task_id TEXT NOT NULL, stage TEXT NOT NULL,
              component TEXT NOT NULL, path TEXT NOT NULL UNIQUE,
              actual_allocated_bytes INTEGER NOT NULL, sha256 TEXT,
              committed_unix_ns INTEGER NOT NULL, source TEXT NOT NULL,
              FOREIGN KEY(stage) REFERENCES budgets(stage));
            CREATE TABLE IF NOT EXISTS events(
              sequence INTEGER PRIMARY KEY AUTOINCREMENT, unix_ns INTEGER NOT NULL,
              kind TEXT NOT NULL, task_id TEXT, stage TEXT, payload_json TEXT NOT NULL);
            """
        )
        with self._tx():
            existing = self.db.execute("SELECT value FROM metadata WHERE key='schema_version'").fetchone()
            if existing is None:
                self.db.execute("INSERT INTO metadata VALUES('schema_version', ?)", (str(SCHEMA_VERSION),))
                self.db.execute("INSERT INTO metadata VALUES('config_json', ?)", (self._config_identity(),))
                for budget in self.config.budgets.values():
                    self.db.execute(
                        "INSERT INTO budgets VALUES(?,?,?)",
                        (budget.name, budget.cap_bytes, budget.fixed_overhead_bytes),
                    )
                for row in self.config.legacy_committed:
                    if bool(row.get("verify_existing_at_start", False)):
                        observed = _tree_allocated_bytes(Path(str(row["path"])))
                        if observed != int(row["actual_allocated_bytes"]):
                            raise ConfigRejected(
                                f"legacy occupancy changed for {row['path']}: "
                                f"configured={row['actual_allocated_bytes']} observed={observed}"
                            )
                    self.db.execute(
                        "INSERT INTO artifacts VALUES(?,?,?,?,?,?,?,?,?)",
                        (
                            str(row["artifact_id"]), str(row.get("task_id", "legacy-baseline")), row["stage"],
                            str(row.get("component", "legacy_published")), str(row["path"]),
                            int(row["actual_allocated_bytes"]), row.get("sha256"), _now_ns(), "LEGACY_BASELINE",
                        ),
                    )
                self._event("ledger_initialized", payload={"legacy_entries": len(self.config.legacy_committed)})
            else:
                if int(existing["value"]) != SCHEMA_VERSION:
                    raise ConfigRejected("ledger schema version mismatch")
                saved = self.db.execute("SELECT value FROM metadata WHERE key='config_json'").fetchone()["value"]
                if saved != self._config_identity():
                    raise ConfigRejected("existing ledger is bound to a different config")

    def _config_identity(self) -> str:
        return _canonical_json({
            "project_root": str(self.config.project_root),
            "reserve_free_bytes": self.config.reserve_free_bytes,
            "budgets": {k: {"cap_bytes": v.cap_bytes, "fixed_overhead_bytes": v.fixed_overhead_bytes}
                        for k, v in sorted(self.config.budgets.items())},
            "legacy_committed": list(self.config.legacy_committed),
        })

    class _Tx:
        def __init__(self, outer: "LedgerScheduler"):
            self.outer = outer
        def __enter__(self):
            self.outer.db.execute("BEGIN IMMEDIATE")
        def __exit__(self, typ, value, tb):
            self.outer.db.execute("ROLLBACK" if typ else "COMMIT")

    def _tx(self) -> "LedgerScheduler._Tx":
        return self._Tx(self)

    def _event(self, kind: str, task_id: str | None = None, stage: str | None = None,
               payload: Mapping[str, Any] | None = None) -> None:
        self.db.execute(
            "INSERT INTO events(unix_ns,kind,task_id,stage,payload_json) VALUES(?,?,?,?,?)",
            (_now_ns(), kind, task_id, stage, _canonical_json(dict(payload or {}))),
        )

    def _budget_usage(self, stage: str) -> dict[str, int]:
        budget = self.config.budgets.get(stage)
        if budget is None:
            raise StateRejected(f"unknown stage: {stage}")
        committed = int(self.db.execute(
            "SELECT COALESCE(SUM(actual_allocated_bytes),0) n FROM artifacts WHERE stage=?", (stage,)
        ).fetchone()["n"])
        reserved = int(self.db.execute(
            "SELECT COALESCE(SUM(reserved_bytes),0) n FROM reservations WHERE stage=? AND state IN ('ACTIVE','HELD')",
            (stage,),
        ).fetchone()["n"])
        return {"cap_bytes": budget.cap_bytes, "fixed_overhead_bytes": budget.fixed_overhead_bytes,
                "committed_bytes": committed, "reserved_bytes": reserved}

    def _inflight_unwritten(self) -> int:
        return int(self.db.execute(
            "SELECT COALESCE(SUM(MAX(reserved_bytes-actual_written_bytes,0)),0) n "
            "FROM reservations WHERE state IN ('ACTIVE','HELD')"
        ).fetchone()["n"])

    def _read_free(self) -> int:
        return int(self._disk_free(self.config.project_root))

    def _check_project_gate(self, stage: str, additional: int) -> dict[str, int]:
        usage = self._budget_usage(stage)
        projected = usage["committed_bytes"] + usage["reserved_bytes"] + usage["fixed_overhead_bytes"] + additional
        if projected > usage["cap_bytes"]:
            raise BudgetRejected(
                f"{stage}: committed={usage['committed_bytes']} + reserved={usage['reserved_bytes']} + "
                f"fixed={usage['fixed_overhead_bytes']} + next={additional} > cap={usage['cap_bytes']}"
            )
        return {**usage, "next_bytes": additional, "projected_bytes": projected}

    def _check_disk_gate(self, additional: int) -> dict[str, int]:
        free = self._read_free()  # df is read for every dispatch/extension/checkpoint.
        unwritten = self._inflight_unwritten()
        projected = free - unwritten - additional
        if projected < self.config.reserve_free_bytes:
            raise DiskRejected(
                f"free={free} - inflight_unwritten={unwritten} - next={additional} "
                f"< reserve={self.config.reserve_free_bytes}"
            )
        return {"current_free_bytes": free, "inflight_unwritten_bytes": unwritten,
                "next_bytes": additional, "projected_free_bytes": projected,
                "reserve_free_bytes": self.config.reserve_free_bytes}

    def reserve(self, *, task_id: str, stage: str, component: str, output_root: str,
                bytes_requested: int) -> dict[str, Any]:
        amount = int(bytes_requested)
        if amount <= 0:
            raise StateRejected("reservation must be positive")
        output = _safe_resolve_under(self.config.project_root, output_root)
        token = uuid.uuid4().hex
        with self._tx():
            project = self._check_project_gate(stage, amount)
            disk = self._check_disk_gate(amount)
            now = _now_ns()
            self.db.execute(
                "INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                (token, task_id, stage, component, str(output), amount, 0, "ACTIVE", now, now),
            )
            self._event("reservation_created", task_id, stage, {"token": token, "bytes": amount, "disk": disk})
        return {"token": token, "task_id": task_id, "stage": stage, "reserved_bytes": amount,
                "project_gate": project, "disk_gate": disk}

    def extend(self, *, token: str, additional_bytes: int) -> dict[str, Any]:
        additional = int(additional_bytes)
        if additional <= 0:
            raise StateRejected("extension must be positive")
        with self._tx():
            row = self._reservation(token, active_only=True)
            project = self._check_project_gate(row["stage"], additional)
            disk = self._check_disk_gate(additional)
            total = int(row["reserved_bytes"]) + additional
            self.db.execute("UPDATE reservations SET reserved_bytes=?, updated_unix_ns=? WHERE token=?",
                            (total, _now_ns(), token))
            self._event("reservation_extended", row["task_id"], row["stage"],
                        {"token": token, "additional_bytes": additional, "reserved_bytes": total, "disk": disk})
        return {"token": token, "reserved_bytes": total, "project_gate": project, "disk_gate": disk}

    def authorize_write(self, *, token: str, actual_written_bytes: int,
                        next_write_bytes: int) -> dict[str, Any]:
        actual = int(actual_written_bytes)
        upcoming = int(next_write_bytes)
        if actual < 0 or upcoming < 0:
            raise StateRejected("write checkpoint bytes must be non-negative")
        with self._tx():
            row = self._reservation(token, active_only=True)
            previous = int(row["actual_written_bytes"])
            if actual < previous:
                raise StateRejected("actual_written_bytes must be monotone")
            reserved = int(row["reserved_bytes"])
            if actual > reserved or actual + upcoming > reserved:
                need = max(0, actual + upcoming - reserved)
                raise ExtensionRequired(f"request at least {need} additional bytes before writing")
            self.db.execute("UPDATE reservations SET actual_written_bytes=?, updated_unix_ns=? WHERE token=?",
                            (actual, _now_ns(), token))
            # Current df already includes actual bytes. Only not-yet-written reservation remains are subtracted.
            disk = self._check_disk_gate(0)
            self._event("write_authorized", row["task_id"], row["stage"],
                        {"token": token, "actual_written_bytes": actual, "next_write_bytes": upcoming,
                         "disk": disk})
        return {"token": token, "authorized": True, "reserved_bytes": reserved,
                "actual_written_bytes": actual, "next_write_bytes": upcoming, "disk_gate": disk}

    def commit(self, *, token: str, actual_allocated_bytes: int, artifact_path: str,
               sha256: str | None = None) -> dict[str, Any]:
        actual = int(actual_allocated_bytes)
        if actual < 0:
            raise StateRejected("negative committed bytes")
        path = _safe_resolve_under(self.config.project_root, artifact_path)
        with self._tx():
            row = self._reservation(token, active_only=True)
            if actual > int(row["reserved_bytes"]):
                raise ExtensionRequired(f"request {actual-int(row['reserved_bytes'])} additional bytes before commit")
            if actual < int(row["actual_written_bytes"]):
                raise StateRejected("commit cannot shrink below last observed bytes")
            artifact_id = uuid.uuid4().hex
            self.db.execute(
                "INSERT INTO artifacts VALUES(?,?,?,?,?,?,?,?,?)",
                (artifact_id, row["task_id"], row["stage"], row["component"], str(path), actual,
                 sha256, _now_ns(), "PRODUCTION_COMMIT"),
            )
            self.db.execute("UPDATE reservations SET actual_written_bytes=?, state='COMMITTED', updated_unix_ns=? WHERE token=?",
                            (actual, _now_ns(), token))
            self._event("reservation_committed", row["task_id"], row["stage"],
                        {"token": token, "artifact_id": artifact_id, "actual_allocated_bytes": actual})
        return {"token": token, "artifact_id": artifact_id, "committed_bytes": actual, "path": str(path)}

    def hold(self, *, token: str, actual_written_bytes: int, reason: str) -> dict[str, Any]:
        actual = int(actual_written_bytes)
        with self._tx():
            row = self._reservation(token, active_only=True)
            if actual < int(row["actual_written_bytes"]) or actual > int(row["reserved_bytes"]):
                raise StateRejected("invalid held-byte checkpoint")
            self.db.execute("UPDATE reservations SET actual_written_bytes=?, state='HELD', updated_unix_ns=? WHERE token=?",
                            (actual, _now_ns(), token))
            self._event("reservation_held", row["task_id"], row["stage"],
                        {"token": token, "actual_written_bytes": actual, "reason": str(reason)})
        return {"token": token, "state": "HELD", "actual_written_bytes": actual,
                "reserved_bytes": int(row["reserved_bytes"])}

    def _token_event_history(self, token: str, row: sqlite3.Row) -> dict[str, Any]:
        """Return complete scheduler event evidence for one reservation token."""
        matched: list[dict[str, Any]] = []
        for event in self.db.execute(
            "SELECT sequence,kind,task_id,stage,payload_json FROM events ORDER BY sequence"
        ):
            try:
                payload = json.loads(event["payload_json"])
            except (TypeError, json.JSONDecodeError) as exc:
                raise StateRejected(
                    f"event evidence is malformed at sequence {event['sequence']}"
                ) from exc
            if not isinstance(payload, dict):
                raise StateRejected(f"event evidence is not an object at sequence {event['sequence']}")
            if payload.get("token") != token:
                continue
            if event["task_id"] != row["task_id"] or event["stage"] != row["stage"]:
                raise StateRejected("token event task/stage binding mismatch")
            matched.append({
                "sequence": int(event["sequence"]),
                "kind": str(event["kind"]),
                "task_id": str(event["task_id"]),
                "stage": str(event["stage"]),
                "payload": payload,
            })
        kinds = [event["kind"] for event in matched]
        if kinds.count("reservation_created") != 1 or kinds.count("reservation_held") != 1:
            raise StateRejected("uncreated close requires exactly one created and one held event")
        if set(kinds) != {"reservation_created", "reservation_held"}:
            raise StateRejected(f"uncreated close rejects additional token events: {kinds}")
        created = next(event for event in matched if event["kind"] == "reservation_created")
        held = next(event for event in matched if event["kind"] == "reservation_held")
        if created["sequence"] >= held["sequence"]:
            raise StateRejected("reservation event order is invalid")
        try:
            created_bytes = int(created["payload"].get("bytes", -1))
            held_bytes = int(held["payload"].get("actual_written_bytes", -1))
        except (TypeError, ValueError) as exc:
            raise StateRejected("reservation event byte evidence is invalid") from exc
        if created_bytes != int(row["reserved_bytes"]):
            raise StateRejected("reservation_created byte evidence does not match reservation")
        if held_bytes != 0:
            raise StateRejected("reservation_held event does not prove a zero-byte checkpoint")
        encoded = _canonical_json(matched).encode("utf-8")
        return {
            "matching_event_count": len(matched),
            "sequences": [event["sequence"] for event in matched],
            "kinds": kinds,
            "write_authorized_count": 0,
            "event_history_sha256": hashlib.sha256(encoded).hexdigest(),
        }

    def _read_bound_evidence_file(
        self, spec: Mapping[str, Any], label: str, *, maximum_bytes: int = 4 * 1024 * 1024
    ) -> dict[str, Any]:
        if not isinstance(spec, Mapping) or set(spec) != {"path", "sha256"}:
            raise StateRejected(f"{label} evidence must contain only path and sha256")
        expected = str(spec["sha256"])
        if len(expected) != 64 or any(ch not in "0123456789abcdef" for ch in expected):
            raise StateRejected(f"{label} evidence sha256 is invalid")
        path = _safe_resolve_under(self.config.project_root, str(spec["path"]))
        if path.is_symlink() or not path.is_file():
            raise StateRejected(f"{label} evidence is missing, not a file, or a symlink: {path}")
        stat_result = path.stat()
        if stat_result.st_size > maximum_bytes:
            raise StateRejected(f"{label} evidence exceeds size limit")
        data = path.read_bytes()
        actual = hashlib.sha256(data).hexdigest()
        if actual != expected:
            raise StateRejected(f"{label} evidence hash mismatch")
        return {"path": str(path), "sha256": actual, "bytes": len(data), "data": data}

    def _synchronous_exit_proof(
        self,
        *,
        manifest_path: str | None,
        manifest_sha256: str | None,
        token: str,
        row: sqlite3.Row,
        output: Path,
    ) -> dict[str, Any]:
        if not manifest_path or not manifest_sha256:
            raise StateRejected("synchronous exit mode requires manifest path and sha256")
        manifest_file = self._read_bound_evidence_file(
            {"path": manifest_path, "sha256": manifest_sha256}, "synchronous manifest"
        )
        try:
            manifest = json.loads(manifest_file["data"].decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise StateRejected("synchronous evidence manifest is not valid UTF-8 JSON") from exc
        if not isinstance(manifest, dict):
            raise StateRejected("synchronous evidence manifest must be an object")
        required = {
            "schema", "evidence_mode", "token", "expected_task_id", "expected_output_root",
            "controller_source", "gate_source", "failure_record", "controller_stderr",
            "gate_stderr", "controller_exit", "controller_invocation_mode", "failure_point",
        }
        if required - set(manifest):
            raise StateRejected(f"synchronous evidence manifest missing fields: {sorted(required-set(manifest))}")
        if manifest["schema"] != SYNC_EVIDENCE_SCHEMA:
            raise StateRejected("synchronous evidence schema mismatch")
        if manifest["evidence_mode"] != "SYNCHRONOUS_CALLER_EXIT_NO_PID":
            raise StateRejected("synchronous evidence mode mismatch")
        if str(manifest["token"]) != token:
            raise StateRejected("synchronous evidence token mismatch")
        if str(manifest["expected_task_id"]) != str(row["task_id"]):
            raise StateRejected("synchronous evidence task mismatch")
        manifest_output = _safe_resolve_under(self.config.project_root, str(manifest["expected_output_root"]))
        if manifest_output != output:
            raise StateRejected("synchronous evidence output root mismatch")
        if manifest["controller_invocation_mode"] != "SUBPROCESS_RUN_CHECK_TRUE":
            raise StateRejected("synchronous controller invocation evidence mismatch")
        if manifest["failure_point"] != "BEFORE_OUTPUT_ROOT_CREATION_AND_BEFORE_LATER_SUBPROCESSES":
            raise StateRejected("synchronous gate failure-point evidence mismatch")
        exit_record = manifest["controller_exit"]
        if not isinstance(exit_record, Mapping):
            raise StateRejected("controller_exit evidence must be an object")
        try:
            subprocess_exit_code = int(exit_record["subprocess_exit_code"])
        except (KeyError, TypeError, ValueError) as exc:
            raise StateRejected("controller_exit evidence lacks subprocess exit code") from exc
        if exit_record.get("status") != "EXITED_AFTER_UNCAUGHT_EXCEPTION" or subprocess_exit_code == 0:
            raise StateRejected("controller_exit evidence does not record terminal uncaught failure")
        if exit_record.get("running_at_evidence_collection") is not False:
            raise StateRejected("controller_exit evidence does not record an exited controller")
        files = {
            label: self._read_bound_evidence_file(manifest[label], label)
            for label in (
                "controller_source", "gate_source", "failure_record",
                "controller_stderr", "gate_stderr",
            )
        }
        if files["controller_source"]["sha256"] != SYNC_CONTROLLER_SHA256:
            raise StateRejected("controller source is not the reviewed synchronous implementation")
        if files["gate_source"]["sha256"] != SYNC_GATE_SHA256:
            raise StateRejected("gate source is not the reviewed pre-write implementation")
        try:
            failure = json.loads(files["failure_record"]["data"].decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise StateRejected("failure record is not valid UTF-8 JSON") from exc
        if not isinstance(failure, dict):
            raise StateRejected("failure record must be an object")
        failure_error = str(failure.get("error", ""))
        required_failure_fragments = (
            "CalledProcessError", token, str(output),
            files["gate_source"]["path"],
            f"returned non-zero exit status {subprocess_exit_code}",
        )
        if failure.get("phase") != "FAILED_NO_CONTINUATION" or failure.get("continuation_authorized") is not False:
            raise StateRejected("failure record is not terminal fail-closed state")
        if any(fragment not in failure_error for fragment in required_failure_fragments):
            raise StateRejected("failure record is not bound to this synchronous gate failure")
        try:
            controller_stderr = files["controller_stderr"]["data"].decode("utf-8")
            gate_stderr = files["gate_stderr"]["data"].decode("utf-8")
        except UnicodeDecodeError as exc:
            raise StateRejected("stderr evidence is not valid UTF-8") from exc
        controller_lines = controller_stderr.rstrip().splitlines()
        gate_lines = gate_stderr.rstrip().splitlines()
        if not controller_lines or controller_lines[0] != "Traceback (most recent call last):":
            raise StateRejected("controller stderr does not begin with traceback")
        if not controller_lines[-1].startswith("subprocess.CalledProcessError:"):
            raise StateRejected("controller stderr does not end with uncaught CalledProcessError")
        if f"returned non-zero exit status {subprocess_exit_code}." not in controller_lines[-1]:
            raise StateRejected("controller traceback exit code mismatch")
        for fragment in (token, str(output), files["controller_source"]["path"],
                         files["gate_source"]["path"]):
            if fragment not in controller_stderr:
                raise StateRejected("controller traceback is not bound to the reviewed invocation")
        if not gate_lines or gate_lines[0] != "Traceback (most recent call last):":
            raise StateRejected("gate stderr does not begin with traceback")
        expected_leaf = "ledger_client.LedgerClientError: EXTENSION_REQUIRED: request at least 65536 additional bytes before writing"
        if gate_lines[-1] != expected_leaf:
            raise StateRejected("gate stderr does not end with the reviewed pre-write rejection")
        if "session.before_chunk(a.authorized_next_bytes); a.output.mkdir(parents=True)" not in gate_stderr:
            raise StateRejected("gate traceback does not bind authorization before root creation")
        if files["gate_source"]["path"] not in gate_stderr:
            raise StateRejected("gate traceback is not bound to the reviewed gate script")
        return {
            "mode": "SYNCHRONOUS_CALLER_EXIT_NO_PID",
            "manifest_path": manifest_file["path"],
            "manifest_sha256": manifest_file["sha256"],
            "controller_source_sha256": files["controller_source"]["sha256"],
            "controller_source_path": files["controller_source"]["path"],
            "gate_source_sha256": files["gate_source"]["sha256"],
            "gate_source_path": files["gate_source"]["path"],
            "failure_record_sha256": files["failure_record"]["sha256"],
            "controller_stderr_sha256": files["controller_stderr"]["sha256"],
            "gate_stderr_sha256": files["gate_stderr"]["sha256"],
            "controller_exit_status": "EXITED_AFTER_UNCAUGHT_EXCEPTION",
            "synchronous_subprocess_exit_code": subprocess_exit_code,
            "pid_identity_available": False,
            "claim": "no PID identity; synchronous caller exit evidence",
        }

    def _close_held_uncreated(
        self,
        *,
        row: sqlite3.Row,
        token: str,
        output: Path,
        worker_pid: int | None,
        worker_start_ticks: int | None,
        sync_evidence_manifest_path: str | None,
        sync_evidence_manifest_sha256: str | None,
        requester_pid: int | None,
    ) -> dict[str, Any]:
        """Close HELD only when the registered writer never received authorization."""
        if output.exists() or output.is_symlink():
            raise StateRejected("uncreated close requires the registered output root to be absent")
        if int(row["actual_written_bytes"]) != 0:
            raise StateRejected("uncreated close requires ledger actual_written_bytes=0")
        pid_mode = worker_pid is not None and worker_start_ticks is not None
        sync_mode = sync_evidence_manifest_path is not None and sync_evidence_manifest_sha256 is not None
        if pid_mode == sync_mode:
            raise StateRejected("uncreated close requires exactly one exit-evidence mode")
        if pid_mode:
            if int(worker_pid) <= 0 or int(worker_start_ticks) <= 0:
                raise StateRejected("invalid registered worker identity")
            current_identity = dict(self._process_identity(int(worker_pid)))
            required_identity_keys = {"pid", "exists", "start_ticks"}
            if required_identity_keys - set(current_identity):
                raise StateRejected("worker identity evidence is incomplete")
            if int(current_identity["pid"]) != int(worker_pid):
                raise StateRejected("worker identity evidence pid mismatch")
            if current_identity["exists"]:
                if current_identity["start_ticks"] is None:
                    raise StateRejected("live worker identity lacks start ticks")
                if int(current_identity["start_ticks"]) == int(worker_start_ticks):
                    raise StateRejected("corresponding worker is still running")
                worker_mode = "PID_REUSED_OR_DIFFERENT_PROCESS"
            else:
                if current_identity["start_ticks"] is not None:
                    raise StateRejected("exited worker identity evidence is inconsistent")
                worker_mode = "PID_IDENTITY_EXITED"
            worker_proof = {
                "mode": worker_mode,
                "worker_pid": int(worker_pid),
                "worker_start_ticks": int(worker_start_ticks),
                "current_identity": current_identity,
            }
        else:
            worker_proof = self._synchronous_exit_proof(
                manifest_path=sync_evidence_manifest_path,
                manifest_sha256=sync_evidence_manifest_sha256,
                token=token,
                row=row,
                output=output,
            )
        history = self._token_event_history(token, row)
        artifacts = [dict(item) for item in self.db.execute(
            "SELECT artifact_id,task_id,path,actual_allocated_bytes,source FROM artifacts "
            "WHERE task_id=? OR path=? ORDER BY committed_unix_ns",
            (row["task_id"], str(output)),
        )]
        if artifacts:
            raise StateRejected("uncreated close rejects an existing artifact record")
        ignore = {os.getpid()}
        if requester_pid is not None:
            ignore.add(int(requester_pid))
        process_scan_evidence: list[dict[str, Any]] = []
        if sync_mode:
            watched_commands = (
                str(worker_proof["controller_source_path"]),
                str(worker_proof["gate_source_path"]),
            )
            scan_before = dict(self._process_scan(output, ignore, watched_commands))
            required_scan = {"complete", "references", "unreadable", "scope", "scanned_process_count"}
            if required_scan - set(scan_before):
                raise StateRejected("same-user process scan evidence is incomplete")
            if scan_before["complete"] is not True or scan_before["unreadable"]:
                raise StateRejected(f"same-user process scan could not inspect every process: {scan_before}")
            if scan_before["references"]:
                raise StateRejected(f"process still references uncreated HELD output root: {scan_before['references']}")
            process_scan_evidence.append(scan_before)
        else:
            refs_before = self._process_refs(output, ignore)
            if refs_before:
                raise StateRejected(f"process still references uncreated HELD output root: {refs_before}")
            process_scan_evidence.append({"complete": True, "scope": "pid_mode_path_reference_scan",
                                          "references": [], "unreadable": []})
        first = {"exists": output.exists(), "is_symlink": output.is_symlink()}
        if first != {"exists": False, "is_symlink": False}:
            raise StateRejected("registered output root appeared before uncreated close observation")
        self._sleep(2.0)
        if sync_mode:
            scan_after = dict(self._process_scan(output, ignore, watched_commands))
            if required_scan - set(scan_after):
                raise StateRejected("second same-user process scan evidence is incomplete")
            if scan_after["complete"] is not True or scan_after["unreadable"]:
                raise StateRejected(f"second same-user process scan is incomplete: {scan_after}")
            if scan_after["references"]:
                raise StateRejected(f"process began referencing uncreated HELD output root: {scan_after['references']}")
            process_scan_evidence.append(scan_after)
        else:
            refs_after = self._process_refs(output, ignore)
            if refs_after:
                raise StateRejected(f"process began referencing uncreated HELD output root: {refs_after}")
            process_scan_evidence.append({"complete": True, "scope": "pid_mode_path_reference_scan",
                                          "references": [], "unreadable": []})
        second = {"exists": output.exists(), "is_symlink": output.is_symlink()}
        if second != first:
            raise StateRejected("registered output root changed during the 2-second observation")
        with self._tx():
            current = self._reservation(token, active_only=False)
            if current["state"] != "HELD" or int(current["updated_unix_ns"]) != int(row["updated_unix_ns"]):
                raise StateRejected("HELD reservation changed during uncreated close verification")
            if int(current["actual_written_bytes"]) != 0:
                raise StateRejected("HELD actual bytes changed during uncreated close verification")
            current_history = self._token_event_history(token, current)
            if current_history != history:
                raise StateRejected("token event history changed during uncreated close verification")
            if output.exists() or output.is_symlink():
                raise StateRejected("registered output root appeared before uncreated close commit")
            now = _now_ns()
            self.db.execute(
                "UPDATE reservations SET state='CLOSED_UNCREATED', updated_unix_ns=? WHERE token=?",
                (now, token),
            )
            payload = {
                "token": token,
                "expected_task_id": str(current["task_id"]),
                "expected_output_root": str(output),
                "previous_actual_written_bytes": 0,
                "committed_residual_bytes": 0,
                "released_unused_bytes": int(current["reserved_bytes"]),
                "worker_exit_proof": worker_proof,
                "token_event_history": history,
                "artifact_record_count": 0,
                "missing_root_observations": [first, second],
                "process_reference_checks": 2,
                "process_scan_evidence": process_scan_evidence,
                "quiescence_seconds": 2.0,
                "files_created_modified_or_deleted": False,
                "evidence_scope": "scheduler events, selected exit-evidence mode, two path observations, and process-reference checks",
                "scheduler_event_log_assumption": "events table is authoritative for writes authorized through this single-writer ledger",
                "external_write_absence_proven": False,
            }
            self._event("held_uncreated_reservation_closed", current["task_id"], current["stage"], payload)
        return {
            "token": token,
            "state": "CLOSED_UNCREATED",
            "committed_residual_bytes": 0,
            "released_unused_bytes": int(row["reserved_bytes"]),
            "worker_exit_proof": worker_proof,
            "token_event_history": history,
            "missing_root_observations": [first, second],
            "process_reference_checks": 2,
            "process_scan_evidence": process_scan_evidence,
            "files_created_modified_or_deleted": False,
            "external_write_absence_proven": False,
        }

    def close_held(self, *, token: str, expected_task_id: str, expected_output_root: str,
                   worker_pid: int | None = None, worker_start_ticks: int | None = None,
                   sync_evidence_manifest_path: str | None = None,
                   sync_evidence_manifest_sha256: str | None = None,
                   expect_uncreated: bool = False,
                   _requester_pid: int | None = None) -> dict[str, Any]:
        """Account retained residue and release only the unused part of a HELD cap.

        No file is removed, truncated, renamed, or rewritten.  The residual tree is
        observed twice after confirming no process references it.  The actual tree
        allocation becomes a committed artifact; only reserved-actual is released.
        """
        row = self._reservation(token, active_only=False)
        if row["state"] != "HELD":
            raise StateRejected(f"reservation is not HELD: {row['state']}")
        if str(row["task_id"]) != str(expected_task_id):
            raise StateRejected("expected task id does not match the HELD reservation")
        output = _safe_resolve_under(self.config.project_root, expected_output_root)
        if output != Path(str(row["output_root"])).resolve():
            raise StateRejected("expected output root does not match the HELD reservation")
        if (worker_pid is None) != (worker_start_ticks is None):
            raise StateRejected("worker_pid and worker_start_ticks must be supplied together")
        if (sync_evidence_manifest_path is None) != (sync_evidence_manifest_sha256 is None):
            raise StateRejected("synchronous evidence manifest path and sha256 must be supplied together")
        if not isinstance(expect_uncreated, bool):
            raise StateRejected("expect_uncreated must be boolean")
        if not expect_uncreated and sync_evidence_manifest_path is not None:
            raise StateRejected("synchronous exit evidence applies only to uncreated close")
        if expect_uncreated:
            return self._close_held_uncreated(
                row=row,
                token=token,
                output=output,
                worker_pid=worker_pid,
                worker_start_ticks=worker_start_ticks,
                sync_evidence_manifest_path=sync_evidence_manifest_path,
                sync_evidence_manifest_sha256=sync_evidence_manifest_sha256,
                requester_pid=_requester_pid,
            )
        worker_proof: dict[str, Any]
        if worker_pid is not None:
            if int(worker_pid) <= 0 or int(worker_start_ticks) < 0:
                raise StateRejected("invalid worker identity")
            observed_start = _proc_start_ticks(int(worker_pid))
            if observed_start == int(worker_start_ticks):
                raise StateRejected("corresponding worker is still running")
            worker_proof = {
                "mode": "PID_START_IDENTITY_EXITED",
                "worker_pid": int(worker_pid),
                "worker_start_ticks": int(worker_start_ticks),
                "current_pid_start_ticks": observed_start,
            }
        else:
            worker_proof = {"mode": "LEGACY_UNBOUND_PATH_QUIESCENCE"}
        ignore = {os.getpid()}
        if _requester_pid is not None:
            ignore.add(int(_requester_pid))
        refs_before = self._process_refs(output, ignore)
        if refs_before:
            raise StateRejected(f"process still references HELD output root: {refs_before}")
        first = _tree_state(output)
        self._sleep(2.0)
        refs_after = self._process_refs(output, ignore)
        if refs_after:
            raise StateRejected(f"process began referencing HELD output root: {refs_after}")
        second = _tree_state(output)
        if first != second:
            raise StateRejected("HELD residual tree changed during the 2-second quiescence interval")
        actual = int(second["actual_allocated_bytes"])
        reserved = int(row["reserved_bytes"])
        if actual > reserved:
            raise ExtensionRequired(f"residual exceeds reservation by {actual-reserved} bytes")
        with self._tx():
            current = self._reservation(token, active_only=False)
            if current["state"] != "HELD" or int(current["updated_unix_ns"]) != int(row["updated_unix_ns"]):
                raise StateRejected("HELD reservation changed during close verification")
            artifact_id = uuid.uuid4().hex
            self.db.execute(
                "INSERT INTO artifacts VALUES(?,?,?,?,?,?,?,?,?)",
                (artifact_id, current["task_id"], current["stage"], current["component"], str(output),
                 actual, None, _now_ns(), "HELD_RESIDUAL_COMMIT"),
            )
            self.db.execute(
                "UPDATE reservations SET actual_written_bytes=?, state='CLOSED_RESIDUAL', updated_unix_ns=? WHERE token=?",
                (actual, _now_ns(), token),
            )
            payload = {
                "token": token,
                "artifact_id": artifact_id,
                "previous_actual_written_bytes": int(current["actual_written_bytes"]),
                "residual": second,
                "released_unused_bytes": reserved - actual,
                "post_exit_reconciled_delta_bytes": int(current["actual_written_bytes"]) - actual,
                "worker_exit_proof": worker_proof,
                "process_reference_checks": 2,
                "quiescence_seconds": 2.0,
                "files_modified_or_deleted": False,
            }
            self._event("held_reservation_closed", current["task_id"], current["stage"], payload)
        return {
            "token": token,
            "state": "CLOSED_RESIDUAL",
            "artifact_id": artifact_id,
            "committed_residual_bytes": actual,
            "released_unused_bytes": reserved - actual,
            "residual": second,
            "worker_exit_proof": worker_proof,
            "files_modified_or_deleted": False,
        }

    def status(self) -> dict[str, Any]:
        stages = {name: self._budget_usage(name) for name in sorted(self.config.budgets)}
        free = self._read_free()
        reservations = [dict(r) for r in self.db.execute(
            "SELECT token,task_id,stage,component,output_root,reserved_bytes,actual_written_bytes,state "
            "FROM reservations ORDER BY created_unix_ns"
        )]
        return {"schema": "cross-stage-ledger-status-v1", "stages": stages,
                "current_free_bytes": free, "inflight_unwritten_bytes": self._inflight_unwritten(),
                "reserve_free_bytes": self.config.reserve_free_bytes, "reservations": reservations}

    def _reservation(self, token: str, *, active_only: bool) -> sqlite3.Row:
        row = self.db.execute("SELECT * FROM reservations WHERE token=?", (token,)).fetchone()
        if row is None:
            raise StateRejected("unknown reservation token")
        if active_only and row["state"] != "ACTIVE":
            raise StateRejected(f"reservation is not ACTIVE: {row['state']}")
        return row


class _RPCHandler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        raw = self.rfile.readline(1024 * 1024)
        try:
            request = json.loads(raw.decode("utf-8"))
            op = request.pop("op")
            if op not in {"reserve", "extend", "authorize_write", "commit", "hold", "close_held", "status"}:
                raise StateRejected(f"unsupported operation: {op}")
            if op == "close_held" and hasattr(socket, "SO_PEERCRED"):
                try:
                    raw_cred = self.request.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize("3i"))
                    request["_requester_pid"] = struct.unpack("3i", raw_cred)[0]
                except OSError:
                    pass
            result = getattr(self.server.scheduler, op)(**request)  # type: ignore[attr-defined]
            response = {"ok": True, "result": result}
        except LedgerError as exc:
            response = {"ok": False, "error": {"code": exc.code, "message": str(exc)}}
        except Exception as exc:
            response = {"ok": False, "error": {"code": "INTERNAL_ERROR", "message": str(exc)}}
        self.wfile.write((_canonical_json(response) + "\n").encode("utf-8"))


if hasattr(socketserver, "UnixStreamServer"):
    class _UnixServer(socketserver.UnixStreamServer):  # type: ignore[attr-defined]
        pass
else:  # Windows test hosts before Python exposed UnixStreamServer.
    _UnixServer = None


class _TCPServer(socketserver.TCPServer):
    allow_reuse_address = False


def serve(config: LedgerConfig) -> None:
    scheduler = LedgerScheduler(config)
    endpoint = config.endpoint
    if endpoint["kind"] == "unix":
        if _UnixServer is None:
            raise ConfigRejected("Unix-domain server is unavailable on this host")
        sock = _safe_resolve_under(config.project_root, endpoint["path"])
        sock.parent.mkdir(parents=True, exist_ok=True)
        if sock.exists() or sock.is_symlink():
            raise StateRejected(f"socket path already exists; inspect the previous scheduler: {sock}")
        server = _UnixServer(str(sock), _RPCHandler)
        os.chmod(sock, stat.S_IRUSR | stat.S_IWUSR)
    else:
        server = _TCPServer((str(endpoint.get("host", "127.0.0.1")), int(endpoint["port"])), _RPCHandler)
    server.scheduler = scheduler  # type: ignore[attr-defined]
    try:
        server.serve_forever(poll_interval=0.25)
    finally:
        server.server_close()
        scheduler.close()
        if endpoint["kind"] == "unix":
            sock.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args()
    serve(LedgerConfig.load(args.config))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
