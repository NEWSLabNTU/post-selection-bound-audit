"""Create immutable local evidence for the gate-wait review package.

Modes are separate so WSL execution can receive its own explicit host approval.
The script never connects to a server and never edits execution_policy.json.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import subprocess
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parent
HANDOFF = PACKAGE.parents[3]
ROOT = HANDOFF.parent
TOOLS = HANDOFF / "tools"
SCALEOUT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
            "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
WINDOWS_PYTHON = Path(r"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe")
WSL_PYTHON = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
WSL_ROOT = "/mnt/d/Codex/Skillformer"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_new(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(raw)


def run_suite(evidence, cases):
    if evidence.exists():
        raise RuntimeError("evidence directory already exists")
    evidence.mkdir(parents=True)
    rows, ok = [], True
    for index, (name, argv, expected, timeout) in enumerate(cases, 1):
        result = subprocess.run(argv, cwd=str(ROOT), stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=timeout, shell=False,
                                check=False)
        prefix = "%02d_%s" % (index, name)
        write_new(evidence / (prefix + ".stdout.bin"), result.stdout)
        write_new(evidence / (prefix + ".stderr.bin"), result.stderr)
        write_new(evidence / (prefix + ".exit_code.txt"),
                  (str(result.returncode) + "\n").encode("ascii"))
        write_new(evidence / (prefix + ".command.json"),
                  (json.dumps({"argv": [str(item) for item in argv],
                               "shell": False, "expected_exit_code": expected},
                              indent=1) + "\n").encode("utf-8"))
        passed = result.returncode == expected
        ok = ok and passed
        rows.append({"name": name, "returncode": result.returncode,
                     "expected_returncode": expected, "pass": passed,
                     "stdout_sha256": sha256(evidence / (prefix + ".stdout.bin")),
                     "stderr_sha256": sha256(evidence / (prefix + ".stderr.bin"))})
    summary = {"schema": "skillformer_gate_wait_local_test_evidence_v1",
               "mode": evidence.name.rsplit("_", 1)[-1].lower(),
               "overall_pass": ok, "server_connection_performed": False,
               "real_data_read": False, "mini_read": False,
               "real_policy_modified": False, "cases": rows}
    write_new(evidence / "SUMMARY.json",
              (json.dumps(summary, sort_keys=True, separators=(",", ":")) + "\n").encode())
    return 0 if ok else 1


def windows_cases():
    py = str(WINDOWS_PYTHON)
    return [
        ("gate_wait_tests", [py, "-I", "-B", str(TOOLS / "test_scaleout_gate_wait_v1.py")], 0, 30),
        ("control_gate_tests", [py, "-I", "-B", str(TOOLS / "test_control_upload_gate_v2.py")], 0, 30),
        ("tool_upload_tests", [py, "-I", "-B", str(PACKAGE / "test_gate_wait_tool_upload_v1.py")], 0, 30),
        ("policy_to_ssh_boundary", [py, "-I", "-B", str(PACKAGE / "test_gate_wait_policy_to_ssh_boundary_v1.py")], 0, 120),
        ("driver_v13_startup_refusal", [py, "-I", "-B", str(TOOLS / "formal_scaleout_driver_v13.py")], 2, 30),
        ("runner_v3_startup_refusal", [py, "-I", "-B", str(TOOLS / "scaleout_batch_runner_v3.py")], 2, 30),
        ("preparer_v3_startup_refusal", [py, "-I", "-B", str(TOOLS / "prepare_scaleout_batch_v3.py")], 2, 30),
    ]


def wsl_path(path):
    relative = Path(path).resolve().relative_to(ROOT.resolve()).as_posix()
    return WSL_ROOT + "/" + relative


def wsl_cases():
    prefix = ["wsl.exe", "-d", "Ubuntu-22.04", "--", WSL_PYTHON, "-I", "-B"]
    return [
        ("gate_wait_tests", prefix + [wsl_path(TOOLS / "test_scaleout_gate_wait_v1.py")], 0, 30),
        ("control_gate_tests", prefix + [wsl_path(TOOLS / "test_control_upload_gate_v2.py")], 0, 30),
        ("tool_upload_tests", prefix + [wsl_path(PACKAGE / "test_gate_wait_tool_upload_v1.py")], 0, 30),
        ("worker_v13_startup_refusal", prefix + [wsl_path(TOOLS / "formal_scaleout_remote_worker_v13.py")], 2, 30),
        ("upload_script_bash_n", ["wsl.exe", "-d", "Ubuntu-22.04", "--", "/bin/bash", "-n",
                                  wsl_path(SCALEOUT / "rcharv4tools03" / "control_upload.sh")], 0, 30),
    ]


def materialize():
    diff_path = PACKAGE / "FULL_SOURCE_DIFF_V1.patch"
    sums_path = PACKAGE / "SHA256SUMS_V1.txt"
    if diff_path.exists() or sums_path.exists():
        raise RuntimeError("review material already exists")
    pairs = [
        (TOOLS / "formal_scaleout_remote_worker_v12.py", TOOLS / "formal_scaleout_remote_worker_v13.py"),
        (TOOLS / "formal_scaleout_driver_v12.py", TOOLS / "formal_scaleout_driver_v13.py"),
        (TOOLS / "formal_scaleout_batch_builder_v3.py", TOOLS / "formal_scaleout_batch_builder_v4.py"),
        (TOOLS / "prepare_scaleout_batch_v2.py", TOOLS / "prepare_scaleout_batch_v3.py"),
        (TOOLS / "scaleout_batch_runner_v2.py", TOOLS / "scaleout_batch_runner_v3.py"),
        (SCALEOUT / "batch_sources_v2.json", SCALEOUT / "batch_sources_v3.json"),
    ]
    parts = []
    for old, new in pairs:
        parts.extend(difflib.unified_diff(
            old.read_text(encoding="utf-8").splitlines(True),
            new.read_text(encoding="utf-8").splitlines(True),
            fromfile=str(old.relative_to(ROOT)), tofile=str(new.relative_to(ROOT))))
    write_new(diff_path, "".join(parts).encode("utf-8"))
    files = [
        HANDOFF / "config" / "execution_policy.json",
        TOOLS / "formal_scaleout_remote_worker_v13.py",
        TOOLS / "formal_scaleout_driver_v13.py",
        TOOLS / "formal_control_upload_gate_v2.py",
        TOOLS / "formal_scaleout_batch_builder_v4.py",
        TOOLS / "prepare_scaleout_batch_v3.py",
        TOOLS / "scaleout_batch_runner_v3.py",
        TOOLS / "test_scaleout_gate_wait_v1.py",
        TOOLS / "test_control_upload_gate_v2.py",
        SCALEOUT / "batch_sources_v3.json",
        SCALEOUT / "rcharv4tools03" / "plan.json",
        SCALEOUT / "rcharv4tools03" / "control_upload.sh",
        SCALEOUT / "rcharv4tools03" / "control_upload_manifest.json",
        PACKAGE / "prepare_gate_wait_tool_upload_v1.py",
        PACKAGE / "test_gate_wait_tool_upload_v1.py",
        PACKAGE / "test_gate_wait_policy_to_ssh_boundary_v1.py",
    ]
    text = "".join("%s  %s\n" % (sha256(path), path.relative_to(ROOT).as_posix()) for path in files)
    write_new(sums_path, text.encode("utf-8"))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("windows", "wsl", "materialize"))
    args = parser.parse_args(argv)
    if args.mode == "materialize":
        return materialize()
    evidence = PACKAGE / ("LOCAL_TEST_EVIDENCE_V1_" + args.mode.upper())
    return run_suite(evidence, windows_cases() if args.mode == "windows" else wsl_cases())


if __name__ == "__main__":
    raise SystemExit(main())
