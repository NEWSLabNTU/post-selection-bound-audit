"""Local-only real-root test for the T8-bound reusable clock chain.

The real preparer creates one test instance below CLOCK_GENERIC_V1.  Gate
operations use policy copies.  Only the final SSH subprocess.Popen call is
replaced.  At the end the whole instance is moved to test-evidence and the
real records root must be empty again.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from unittest import mock


ROOT = Path(r"D:\Codex\Skillformer")
TOOLS = ROOT / "aris-handoff" / "tools"
HANDOFF = ROOT / "aris-handoff"
POLICY = HANDOFF / "config" / "execution_policy.json"
RECORDS_BASE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "CLOCK_GENERIC_V1")
ENTRY = "scaleout_clock_remeasure_t8test1"
INSTANCE = RECORDS_BASE / ENTRY
ARCHIVE = ROOT / "test-evidence" / "CLOCK_T8_SHORT_ROOT_V1_ATTEMPT1"
PREPARER = TOOLS / "prepare_reusable_clock_instance_v4.py"
GATE_PATH = TOOLS / "update_scaleout_clock_gate_v6.py"
RUNNER_PATH = TOOLS / "scaleout_clock_runner_v7.py"
REQUEST = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "POST_20261102_T8_COEXISTENCE" /
           "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_T8_V2_DRAFT.md")
USER_DECISION_SHA256 = (
    "cc26f2b66d0a7343d34a85b10e7d63d5b9ff1f0a4886b90b22477850848c4269")
OTHER_MAINLINE_REPLY_SHA256 = (
    "4dc50e13b6bb3fca2ec121140a76d041a921e1fa1525dc8a7b56efda4321697f")


class SSHBoundaryReached(BaseException):
    pass


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


def write_json(path, value):
    path = Path(path)
    if os.path.lexists(path):
        raise RuntimeError("refusing to overwrite test evidence: " + str(path))
    path.write_bytes(canonical(value))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot import " + str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def gate_cli(*args):
    return subprocess.run(
        [sys.executable, "-I", "-B", str(GATE_PATH), *map(str, args)],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, shell=False, timeout=30)


def approval(gate, runner, *, running=True, job="T8",
             user_sha=USER_DECISION_SHA256,
             reply_sha=OTHER_MAINLINE_REPLY_SHA256):
    base = runner._base
    value = {
        "schema": gate.APPROVAL_SCHEMA,
        "entry_name": ENTRY,
        "record_root": str(INSTANCE.resolve()),
        "attempt_number": 1,
        "user_approval_verbatim": "synthetic local-only T8 boundary approval",
        "occupancy_window_id": "t8-clock-local-test-hold",
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
        "other_mainline_server_action_running_user_confirmed": running,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
        "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True,
        "request_document_sha256": digest(REQUEST),
        "runner_sha256": digest(RUNNER_PATH),
        "clock_tool_sha256": base._v2.CLOCK_TOOL_SHA256,
        "driver_formula_source_sha256": base.DRIVER_SHA256,
        "review_response_sha256": "b" * 64,
        "review_status": "PASS",
        "coexistence_other_mainline_job_name": job,
        "coexistence_user_decision_sha256": user_sha,
        "coexistence_other_mainline_reply_sha256": reply_sha,
    }
    if not running:
        value["coexistence_other_mainline_job_name"] = None
        value["coexistence_user_decision_sha256"] = None
        value["coexistence_other_mainline_reply_sha256"] = None
    return value


def init_policy_copy(test_dir, init_json):
    policy = test_dir / "policy_copy.json"
    shutil.copyfile(POLICY, policy)
    result = gate_cli(
        "--mode", "init", "--entry", ENTRY,
        "--record-root", INSTANCE,
        "--policy", policy,
        "--audit", test_dir / "init_audit.json",
        "--expected-before-sha256", digest(policy),
        "--init-json", init_json)
    if result.returncode != 0:
        raise AssertionError("gate init failed: " +
                             result.stderr.decode("utf-8", "replace"))
    return policy


def run_negative(gate, runner, init_json, name, value):
    test_dir = INSTANCE / ("negative_" + name)
    test_dir.mkdir()
    policy = init_policy_copy(test_dir, init_json)
    approval_path = test_dir / "approval.json"
    write_json(approval_path, value)
    result = gate_cli(
        "--mode", "open", "--entry", ENTRY,
        "--record-root", INSTANCE,
        "--policy", policy,
        "--audit", test_dir / "open_audit.json",
        "--expected-before-sha256", digest(policy),
        "--approval-json", approval_path)
    if result.returncode == 0:
        raise AssertionError(name + " negative unexpectedly opened the gate")
    if os.path.lexists(INSTANCE / "CLOCK_MEASURE_ATTEMPT1"):
        raise AssertionError(name + " negative created the attempt record")
    return result.returncode


def main():
    if os.name != "nt":
        raise RuntimeError("fixed Windows OpenSSH test requires Windows")
    if not RECORDS_BASE.is_dir() or RECORDS_BASE.is_symlink():
        raise RuntimeError("real clock records base is absent/non-plain")
    if any(RECORDS_BASE.iterdir()):
        raise RuntimeError("real clock records base is not empty before test")
    if os.path.lexists(INSTANCE) or os.path.lexists(ARCHIVE):
        raise RuntimeError("test instance/archive already exists")
    real_policy_sha = digest(POLICY)

    prepared = subprocess.run(
        [sys.executable, "-I", "-B", str(PREPARER), ENTRY],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, shell=False, timeout=30)
    if prepared.returncode != 0:
        raise AssertionError("preparer failed: " +
                             prepared.stderr.decode("utf-8", "replace"))
    prepared_value = json.loads(prepared.stdout.decode("utf-8"))
    if Path(prepared_value["record_root"]) != INSTANCE.resolve():
        raise AssertionError("preparer record root differs")
    init_json = Path(prepared_value["init_json"])

    gate = load("clock_t8_gate_v6_test", GATE_PATH)
    runner = load("clock_t8_runner_v7_test", RUNNER_PATH)
    negatives = {
        "wrong_job": approval(gate, runner, job="T9"),
        "wrong_user_sha": approval(gate, runner, user_sha="0" * 64),
        "wrong_reply_sha": approval(gate, runner, reply_sha="0" * 64),
        "false_with_field": approval(gate, runner, running=False),
    }
    negatives["false_with_field"]["coexistence_other_mainline_job_name"] = "T8"
    negative_codes = {
        name: run_negative(gate, runner, init_json, name, value)
        for name, value in negatives.items()
    }

    positive = INSTANCE / "positive"
    positive.mkdir()
    policy = init_policy_copy(positive, init_json)
    approval_path = positive / "approval.json"
    write_json(approval_path, approval(gate, runner))
    open_audit = positive / "open_audit.json"
    opened = gate_cli(
        "--mode", "open", "--entry", ENTRY,
        "--record-root", INSTANCE,
        "--policy", policy,
        "--audit", open_audit,
        "--expected-before-sha256", digest(policy),
        "--approval-json", approval_path)
    if opened.returncode != 0:
        raise AssertionError("positive gate open failed: " +
                             opened.stderr.decode("utf-8", "replace"))

    old_policy = runner._base._v2.POLICY
    runner._base._v2.POLICY = policy
    boundary_reached = False

    def stop_at_ssh(argv, *args, **kwargs):
        if Path(argv[0]).name.lower() != "ssh.exe" or kwargs.get("shell") is not False:
            raise AssertionError("replaced Popen was not the final shell=False SSH launch")
        raise SSHBoundaryReached

    try:
        with mock.patch.object(
                runner._base._v2.subprocess, "Popen",
                side_effect=stop_at_ssh), \
                mock.patch.object(runner._base.sys, "argv", [
                    str(RUNNER_PATH), ENTRY, str(INSTANCE), "clock-measure"]):
            try:
                runner.main()
            except SSHBoundaryReached:
                boundary_reached = True
    finally:
        runner._base._v2.POLICY = old_policy
    if not boundary_reached:
        raise AssertionError("real runner did not reach SSH Popen boundary")

    closed = gate_cli(
        "--mode", "close", "--entry", ENTRY,
        "--record-root", INSTANCE,
        "--policy", policy,
        "--audit", positive / "close_audit.json",
        "--expected-before-sha256", digest(policy),
        "--open-audit", open_audit,
        "--execution-started", "yes")
    if closed.returncode != 0:
        raise AssertionError("gate close failed: " +
                             closed.stderr.decode("utf-8", "replace"))

    expected_files = [
        INSTANCE / "CLOCK_MEASURE_ATTEMPT1" / "001_date.stdout.bin",
        INSTANCE / "CLOCK_MEASURE_ATTEMPT1" / "001_date.stderr.bin",
        INSTANCE / "CLOCK_MEASURE_ATTEMPT1" / "001_date.command.json",
        INSTANCE / "CLOCK_MEASURE_ATTEMPT1" / "001_date.outcome.json",
        INSTANCE / "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json",
        INSTANCE / "CLOCK_MEASURE_ATTEMPT1" / "SUMMARY.json",
    ]
    actual_paths = [path for path in INSTANCE.rglob("*")]
    actual_longest = max((len(str(path)) for path in actual_paths), default=0)
    expected_longest = max(len(str(path)) for path in expected_files)
    longest = max(actual_longest, expected_longest)
    if longest >= 240:
        raise AssertionError("clock evidence path is not below 240 characters")
    if digest(POLICY) != real_policy_sha:
        raise AssertionError("real policy changed during local test")

    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(INSTANCE), str(ARCHIVE))
    if os.path.lexists(INSTANCE) or any(RECORDS_BASE.iterdir()):
        raise AssertionError("real clock records root retained test evidence")
    write_json(ARCHIVE / "TEST_RESULT.json", {
        "schema": "skillformer_clock_t8_short_root_test_result_v1",
        "status": "PASS_LOCAL_ONLY_NOT_AUTHORIZED",
        "preparer_cli_exit_code": prepared.returncode,
        "negative_exit_codes": negative_codes,
        "positive_reached_ssh_popen_boundary": boundary_reached,
        "actual_longest_path_chars_before_archive": actual_longest,
        "expected_longest_path_chars": expected_longest,
        "reported_longest_path_chars": longest,
        "required_less_than_chars": 240,
        "real_records_root_empty_after_archive": True,
        "archive_path": str(ARCHIVE),
        "real_policy_sha256_before_after": real_policy_sha,
        "server_connected": False,
        "real_policy_modified": False,
    })
    print(json.dumps({
        "status": "PASS_LOCAL_ONLY_NOT_AUTHORIZED",
        "negative_exit_codes": negative_codes,
        "ssh_popen_boundary_reached": boundary_reached,
        "longest_path_chars": longest,
        "archive": str(ARCHIVE),
        "real_records_root_empty": True,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
