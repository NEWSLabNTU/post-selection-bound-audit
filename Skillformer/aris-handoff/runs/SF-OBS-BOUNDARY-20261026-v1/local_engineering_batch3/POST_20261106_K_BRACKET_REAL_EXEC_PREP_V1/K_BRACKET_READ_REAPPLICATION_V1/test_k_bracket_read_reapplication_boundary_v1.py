"""Exercise the reapplication init/open/read-runner path on a policy copy.

The only substituted operation is subprocess.Popen at the SSH launch boundary.
No server connection is made and execution_policy.json is never written.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
POLICY = ROOT / "aris-handoff" / "config" / "execution_policy.json"
CHAIN = HERE.parent.parent / "POST_20261105_K_BRACKET_SENSITIVITY_V1"
PLAN = HERE / "read_plan.json"
REQUEST = HERE / "K_BRACKET_READ_EXECUTION_REQUEST_V2.md"
TEMPLATE = HERE.parent / "FINALIZED_REAL_BUNDLE_V2" / "read_approval_template_v2.json"
EVIDENCE = HERE.parents[1] / "KRBR1" / "BOUNDARY_V1"
ENTRY = "k_bracket_real_v1_read_reapply1"
REVIEW_SHA = "2ec5cd9d38fa68a1194485acbbce1494945682aa237dc863d56b97f756ec0af2"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_gate(gate, mode, policy, audit, before, extra=None):
    argv = [mode, "--policy", str(policy), "--before-sha256", before,
            "--plan", str(PLAN), "--plan-sha256", sha(PLAN),
            "--audit", str(audit)]
    if extra:
        argv.extend(extra)
    code = gate.main(argv)
    if code != 0:
        raise AssertionError("gate %s exit %s" % (mode, code))


def main():
    if EVIDENCE.exists():
        raise AssertionError("evidence exists")
    EVIDENCE.mkdir(parents=True)
    real_policy_before = sha(POLICY)
    policy_copy = EVIDENCE / "execution_policy.copy.json"
    shutil.copyfile(POLICY, policy_copy)
    record = EVIDENCE / "runner-record"

    gate = load("k_read_reapply_gate_v3_test", CHAIN / "k_select_gate_v3.py")
    runner = load("k_read_reapply_runner_v3_test", CHAIN / "k_select_runner_v3.py")
    gate.c.record_path = lambda plan: record
    runner.c.record_path = lambda plan: record

    plan = json.loads(PLAN.read_bytes())
    original = json.loads((HERE.parent / "FINALIZED_REAL_BUNDLE_V2" /
                           "read_plan.json").read_bytes())
    changed = {key for key in plan if plan[key] != original[key]}
    if changed != {"entry"} or plan["entry"] != ENTRY:
        raise AssertionError("reapplication plan differs beyond entry")

    init_audit = EVIDENCE / "INIT_AUDIT.json"
    run_gate(gate, "init", policy_copy, init_audit, sha(policy_copy), [
        "--request", str(REQUEST), "--request-sha256", sha(REQUEST)])
    initialized = json.loads(policy_copy.read_bytes())[ENTRY]
    if initialized["status"] != "LOCKED_NOT_STARTED" \
            or initialized["execution_forbidden"] is not True \
            or any(value is True for key, value in initialized.items()
                   if key.endswith("_authorized")):
        raise AssertionError("init is not fully locked")

    template = json.loads(TEMPLATE.read_bytes())
    clock = json.loads(Path(template["clock_measurement"]["path"]).read_bytes())
    expires = datetime.now(timezone.utc) + timedelta(minutes=410)
    server_expires = expires + timedelta(
        seconds=clock["server_clock_offset_seconds"])
    approval = dict(template)
    approval.update({
        "plan_sha256": sha(PLAN),
        "request_document_sha256": sha(REQUEST),
        "review_status": "PASS",
        "review_response_sha256": REVIEW_SHA,
        "expires_at": expires.isoformat(),
        "server_expires_at": server_expires.isoformat(),
        "user_approval_verbatim": "synthetic policy-copy boundary test only",
        "occupancy_window_id": "k-read-reapply-local-boundary-test",
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
        "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True,
        "K_mainline_mutex_released_user_confirmed": True,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 410,
        "other_mainline_server_action_running_user_confirmed": False,
        "coexistence_decision_path": None,
        "coexistence_decision_sha256": None,
        "coexistence_other_mainline_job_name": None,
        "coexistence_user_decision_verbatim": None,
        "coexistence_other_mainline_reply_sha256": None,
    })
    approval_path = EVIDENCE / "APPROVAL.synthetic.json"
    approval_path.write_bytes(runner.c.canon(approval))
    open_audit = EVIDENCE / "OPEN_AUDIT.json"
    run_gate(gate, "open", policy_copy, open_audit, sha(policy_copy), [
        "--approval", str(approval_path),
        "--approval-sha256", sha(approval_path)])

    calls = []
    original_popen = runner.subprocess.Popen

    def stop_at_popen(*args, **kwargs):
        calls.append({"argv": args[0], "shell": kwargs.get("shell")})
        raise subprocess.SubprocessError("REACHED_SSH_POPEN_BOUNDARY")

    runner.subprocess.Popen = stop_at_popen
    try:
        code = runner.run(policy_copy, {"path": str(PLAN.resolve()),
                                        "sha256": sha(PLAN)})
    finally:
        runner.subprocess.Popen = original_popen
    if code != 2 or len(calls) != 1 or calls[0]["shell"] is not False:
        raise AssertionError("runner did not stop once at shell=False Popen")

    close_audit = EVIDENCE / "CLOSE_AUDIT.json"
    run_gate(gate, "close", policy_copy, close_audit, sha(policy_copy), [
        "--open-audit", str(open_audit),
        "--open-audit-sha256", sha(open_audit),
        "--execution-started", "yes"])
    closed = json.loads(policy_copy.read_bytes())[ENTRY]
    if closed["status"] != "CLOSED_PENDING_RESULT" \
            or closed["execution_forbidden"] is not True \
            or any(value is True for key, value in closed.items()
                   if key.endswith("_authorized")):
        raise AssertionError("close did not restore all locks")
    if sha(POLICY) != real_policy_before:
        raise AssertionError("real policy changed")

    summary = json.loads((record / "SUMMARY.json").read_bytes())
    if summary["status"] != "FAILED_NO_RETRY" \
            or "REACHED_SSH_POPEN_BOUNDARY" not in summary["error"]:
        raise AssertionError("boundary sentinel was not preserved")
    result = {
        "schema": "skillformer_k_bracket_read_reapplication_boundary_test_v1",
        "status": "PASS",
        "entry": ENTRY,
        "plan_diff_only_entry": True,
        "quiet_minutes": 410,
        "approval_lifetime_minutes": 410,
        "init_locked": True,
        "open_validated_real_approval_shape": True,
        "ssh_popen_calls": 1,
        "shell": False,
        "close_restored_locks": True,
        "real_policy_sha256_before_after": real_policy_before,
        "real_policy_modified": False,
        "server_connected": False,
        "numeric_arrays_read": False,
        "K_frozen": False,
    }
    (EVIDENCE / "TEST_RESULT.json").write_bytes(runner.c.canon(result))
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("FAIL: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
