#!/usr/bin/env python3
"""Thin, fail-closed batch registry layered beside the v1.1 budget scheduler.

This module never writes the production budget ledger and never launches a
converter.  A single local RPC server owns this batch-control SQLite file.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import os
import re
import shutil
import socketserver
import sqlite3
import stat
import time
from pathlib import Path
from typing import Any, Mapping

from main_controller_held_exception import (
    ExactHeldExceptionValidator,
    HeldExceptionIntegrationError,
)
from reservation_semantics_v1 import (
    RESERVATION_SIZING_VERSION,
    ReservationSemanticsError,
    ReservationSizing,
    reservation_for_logical_limit,
)


HEX64 = re.compile(r"^[0-9a-f]{64}$")
SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$")
STAGES = ("scenes", "wayformer_h5", "autobot_h5")
TIERS = (1, 2, 4)
FLOOR_BYTES = 4_000_000_000_000
GATE_MAX_AGE_SECONDS = 60
BINDING_CONTRACT_VERSION = "task-c-batch-binding-v2"
GATE_VERSION = "task-c-batch-gate-v2"
PREPROCESS_CONTRACT_VERSION = "task-c-preprocess-target-check-v2"
PASS_RECEIPT_VERSION = "batch-pass-receipt-v2"


class BatchError(RuntimeError):
    code = "BATCH_ERROR"


class BatchHashConflict(BatchError):
    code = "BATCH_HASH_CONFLICT"


class BatchStateRejected(BatchError):
    code = "BATCH_STATE_REJECTED"


class GateRejected(BatchError):
    code = "GATE_REJECTED"


class StalePassRejected(BatchError):
    code = "STALE_OR_REUSED_PASS_REJECTED"


def next_reservation_sizing(live_space_evidence: Mapping[str, Any]) -> ReservationSizing:
    """Recompute the next reservation from its logical limit, fail closed.

    ``next_reservation_bytes`` is evidence only.  It is never used as the
    logical input, and must equal the result of the shared versioned function.
    """
    required = {
        "reservation_sizing_version",
        "next_logical_limit_bytes",
        "allocation_quantum_bytes",
        "artifact_margin_bytes",
        "next_reservation_bytes",
    }
    missing = required - set(live_space_evidence)
    if missing:
        raise GateRejected(f"reservation sizing evidence missing: {sorted(missing)}")
    if live_space_evidence["reservation_sizing_version"] != RESERVATION_SIZING_VERSION:
        raise GateRejected("reservation sizing version mismatch")
    try:
        sizing = reservation_for_logical_limit(
            logical_limit_bytes=live_space_evidence["next_logical_limit_bytes"],
            allocation_quantum_bytes=live_space_evidence["allocation_quantum_bytes"],
            artifact_margin_bytes=live_space_evidence["artifact_margin_bytes"],
        )
    except ReservationSemanticsError as exc:
        raise GateRejected(f"invalid reservation sizing: {exc}") from exc
    claimed = live_space_evidence["next_reservation_bytes"]
    if isinstance(claimed, bool) or not isinstance(claimed, int):
        raise GateRejected("next_reservation_bytes must be an integer byte count")
    if claimed != sizing.reservation_bytes:
        raise GateRejected("next reservation does not match shared logical-limit sizing")
    return sizing


def canonical(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value: object) -> str:
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def require_hash(value: Any, label: str) -> str:
    text = str(value)
    if not HEX64.fullmatch(text):
        raise BatchStateRejected(f"{label} must be a lowercase SHA-256")
    return text


def require_under(root: Path, value: str | Path) -> Path:
    root = root.resolve()
    target = Path(value).resolve()
    if target != root and root not in target.parents:
        raise BatchStateRejected(f"path escapes project root: {target}")
    return target


def validate_binding(raw: Mapping[str, Any], project_root: Path) -> dict[str, Any]:
    required = {
        "batch_id", "ordinal", "stage", "output_root", "plan_sha256", "list_sha256",
        "conversion_config_sha256", "read_config_sha256", "code_version_sha256",
        "sample_plan_sha256", "estimate_config_sha256", "requested_workers",
        "binding_contract_version", "target_checker_sha256",
    }
    missing = required - set(raw)
    if missing:
        raise BatchStateRejected(f"binding missing fields: {sorted(missing)}")
    if raw["binding_contract_version"] != BINDING_CONTRACT_VERSION:
        raise BatchStateRejected("binding contract version mismatch")
    batch_id = str(raw["batch_id"])
    if not SAFE_ID.fullmatch(batch_id):
        raise BatchStateRejected("unsafe batch id")
    ordinal = int(raw["ordinal"])
    if ordinal <= 0:
        raise BatchStateRejected("batch ordinal must be positive")
    stage = str(raw["stage"])
    if stage not in STAGES:
        raise BatchStateRejected("unknown stage")
    output = require_under(project_root, str(raw["output_root"]))
    if output.name != batch_id:
        raise BatchStateRejected("batch output must be a unique leaf named exactly batch_id")
    workers = int(raw["requested_workers"])
    if workers not in TIERS:
        raise BatchStateRejected("requested_workers must be 1, 2, or 4")
    result = {
        "batch_id": batch_id, "ordinal": ordinal, "stage": stage,
        "output_root": str(output), "requested_workers": workers,
        "binding_contract_version": BINDING_CONTRACT_VERSION,
    }
    for name in sorted(required - set(result)):
        if name.endswith("_sha256"):
            result[name] = require_hash(raw[name], name)
    return result


def preprocess_errors(preprocess: Any, bound: Mapping[str, Any]) -> list[str]:
    """Validate checker-produced target and independent scene-SDC evidence.

    Counts come from the bound checker/sample/A list, never a first-batch
    constant. This function validates their contract, not the H5 itself.
    """
    errors: list[str] = []
    if not isinstance(preprocess, dict):
        return ["PREPROCESS_TARGET_CHECK_MISSING"]
    if preprocess.get("schema") != PREPROCESS_CONTRACT_VERSION:
        errors.append("PREPROCESS_CONTRACT_VERSION_MISMATCH")
    if preprocess.get("status") != "PASS":
        errors.append("PREPROCESS_TARGET_CHECK_NOT_PASS")
    if preprocess.get("timed_out") is not False:
        errors.append("PREPROCESS_CHECK_TIMEOUT_OR_MISSING")

    def count(obj: Mapping[str, Any], key: str, prefix: str = "PREPROCESS") -> int | None:
        value = obj.get(key)
        if type(value) is not int or value < 0:
            errors.append(f"{prefix}_{key.upper()}_MISSING_OR_INVALID")
            return None
        return value

    for key in ("exit_code", "mismatch_count", "missing_count", "unexpected_count",
                "duplicate_identity_count", "unmapped_count"):
        value = count(preprocess, key)
        if value is not None and value != 0:
            errors.append(f"PREPROCESS_{key.upper()}_NOT_ZERO")
    for key in ("checker_sha256", "sample_manifest_sha256", "expected_target_ids_sha256",
                "observed_target_ids_sha256"):
        if not isinstance(preprocess.get(key), str) or not HEX64.fullmatch(preprocess[key]):
            errors.append(f"PREPROCESS_{key.upper()}_MISSING_OR_INVALID")
    if preprocess.get("checker_sha256") != bound.get("target_checker_sha256"):
        errors.append("PREPROCESS_CHECKER_SHA256_BINDING_MISMATCH")
    if preprocess.get("sample_manifest_sha256") != bound.get("sample_plan_sha256"):
        errors.append("PREPROCESS_SAMPLE_MANIFEST_SHA256_BINDING_MISMATCH")
    if preprocess.get("expected_target_ids_sha256") != preprocess.get("observed_target_ids_sha256"):
        errors.append("PREPROCESS_TARGET_HASH_MISMATCH")

    counts = {key: count(preprocess, key) for key in (
        "expected_target_count", "actual_target_count", "sample_anchor_count",
        "expected_ego_training_targets", "actual_ego_training_targets_present",
    )}
    if counts["expected_target_count"] != counts["actual_target_count"]:
        errors.append("PREPROCESS_TARGET_COUNT_MISMATCH")
    if counts["sample_anchor_count"] == 0:
        errors.append("PREPROCESS_SAMPLE_ANCHOR_COUNT_ZERO")
    if counts["expected_ego_training_targets"] != counts["actual_ego_training_targets_present"]:
        errors.append("PREPROCESS_EGO_TRAINING_TARGET_COUNT_MISMATCH")
    ego = counts["expected_ego_training_targets"]
    for upper in (counts["sample_anchor_count"], counts["expected_target_count"]):
        if ego is not None and upper is not None and ego > upper:
            errors.append("PREPROCESS_EGO_TRAINING_TARGET_COUNT_OUT_OF_RANGE")
    scene = preprocess.get("scene_sdc_check")
    if not isinstance(scene, dict):
        errors.append("SCENE_SDC_CHECK_MISSING")
    else:
        if scene.get("status") != "PASS":
            errors.append("SCENE_SDC_CHECK_NOT_PASS")
        expected = count(scene, "expected_count", "SCENE_SDC")
        passed = count(scene, "passed_count", "SCENE_SDC")
        if expected == 0 or expected != counts["sample_anchor_count"]:
            errors.append("SCENE_SDC_EXPECTED_COUNT_SAMPLE_MISMATCH")
        if passed != expected:
            errors.append("SCENE_SDC_PASSED_COUNT_MISMATCH")
    return errors


def pass_binding(row: Mapping[str, Any], bound: Mapping[str, Any], evidence_sha: str) -> dict[str, Any]:
    return {
        "schema": PASS_RECEIPT_VERSION, "batch_id": row["batch_id"],
        "binding_sha256": row["binding_sha256"],
        "binding_contract_version": BINDING_CONTRACT_VERSION,
        "artifact_manifest_sha256": row["artifact_manifest_sha256"],
        "gate_version": GATE_VERSION, "evidence_sha256": evidence_sha,
        "target_checker_sha256": bound["target_checker_sha256"],
        "sample_plan_sha256": bound["sample_plan_sha256"],
        "commit_record_version": row["commit_record_version"],
        "commit_record_sha256": row["commit_record_sha256"],
        "committed_bytes": json.loads(row["committed_bytes_json"]),
        "in_flight_bytes": 0, "remaining_list_sha256": row["remaining_list_sha256"],
        "estimate_config_sha256": row["estimate_config_sha256"],
    }


def validate_charges(value: Mapping[str, Any]) -> dict[str, int]:
    if set(value) != set(STAGES):
        raise BatchStateRejected(f"committed_bytes must contain exactly {STAGES}")
    result = {stage: int(value[stage]) for stage in STAGES}
    if any(v < 0 for v in result.values()) or sum(result.values()) <= 0:
        raise BatchStateRejected("committed charge must be non-negative and non-zero")
    return result


class BatchRegistry:
    SCHEMA_VERSION = 1

    def __init__(self, db_path: Path, project_root: Path, now=time.time, disk_free=None,
                 held_exception: ExactHeldExceptionValidator | None = None):
        self.db_path = Path(db_path).resolve()
        self.project_root = Path(project_root).resolve()
        self._now = now
        self._disk_free = disk_free or (lambda path: shutil.disk_usage(path).free)
        # None is the default and preserves the zero-in-flight rule.  Production
        # CLI wiring is intentionally absent from this candidate version.
        self._held_exception = held_exception
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.db_path, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=FULL")
        self._initialize()

    def close(self) -> None:
        self.db.close()

    @contextlib.contextmanager
    def tx(self):
        self.db.execute("BEGIN IMMEDIATE")
        try:
            yield
        except BaseException:
            self.db.execute("ROLLBACK")
            raise
        else:
            self.db.execute("COMMIT")

    def _initialize(self) -> None:
        self.db.executescript(
            """
            CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY,value TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS batches(
              batch_id TEXT PRIMARY KEY, ordinal INTEGER NOT NULL, stage TEXT NOT NULL,
              output_root TEXT NOT NULL UNIQUE, binding_sha256 TEXT NOT NULL, binding_json TEXT NOT NULL,
              state TEXT NOT NULL, gate_state TEXT NOT NULL, effective_workers INTEGER NOT NULL,
              first_batch_approved INTEGER NOT NULL DEFAULT 0,
              artifact_manifest_sha256 TEXT, commit_record_version TEXT, commit_record_sha256 TEXT,
              committed_bytes_json TEXT, remaining_list_sha256 TEXT, estimate_config_sha256 TEXT,
              pass_receipt_sha256 TEXT, created_unix_ns INTEGER NOT NULL, updated_unix_ns INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS charges(
              batch_id TEXT PRIMARY KEY, committed_bytes_json TEXT NOT NULL, reason TEXT NOT NULL,
              charge_record_sha256 TEXT NOT NULL, created_unix_ns INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS gate_records(
              batch_id TEXT PRIMARY KEY, gate_version TEXT NOT NULL, evidence_sha256 TEXT NOT NULL,
              decision TEXT NOT NULL, errors_json TEXT NOT NULL, pass_receipt_sha256 TEXT,
              created_unix_ns INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS approvals(
              batch_id TEXT NOT NULL, scope TEXT NOT NULL, approved INTEGER NOT NULL,
              approval_record_sha256 TEXT NOT NULL, created_unix_ns INTEGER NOT NULL,
              PRIMARY KEY(batch_id,scope));
            CREATE TABLE IF NOT EXISTS admissions(
              previous_batch_id TEXT PRIMARY KEY, next_batch_id TEXT NOT NULL UNIQUE,
              pass_receipt_sha256 TEXT NOT NULL, live_evidence_sha256 TEXT NOT NULL,
              effective_workers INTEGER NOT NULL, created_unix_ns INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS events(
              sequence INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT NOT NULL,
              batch_id TEXT, payload_json TEXT NOT NULL, created_unix_ns INTEGER NOT NULL);
            """
        )
        with self.tx():
            row = self.db.execute("SELECT value FROM metadata WHERE key='schema_version'").fetchone()
            if row is None:
                self.db.execute("INSERT INTO metadata VALUES('schema_version',?)", (str(self.SCHEMA_VERSION),))
                self.db.execute("INSERT INTO metadata VALUES('project_root',?)", (str(self.project_root),))
            elif int(row["value"]) != self.SCHEMA_VERSION:
                raise BatchStateRejected("batch registry schema mismatch")
            bound = self.db.execute("SELECT value FROM metadata WHERE key='project_root'").fetchone()["value"]
            if Path(bound).resolve() != self.project_root:
                raise BatchStateRejected("batch registry project-root mismatch")

    def event(self, kind: str, batch_id: str | None, payload: Mapping[str, Any]) -> None:
        self.db.execute("INSERT INTO events(kind,batch_id,payload_json,created_unix_ns) VALUES(?,?,?,?)",
                        (kind, batch_id, canonical(dict(payload)), time.time_ns()))

    def row(self, batch_id: str) -> sqlite3.Row:
        row = self.db.execute("SELECT * FROM batches WHERE batch_id=?", (batch_id,)).fetchone()
        if row is None:
            raise BatchStateRejected("unknown batch id")
        return row

    def register(self, *, binding: Mapping[str, Any]) -> dict[str, Any]:
        bound = validate_binding(binding, self.project_root)
        binding_sha = digest(bound)
        with self.tx():
            existing = self.db.execute("SELECT * FROM batches WHERE batch_id=?", (bound["batch_id"],)).fetchone()
            if existing is not None:
                if existing["binding_sha256"] != binding_sha:
                    raise BatchHashConflict("same batch id is bound to different plan/list/config/code hashes")
                if existing["state"] == "COMMITTED" and existing["gate_state"] == "PASS":
                    self._require_current_pass(existing)
                    charge_count = int(self.db.execute(
                        "SELECT COUNT(*) n FROM charges WHERE batch_id=?", (bound["batch_id"],)
                    ).fetchone()["n"])
                    return {
                        "batch_id": bound["batch_id"], "idempotent_replay": True,
                        "pass_receipt_sha256": existing["pass_receipt_sha256"],
                        "commit_record_sha256": existing["commit_record_sha256"],
                        "charge_count": charge_count, "new_charge_applied": False,
                    }
                raise BatchStateRejected(
                    f"existing batch is not replayable: state={existing['state']} gate={existing['gate_state']}"
                )
            now = time.time_ns()
            self.db.execute(
                "INSERT INTO batches(batch_id,ordinal,stage,output_root,binding_sha256,binding_json,state,gate_state,"
                "effective_workers,created_unix_ns,updated_unix_ns) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                (bound["batch_id"], bound["ordinal"], bound["stage"], bound["output_root"], binding_sha,
                 canonical(bound), "REGISTERED", "PENDING", 1, now, now),
            )
            self.event("batch_registered", bound["batch_id"], {"binding_sha256": binding_sha})
        return {"batch_id": bound["batch_id"], "binding_sha256": binding_sha,
                "state": "REGISTERED", "idempotent_replay": False, "new_charge_applied": False}

    def approve_first_batch(self, *, batch_id: str, approval_record_sha256: str) -> dict[str, Any]:
        approval_sha = require_hash(approval_record_sha256, "approval_record_sha256")
        with self.tx():
            row = self.row(batch_id)
            if int(row["ordinal"]) != 1 or row["state"] != "REGISTERED":
                raise BatchStateRejected("first-batch approval applies only to registered ordinal 1")
            self.db.execute("INSERT INTO approvals VALUES(?,?,?,?,?)",
                            (batch_id, "FIRST_BATCH", 1, approval_sha, time.time_ns()))
            self.db.execute("UPDATE batches SET first_batch_approved=1, updated_unix_ns=? WHERE batch_id=?",
                            (time.time_ns(), batch_id))
            self.event("first_batch_approved", batch_id, {"approval_record_sha256": approval_sha})
        return {"batch_id": batch_id, "approved": True, "scope": "FIRST_BATCH"}

    def mark_running(self, *, batch_id: str) -> dict[str, Any]:
        with self.tx():
            row = self.row(batch_id)
            allowed = row["state"] == "ADMITTED" or (
                row["state"] == "REGISTERED" and int(row["ordinal"]) == 1 and int(row["first_batch_approved"]) == 1
            )
            if not allowed:
                raise BatchStateRejected("batch lacks first-batch approval or boundary admission")
            self.db.execute("UPDATE batches SET state='RUNNING',updated_unix_ns=? WHERE batch_id=?",
                            (time.time_ns(), batch_id))
            self.event("batch_running", batch_id, {"effective_workers": int(row["effective_workers"])})
        return {"batch_id": batch_id, "state": "RUNNING", "effective_workers": int(row["effective_workers"])}

    def confirm_promotion(self, *, boundary_batch_id: str, target_workers: int,
                          approval_record_sha256: str) -> dict[str, Any]:
        approval_sha = require_hash(approval_record_sha256, "approval_record_sha256")
        target = int(target_workers)
        with self.tx():
            row = self.row(boundary_batch_id)
            current = int(row["effective_workers"])
            if row["state"] != "COMMITTED" or row["gate_state"] != "PASS":
                raise BatchStateRejected("promotion confirmation is accepted only at a passed batch boundary")
            self._require_current_pass(row)
            if (current, target) not in {(1, 2), (2, 4)}:
                raise BatchStateRejected("promotion must be exactly 1->2 or 2->4")
            scope = f"PROMOTE_{current}_TO_{target}"
            self.db.execute("INSERT INTO approvals VALUES(?,?,?,?,?)",
                            (boundary_batch_id, scope, 1, approval_sha, time.time_ns()))
            self.event("concurrency_promotion_confirmed", boundary_batch_id,
                       {"scope": scope, "approval_record_sha256": approval_sha})
        return {"batch_id": boundary_batch_id, "scope": scope, "approved": True}

    def _charge(self, batch_id: str, charges: Mapping[str, int], reason: str) -> str:
        record = {"schema": "batch-charge-v1", "batch_id": batch_id,
                  "committed_bytes": dict(charges), "reason": reason}
        record_sha = digest(record)
        self.db.execute("INSERT INTO charges VALUES(?,?,?,?,?)",
                        (batch_id, canonical(charges), reason, record_sha, time.time_ns()))
        return record_sha

    def commit(self, *, batch_id: str, artifact_manifest_sha256: str,
               committed_bytes: Mapping[str, Any], in_flight_bytes: int,
               remaining_list_sha256: str, estimate_config_sha256: str) -> dict[str, Any]:
        manifest_sha = require_hash(artifact_manifest_sha256, "artifact_manifest_sha256")
        remaining_sha = require_hash(remaining_list_sha256, "remaining_list_sha256")
        estimate_sha = require_hash(estimate_config_sha256, "estimate_config_sha256")
        charges = validate_charges(committed_bytes)
        if int(in_flight_bytes) != 0:
            raise BatchStateRejected("batch commit barrier requires zero in-flight bytes")
        with self.tx():
            row = self.row(batch_id)
            if row["state"] != "RUNNING":
                raise BatchStateRejected("only a RUNNING batch can commit")
            commit_record = {
                "schema": "batch-commit-v1", "batch_id": batch_id,
                "binding_sha256": row["binding_sha256"], "output_root": row["output_root"],
                "artifact_manifest_sha256": manifest_sha, "committed_bytes": charges,
                "in_flight_bytes": 0, "remaining_list_sha256": remaining_sha,
                "estimate_config_sha256": estimate_sha,
            }
            commit_sha = digest(commit_record)
            charge_sha = self._charge(batch_id, charges, "COMMITTED_OUTPUT")
            self.db.execute(
                "UPDATE batches SET state='COMMITTED',gate_state='PENDING',artifact_manifest_sha256=?,"
                "commit_record_version='batch-commit-v1',commit_record_sha256=?,committed_bytes_json=?,"
                "remaining_list_sha256=?,estimate_config_sha256=?,updated_unix_ns=? WHERE batch_id=?",
                (manifest_sha, commit_sha, canonical(charges), remaining_sha, estimate_sha, time.time_ns(), batch_id),
            )
            self.event("batch_committed", batch_id, {"commit_record_sha256": commit_sha,
                                                     "charge_record_sha256": charge_sha})
        return {"batch_id": batch_id, "state": "COMMITTED", "gate_state": "PENDING",
                "commit_record_version": "batch-commit-v1", "commit_record_sha256": commit_sha,
                "charge_record_sha256": charge_sha, "new_charge_applied": True}

    def retain_partial(self, *, batch_id: str, committed_bytes: Mapping[str, Any], reason: str) -> dict[str, Any]:
        charges = validate_charges(committed_bytes)
        with self.tx():
            row = self.row(batch_id)
            if row["state"] != "RUNNING":
                raise BatchStateRejected("only a RUNNING batch can retain a partial failure")
            charge_sha = self._charge(batch_id, charges, "FAILED_RETAINED_OUTPUT")
            self.db.execute(
                "UPDATE batches SET state='PARTIAL',gate_state='FAIL',committed_bytes_json=?,updated_unix_ns=? "
                "WHERE batch_id=?", (canonical(charges), time.time_ns(), batch_id),
            )
            self.event("batch_partial_retained", batch_id,
                       {"charge_record_sha256": charge_sha, "reason": str(reason)})
        return {"batch_id": batch_id, "state": "PARTIAL", "gate_state": "FAIL",
                "charge_record_sha256": charge_sha, "artifacts_retained_and_charged": True}

    def evaluate_gate(self, *, batch_id: str, evidence: Mapping[str, Any]) -> dict[str, Any]:
        row = self.row(batch_id)
        if row["state"] != "COMMITTED" or row["gate_state"] != "PENDING":
            raise BatchStateRejected("gate accepts only a committed batch with PENDING gate")
        errors: list[str] = []
        bound: dict[str, Any] = {}
        try:
            bound = validate_binding(json.loads(row["binding_json"]), self.project_root)
            if digest(bound) != row["binding_sha256"]:
                errors.append("REGISTERED_BINDING_HASH_MISMATCH")
        except (BatchError, ValueError, TypeError):
            errors.append("REGISTERED_BINDING_CONTRACT_INVALID")
        required = {
            "batch_id", "artifact_manifest_sha256", "gate_version", "commit_record_version",
            "commit_record_sha256", "committed_bytes", "in_flight_bytes", "remaining_list_sha256",
            "estimate_config_sha256", "cheap_identity_check", "preprocess_target_check", "decision",
        }
        missing = required - set(evidence)
        if missing:
            errors.append(f"MISSING_EVIDENCE_FIELDS:{sorted(missing)}")
        if str(evidence.get("batch_id")) != batch_id:
            errors.append("BATCH_ID_MISMATCH")
        comparisons = (
            ("artifact_manifest_sha256", row["artifact_manifest_sha256"]),
            ("commit_record_version", row["commit_record_version"]),
            ("commit_record_sha256", row["commit_record_sha256"]),
            ("remaining_list_sha256", row["remaining_list_sha256"]),
            ("estimate_config_sha256", row["estimate_config_sha256"]),
        )
        for key, expected in comparisons:
            if evidence.get(key) != expected:
                errors.append(f"{key.upper()}_MISMATCH")
        try:
            if validate_charges(evidence.get("committed_bytes", {})) != json.loads(row["committed_bytes_json"]):
                errors.append("COMMITTED_BYTES_MISMATCH")
        except (BatchError, TypeError, ValueError):
            errors.append("COMMITTED_BYTES_INVALID")
        if type(evidence.get("in_flight_bytes")) is not int or evidence["in_flight_bytes"] != 0:
            errors.append("BATCH_BARRIER_IN_FLIGHT_NOT_ZERO")
        cheap = evidence.get("cheap_identity_check", {})
        if not isinstance(cheap, dict) or cheap.get("status") != "PASS":
            errors.append("CHEAP_IDENTITY_CHECK_NOT_PASS")
        else:
            exact = {
                "expected_count": lambda v: int(v) > 0,
                "published_count": lambda v: int(v) == int(cheap.get("expected_count", -1)),
                "missing_count": lambda v: int(v) == 0,
                "extra_count": lambda v: int(v) == 0,
                "duplicate_expected_count": lambda v: int(v) == 0,
                "duplicate_published_count": lambda v: int(v) == 0,
                "outputs_committed": lambda v: v is True,
            }
            for key, predicate in exact.items():
                try:
                    if not predicate(cheap[key]):
                        errors.append(f"CHEAP_{key.upper()}_INVALID")
                except (KeyError, TypeError, ValueError):
                    errors.append(f"CHEAP_{key.upper()}_MISSING")
        errors.extend(preprocess_errors(evidence.get("preprocess_target_check"), bound))
        if evidence.get("decision") != "PASS":
            errors.append("DECISION_NOT_PASS")
        evidence_sha = digest(dict(evidence))
        gate_version = str(evidence.get("gate_version", "MISSING"))
        if gate_version != GATE_VERSION:
            errors.append("GATE_VERSION_MISMATCH")
        pass_receipt = None
        if not errors:
            pass_receipt = digest(pass_binding(row, bound, evidence_sha))
        with self.tx():
            self.db.execute("INSERT INTO gate_records VALUES(?,?,?,?,?,?,?)",
                            (batch_id, gate_version, evidence_sha, "FAIL" if errors else "PASS",
                             canonical(errors), pass_receipt, time.time_ns()))
            self.db.execute("UPDATE batches SET gate_state=?,pass_receipt_sha256=?,updated_unix_ns=? WHERE batch_id=?",
                            ("FAIL" if errors else "PASS", pass_receipt, time.time_ns(), batch_id))
            self.event("gate_evaluated", batch_id, {"decision": "FAIL" if errors else "PASS",
                                                    "errors": errors, "evidence_sha256": evidence_sha,
                                                    "pass_receipt_sha256": pass_receipt})
        if errors:
            raise GateRejected(";".join(errors))
        return {"batch_id": batch_id, "gate_state": "PASS", "gate_version": GATE_VERSION,
                "pass_receipt_version": PASS_RECEIPT_VERSION, "pass_receipt_sha256": pass_receipt,
                "evidence_sha256": evidence_sha}

    def _require_current_pass(self, row: sqlite3.Row) -> None:
        """Reject persisted v1 PASS even when its opaque receipt still matches."""
        gate = self.db.execute("SELECT * FROM gate_records WHERE batch_id=?", (row["batch_id"],)).fetchone()
        if gate is None or gate["gate_version"] != GATE_VERSION or gate["decision"] != "PASS":
            raise StalePassRejected("PASS gate record is missing or is not the current gate version")
        try:
            bound = validate_binding(json.loads(row["binding_json"]), self.project_root)
            if digest(bound) != row["binding_sha256"] or json.loads(gate["errors_json"]) != []:
                raise ValueError("invalid stored binding or gate errors")
            require_hash(gate["evidence_sha256"], "evidence_sha256")
            expected = digest(pass_binding(row, bound, gate["evidence_sha256"]))
        except (BatchError, TypeError, ValueError, KeyError) as exc:
            raise StalePassRejected("PASS binding does not satisfy current contract") from exc
        if row["pass_receipt_sha256"] != expected or gate["pass_receipt_sha256"] != expected:
            raise StalePassRejected("PASS receipt is not bound to the current gate contract and evidence")

    def admit_next(self, *, previous_batch_id: str, next_batch_id: str,
                   pass_receipt_sha256: str, live_space_evidence: Mapping[str, Any]) -> dict[str, Any]:
        receipt = require_hash(pass_receipt_sha256, "pass_receipt_sha256")
        with self.tx():
            previous = self.row(previous_batch_id)
            next_row = self.row(next_batch_id)
            if previous["state"] != "COMMITTED" or previous["gate_state"] != "PASS":
                raise StalePassRejected("previous batch is not committed with PASS")
            if previous["pass_receipt_sha256"] != receipt:
                raise StalePassRejected("PASS receipt is not bound to previous batch")
            self._require_current_pass(previous)
            if next_row["state"] != "REGISTERED":
                raise BatchStateRejected("next batch is not newly registered")
            if int(next_row["ordinal"]) != int(previous["ordinal"]) + 1:
                raise BatchStateRejected("batch ordinal is not contiguous")
            previous_binding = json.loads(previous["binding_json"])
            next_binding = json.loads(next_row["binding_json"])
            if validate_binding(next_binding, self.project_root) != next_binding:
                raise BatchStateRejected("next batch does not satisfy current binding contract")
            if digest(next_binding) != next_row["binding_sha256"]:
                raise BatchStateRejected("next batch binding hash mismatch")
            if previous_binding["plan_sha256"] != next_binding["plan_sha256"]:
                raise BatchHashConflict("next batch is bound to a different machine plan")
            if self.db.execute("SELECT 1 FROM admissions WHERE previous_batch_id=?", (previous_batch_id,)).fetchone():
                raise StalePassRejected("PASS receipt was already consumed at a batch boundary")
            required = {"evidence_version", "observed_unix_seconds", "df_free_bytes", "ledger_committed_bytes",
                        "ledger_in_flight_bytes", "ledger_summary_sha256", "next_logical_limit_bytes",
                        "next_reservation_bytes", "reservation_sizing_version", "allocation_quantum_bytes",
                        "artifact_margin_bytes", "reserve_free_bytes"}
            missing = required - set(live_space_evidence)
            if missing:
                raise GateRejected(f"fresh live-space evidence missing: {sorted(missing)}")
            if live_space_evidence["evidence_version"] != "task-c-live-space-evidence-v1":
                raise GateRejected("live-space evidence version mismatch")
            observed = float(live_space_evidence["observed_unix_seconds"])
            age = float(self._now()) - observed
            if age < -5 or age > GATE_MAX_AGE_SECONDS:
                raise StalePassRejected(f"live df/ledger evidence age is invalid: {age}")
            ledger_in_flight = int(live_space_evidence["ledger_in_flight_bytes"])
            if ledger_in_flight < 0:
                raise GateRejected("negative ledger in-flight bytes")
            held_proof: dict[str, Any] | None = None
            if self._held_exception is None:
                if ledger_in_flight != 0:
                    raise GateRejected("batch boundary requires zero ledger in-flight bytes")
            else:
                try:
                    held_proof = self._held_exception.validate(require_baseline=False)
                except HeldExceptionIntegrationError as exc:
                    raise GateRejected(f"exact HELD exception rejected: {exc}") from exc
                retained = int(held_proof["retained_unwritten_bytes"])
                if held_proof["other_unsettled_count"] != 0:
                    raise GateRejected("exact HELD checker reported another unsettled reservation")
                if not held_proof["output_root_absent"]:
                    raise GateRejected("exact HELD checker did not confirm absent output root")
                if ledger_in_flight != retained:
                    raise GateRejected(
                        "ledger in-flight bytes do not equal the fully charged bound HELD reservation"
                    )
            if int(live_space_evidence["reserve_free_bytes"]) != FLOOR_BYTES:
                raise GateRejected("reserve floor mismatch")
            require_hash(live_space_evidence["ledger_summary_sha256"], "ledger_summary_sha256")
            if int(live_space_evidence["ledger_committed_bytes"]) < 0:
                raise GateRejected("negative ledger committed bytes")
            free = int(self._disk_free(self.project_root))
            if int(live_space_evidence["df_free_bytes"]) != free:
                raise GateRejected("reported df does not match controller's fresh df read")
            sizing = next_reservation_sizing(live_space_evidence)
            next_reservation = sizing.reservation_bytes
            # The approved exception permits the exact old HELD to remain open;
            # it never discounts that reservation from the disk gate.
            if free - ledger_in_flight - next_reservation < FLOOR_BYTES:
                raise GateRejected("fresh disk gate rejects next reservation")
            current_workers = int(previous["effective_workers"])
            requested = int(next_binding["requested_workers"])
            if requested > current_workers:
                scope = f"PROMOTE_{current_workers}_TO_{requested}"
                approval = self.db.execute(
                    "SELECT approved FROM approvals WHERE batch_id=? AND scope=?", (previous_batch_id, scope)
                ).fetchone()
                effective = requested if approval is not None and int(approval["approved"]) == 1 else current_workers
            else:
                effective = requested
            held_proof_sha = digest(held_proof) if held_proof is not None else None
            live_sha = (
                digest(dict(live_space_evidence))
                if held_proof is None
                else digest({
                    "live_space_evidence": dict(live_space_evidence),
                    "held_exception_proof_sha256": held_proof_sha,
                })
            )
            self.db.execute("INSERT INTO admissions VALUES(?,?,?,?,?,?)",
                            (previous_batch_id, next_batch_id, receipt, live_sha, effective, time.time_ns()))
            self.db.execute("UPDATE batches SET state='ADMITTED',effective_workers=?,updated_unix_ns=? WHERE batch_id=?",
                            (effective, time.time_ns(), next_batch_id))
            self.event("next_batch_admitted", next_batch_id,
                       {"previous_batch_id": previous_batch_id, "effective_workers": effective,
                        "requested_workers": requested, "live_evidence_sha256": live_sha,
                        "promotion_confirmed": effective == requested,
                        "next_logical_limit_bytes": sizing.logical_limit_bytes,
                        "next_reservation_bytes": sizing.reservation_bytes,
                        "reservation_sizing_version": sizing.version,
                        "ledger_in_flight_bytes_charged": ledger_in_flight,
                        "held_exception_applied": held_proof is not None,
                        "held_exception_proof_sha256": held_proof_sha})
        return {"previous_batch_id": previous_batch_id, "next_batch_id": next_batch_id,
                "state": "ADMITTED", "effective_workers": effective,
                "requested_workers": requested, "promotion_confirmed": effective == requested,
                "live_evidence_sha256": live_sha,
                "next_logical_limit_bytes": sizing.logical_limit_bytes,
                "next_reservation_bytes": sizing.reservation_bytes,
                "reservation_sizing_version": sizing.version,
                "ledger_in_flight_bytes_charged": ledger_in_flight,
                "held_exception_applied": held_proof is not None,
                "held_exception_proof_sha256": held_proof_sha}

    def status(self, *, batch_id: str) -> dict[str, Any]:
        row = dict(self.row(batch_id))
        charge = self.db.execute("SELECT * FROM charges WHERE batch_id=?", (batch_id,)).fetchone()
        gate = self.db.execute("SELECT * FROM gate_records WHERE batch_id=?", (batch_id,)).fetchone()
        return {"batch": row, "charge": dict(charge) if charge else None,
                "gate": dict(gate) if gate else None}


class BatchService:
    OPS = {"register", "approve_first_batch", "mark_running", "confirm_promotion", "commit",
           "retain_partial", "evaluate_gate", "admit_next", "status"}

    def __init__(self, registry: BatchRegistry):
        self.registry = registry

    def dispatch(self, request: Mapping[str, Any]) -> dict[str, Any]:
        payload = dict(request)
        op = payload.pop("op", None)
        if op not in self.OPS:
            return {"ok": False, "error": {"code": "UNSUPPORTED_OPERATION", "message": str(op)}}
        try:
            result = getattr(self.registry, str(op))(**payload)
            return {"ok": True, "result": result}
        except BatchError as exc:
            return {"ok": False, "error": {"code": exc.code, "message": str(exc)}}
        except Exception as exc:
            return {"ok": False, "error": {"code": "INTERNAL_ERROR", "message": str(exc)}}


class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        request = json.loads(self.rfile.readline(1024 * 1024).decode("utf-8"))
        response = self.server.service.dispatch(request)  # type: ignore[attr-defined]
        self.wfile.write((canonical(response) + "\n").encode("utf-8"))


if hasattr(socketserver, "UnixStreamServer"):
    class UnixServer(socketserver.UnixStreamServer):  # type: ignore[attr-defined]
        pass
else:
    UnixServer = None


def serve(db_path: Path, endpoint: Path, project_root: Path,
          held_exception: ExactHeldExceptionValidator | None = None) -> None:
    if UnixServer is None:
        raise RuntimeError("UnixStreamServer unavailable")
    endpoint = require_under(project_root, endpoint)
    endpoint.parent.mkdir(parents=True, exist_ok=True)
    if endpoint.exists() or endpoint.is_symlink():
        raise RuntimeError("endpoint exists; inspect previous batch controller")
    registry = BatchRegistry(db_path, project_root, held_exception=held_exception)
    server = UnixServer(str(endpoint), Handler)
    server.service = BatchService(registry)  # type: ignore[attr-defined]
    os.chmod(endpoint, stat.S_IRUSR | stat.S_IWUSR)
    try:
        server.serve_forever(0.25)
    finally:
        server.server_close()
        registry.close()
        endpoint.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("serve",))
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--endpoint", type=Path, required=True)
    parser.add_argument("--project-root", type=Path, required=True)
    args = parser.parse_args()
    serve(args.db, args.endpoint, args.project_root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
