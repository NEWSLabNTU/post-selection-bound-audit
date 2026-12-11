"""Run the local-only WSL synthetic map wrapper chain and record its result."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[4]
TOOLS = PROJECT / "aris-handoff" / "tools"
OLD_PREP = HERE.parent / "POST_REVIEW_099_EVIDENCE_ACTIONS_PREPARATION_20261031"
SCRIPT = HERE / "map_recheck_execute_v2.sh"
STUB = HERE / "synthetic_map_tool_v4_schema_stub.py"
SUPERVISOR = TOOLS / "proc_io_supervisor_v4.py"
HELPER = TOOLS / "formal_frozen_parents_v1.py"
REQUEST = OLD_PREP / "MAP_RECHECK_REQUEST_V4_SINGAPORE_20261031.json"
RUNNER_PATH = TOOLS / "scaleout_evidence_runner_v2.py"
GATE_PATH = HERE / "update_execution_policy_gate_v5.py"
TEST_MODULE_PATH = HERE / "test_update_execution_policy_gate_v5.py"
EXPECTED_TOOL_SHA = "3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load " + str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def to_wsl(path):
    resolved = Path(path).resolve()
    drive = resolved.drive.rstrip(":").lower()
    suffix = resolved.as_posix()[2:]
    return "/mnt/%s%s" % (drive, suffix)


def write_bytes_new(path, data):
    path = Path(path)
    if path.exists() or path.is_symlink():
        raise RuntimeError("evidence path already exists: " + str(path))
    path.write_bytes(data)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        raise SystemExit("usage: run_map_recheck_e2e_v2.py EVIDENCE_DIRECTORY")
    evidence = Path(argv[0]).resolve()
    evidence.mkdir(parents=True, exist_ok=False)
    fixture = evidence / "WSL_FIXTURE"
    work = fixture / "work"
    run = work / "runs" / "map_recheck_v4_singapore_attempt1"
    tool_dir = work / "code" / "aris-handoff" / "tools_post091_v1"
    supervisor_dir = work / "tools" / "first_d0_gate_v1"
    python_dir = work / "env" / "sf_server_cu128" / "bin"
    for path in (run, tool_dir, supervisor_dir, python_dir,
                 work / "tmp" / "home" / ".cache",
                 work / "tmp" / "home" / ".config",
                 work / "tmp" / "mpl", work / "tmp" / "t"):
        path.mkdir(parents=True, exist_ok=True)

    shutil.copyfile(STUB, tool_dir / "verify_server_parent_map_v4.py")
    shutil.copyfile(HELPER, tool_dir / "formal_frozen_parents_v1.py")
    shutil.copyfile(SUPERVISOR, supervisor_dir / "proc_io_supervisor_v4.py")
    shutil.copyfile(REQUEST, run / "request.json.partial")
    wrapper = python_dir / "python"
    write_bytes_new(wrapper, ("#!/bin/sh\nexec /home/thsxw/skillformer_envs/"
                              "sf_server_cu128/bin/python \"$@\"\n").encode("ascii"))

    original = SCRIPT.read_bytes()
    old_work = b"WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
    new_work = ("WORK=" + to_wsl(work)).encode("ascii")
    old_sha = ("TOOL_SHA=" + EXPECTED_TOOL_SHA).encode("ascii")
    new_sha = ("TOOL_SHA=" + digest(STUB)).encode("ascii")
    if original.count(old_work) != 1 or original.count(old_sha) != 1:
        raise RuntimeError("production script replacement anchors differ")
    test_bytes = original.replace(old_work, new_work).replace(old_sha, new_sha)
    reconstructed = test_bytes.replace(new_work, old_work).replace(new_sha, old_sha)
    if reconstructed != original:
        raise RuntimeError("test-copy transform changed bytes outside two anchors")
    test_script = evidence / "map_recheck_execute_v2.TEST_COPY.sh"
    write_bytes_new(test_script, test_bytes)
    transform = {
        "schema": "skillformer_map_recheck_test_copy_transform_v1",
        "production_script_sha256": digest(SCRIPT),
        "test_copy_sha256": digest(test_script),
        "replacements": ["WORK", "TOOL_SHA"],
        "replacement_count": 2,
        "reverse_reconstruction_byte_equal": True,
        "real_supervisor_v4_sha256": digest(SUPERVISOR),
        "map_tool": "synthetic schema-compatible substitute",
        "map_tool_substitute_sha256": digest(STUB),
        "real_map_v4_not_used_in_this_chain_reason": (
            "The byte-faithful production request is SHA-pinned and contains absolute server paths; "
            "using a synthetic real-v4 request would require changing more than WORK and TOOL_SHA."),
        "server_connection_performed": False,
        "real_or_mini_data_read": False,
    }
    write_bytes_new(evidence / "TEST_COPY_TRANSFORM_AUDIT.json",
                    (json.dumps(transform, sort_keys=True, indent=2) + "\n").encode("utf-8"))

    subprocess.run(["wsl.exe", "-d", "Ubuntu-22.04", "--", "/bin/chmod", "+x",
                    to_wsl(wrapper), to_wsl(test_script)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    stdout_path = evidence / "map_shell.stdout.bin"
    stderr_path = evidence / "map_shell.stderr.bin"
    with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        completed = subprocess.run(
            ["wsl.exe", "-d", "Ubuntu-22.04", "--", "/bin/bash",
             to_wsl(test_script), "singapore", "1"],
            stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr, shell=False,
            timeout=1200, check=False)
    write_bytes_new(evidence / "map_shell.exit_code.txt",
                    (str(completed.returncode) + "\n").encode("ascii"))
    if completed.returncode != 0:
        write_bytes_new(evidence / "E2E_RESULT.json", (json.dumps({
            "schema": "skillformer_map_recheck_local_e2e_v2",
            "status": "SHELL_CHAIN_FAILED", "exit_code": completed.returncode,
            "server_connection_performed": False,
        }, sort_keys=True, indent=2) + "\n").encode("utf-8"))
        return 1

    runner = load("scaleout_evidence_runner_v2_e2e", RUNNER_PATH)
    production_work = runner.WORK
    runner.WORK = to_wsl(work)
    try:
        parsed = runner.parse_map_summary(stdout_path.read_bytes(), "singapore")
    finally:
        runner.WORK = production_work
    expected_remote = to_wsl(run / "report.json")
    if parsed["report_remote_path"] != expected_remote:
        raise RuntimeError("synthetic shell report path differs")
    # The real parser normally requires the fixed server path.  This test copy
    # deliberately changes WORK, so restore only this field after successful
    # real-parser validation of every other summary field.
    parsed["report_remote_path"] = (
        production_work + "/runs/map_recheck_v4_singapore_attempt1/report.json")

    record_root = evidence / "GATE_RECORDS"
    record = record_root / "SCALEOUT_EVIDENCE_MAP_RECHECK_ATTEMPT1"
    record.mkdir(parents=True)
    summary = {
        "schema": "skillformer_scaleout_evidence_runner_summary_v2",
        "action": "map-recheck",
        "status": "MAP_ENGINEERING_GATE_PASS_PENDING_REQUEST_ACCEPTANCE",
        "result": parsed,
    }
    summary_path = record / "SUMMARY.json"
    write_bytes_new(summary_path,
                    (json.dumps(summary, sort_keys=True) + "\n").encode("utf-8"))

    gate = load("update_execution_policy_gate_v5_e2e", GATE_PATH)
    test_module = load("gate_v5_test_fixture_e2e", TEST_MODULE_PATH)
    target = test_module.entry()
    test_module.GateV5Tests.set_stat_pass(None, target)
    map_state = target["actions"]["map-recheck"]
    map_state.update({"status": "GATE_CLOSED_RESULT_PENDING_EVIDENCE_INTERPRETATION",
                      "attempt_limit": 1, "attempts_started": 1, "attempt_number": 1,
                      "result_status": "PENDING_EVIDENCE_INTERPRETATION"})
    map_state["attempt_history"].append({
        "attempt_number": 1, "city": "singapore", "approval_sha256": "a" * 64,
        "review_response_sha256": "b" * 64, "execution_started": True,
        "attempt_consumed": True, "record_directory": str(record),
        "record_directory_exists_at_close": True,
        "result_status": "PENDING_EVIDENCE_INTERPRETATION",
    })
    target["map_recheck_cities"]["singapore"]["status"] = "RESULT_PENDING"
    policy = evidence / "policy-copy.json"
    write_bytes_new(policy, (json.dumps({"fixed": {"preserve": True},
                                         gate.POLICY_ENTRY: target},
                                        ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    acceptance = evidence / "synthetic_acceptance.md"
    review = evidence / "synthetic_review.md"
    write_bytes_new(acceptance, b"synthetic engineering PASS for local chain only\n")
    write_bytes_new(review, b"synthetic review fixture; not an actual review\n")
    gate.write_target_entry(
        policy, evidence / "record_result_audit.json", digest(policy), "record-result",
        record_root=record_root, action="map-recheck", attempt=1, result_status="PASS",
        summary_status=summary["status"], summary_sha256=digest(summary_path),
        acceptance_report=acceptance, review_response=review,
        review_response_sha256=digest(review))
    after = json.loads(policy.read_text(encoding="utf-8"))[gate.POLICY_ENTRY]
    city = after["map_recheck_cities"]["singapore"]
    if city["status"] != "PASS" or city["report_sha256"] != parsed["report_sha256"]:
        raise RuntimeError("record-result did not pin the parsed map evidence")
    result = {
        "schema": "skillformer_map_recheck_local_e2e_v2",
        "status": "PASS",
        "production_script_test_copy_replacements": ["WORK", "TOOL_SHA"],
        "real_supervisor_v4_used": True,
        "real_wrapper_chain_used": ["nice", "timeout", "env", "choom", "prlimit", "time"],
        "real_parse_map_summary_used": True,
        "gate_record_result_used": True,
        "map_tool": "synthetic schema-compatible substitute",
        "final_output_bytes": parsed["final_output_bytes"],
        "artifact_sizes": parsed["artifact_sizes"],
        "server_connection_performed": False,
        "real_or_mini_data_read": False,
    }
    write_bytes_new(evidence / "E2E_RESULT.json",
                    (json.dumps(result, sort_keys=True, indent=2) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
