"""D's single continuation-boundary orchestration; no implicit retries.

Both real-data isolation and synthetic isolation use advance_once. The caller
must supply C's real registry/budget services; only the outer dispatcher is
replaced by HardStopDispatcher in rehearsal. No production adapter is enabled.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
from pathlib import Path

from frozen_sample_expectations import file_sha256


class ContinuationRejected(RuntimeError):
    pass


def canonical_hash(value) -> str:
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def validate_plan(plan_path: Path, expected_sha256: str) -> dict:
    if file_sha256(plan_path) != expected_sha256:
        raise ContinuationRejected("machine plan hash mismatch")
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    if plan.get("mode") not in {"SYNTHETIC_ISOLATION", "REAL_SNAPSHOT_ISOLATION"}:
        raise ContinuationRejected("production execution has no authorization or adapter")
    if not plan.get("authorization") or any(value is not False for value in plan["authorization"].values()):
        raise ContinuationRejected("all production authorization fields must remain false")
    if plan["execution"] != {"maximum_conversion_processes": 1, "internal_threads": 1, "gpu": False}:
        raise ContinuationRejected("single-process CPU execution binding mismatch")
    root = Path(plan["isolation_root"]).resolve(strict=True)
    for field in ("budget_database", "batch_database", "output_root"):
        path = Path(plan[field]).resolve()
        if root not in path.parents:
            raise ContinuationRejected(f"{field} is outside isolation")
    if Path(plan["budget_database"]).resolve() == Path(plan["batch_database"]).resolve():
        raise ContinuationRejected("budget and batch registry databases must be distinct")
    for row in plan["batches"]:
        for name in ("sample", "a_targets", "identities"):
            binding = row[name]
            if file_sha256(Path(binding["path"])) != binding["sha256"]:
                raise ContinuationRejected(f"{row['batch_id']} {name} hash mismatch")
    return plan


def run_checker(*, plan: dict, plan_path: Path, plan_sha256: str, batch_id: str):
    binding = plan["checker"]
    path = Path(binding["path"]).resolve(strict=True)
    if file_sha256(path) != binding["sha256"]:
        raise ContinuationRejected("checker code hash mismatch")
    env = dict(os.environ)
    env.update({"CUDA_VISIBLE_DEVICES": "", "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
                "OPENBLAS_NUM_THREADS": "1", "NUMEXPR_NUM_THREADS": "1", "PYTHONDONTWRITEBYTECODE": "1"})
    completed = subprocess.run(
        [binding["python"], "-B", str(path), "--plan", str(plan_path),
         "--plan-sha256", plan_sha256, "--batch-id", batch_id],
        stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
        env=env, timeout=int(binding["timeout_seconds"]), check=False,
    )
    logs = Path(plan["isolation_root"]) / "checker_logs"
    logs.mkdir(exist_ok=True)
    for suffix, value in (("stdout", completed.stdout), ("stderr", completed.stderr)):
        with (logs / (batch_id + "." + suffix)).open("x", encoding="utf-8") as handle:
            handle.write(value)
    if completed.returncode != 0:
        raise ContinuationRejected(f"checker exited {completed.returncode}: {completed.stderr[-2000:]}")
    result = json.loads(completed.stdout)
    execution = result.get("checker_execution", {})
    if execution.get("code_sha256") != binding["sha256"] or execution.get("plan_sha256") != plan_sha256:
        raise ContinuationRejected("checker execution receipt binding mismatch")
    return result


def validate_gate(result: dict) -> None:
    counts = ("missing_count", "unexpected_count", "duplicate_identity_count", "unmapped_count")
    if result.get("status") != "PASS" or any(result.get(k) != 0 for k in counts):
        raise ContinuationRejected("target identity gate failed")
    if result.get("targets_expected") != result.get("targets_actual"):
        raise ContinuationRejected("target count mismatch")
    if result.get("expected_ego_training_targets") != result.get("expected_ego_training_targets_present"):
        raise ContinuationRejected("A-derived ego target count mismatch")
    if result.get("scene_sdc_status") != "PASS" or result.get("scene_sdc_mappings_expected") != result.get("scene_sdc_mappings_passed"):
        raise ContinuationRejected("independent scene sdc mapping failed")
    rows = result.get("identity_count_table")
    scenes = result.get("scene_sdc_evidence")
    if not isinstance(rows, list) or not rows or any(row["expected"] != row["actual"] or row["actual"] != 1 for row in rows):
        raise ContinuationRejected("complete identity count table is absent or differs")
    if not isinstance(scenes, list) or len(scenes) != result["scene_sdc_mappings_expected"] or not all(row["pass"] for row in scenes):
        raise ContinuationRejected("complete independent sdc evidence is absent or differs")


def advance_once(*, plan_path: Path, expected_plan_sha256: str, completed_batch_id: str,
                 services, dispatcher):
    """Real call sequence. Any exception propagates; there is no retry loop."""
    plan = validate_plan(plan_path, expected_plan_sha256)
    services.verify_isolation(plan)
    by_id = {row["batch_id"]: row for row in plan["batches"]}
    if len(by_id) != len(plan["batches"]):
        raise ContinuationRejected("duplicate batch ID")
    previous = by_id[completed_batch_id]
    next_rows = [row for row in plan["batches"] if row["ordinal"] == previous["ordinal"] + 1]
    if len(next_rows) != 1:
        raise ContinuationRejected("next fixed batch is missing or ambiguous")
    nxt = next_rows[0]
    # Revalidate N+1's independently bound sample/A before any reservation.
    result = run_checker(plan=plan, plan_path=plan_path, plan_sha256=expected_plan_sha256,
                         batch_id=previous["batch_id"])
    validate_gate(result)
    # C adapter is version-bound and must validate its new gate contract too.
    gate_receipt = services.record_gate(
        previous=previous, result=result, checker_sha256=plan["checker"]["sha256"],
        plan_sha256=expected_plan_sha256,
    )
    sizing = services.reservation_for_logical_limit(logical_limit_bytes=int(nxt["logical_limit_bytes"]))
    services.check_stage_budget(nxt=nxt, sizing=sizing)
    admission = services.admit(
        previous=previous, nxt=nxt, gate_receipt=gate_receipt,
        sizing=sizing, plan_sha256=expected_plan_sha256,
    )
    reservation = services.reserve(
        task_id=nxt["task_id"], stage="scenes", component=nxt["component"],
        output_root=nxt["output_root"], bytes_requested=sizing.reservation_bytes,
    )
    # This is an actual method call. Rehearsal's dispatcher records and raises.
    return dispatcher.dispatch(
        batch_id=nxt["batch_id"], plan_sha256=expected_plan_sha256,
        reservation=reservation, admission=admission, output_root=Path(nxt["output_root"]),
    )
