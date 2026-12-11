"""Gate S ScenarioNet execution wrapper candidate.

This runtime calls the bounded writer in-process and is also used by the reviewed
ScenarioNet converter-entry binding.  It does not accept a shell command or
converter subprocess.  The normal write surface is therefore limited to the
adapter root; pickle is in-memory and the audit log is an adapter artifact.
"""
from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Mapping, Optional, Tuple

from adapter.bounded_writer import (
    AdapterStop,
    BudgetCoordinator,
    FrozenLimits,
    HardLimitStop,
    StateMismatchStop,
    _canonical_json,
    _round_up,
    _locked_file,
    _allocated_bytes,
)
from adapter.format_adapters import write_scenarionet_recording


@dataclass(frozen=True)
class GateSConfig:
    max_recordings: int
    recording_hard_limit_bytes: int
    scenario_pickle_hard_limit_bytes: int
    summary_hard_limit_bytes: int
    mapping_hard_limit_bytes: int
    audit_log_hard_limit_bytes: int
    control_state_hard_limit_bytes: int
    writer_allocation_hard_limit_bytes: int
    directory_entry_allocation_upper_bound_bytes: Optional[int]
    stage_data_budget_bytes: int
    fixed_data_budget_bytes: int
    reserve_free_bytes: int
    filesystem_allocation_quantum: int
    manifest_hard_limit_bytes: int
    pilot_manifest_sha256: str
    parent_protocol_sha256: str
    budget_semantics: str
    stage_planning_charge_bytes: Optional[int]
    nonwriter_remaining_peak_bytes: Optional[int]

    @classmethod
    def load(cls, path: Path) -> "GateSConfig":
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        if raw.get("schema") != "gate-s-wrapper-candidate-v1":
            raise ValueError("wrong Gate S config schema")
        values = {k: raw[k] for k in cls.__dataclass_fields__}
        cfg = cls(**values)
        for name, value in values.items():
            if name.endswith("_bytes") or name == "max_recordings":
                if name in {
                    "directory_entry_allocation_upper_bound_bytes",
                    "stage_planning_charge_bytes",
                    "nonwriter_remaining_peak_bytes",
                } and value is None:
                    continue
                if name in {"stage_planning_charge_bytes", "nonwriter_remaining_peak_bytes"} and value == 0:
                    continue
                if type(value) is not int or value <= 0:
                    raise ValueError(f"{name} must be a positive exact integer")
        for name in ("pilot_manifest_sha256", "parent_protocol_sha256"):
            if len(getattr(cfg, name)) != 64:
                raise ValueError(f"invalid {name}")
        derived_per_recording_ceiling = cfg.max_recordings * cfg.recording_hard_limit_bytes
        if cfg.stage_data_budget_bytes > derived_per_recording_ceiling:
            raise ValueError("stage_data_budget_bytes exceeds aggregate per-recording ceilings")
        if cfg.stage_data_budget_bytes > cfg.fixed_data_budget_bytes:
            raise ValueError("Gate S stage cap exceeds frozen ScenarioNet full-build budget")
        return cfg

    def limits(self) -> FrozenLimits:
        # Logs are recording artifacts.  The only non-payload mutable file is the
        # bounded coordinator state, charged separately in stage_peak_bound().
        observed = self.budget_semantics == "logical_hard_limit_with_observed_allocation"
        if self.budget_semantics not in {"strict_physical_prewrite", "logical_hard_limit_with_observed_allocation"}:
            raise ValueError("unsupported budget_semantics")
        if not observed and self.directory_entry_allocation_upper_bound_bytes is None:
            raise ValueError("directory allocation bound is unproven; reviewed filesystem proof or quota is required")
        if observed and (self.stage_planning_charge_bytes is None or self.nonwriter_remaining_peak_bytes is None):
            raise ValueError("observed-allocation mode requires approved planning and nonwriter charges")
        return FrozenLimits(
            fixed_data_budget_bytes=self.stage_data_budget_bytes,
            reserve_free_bytes=self.reserve_free_bytes,
            filesystem_allocation_quantum=self.filesystem_allocation_quantum,
            manifest_hard_limit_bytes=self.manifest_hard_limit_bytes,
            writer_allocation_hard_limit_bytes=self.writer_allocation_hard_limit_bytes,
            directory_entry_allocation_upper_bound_bytes=(self.directory_entry_allocation_upper_bound_bytes or 1),
            nonwriter_remaining_peak_bytes=(self.nonwriter_remaining_peak_bytes or 0),
            budget_semantics=self.budget_semantics,
            stage_planning_charge_bytes=(self.stage_planning_charge_bytes or 0),
        )

    def stage_peak_bound(self) -> Mapping[str, int]:
        if self.budget_semantics == "strict_physical_prewrite":
            total = self.writer_allocation_hard_limit_bytes
            return {
                "gate_s_writer_root_peak_bytes": total,
                "reserve_free_bytes": self.reserve_free_bytes,
                "required_free_before_empty_stage_bytes": total + self.reserve_free_bytes,
            }
        total = self.stage_planning_charge_bytes
        if total is None or self.nonwriter_remaining_peak_bytes is None:
            raise ValueError("stage planning and nonwriter charges are not approved")
        return {
            "gate_s_writer_planning_charge_bytes": total,
            "nonwriter_remaining_peak_bytes": self.nonwriter_remaining_peak_bytes,
            "reserve_free_bytes": self.reserve_free_bytes,
            "required_free_before_empty_stage_bytes": (
                total + self.nonwriter_remaining_peak_bytes + self.reserve_free_bytes
            ),
        }


