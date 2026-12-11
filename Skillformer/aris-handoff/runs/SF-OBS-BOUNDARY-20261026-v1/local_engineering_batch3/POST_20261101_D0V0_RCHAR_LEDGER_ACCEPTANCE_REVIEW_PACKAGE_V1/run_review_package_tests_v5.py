"""Final capture after selecting only planned roles from full timeline files."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
EVIDENCE = HERE / "LOCAL_SYNTHETIC_TEST_ATTEMPT5"
OLD_PACKAGE = HERE.parent / "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1"
WSL = Path(r"C:\Windows\System32\wsl.exe")
WSL_PYTHON = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
WSL_ACCEPTANCE = ("/mnt/d/Codex/Skillformer/aris-handoff/runs/"
                  "SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
                  "POST_20261101_D0V0_RCHAR_LEDGER_ACCEPTANCE_REVIEW_PACKAGE_V1/"
                  "test_validate_full_batch_acceptance_v2.py")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def capture(name, argv, cwd, timeout=300):
    stdout_path = EVIDENCE / (name + ".stdout.bin")
    stderr_path = EVIDENCE / (name + ".stderr.bin")
    timed_out = False
    with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        try:
            completed = subprocess.run(
                argv, cwd=str(cwd), stdin=subprocess.DEVNULL,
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
        "cwd": str(cwd),
        "returncode": code,
        "timed_out": timed_out,
        "stdout_sha256": sha256(stdout_path),
        "stderr_sha256": sha256(stderr_path),
    }


def main():
    if os.name != "nt" or sys.version_info[:2] != (3, 9) or EVIDENCE.exists():
        return 2
    EVIDENCE.mkdir(parents=True)
    tests = (
        ("windows_rchar_v3", HERE / "test_rchar_formula_v3_candidate.py", HERE),
        ("windows_ledger_import_v1", OLD_PACKAGE / "test_full_batch_ledger_import_v1.py",
         OLD_PACKAGE),
        ("windows_batch_acceptance_v2", HERE / "test_validate_full_batch_acceptance_v2.py",
         HERE),
    )
    results = []
    for name, test, cwd in tests:
        row = capture(name, [sys.executable, "-B", str(test)], cwd)
        row["test_path"] = str(test)
        row["test_sha256"] = sha256(test)
        results.append(row)
    wsl_test = HERE / "test_validate_full_batch_acceptance_v2.py"
    row = capture(
        "wsl_batch_acceptance_v2",
        [str(WSL), "-d", "Ubuntu-22.04", "--", WSL_PYTHON, "-B", WSL_ACCEPTANCE],
        ROOT,
    )
    row["test_path"] = str(wsl_test)
    row["test_sha256"] = sha256(wsl_test)
    results.append(row)
    passed = all(row["returncode"] == 0 for row in results)
    summary = {
        "schema": "skillformer_d0v0_rchar_ledger_acceptance_test_capture_v5",
        "status": "PASS" if passed else "FAIL",
        "windows_interpreter": sys.executable,
        "windows_python_version": sys.version.replace("\n", " "),
        "wsl_interpreter": WSL_PYTHON,
        "attempts_1_to_4_preserved": True,
        "attempt4_status": "PASS_SUPERSEDED_BY_PRE_REVIEW_HARDENING",
        "server_connection": False,
        "real_or_mini_data_read": False,
        "numeric_arrays_opened": False,
        "results": results,
    }
    (EVIDENCE / "summary.json").write_bytes(canonical(summary))
    print(json.dumps({"status": summary["status"], "evidence": str(EVIDENCE)},
                     sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
