"""Capture K-adapter repair tests; v4's root-resolution failure is preserved."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
TOOLS = ROOT / "aris-handoff" / "tools"
EVIDENCE = HERE / "LOCAL_SYNTHETIC_TEST_ATTEMPT5"
WSL = Path(r"C:\Windows\System32\wsl.exe")
WSL_PYTHON = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
WSL_TOOLS = "/mnt/d/Codex/Skillformer/aris-handoff/tools"
TESTS = (
    "test_formal_a_lidar_filter_v3.py",
    "test_formal_a_lidar_filter_v4.py",
    "test_formal_k_a_filter_integration_v2.py",
    "test_formal_a4_calibration_plan_gate_v1.py",
)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def capture(name, argv, timeout=300):
    stdout_path = EVIDENCE / (name + ".stdout.bin")
    stderr_path = EVIDENCE / (name + ".stderr.bin")
    timed_out = False
    with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        try:
            completed = subprocess.run(
                argv, cwd=str(ROOT), stdin=subprocess.DEVNULL,
                stdout=stdout, stderr=stderr, shell=False, timeout=timeout,
                check=False,
            )
            code = completed.returncode
        except subprocess.TimeoutExpired:
            code = 124
            timed_out = True
    (EVIDENCE / (name + ".exit_code.txt")).write_bytes(
        ("%d\n" % code).encode("ascii"))
    return {
        "name": name,
        "argv": [str(item) for item in argv],
        "returncode": code,
        "timed_out": timed_out,
        "stdout_sha256": sha256(stdout_path),
        "stderr_sha256": sha256(stderr_path),
    }


def main():
    if os.name != "nt" or sys.version_info[:2] != (3, 9) or EVIDENCE.exists():
        return 2
    EVIDENCE.mkdir(parents=True)
    results = []
    for filename in TESTS:
        local = TOOLS / filename
        for platform, argv in (
            ("windows", [sys.executable, "-B", str(local)]),
            ("wsl", [str(WSL), "-d", "Ubuntu-22.04", "--", WSL_PYTHON,
                     "-B", WSL_TOOLS + "/" + filename]),
        ):
            row = capture(platform + "_" + local.stem, argv)
            row["test_path"] = str(local)
            row["test_sha256"] = sha256(local)
            results.append(row)
    passed = all(row["returncode"] == 0 for row in results)
    summary = {
        "schema": "skillformer_k_a4_local_synthetic_test_summary_v2",
        "attempt": 5,
        "status": "PASS" if passed else "FAIL",
        "attempts_1_to_4_preserved": True,
        "attempt4_status": "HARNESS_STARTUP_FAILURE",
        "windows_interpreter": sys.executable,
        "windows_python_version": sys.version.replace("\n", " "),
        "wsl_interpreter": WSL_PYTHON,
        "server_connection": False,
        "real_or_mini_data_read": False,
        "numeric_arrays_opened": False,
        "actual_K_run": False,
        "actual_K_frozen": False,
        "A4_run": False,
        "results": results,
    }
    (EVIDENCE / "summary.json").write_bytes(canonical(summary))
    print(json.dumps({"status": summary["status"], "evidence": str(EVIDENCE)},
                     sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
