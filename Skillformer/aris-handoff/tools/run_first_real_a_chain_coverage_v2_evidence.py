"""Run the authorized synthetic A v2 tests once with direct evidence files."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = (ROOT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1"
            / "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031"
            / "A_FIRST_REAL_BATCH_COVERAGE_V2_ATTEMPT1")
WSL_PYTHON = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
WSL_TEST = "/mnt/d/Codex/Skillformer/aris-handoff/tools/test_first_real_a_chain_coverage_v2.py"
ARGV = ["wsl.exe", "-d", "Ubuntu-22.04", "--", WSL_PYTHON, "-B", WSL_TEST]


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    if os.name != "nt" or sys.version_info[:2] != (3, 9):
        print("runner requires Windows CPython 3.9", file=sys.stderr)
        return 2
    if EVIDENCE.exists():
        print("evidence directory already exists", file=sys.stderr)
        return 2
    EVIDENCE.mkdir(parents=True)
    stdout_path = EVIDENCE / "stdout.bin"
    stderr_path = EVIDENCE / "stderr.bin"
    timed_out = False
    with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        try:
            result = subprocess.run(
                ARGV, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr,
                shell=False, timeout=600, check=False)
            code = result.returncode
        except subprocess.TimeoutExpired:
            timed_out = True
            code = 124
    (EVIDENCE / "exit_code.txt").write_bytes(("%d\n" % code).encode("ascii"))
    metadata = {
        "schema": "skillformer_a_coverage_v2_evidence_capture",
        "windows_runner_executable": sys.executable,
        "windows_runner_version": sys.version.replace("\n", " "),
        "argv": ARGV,
        "requested_wsl_interpreter": WSL_PYTHON,
        "test_path": WSL_TEST,
        "test_sha256": sha256(ROOT / "aris-handoff" / "tools"
                              / "test_first_real_a_chain_coverage_v2.py"),
        "returncode": code,
        "timed_out": timed_out,
        "stdout_sha256": sha256(stdout_path),
        "stderr_sha256": sha256(stderr_path),
    }
    (EVIDENCE / "capture_metadata.json").write_bytes(canonical(metadata))
    print(json.dumps({"returncode": code, "evidence": str(EVIDENCE)},
                     sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
