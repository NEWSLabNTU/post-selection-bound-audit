"""Exercise the initialized real clock-v2 entry on a policy byte copy.

The real policy is read and hashed before/after, but never passed to the gate.
The reviewed gate v2 opens a byte copy, the reviewed runner v3 reaches its
fixed ssh.exe creation point, and only that ``subprocess.Popen`` is replaced.
The copied policy is then closed and checked for a fully locked entry.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path
from unittest import mock


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
EXPECTED_REAL_POLICY_SHA256 = (
    "75e0ea5e7ace54505317254d9df1a3ceb5cd220c3495247caa611ebe77768935"
)
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import scaleout_clock_runner_v3 as runner
import update_scaleout_clock_gate_v2 as gate


class SSHLaunchReached(BaseException):
    pass


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def write_new(path, value):
    path = Path(path)
    if os.path.lexists(path):
        raise RuntimeError("test output already exists: %s" % path)
    path.write_bytes(canonical(value))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("evidence_dir")
    parser.add_argument("review_response_sha256")
    args = parser.parse_args(argv)
    evidence = Path(args.evidence_dir).resolve()
    if not evidence.is_dir() or evidence.is_symlink():
        raise RuntimeError("evidence directory must already exist and be plain")
    if any(evidence.iterdir()):
        raise RuntimeError("evidence directory must be empty")
    if len(args.review_response_sha256) != 64:
        raise RuntimeError("review SHA length differs")

    real_before = sha(REAL_POLICY)
    if real_before != EXPECTED_REAL_POLICY_SHA256:
        raise RuntimeError("real policy SHA differs before copy test")
    policy_copy = evidence / "policy_copy.json"
    shutil.copyfile(REAL_POLICY, policy_copy)

    records = evidence / "records"
    records.mkdir()
    record = records / "CLOCK_MEASURE_ATTEMPT1"
    gate.RECORD_ROOT = records
    gate.RECORD = record
    gate._v1.RECORD_ROOT = records
    gate._v1.RECORD = record
    runner.RECORD_ROOT = records
    runner.RECORD = record
    runner._v2.POLICY = policy_copy
    runner._v2.RECORD_ROOT = records
    runner._v2.RECORD = record

    approval_path = evidence / "approval.json"
    write_new(approval_path, {
        "schema": gate.APPROVAL_SCHEMA,
        "attempt_number": 1,
        "user_approval_verbatim": (
            "SYNTHETIC LOCAL POLICY-COPY SSH-BOUNDARY TEST; "
            "THIS IS NOT SERVER AUTHORIZATION"),
        "occupancy_window_id": "local-policy-copy-test-only",
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
        "other_mainline_server_action_running_user_confirmed": True,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
        "t7_coexistence_user_verbatim": gate.T7_COEXISTENCE_USER_VERBATIM,
        "t7_coexistence_reply_sha256": gate.T7_COEXISTENCE_REPLY_SHA256,
        "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True,
        "request_document_sha256": sha(runner.REQUEST),
        "runner_sha256": sha(runner.__file__),
        "clock_tool_sha256": runner._v2.CLOCK_TOOL_SHA256,
        "driver_formula_source_sha256": runner._v2.DRIVER_FORMULA_SOURCE_SHA256,
        "review_response_sha256": args.review_response_sha256,
        "review_status": "PASS",
    })

    open_audit = evidence / "open_audit.json"
    if gate.run([
        "--mode", "open", "--policy", str(policy_copy),
        "--audit", str(open_audit),
        "--expected-before-sha256", sha(policy_copy),
        "--approval-json", str(approval_path),
    ]) != 0:
        raise RuntimeError("gate open failed")

    captured = {}

    def boundary(*popen_args, **popen_kwargs):
        captured["args"] = popen_args
        captured["kwargs"] = popen_kwargs
        raise SSHLaunchReached()

    reached = False
    try:
        with mock.patch.object(runner._v2.subprocess, "Popen",
                               side_effect=boundary):
            runner.run()
    except SSHLaunchReached:
        reached = True
    if not reached:
        raise RuntimeError("runner did not reach SSH Popen")
    command = captured["args"][0]
    if captured["kwargs"].get("shell") is not False:
        raise RuntimeError("SSH Popen did not use shell=False")
    if not str(command[0]).lower().endswith("ssh.exe"):
        raise RuntimeError("fixed ssh.exe was not reached")
    if command[-1] != "/usr/bin/date -u +%s.%N":
        raise RuntimeError("remote date command differs")

    close_audit = evidence / "close_audit.json"
    if gate.run([
        "--mode", "close", "--policy", str(policy_copy),
        "--audit", str(close_audit), "--open-audit", str(open_audit),
        "--execution-started", "yes",
    ]) != 0:
        raise RuntimeError("gate close failed")
    entry = json.loads(policy_copy.read_text(encoding="utf-8"))[gate.ENTRY]
    true_authorized = sorted(
        key for key, value in entry.items()
        if key.endswith("_authorized") and value is True)
    if (entry.get("execution_forbidden") is not True
            or entry.get("active_action") is not None
            or true_authorized):
        raise RuntimeError("copied policy did not return to fully locked state")
    old = json.loads(policy_copy.read_text(encoding="utf-8"))[
        "scaleout_clock_remeasure_v1_20261101"]
    old_true = [key for key, value in old.items()
                if key.endswith("_authorized") and value is True]
    if old.get("execution_forbidden") is not True or old_true:
        raise RuntimeError("old clock entry is not still locked")
    if sha(REAL_POLICY) != real_before:
        raise RuntimeError("real policy changed during copy test")

    write_new(evidence / "test_result.json", {
        "schema": "skillformer_initialized_clock_v2_policy_copy_boundary_test_v1",
        "status": "PASS",
        "real_policy_sha256": real_before,
        "policy_copy_sha256_after_close": sha(policy_copy),
        "target_entry": gate.ENTRY,
        "old_entry_locked": True,
        "new_entry_locked_after_copy_test": True,
        "ssh_popen_reached": True,
        "shell": False,
        "remote_command": command[-1],
        "server_connection_performed": False,
        "real_policy_modified": False,
    })
    print(json.dumps({"status": "PASS", "ssh_popen_reached": True,
                      "real_policy_unchanged": True}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