class GateSCoordinator(BudgetCoordinator):
    def __init__(self, root: Path, cfg: GateSConfig):
        self.gate_s_config = cfg
        super().__init__(root, cfg.limits())

    def _write_state(self, state: dict) -> None:
        data = _canonical_json(state)
        if len(data) > self.gate_s_config.control_state_hard_limit_bytes:
            raise HardLimitStop("coordinator state exceeds Gate S control-state limit")
        super()._write_state(state)

    def assert_stage_closed(self) -> None:
        state = self._read_state()
        unknown = {p.name for p in self.staging_root.iterdir()} - {
            row["staging_name"] for row in state["reservations"].values()
        }
        if unknown:
            raise StateMismatchStop(f"unledgered staging directories: {sorted(unknown)}")
        if len(state["published"]) > self.gate_s_config.max_recordings:
            raise StateMismatchStop("published recording count exceeds Gate S manifest count")

    def failed_reservations(self) -> Mapping[str, Mapping[str, object]]:
        """Return reviewable crash residue without changing it."""
        state = self._read_state()
        return {token: dict(row) for token, row in state["reservations"].items()}

    def assert_writer_root_allocation_within_peak(self) -> int:
        return self._assert_writer_allocation()

    def release_reviewed_reservation(self, token: str) -> None:
        """Release only after an operator has archived/removed the exact residue.

        This method never deletes or moves data.  It prevents an accidental retry
        while evidence still exists, but avoids an unrecoverable permanent stop.
        A fresh dynamic df check occurs on the next begin_recording call.
        """
        with _locked_file(self.lock_path):
            state = self._read_state()
            row = state["reservations"].get(token)
            if row is None:
                raise StateMismatchStop("unknown failed reservation token")
            residue = self.staging_root / str(row["staging_name"])
            if residue.exists() or residue.is_symlink():
                raise StateMismatchStop("residue still exists; archive/remove it explicitly before release")
            del state["reservations"][token]
            self._write_state(state)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def run_recording(
    root: Path,
    cfg: GateSConfig,
    recording_id: str,
    scenarios: Iterable[Tuple[str, object]],
    audit_events: Iterable[Mapping[str, object]],
) -> Path:
    """Publish one synthetic/real already-materialized recording.

    A crash intentionally leaves both reservation and staging evidence.  The next
    run fails closed until that exact residue is reviewed; it is never silently
    cleared or excluded from the peak.
    """
    coordinator = GateSCoordinator(root, cfg)
    coordinator.assert_stage_closed()
    coordinator.assert_writer_root_allocation_within_peak()
    state = coordinator._read_state()
    if state["reservations"]:
        raise StateMismatchStop("retained failed transaction requires explicit review")
    if len(state["published"]) >= cfg.max_recordings:
        raise HardLimitStop("Gate S configured recording count reached")
    tx = coordinator.begin_recording(recording_id, cfg.recording_hard_limit_bytes)
    log = b"".join(_canonical_json(dict(row)) for row in audit_events)
    tx.write_bytes(
        "control/audit.jsonl",
        log,
        component="control_log",
        hard_limit_bytes=cfg.audit_log_hard_limit_bytes,
        billing_units={"event_count": log.count(b"\n"), "artifact_count": 1},
    )
    write_scenarionet_recording(
        tx,
        scenarios,
        scenario_hard_limit_bytes=cfg.scenario_pickle_hard_limit_bytes,
        summary_hard_limit_bytes=cfg.summary_hard_limit_bytes,
        mapping_hard_limit_bytes=cfg.mapping_hard_limit_bytes,
    )
    destination = tx.commit({"gate": "S", "pilot_manifest_sha256": cfg.pilot_manifest_sha256})
    coordinator.assert_writer_root_allocation_within_peak()
    return destination

