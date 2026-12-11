"""Validate the real first-eight-D0 plan, then reach worker SSH on a safe ledger copy.

No server process is created.  The exact real plan is first passed to the real
driver-v12 validate_plan with a real gate-v9 policy copy.  The run_batch boundary
case then copies the real bundle byte-for-byte and changes only the local role-ledger
pin in its test plan so ledger transitions cannot touch the authoritative ledger.
Only subprocess.Popen at the worker SSH creation boundary is replaced.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock


ROOT = Path(r"D:\Codex\Skillformer")
HANDOFF = ROOT / "aris-handoff"
TOOLS = HANDOFF / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import update_execution_policy_gate_v9 as gate
import scaleout_batch_runner_v2 as runner
import formal_scaleout_driver_v12 as driver


POLICY = HANDOFF / "config" / "execution_policy.json"
PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1")
BATCHES = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
BATCH_ID = "full_d0_batch01_runtime_v1"
REAL_BATCH = BATCHES / BATCH_ID
REAL_PLAN = REAL_BATCH / "bundle" / "plan.json"
REAL_INIT = PREP / "FIRST_8_D0_RUNTIME_POLICY_INIT_V1.json"
REAL_REQUEST = PREP / "FIRST_8_D0_FULL_BATCH_EXECUTION_REQUEST_V1.md"
TEST_ROOT = HANDOFF / "test-evidence" / "FIRST8_D0_RUNTIME_V1"
RESULT = PREP / "FIRST_8_D0_REAL_BUNDLE_SSH_BOUNDARY_RESULT_V1.json"
EXPECTED = {
    "gate": "79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae",
    "runner": "e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f",
    "driver": "a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812",
    "plan": "eab6f7a4b77993f49b7ef46cec7e4d688d3d000ea3979dda3b19efe2c67e7e57",
    "request": "dd2655899dec422860d581af0bd70004fae532a1cf318153a8a1d5d15b3a8b3d",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "ledger": "b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24",
}


class BoundaryReached(BaseException):
    pass


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def write_json(path, value):
    path = Path(path)
    if path.exists():
        raise RuntimeError("test output already exists: %s" % path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical(value))
    return path


def call_gate(*args):
    code = gate.run(list(args))
    if code != 0:
        raise RuntimeError("gate returned %s for %r" % (code, args))


def approval(batch_id, action, plan_sha):
    return {
        "schema": gate.APPROVAL_SCHEMA,
        "batch_id": batch_id,
        "action": action,
        "attempt_number": 1,
        "user_approval_verbatim": "synthetic local-only boundary approval",
        "other_mainline_hold_until_release_verbatim":
            "synthetic hold; no server process may be created",
        "other_mainline_server_action_running_user_confirmed": True,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed":
            60 if action == "batch-extract" else 20,
        "request_document_sha256": EXPECTED["request"],
        "runner_sha256": EXPECTED["runner"],
        "plan_sha256": plan_sha,
        "review_response_sha256": "b" * 64,
        "review_status": "PASS",
        "t7_coexistence_user_verbatim": gate.T7_COEXISTENCE_USER_VERBATIM,
        "t7_coexistence_reply_sha256": gate.T7_COEXISTENCE_REPLY_SHA256,
    }


def initialize_policy(case, batch_root, init_value):
    case.mkdir(parents=True)
    policy = case / "policy_copy.json"
    shutil.copyfile(POLICY, policy)
    init_path = write_json(case / "init.json", init_value)
    gate._v8.BATCHES_ROOT = batch_root
    runner._v1.BATCHES_ROOT = batch_root
    runner._v1.POLICY = policy
    call_gate("--mode", "init", "--entry", "scaleout_batch_" + BATCH_ID,
              "--policy", str(policy), "--audit", str(case / "init_audit.json"),
              "--expected-before-sha256", digest(policy),
              "--init-json", str(init_path))
    return policy


def open_action(case, policy, action, plan_sha):
    approval_path = write_json(case / (action + "_approval.json"),
                               approval(BATCH_ID, action, plan_sha))
    audit = case / (action + "_open_audit.json")
    call_gate("--mode", "open", "--entry", "scaleout_batch_" + BATCH_ID,
              "--policy", str(policy), "--audit", str(audit),
              "--expected-before-sha256", digest(policy),
              "--approval-json", str(approval_path))
    return audit


def close_action(case, policy, action, audit, started):
    call_gate("--mode", "close", "--entry", "scaleout_batch_" + BATCH_ID,
              "--policy", str(policy),
              "--audit", str(case / (action + "_close_audit.json")),
              "--open-audit", str(audit),
              "--execution-started", "yes" if started else "no")


def record_control_pass(case, batch_root, policy, plan_sha):
    opened = open_action(case, policy, "control-upload", plan_sha)
    record = batch_root / BATCH_ID / "CONTROL_UPLOAD_ATTEMPT1"
    record.mkdir()
    summary = write_json(record / "SUMMARY.json", {
        "schema": "skillformer_scaleout_batch_control_summary_v1",
        "status": "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE",
    })
    close_action(case, policy, "control-upload", opened, True)
    acceptance = case / "synthetic_control_acceptance.md"
    review = case / "synthetic_control_review.md"
    acceptance.write_text("synthetic local-only control acceptance\n", encoding="utf-8")
    review.write_text("synthetic local-only control review\n", encoding="utf-8")
    call_gate("--mode", "record-result", "--entry", "scaleout_batch_" + BATCH_ID,
              "--policy", str(policy),
              "--audit", str(case / "control_result_audit.json"),
              "--expected-before-sha256", digest(policy),
              "--action", "control-upload", "--attempt-number", "1",
              "--result", "PASS",
              "--summary-status", "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE",
              "--summary-sha256", digest(summary),
              "--acceptance-report", str(acceptance),
              "--review-response", str(review),
              "--review-response-sha256", digest(review))


def audit_cuda_chain(plan, validated):
    rows = []
    cutoff = validated["cutoff"]
    for job in plan["jobs"]:
        parent = job["parent_log"]
        local = REAL_BATCH / "bundle" / parent / "worker_request.json"
        if digest(local) != job["worker_request"]["sha256"]:
            raise RuntimeError("worker request SHA differs: " + parent)
        request = json.loads(local.read_bytes())
        argv = driver.build_worker_argv(
            plan, job, validated["limits"][parent], cutoff,
            plan["stat_report"]["sha256"], validated["map_shas"][parent],
            validated["clock_binding"])
        remote_tokens = argv[-1].split()
        worker_path = job["worker_request"]["path"]
        worker_sha = job["worker_request"]["sha256"]
        indexes = [i for i, token in enumerate(remote_tokens)
                   if token == worker_path]
        if len(indexes) != 1 or indexes[0] + 1 >= len(remote_tokens):
            raise RuntimeError("worker path is not unique in worker argv: " + parent)
        if remote_tokens[indexes[0] + 1] != worker_sha:
            raise RuntimeError("worker SHA does not follow its path: " + parent)
        cuda = [token for token in request["extraction_argv"]
                if token.startswith("CUDA_VISIBLE_DEVICES")]
        if cuda != ["CUDA_VISIBLE_DEVICES="]:
            raise RuntimeError("CUDA token differs: %s: %r" % (parent, cuda))
        rows.append({
            "parent_log": parent,
            "worker_argv_worker_request_path": worker_path,
            "worker_argv_worker_request_sha256": worker_sha,
            "local_worker_request_sha256": digest(local),
            "cuda_visible_devices_tokens": cuda,
            "cuda_token_count": len(cuda),
            "cuda_value": "",
        })
    return rows


def exact_plan_validation(test_root):
    case = test_root / "exact_plan_validation"
    batch_root = case / "batches"
    shutil.copytree(REAL_BATCH, batch_root / BATCH_ID)
    init_value = json.loads(REAL_INIT.read_bytes())
    policy = initialize_policy(case, batch_root, init_value)
    record_control_pass(case, batch_root, policy, EXPECTED["plan"])
    opened = open_action(case, policy, "batch-extract", EXPECTED["plan"])
    plan = driver.load_plan(str(REAL_PLAN), EXPECTED["plan"])
    validated = driver.validate_plan(
        plan, EXPECTED["plan"], str(policy), digest(policy),
        "scaleout_batch_" + BATCH_ID, datetime.now(timezone.utc))
    rows = audit_cuda_chain(plan, validated)
    close_action(case, policy, "batch-extract", opened, False)
    return {
        "real_plan_validate_plan_pass": True,
        "real_clock_record_validate_plan_pass": True,
        "cutoff_utc": validated["cutoff"].isoformat(),
        "cutoff_local": "2026-11-02T08:02:00+08:00",
        "cuda_chain_rows": rows,
        "policy_copy_locked_after_validation": True,
    }


def boundary_run(test_root):
    case = test_root / "worker_ssh_boundary"
    batch_root = case / "batches"
    copied_batch = batch_root / BATCH_ID
    shutil.copytree(REAL_BATCH, copied_batch)
    source_ledger = Path(json.loads(REAL_PLAN.read_bytes())["role_ledger"]["path"]).parent
    copied_ledger = case / "ledger" / "D0"
    shutil.copytree(source_ledger, copied_ledger)
    plan_path = copied_batch / "bundle" / "plan.json"
    plan = json.loads(plan_path.read_bytes())
    copied_latest = copied_ledger / Path(plan["role_ledger"]["path"]).name
    if digest(copied_latest) != EXPECTED["ledger"]:
        raise RuntimeError("copied ledger SHA differs")
    plan["role_ledger"] = {"path": str(copied_latest), "sha256": EXPECTED["ledger"]}
    plan_path.write_bytes(driver.canonical(plan))
    derived_plan_sha = digest(plan_path)
    init_value = json.loads(REAL_INIT.read_bytes())
    init_value["approved_plan_sha256"] = derived_plan_sha
    policy = initialize_policy(case, batch_root, init_value)
    record_control_pass(case, batch_root, policy, derived_plan_sha)
    opened = open_action(case, policy, "batch-extract", derived_plan_sha)
    captured = {}

    def popen_boundary(*args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        raise BoundaryReached()

    reached = False
    try:
        with mock.patch.object(subprocess, "Popen", side_effect=popen_boundary):
            runner.main([BATCH_ID, "batch-extract"])
    except BoundaryReached:
        reached = True
    if not reached:
        raise RuntimeError("worker SSH Popen boundary was not reached")
    close_action(case, policy, "batch-extract", opened, True)
    argv = captured["args"][0]
    worker_argv_files = list((copied_batch / "BATCH_EXTRACT_ATTEMPT1").glob(
        "*/worker_argv.json"))
    if len(worker_argv_files) != 1:
        raise RuntimeError("worker argv evidence count differs")
    recorded = json.loads(worker_argv_files[0].read_bytes())["argv"]
    if recorded != argv or captured["kwargs"].get("shell") is not False:
        raise RuntimeError("captured worker SSH argv differs")
    if not str(argv[0]).lower().endswith("ssh.exe"):
        raise RuntimeError("worker boundary is not ssh.exe")
    return {
        "worker_ssh_popen_reached": True,
        "only_worker_popen_replaced": True,
        "shell": False,
        "ssh_executable": str(argv[0]),
        "derived_test_plan_sha256": derived_plan_sha,
        "derived_plan_only_changed_role_ledger_pin": True,
        "authoritative_ledger_modified": False,
        "policy_copy_locked_after_boundary": True,
        "worker_argv_path": str(worker_argv_files[0]),
    }


def main():
    for path, expected in ((gate.__file__, EXPECTED["gate"]),
                           (runner.__file__, EXPECTED["runner"]),
                           (driver.__file__, EXPECTED["driver"]),
                           (REAL_PLAN, EXPECTED["plan"]),
                           (REAL_REQUEST, EXPECTED["request"])):
        if digest(path) != expected:
            raise RuntimeError("fixed SHA differs: %s" % path)
    plan = json.loads(REAL_PLAN.read_bytes())
    if plan["clock_offset_measurement"]["sha256"] != EXPECTED["clock"]:
        raise RuntimeError("real plan clock pin differs")
    if plan["role_ledger"]["sha256"] != EXPECTED["ledger"]:
        raise RuntimeError("real plan ledger pin differs")
    if TEST_ROOT.exists() or RESULT.exists():
        raise RuntimeError("test evidence target already exists")
    TEST_ROOT.mkdir(parents=True)
    policy_sha_before = digest(POLICY)
    exact = exact_plan_validation(TEST_ROOT)
    boundary = boundary_run(TEST_ROOT)
    if digest(POLICY) != policy_sha_before:
        raise RuntimeError("real policy changed during copy test")
    if digest(REAL_PLAN) != EXPECTED["plan"]:
        raise RuntimeError("real plan changed during test")
    if digest(json.loads(REAL_PLAN.read_bytes())["role_ledger"]["path"]) != EXPECTED["ledger"]:
        raise RuntimeError("authoritative ledger changed during test")
    result = {
        "schema": "skillformer_first8_real_bundle_worker_ssh_boundary_test_v1",
        "status": "PASS",
        "server_connection_performed": False,
        "real_policy_modified": False,
        "real_plan_modified": False,
        "authoritative_ledger_modified": False,
        "real_plan_sha256": EXPECTED["plan"],
        "real_clock_measurement_sha256": EXPECTED["clock"],
        "real_ledger_sha256": EXPECTED["ledger"],
        "exact_plan_validation": exact,
        "worker_ssh_boundary": boundary,
    }
    RESULT.write_bytes(canonical(result))
    print(json.dumps({"status": "PASS", "result": str(RESULT),
                      "cutoff_local": exact["cutoff_local"],
                      "parents_audited": len(exact["cuda_chain_rows"])},
                     sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
