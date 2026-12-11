"""Exercise the complete gate-v5 workflow on a byte copy of the real policy."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[4]
REAL_POLICY = PROJECT / "aris-handoff" / "config" / "execution_policy.json"
GATE_PATH = HERE / "update_execution_policy_gate_v5.py"


def load_gate():
    spec = importlib.util.spec_from_file_location("gate_v5_real_copy", GATE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load gate v5")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_new(path, data):
    path = Path(path)
    if path.exists() or path.is_symlink():
        raise RuntimeError("evidence path exists: " + str(path))
    path.write_bytes(data)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        raise SystemExit("usage: test_gate_v5_real_policy_copy_workflow.py EVIDENCE_DIR")
    root = Path(argv[0]).resolve()
    root.mkdir(parents=True, exist_ok=False)
    gate = load_gate()
    policy = root / "execution_policy.REAL_COPY.json"
    shutil.copyfile(REAL_POLICY, policy)
    original = json.loads(policy.read_text(encoding="utf-8"))
    target = original[gate.POLICY_ENTRY]
    record_root = root / "records"
    record_root.mkdir()
    acceptance = root / "acceptance.md"
    review = root / "review.md"
    write_new(acceptance, b"synthetic acceptance for gate workflow only\n")
    write_new(review, b"synthetic review fixture; not an actual review\n")
    checks = []

    def write_json(name, value):
        path = root / name
        write_new(path, (json.dumps(value, sort_keys=True) + "\n").encode("utf-8"))
        return path

    def approval(action, attempt, city, minutes, name):
        value = {
            "schema": gate.APPROVAL_SCHEMA, "action": action,
            "attempt_number": attempt, "city": city,
            "user_approval_verbatim": "synthetic policy-copy approval; no server action",
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": minutes,
            "request_document_sha256": target["actions"][action]["request_document_sha256"],
            "runner_sha256": target["approved_runner_sha256"],
            "review_response_sha256": "b" * 64, "review_status": "PASS",
        }
        return write_json(name, value)

    def open_gate(action, attempt, city, minutes, stem):
        app = approval(action, attempt, city, minutes, stem + "-approval.json")
        audit = root / (stem + "-open-audit.json")
        gate.write_target_entry(policy, audit, digest(policy), "open",
                                approval_path=app, record_root=record_root)
        return audit

    def close_gate(open_audit, started, stem):
        audit = root / (stem + "-close-audit.json")
        gate.write_target_entry(policy, audit, digest(policy), "close",
                                open_audit_path=open_audit, execution_started=started)
        return audit

    def summary(action, attempt, status, result):
        record = gate.record_directory(record_root, action, attempt)
        record.mkdir()
        path = record / "SUMMARY.json"
        write_new(path, (json.dumps({"schema": gate.SUMMARY_SCHEMA, "action": action,
                                     "status": status, "result": result},
                                    sort_keys=True) + "\n").encode("utf-8"))
        return path

    def record_result(action, attempt, result, status, summary_path, stem):
        audit = root / (stem + "-result-audit.json")
        gate.write_target_entry(
            policy, audit, digest(policy), "record-result", record_root=record_root,
            action=action, attempt=attempt, result_status=result,
            summary_status=status, summary_sha256=digest(summary_path),
            acceptance_report=acceptance, review_response=review,
            review_response_sha256=digest(review))

    stat_open = open_gate("stat-report-upload", 1, None, 20, "stat1")
    stat_summary = summary("stat-report-upload", 1,
                           gate.SUCCESS_SUMMARY_STATUS["stat-report-upload"],
                           {"remote_sha256": "e" * 64})
    close_gate(stat_open, True, "stat1")
    record_result("stat-report-upload", 1, "PASS",
                  gate.SUCCESS_SUMMARY_STATUS["stat-report-upload"],
                  stat_summary, "stat1")
    checks.append("stat_open_close_record_pass")
    try:
        open_gate("stat-report-upload", 2, None, 20, "stat2-forbidden")
        raise AssertionError("stat PASS reopened")
    except gate.Refused:
        checks.append("stat_pass_reopen_refused")

    sg_open = open_gate("map-recheck", 1, "singapore", 35, "sg1")
    sg_result = {
        "schema": "skillformer_map_recheck_transport_summary_v2",
        "city": "singapore", "aligned_by_precommitted_rule": True,
        "supervisor_status": "completed", "retry_performed": False,
        "final_output_bytes": 0,
        "report_remote_path": (gate.SERVER_WORK +
                               "/runs/map_recheck_v4_singapore_attempt1/report.json"),
        "report_sha256": "c" * 64, "receipt_sha256": "d" * 64,
    }
    sg_summary = summary("map-recheck", 1,
                         gate.SUCCESS_SUMMARY_STATUS["map-recheck"], sg_result)
    close_gate(sg_open, True, "sg1")
    record_result("map-recheck", 1, "PASS",
                  gate.SUCCESS_SUMMARY_STATUS["map-recheck"], sg_summary, "sg1")
    checks.append("singapore_pass_recorded")

    boston_open = open_gate("map-recheck", 2, "boston", 35, "boston2")
    boston_summary = summary("map-recheck", 2, "MAP_EXECUTION_FAILED", None)
    close_gate(boston_open, True, "boston2")
    record_result("map-recheck", 2, "FAILED", "MAP_EXECUTION_FAILED",
                  boston_summary, "boston2")
    checks.append("next_city_opened_and_failed_recorded")
    try:
        open_gate("map-recheck", 3, "boston", 35, "boston3-no-retry")
        raise AssertionError("FAILED city reopened without retry approval")
    except gate.Refused:
        checks.append("failed_city_refused_before_retry_approval")

    retry = write_json("boston-retry-approval.json", {
        "schema": gate.RETRY_APPROVAL_SCHEMA, "action": "map-recheck",
        "city": "boston", "user_approval_verbatim": "approve synthetic retry on policy copy",
    })
    gate.write_target_entry(policy, root / "boston-retry-audit.json", digest(policy),
                            "approve-retry", retry_approval_path=retry)
    checks.append("approve_retry_transition")
    try:
        open_gate("map-recheck", 3, "boston", 34, "boston3-window34")
        raise AssertionError("34-minute window accepted")
    except gate.Refused:
        checks.append("window_34_refused")
    boston_retry_open = open_gate("map-recheck", 3, "boston", 35, "boston3-window35")
    close_gate(boston_retry_open, False, "boston3-window35")
    checks.append("window_35_opened_and_not_run_reopened")

    pending_open = open_gate("map-recheck", 3, "boston", 35, "boston3-pending")
    summary("map-recheck", 3, "MAP_EXECUTION_FAILED", None)
    close_gate(pending_open, True, "boston3-pending")
    try:
        open_gate("map-recheck", 4, "boston", 35, "boston4-unrecorded")
        raise AssertionError("next attempt opened with unrecorded result")
    except gate.Refused:
        checks.append("unrecorded_result_blocks_next_attempt")

    after = json.loads(policy.read_text(encoding="utf-8"))
    for key, value in original.items():
        if key != gate.POLICY_ENTRY and after[key] != value:
            raise AssertionError("non-target real-policy entry changed: " + key)
    final_target = after[gate.POLICY_ENTRY]
    if not final_target["execution_forbidden"]:
        raise AssertionError("final policy copy is not locked")
    if any(value for key, value in final_target.items() if key.endswith("_authorized")):
        raise AssertionError("an authorization remains true in policy copy")
    checks.append("other_46_entries_equal_and_final_lock_closed")
    write_new(root / "RESULT.json", (json.dumps({
        "schema": "skillformer_gate_v5_real_policy_copy_workflow_v1",
        "status": "PASS", "checks": checks, "check_count": len(checks),
        "real_policy_sha256_source": digest(REAL_POLICY),
        "real_policy_modified": False, "server_connection_performed": False,
    }, sort_keys=True, indent=2) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
