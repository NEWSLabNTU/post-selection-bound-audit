"""Capture the supplemental full-role invariance test directly to evidence files."""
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
            / "A_FIRST_REAL_BATCH_FULL_OUTPUT_INVARIANCE_V1_ATTEMPT1")
WSL_PYTHON = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
WSL_TEST = "/mnt/d/Codex/Skillformer/aris-handoff/tools/test_first_real_a_full_output_invariance_v1.py"
ARGV = ["wsl.exe", "-d", "Ubuntu-22.04", "--", WSL_PYTHON, "-B", WSL_TEST]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def main():
    if os.name != "nt" or sys.version_info[:2] != (3, 9) or EVIDENCE.exists():
        return 2
    EVIDENCE.mkdir(parents=True)
    stdout_path, stderr_path = EVIDENCE / "stdout.bin", EVIDENCE / "stderr.bin"
    with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
        try:
            result = subprocess.run(
                ARGV, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr,
                shell=False, timeout=600, check=False)
            code, timed_out = result.returncode, False
        except subprocess.TimeoutExpired:
            code, timed_out = 124, True
    (EVIDENCE / "exit_code.txt").write_bytes(("%d\n" % code).encode("ascii"))
    (EVIDENCE / "capture_metadata.json").write_bytes(canonical({
        "schema": "skillformer_a_full_output_invariance_capture_v1",
        "windows_runner_executable": sys.executable,
        "windows_runner_version": sys.version.replace("\n", " "),
        "argv": ARGV,
        "requested_wsl_interpreter": WSL_PYTHON,
        "test_sha256": sha(ROOT / "aris-handoff" / "tools"
                           / "test_first_real_a_full_output_invariance_v1.py"),
        "returncode": code,
        "timed_out": timed_out,
        "stdout_sha256": sha(stdout_path),
        "stderr_sha256": sha(stderr_path),
    }))
    print(json.dumps({"returncode": code, "evidence": str(EVIDENCE)}, sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
