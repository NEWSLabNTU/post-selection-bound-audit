"""Capture the final local-only evidence for the A input-only repair round."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EVIDENCE = (ROOT / "aris-handoff" / "runs" /
            "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
            "SCALEOUT_BATCHES_20261031" /
            "A_FIRST_REAL_BATCH_COVERAGE_V3_ATTEMPT1")
WSL = Path(r"C:\Windows\System32\wsl.exe")
WSL_PYTHON = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
WSL_TOOLS = "/mnt/d/Codex/Skillformer/aris-handoff/tools"
TESTS = (
    "test_first_real_a_chain_coverage_v3.py",
    "test_first_real_a_full_output_invariance_v2.py",
)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def run_capture(name, argv, timeout):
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
    version = run_capture(
        "wsl_python_version",
        [str(WSL), "-d", "Ubuntu-22.04", "--", WSL_PYTHON, "-c",
         "import sys; print(sys.executable); print(sys.version.replace('\\n',' '))"],
        30,
    )
    results.append(version)
    for filename in TESTS:
        local = HERE / filename
        result = run_capture(
            Path(filename).stem,
            [str(WSL), "-d", "Ubuntu-22.04", "--", WSL_PYTHON, "-B",
             WSL_TOOLS + "/" + filename],
            300,
        )
        result["test_path"] = str(local)
        result["test_sha256"] = sha256(local)
        results.append(result)
    passed = all(row["returncode"] == 0 for row in results)
    summary = {
        "schema": "skillformer_a_input_only_coverage_test_capture_v3",
        "status": "PASS" if passed else "FAIL",
        "capture_interpreter": sys.executable,
        "capture_python_version": sys.version.replace("\n", " "),
        "wsl_interpreter": WSL_PYTHON,
        "old_v1_v2_tests_preserved": True,
        "production_implementation_modified": False,
        "synthetic_only": True,
        "server_connection": False,
        "real_or_mini_data_read": False,
        "results": results,
    }
    (EVIDENCE / "capture_metadata.json").write_bytes(canonical(summary))
    print(json.dumps({"status": summary["status"], "evidence": str(EVIDENCE)},
                     sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
