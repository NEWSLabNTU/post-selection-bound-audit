"""Run the post-review local synthetic suites with direct evidence landing."""
from __future__ import annotations

import argparse
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[5]
TOOLS = ROOT / "aris-handoff" / "tools"
WINDOWS_PYTHON = Path(r"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe")
WSL_PYTHON = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
WSL_TOOLS = "/mnt/d/Codex/Skillformer/aris-handoff/tools"
COMMON_SUITES = (
    "test_scaleout_rchar_v4_package.py",
    "test_scaleout_rchar_v4_repair_v2.py",
    "test_scaleout_rchar_v4_upload_prep_v1.py",
)
WSL_ONLY_SUITES = ("test_proc_io_supervisor_v9.py",)


def run_one(argv, stdout, stderr):
    with open(stdout, "xb") as out, open(stderr, "xb") as err:
        completed = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=out,
                                   stderr=err, shell=False, timeout=180,
                                   check=False)
    return completed.returncode


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("windows", "wsl"), required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    output = Path(args.output)
    output.mkdir(parents=False, exist_ok=False)
    rows = []
    suites = COMMON_SUITES + (WSL_ONLY_SUITES if args.mode == "wsl" else ())
    for index, suite in enumerate(suites, 1):
        if args.mode == "windows":
            command = [str(WINDOWS_PYTHON), "-I", "-B", str(TOOLS / suite)]
        else:
            isolated = [] if suite == "test_proc_io_supervisor_v9.py" else ["-I"]
            command = (["wsl.exe", "-d", "Ubuntu-22.04", "--", WSL_PYTHON]
                       + isolated + ["-B", WSL_TOOLS + "/" + suite])
        stem = "%03d_%s" % (index, suite[:-3])
        code = run_one(command, output / (stem + ".stdout.bin"),
                       output / (stem + ".stderr.bin"))
        rows.append({"suite": suite, "argv": command, "returncode": code})
        if code != 0:
            break
    if args.mode == "wsl" and all(row["returncode"] == 0 for row in rows):
        command = ["wsl.exe", "-d", "Ubuntu-22.04", "--", "/bin/bash", "-n",
                   "/mnt/d/Codex/Skillformer/aris-handoff/runs/"
                   "SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
                   "SCALEOUT_BATCHES_20261031/rcharv4tools/control_upload.sh"]
        code = run_one(command, output / "005_upload_script_bash_n.stdout.bin",
                       output / "005_upload_script_bash_n.stderr.bin")
        rows.append({"suite": "control_upload.sh bash -n", "argv": command,
                     "returncode": code})
    summary = {
        "schema": "skillformer_local_synthetic_test_evidence_v1",
        "mode": args.mode,
        "runner": str(Path(__file__).resolve()),
        "runtime": {"implementation": platform.python_implementation(),
                    "version": platform.python_version()},
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "server_connection_performed": False,
        "real_or_mini_data_read": False,
        "gpu_used": False,
        "rows": rows,
        "status": "PASS" if len(rows) == (5 if args.mode == "wsl" else 3)
                  and all(row["returncode"] == 0 for row in rows) else "FAILED",
    }
    with open(output / "SUMMARY.json", "xb") as handle:
        handle.write((json.dumps(summary, sort_keys=True, indent=2) + "\n").encode("utf-8"))
    return 0 if summary["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())


