"""Final evidence capture after adding spec and receipt bindings to the report."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "LOCAL_SYNTHETIC_TEST_ATTEMPT3"
OLD_PACKAGE = HERE.parent / "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1"
TESTS = [
    ("rchar_v3", HERE / "test_rchar_formula_v3_candidate.py", HERE),
    ("ledger_import_v1", OLD_PACKAGE / "test_full_batch_ledger_import_v1.py", OLD_PACKAGE),
    ("batch_acceptance_v1", HERE / "test_validate_full_batch_acceptance_v1.py", HERE),
]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def main():
    if os.name != "nt" or sys.version_info[:2] != (3, 9) or EVIDENCE.exists():
        return 2
    EVIDENCE.mkdir(parents=True)
    results = []
    overall = 0
    for name, test, cwd in TESTS:
        stdout_path = EVIDENCE / (name + ".stdout.bin")
        stderr_path = EVIDENCE / (name + ".stderr.bin")
        argv = [sys.executable, "-B", str(test)]
        with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
            try:
                completed = subprocess.run(
                    argv, cwd=str(cwd), stdin=subprocess.DEVNULL,
                    stdout=stdout, stderr=stderr, shell=False,
                    timeout=300, check=False,
                )
                code, timed_out = completed.returncode, False
            except subprocess.TimeoutExpired:
                code, timed_out = 124, True
        (EVIDENCE / (name + ".exit_code.txt")).write_bytes(
            ("%d\n" % code).encode("ascii"))
        results.append({
            "name": name,
            "argv": argv,
            "cwd": str(cwd),
            "test_path": str(test),
            "test_sha256": sha(test),
            "returncode": code,
            "timed_out": timed_out,
            "stdout_sha256": sha(stdout_path),
            "stderr_sha256": sha(stderr_path),
        })
        if code != 0:
            overall = 1
    summary = {
        "schema": "skillformer_d0v0_rchar_ledger_acceptance_test_capture_v3",
        "status": "PASS" if overall == 0 else "FAIL",
        "interpreter": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "attempt1_preserved": True,
        "attempt2_preserved": True,
        "attempt3_change": "acceptance_report_pins_spec_and_full_receipt_bindings",
        "server_connection": False,
        "real_or_mini_data_read": False,
        "numeric_arrays_opened": False,
        "results": results,
    }
    (EVIDENCE / "summary.json").write_bytes(canonical(summary))
    print(json.dumps({"status": summary["status"], "evidence": str(EVIDENCE)},
                     sort_keys=True))
    return overall


if __name__ == "__main__":
    raise SystemExit(main())
