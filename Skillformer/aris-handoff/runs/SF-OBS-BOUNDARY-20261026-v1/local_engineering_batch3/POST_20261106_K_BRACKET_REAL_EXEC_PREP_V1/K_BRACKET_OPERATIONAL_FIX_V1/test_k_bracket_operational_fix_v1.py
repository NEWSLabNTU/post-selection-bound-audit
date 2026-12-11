"""Local tests for the K policy adapter and exact v4 upload boundary."""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
STABLE_FILES = HERE.parent / "STABLE_BUNDLE_V2" / "files"
sys.path[:0] = [str(HERE), str(STABLE_FILES)]
POLICY = ROOT / "aris-handoff" / "config" / "execution_policy.json"
OUT = HERE / "FINALIZED_OPERATIONAL_FIX_V3"
PLAN = OUT / "upload_plan.json"
REQUEST = OUT / "K_BRACKET_OPERATIONAL_FIX_EXECUTION_REQUEST_V1.md"
TEMPLATE = OUT / "upload_approval_template.json"
EVIDENCE = HERE / "test-evidence" / ("BOUNDARY_V4_" + uuid.uuid4().hex[:8])


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_gate(gate, mode, policy, audit, before, extra=None):
    args = [mode, "--policy", str(policy), "--before-sha256", before,
            "--plan", str(PLAN), "--plan-sha256", sha(PLAN),
            "--audit", str(audit)]
    if extra:
        args.extend(extra)
    assert gate.main(args) == 0


def adapter_test(boundary):
    plan = json.loads(PLAN.read_bytes())
    uploads = plan["uploads"]
    names = {
        "policy": "K_control_policy_authorized_v2.json",
        "freeze": "role_freeze.json",
        "parents": "parents.csv",
        "contract": "research_contract.md",
    }
    data = {key: Path(uploads[name]["path"]).read_bytes()
            for key, name in names.items()}
    hashes = {key: hashlib.sha256(value).hexdigest()
              for key, value in data.items()}
    roles = boundary.validate_k_frozen_roles(data, hashes)
    assert roles and set(roles.values()) == {"D0", "V0", "A", "B"}

    bad_data = dict(data)
    bad_policy = json.loads(data["policy"])
    bad_policy["input_only_K"]["control_sha256"]["freeze"] = "0" * 64
    bad_data["policy"] = boundary.canonical(bad_policy)
    bad_hashes = dict(hashes, policy=boundary.digest(bad_data["policy"]))
    try:
        boundary.validate_k_frozen_roles(bad_data, bad_hashes)
    except ValueError as exc:
        assert "freeze binding differs" in str(exc)
    else:
        raise AssertionError("wrong K freeze binding accepted")
    return len(roles)


def main():
    EVIDENCE.mkdir(parents=True)
    boundary = load("formal_k_boundary_v7_test", HERE / "formal_k_boundary_v7.py")
    role_count = adapter_test(boundary)
    common = load("k_select_common_v4_test", HERE / "k_select_common_v4.py")
    plan, spec = common.load_plan({"path": str(PLAN.resolve()), "sha256": sha(PLAN)})
    assert plan["entry"] == "k_bracket_real_v2_upload"
    assert "formal_k_boundary_v7.py" in spec["module_sha256"]
    assert "k_select_worker_v4.py" in spec["module_sha256"]
    assert "k_select_worker_v3.py" not in spec["module_sha256"]

    real_policy_before = sha(POLICY)
    policy_copy = EVIDENCE / "execution_policy.copy.json"
    shutil.copyfile(POLICY, policy_copy)
    record = EVIDENCE / "runner-record"
    gate = load("k_select_gate_v4_test", HERE / "k_select_gate_v4.py")
    runner = load("k_select_runner_v4_test", HERE / "k_select_runner_v4.py")
    gate.c.record_path = lambda value: record
    runner.c.record_path = lambda value: record

    init_audit = EVIDENCE / "INIT_AUDIT.json"
    run_gate(gate, "init", policy_copy, init_audit, sha(policy_copy), [
        "--request", str(REQUEST), "--request-sha256", sha(REQUEST)])
    entry = json.loads(policy_copy.read_bytes())[plan["entry"]]
    assert entry["status"] == "LOCKED_NOT_STARTED"
    assert entry["execution_forbidden"] is True

    template = json.loads(TEMPLATE.read_bytes())
    clock = json.loads(Path(template["clock_measurement"]["path"]).read_bytes())
    expires = datetime.now(timezone.utc) + timedelta(hours=8)
    approval = copy.deepcopy(template)
    approval.update({
        "review_status": "PASS",
        "review_response_sha256": "1" * 64,
        "expires_at": expires.isoformat(),
        "server_expires_at": (expires + timedelta(
            seconds=clock["server_clock_offset_seconds"])).isoformat(),
        "user_approval_verbatim": "local policy-copy test only",
        "occupancy_window_id": "k-operational-fix-local-test",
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
    approval_path = EVIDENCE / "APPROVAL.json"
    approval_path.write_bytes(common.canon(approval))
    open_audit = EVIDENCE / "OPEN_AUDIT.json"
    run_gate(gate, "open", policy_copy, open_audit, sha(policy_copy), [
        "--approval", str(approval_path), "--approval-sha256", sha(approval_path)])

    calls = []
    original = runner.subprocess.Popen

    def stop_at_popen(*args, **kwargs):
        calls.append({"argv": args[0], "shell": kwargs.get("shell")})
        raise subprocess.SubprocessError("REACHED_SSH_POPEN_BOUNDARY")

    runner.subprocess.Popen = stop_at_popen
    try:
        code = runner.run(policy_copy, {"path": str(PLAN.resolve()),
                                        "sha256": sha(PLAN)})
    finally:
        runner.subprocess.Popen = original
    assert code == 2 and len(calls) == 1 and calls[0]["shell"] is False
    close_audit = EVIDENCE / "CLOSE_AUDIT.json"
    run_gate(gate, "close", policy_copy, close_audit, sha(policy_copy), [
        "--open-audit", str(open_audit), "--open-audit-sha256", sha(open_audit),
        "--execution-started", "yes"])
    entry = json.loads(policy_copy.read_bytes())[plan["entry"]]
    assert entry["status"] == "CLOSED_PENDING_RESULT"
    assert entry["execution_forbidden"] is True
    assert not any(value is True for key, value in entry.items()
                   if key.endswith("_authorized"))
    assert sha(POLICY) == real_policy_before
    result = {
        "schema": "skillformer_k_bracket_operational_fix_test_v1",
        "status": "PASS_LOCAL_SYNTHETIC_ONLY",
        "authenticated_frozen_parent_count": role_count,
        "wrong_freeze_binding_refused": True,
        "real_plan_loaded": True,
        "policy_copy_init_open_close": True,
        "ssh_popen_calls": 1,
        "shell": False,
        "real_policy_modified": False,
        "server_connected": False,
        "K_computed": False,
        "K_frozen": False,
    }
    (EVIDENCE / "TEST_RESULT.json").write_bytes(common.canon(result))
    print(json.dumps({**result, "evidence": str(EVIDENCE)}, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("FAIL: " + str(exc), file=sys.stderr)
        raise SystemExit(2)

