"""Validate one explicitly approved V0 preserved-failure retry (v2).

This adapter keeps the reviewed full-batch v5 runtime, resource, grid,
control-upload, clock, and receipt checks.  The retry-specific ledger path
requires a FAILED_PRESERVED predecessor with nonempty history, a RUNNING
attempt pinned to the approved retry sidecar, and an accepted entry that
preserves the old history verbatim before appending the new receipt.

The ordinary plan-tool path cannot be rerun after the live ledger advances.
Instead, this version pins the immutable pre-run retry validation and binds
each of its plan, parent, ledger revision, cutoff, worker, and worker-request
identities to the executed runtime evidence before publishing a result.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
TOOLS = ROOT / "tools"
FULL_V5 = (HERE.parent / "POST_20261104_V0B06_ACCEPTANCE_V5_FIX_V1" /
           "validate_full_batch_acceptance_v5.py")
FULL_V5_SHA256 = "78076c4ec391a27338eb5e53821c723f2bc5031a02f8161d93946438328eda07"
RETRY_V2 = TOOLS / "validate_v0_retry_bundle_v2.py"
RETRY_V2_SHA256 = "1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SPEC_KEYS = {
    "schema", "contract_id", "batch_id", "role", "created_at_utc",
    "retry_bundle_validator", "retry_validation_spec",
    "retry_validation_result", "retry_approval", "ledger_tool",
    "receipt_tool", "pre_ledger", "post_ledger", "runtime_plan",
    "runtime_policy", "clock_measurement", "batch_summary",
    "control_upload", "timeline_payloads", "receipt",
}
PIN_KEYS = {"path", "sha256"}
CONTROL_KEYS = {"summary", "outcome", "stdout", "stderr"}
ROW_KEYS = {
    "parent_log", "attempt_id", "request_sha256", "policy_sha256",
    "receipt", "worker_stdout", "worker_stderr", "handshake_timing",
    "limits", "extractor_grid",
}
LIMIT_KEYS = {
    "shard_bytes", "map_bytes", "grid_points", "max_records",
    "per_record_bytes", "fsize_bytes", "output_cap_bytes",
    "read_bytes_limit", "rchar_limit",
}


def load_exact(name: str, path: Path, expected_sha256: str):
    raw = path.read_bytes()
    actual = hashlib.sha256(raw).hexdigest()
    if actual != expected_sha256:
        raise RuntimeError("pinned retry-acceptance dependency differs: " + path.name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


full = load_exact("_skillformer_full_acceptance_v5_for_retry_acceptance_v2",
                  FULL_V5, FULL_V5_SHA256)
v1 = full.base.v1
v2 = full.base.v2
require = v2.require
Refused = v2.Refused


def valid_pin(value):
    return (isinstance(value, dict) and set(value) == PIN_KEYS
            and isinstance(value["path"], str) and value["path"]
            and v1.valid_sha(value["sha256"]))


def validate_spec_shape(spec):
    require(isinstance(spec, dict) and set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_v0_retry_acceptance_spec_v1"
            and spec["contract_id"] == CONTRACT
            and spec["role"] == "V0"
            and isinstance(spec["batch_id"], str) and spec["batch_id"]
            and isinstance(spec["created_at_utc"], str) and spec["created_at_utc"],
            "retry acceptance spec identity differs")
    for name in (
        "retry_bundle_validator", "retry_validation_spec",
        "retry_validation_result", "retry_approval", "ledger_tool",
        "receipt_tool", "pre_ledger", "post_ledger", "runtime_plan",
        "runtime_policy", "clock_measurement", "batch_summary",
    ):
        require(valid_pin(spec[name]), name + " pin differs")
    require(spec["retry_bundle_validator"]["sha256"] == RETRY_V2_SHA256,
            "retry bundle validator identity differs")
    require(isinstance(spec["control_upload"], dict)
            and set(spec["control_upload"]) == CONTROL_KEYS
            and all(valid_pin(spec["control_upload"][name])
                    for name in CONTROL_KEYS),
            "control-upload evidence pins differ")
    require(isinstance(spec["timeline_payloads"], list)
            and 1 <= len(spec["timeline_payloads"]) <= 4
            and all(valid_pin(pin) for pin in spec["timeline_payloads"]),
            "timeline payload pins differ")
    row = spec["receipt"]
    require(isinstance(row, dict) and set(row) == ROW_KEYS
            and v1.PARENT.fullmatch(row["parent_log"] or "")
            and isinstance(row["attempt_id"], str) and row["attempt_id"]
            and v1.valid_sha(row["request_sha256"])
            and v1.valid_sha(row["policy_sha256"])
            and all(valid_pin(row[name]) for name in
                    ("receipt", "worker_stdout", "worker_stderr",
                     "handshake_timing", "limits", "extractor_grid")),
            "retry receipt row differs")


def validate_retry_bundle_precheck_values(
        spec, validation_spec, result, runtime_plan, batch_summary,
        row, cutoff, pre_ledger, job):
    """Bind the immutable pre-run result to this exact executed runtime."""
    checks = result.get("worker_checks")
    require(result.get("status") == "STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED"
            and result.get("schema") == "skillformer_v0_retry_bundle_validation_v2"
            and result.get("contract_id") == CONTRACT
            and result.get("role") == "V0"
            and result.get("plan_sha256") == validation_spec["plan"]["sha256"]
            and result.get("plan_sha256") == spec["runtime_plan"]["sha256"]
            and result.get("plan_sha256") == batch_summary.get("plan_sha256")
            and result.get("parent_count") == 1
            and result.get("retry_parent") == result.get("parent_order", [None])[0]
            and result.get("retry_parent") == row["parent_log"]
            and result.get("retry_parent") == job.get("parent_log")
            and result.get("latest_ledger_revision") == pre_ledger.get("revision")
            and v2.parse_time(result.get("start_cutoff_utc"),
                              "pre-run start cutoff") == cutoff
            and result.get("worker_sha256")
                == runtime_plan.get("remote_worker", {}).get("sha256")
            and isinstance(checks, list) and len(checks) == 1
            and checks[0].get("parent_log") == row["parent_log"]
            and checks[0].get("request_sha256")
                == job.get("worker_request", {}).get("sha256")
            and result.get("retry_approval_sha256")
                == spec["retry_approval"]["sha256"]
            and result.get("approved_retry_approval_sha256")
                == spec["retry_approval"]["sha256"]
            and result.get("execution_authorized") is False
            and result.get("numeric_arrays_opened") is False
            and result.get("server_connected") is False,
            "retry bundle precheck/runtime binding differs")


def validate_retry_bundle_precheck(
        spec, runtime_plan, batch_summary, row, cutoff, job):
    # The validator bytes are both fixed by code and consumed through their
    # supplied pin, so the acceptance spec cannot name unrelated bytes.
    validator_raw = v2.read_raw(
        spec["retry_bundle_validator"], "retry bundle validator")
    require(Path(spec["retry_bundle_validator"]["path"]).resolve()
            == RETRY_V2.resolve()
            and hashlib.sha256(validator_raw).hexdigest() == RETRY_V2_SHA256,
            "retry bundle validator path or bytes differ")
    validation_spec, _ = v2.read_json(
        spec["retry_validation_spec"], "retry validation spec")
    result, _ = v2.read_json(
        spec["retry_validation_result"], "retry validation result")
    pre_ledger, _ = v2.read_json(spec["pre_ledger"], "pre-retry ledger")
    validate_retry_bundle_precheck_values(
        spec, validation_spec, result, runtime_plan, batch_summary,
        row, cutoff, pre_ledger, job)
    return result, validation_spec


def validate_worker_request_binding(validation_spec, job, row, limits):
    bundle_root = Path(validation_spec["bundle_root"]).resolve()
    local_request = (bundle_root / row["parent_log"] /
                     "worker_request.json").resolve()
    require(local_request.parent.parent == bundle_root,
            "local worker-request path escapes the fixed bundle root")
    worker_request, _ = v2.read_json(
        {"path": str(local_request),
         "sha256": job["worker_request"]["sha256"]},
        "local worker request")
    require(worker_request.get("schema")
            == "skillformer_scaleout_remote_worker_request_v6"
            and worker_request.get("contract_id") == CONTRACT
            and worker_request.get("role") == "V0"
            and worker_request.get("parent_log") == row["parent_log"]
            and worker_request.get("attempt_id") == row["attempt_id"],
            "local worker request identity differs")
    cuda_tokens = [item for item in worker_request.get("extraction_argv", [])
                   if isinstance(item, str)
                   and item.startswith("CUDA_VISIBLE_DEVICES=")]
    require(cuda_tokens == ["CUDA_VISIBLE_DEVICES="],
            "CUDA visibility token differs")
    expected = worker_request.get("expected_limits")
    require(isinstance(expected, dict)
            and all(expected.get(key) == limits.get(key) for key in LIMIT_KEYS),
            "worker-request limits differ from pinned runtime limits")
    return worker_request


def validate_retry_parent_pair(receipt_tool, row, retry_approval,
                               before, running, accepted):
    parent = row["parent_log"]
    old, active = v1.only_parent_changed(before, running, parent)
    active_again, final = v1.only_parent_changed(running, accepted, parent)
    require(old["state"] == "FAILED_PRESERVED"
            and old["active_attempt"] is None
            and isinstance(old["attempt_history"], list)
            and len(old["attempt_history"]) >= 1,
            "retry parent was not a preserved failure")
    attempt = active["active_attempt"]
    require(active["state"] == "RUNNING"
            and active["attempt_history"] == old["attempt_history"]
            and isinstance(attempt, dict)
            and attempt["attempt_id"] == row["attempt_id"]
            and attempt["request_sha256"] == row["request_sha256"]
            and attempt["policy_sha256"] == row["policy_sha256"]
            and attempt["retry_approval"] == retry_approval
            and attempt["terminal_record"] is None,
            "FAILED_PRESERVED to approved RUNNING retry differs")
    require(active_again == active,
            "RUNNING retry entry changed before terminal transition")
    require(final["state"] == "ENGINEERING_ACCEPTED"
            and final["active_attempt"] is None
            and final["attempt_history"][:-1] == old["attempt_history"]
            and len(final["attempt_history"]) == len(old["attempt_history"]) + 1,
            "retry acceptance did not preserve old attempt history")
    completed = final["attempt_history"][-1]
    terminal = completed["terminal_record"]
    require(completed["attempt_id"] == row["attempt_id"]
            and completed["request_sha256"] == row["request_sha256"]
            and completed["policy_sha256"] == row["policy_sha256"]
            and completed["retry_approval"] == retry_approval
            and terminal["kind"] == "parent_receipt"
            and terminal["path"] == row["receipt"]["path"]
            and terminal["sha256"] == row["receipt"]["sha256"],
            "accepted retry does not bind the pinned approval and receipt")
    receipt, _ = receipt_tool.load_receipt(
        row["receipt"]["path"], row["receipt"]["sha256"])
    controls = receipt.get("control_sha256")
    require(receipt.get("role") == "V0"
            and receipt.get("parent_log") == parent
            and receipt.get("attempt_id") == row["attempt_id"]
            and isinstance(controls, dict)
            and controls.get("request") == row["request_sha256"]
            and controls.get("policy") == row["policy_sha256"],
            "retry receipt identity/control binding differs")
    return receipt


def validate(spec_path, spec_sha, output):
    spec, _ = v2.read_json({"path": str(Path(spec_path)), "sha256": spec_sha},
                           "retry acceptance spec")
    validate_spec_shape(spec)
    runtime_plan, _ = v2.read_json(spec["runtime_plan"], "runtime plan")
    jobs = runtime_plan.get("jobs")
    row = spec["receipt"]
    require(runtime_plan.get("schema") == "skillformer_scaleout_batch_plan_v6"
            and runtime_plan.get("contract_id") == CONTRACT
            and runtime_plan.get("role") == "V0"
            and isinstance(jobs, list) and len(jobs) == 1,
            "retry runtime plan identity differs")
    job = jobs[0]
    require(job.get("parent_log") == row["parent_log"]
            and job.get("attempt_id") == row["attempt_id"]
            and job.get("request_sha256") == row["request_sha256"]
            and job.get("policy_sha256") == row["policy_sha256"]
            and runtime_plan.get("role_ledger") == spec["pre_ledger"],
            "retry runtime job or pre-ledger binding differs")

    batch_summary, _ = v2.read_json(spec["batch_summary"], "batch summary")
    planned = [row["parent_log"]]
    require(batch_summary.get("schema") == "skillformer_scaleout_batch_driver_summary_v6"
            and batch_summary.get("contract_id") == CONTRACT
            and batch_summary.get("role") == "V0"
            and batch_summary.get("planned_parents") == planned
            and batch_summary.get("accepted_parents") == planned
            and batch_summary.get("status")
                == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"
            and batch_summary.get("reason") is None
            and batch_summary.get("retry_performed") is False
            and batch_summary.get("automatic_cleanup_performed") is False
            and batch_summary.get("single_parent_concurrency") == 1
            and batch_summary.get("unclosed_running_parent") is None
            and batch_summary.get("final_ledger") == spec["post_ledger"],
            "retry batch summary identity or fail-closed fields differ")

    runtime_checked, _, cutoff = v2.validate_plan_clock(spec, batch_summary)
    require(runtime_checked == runtime_plan,
            "runtime plan changed across retry acceptance checks")
    precheck, validation_spec = validate_retry_bundle_precheck(
        spec, runtime_plan, batch_summary, row, cutoff, job)
    control_result = v2.validate_control_upload(spec["control_upload"],
                                                runtime_plan)
    timeline = v2.timeline_grid_index(spec["timeline_payloads"], planned)
    events = batch_summary.get("events")
    require(isinstance(events, list) and len(events) == 1
            and events[0].get("parent_log") == row["parent_log"],
            "retry batch event differs")
    original_limits = v2.validate_limits_and_receipt
    v2.validate_limits_and_receipt = full.validate_limits_and_receipt
    try:
        parent_evidence = v2.validate_runtime_row(
            row, full.base.v1.load_tool(spec["receipt_tool"], "retry_receipt",
                                        ("load_receipt",)),
            runtime_plan, batch_summary, cutoff, events[0], timeline)
    finally:
        v2.validate_limits_and_receipt = original_limits

    ledger_tool = full.base.v1.load_tool(
        spec["ledger_tool"], "retry_ledger",
        ("validate_ledger_chain", "validate_ledger"))
    receipt_tool = full.base.v1.load_tool(
        spec["receipt_tool"], "retry_receipt_for_ledger", ("load_receipt",))
    pre, post, segment = v1.chain_segment(
        ledger_tool, spec["pre_ledger"], spec["post_ledger"])
    require(pre["role"] == "V0" and post["role"] == "V0"
            and len(segment) == 3
            and post["revision"] == pre["revision"] + 2,
            "retry ledger segment is not exactly two transitions")
    retry_pin = {"path": spec["retry_approval"]["path"],
                 "sha256": spec["retry_approval"]["sha256"]}
    receipt = validate_retry_parent_pair(
        receipt_tool, row, retry_pin,
        segment[0][2], segment[1][2], segment[2][2])

    limits, _ = v2.read_json(row["limits"], "pinned runtime limits")
    worker_request = validate_worker_request_binding(
        validation_spec, job, row, limits)

    result = {
        "schema": "skillformer_v0_retry_acceptance_validation_v2",
        "contract_id": CONTRACT,
        "status": "V0_RETRY_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY",
        "role": "V0",
        "batch_id": spec["batch_id"],
        "parent_log": row["parent_log"],
        "attempt_id": row["attempt_id"],
        "acceptance_spec_sha256": spec_sha,
        "retry_bundle_validator_sha256": RETRY_V2_SHA256,
        "retry_bundle_precheck_status": precheck["status"],
        "retry_approval_sha256": spec["retry_approval"]["sha256"],
        "control_upload": control_result,
        "parent_evidence": parent_evidence,
        "pre_ledger_sha256": spec["pre_ledger"]["sha256"],
        "pre_ledger_revision": pre["revision"],
        "pre_retry_state": "FAILED_PRESERVED",
        "post_ledger_sha256": spec["post_ledger"]["sha256"],
        "post_ledger_revision": post["revision"],
        "post_retry_state": "ENGINEERING_ACCEPTED",
        "old_failure_history_preserved": True,
        "explicit_retry_approval_pinned": True,
        "pre_run_result_bound_to_runtime": True,
        "worker_request_sha256": job["worker_request"]["sha256"],
        "cuda_visible_devices_empty_exactly_once": True,
        "receipt_records": receipt["records"],
        "receipt_exclusions": receipt["exclusion_count"],
        "extractor_grid_count": parent_evidence["extractor_grid_count"],
        "frozen_grid_points_disclosure": limits["grid_points"],
        "grid_count_difference_not_explained": True,
        "numeric_arrays_opened": False,
        "loader_run": False,
        "scientific_analysis": False,
        "authorizes_loader": False,
        "authorizes_next_batch": False,
        "server_connected": False,
        "release_decision": {
            "decided_by_this_validator": False,
            "status": "NOT_JUDGED_BY_THIS_VALIDATOR",
        },
        "created_at_utc": spec["created_at_utc"],
    }
    require(worker_request["expected_limits"]["grid_points"]
            == result["frozen_grid_points_disclosure"],
            "pinned worker request and limits grid disclosure differ")
    output_path = v1.new_output(output)
    with open(output_path, "xb") as handle:
        handle.write(v1.canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: validate_v0_retry_acceptance_v2.py SPEC SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, RuntimeError, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({
        "status": result["status"],
        "batch_id": result["batch_id"],
        "parent_log": result["parent_log"],
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
