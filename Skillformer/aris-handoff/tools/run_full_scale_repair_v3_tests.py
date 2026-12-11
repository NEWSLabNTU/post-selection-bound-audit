"""Run the final local repair test package with direct-to-disk evidence."""
from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


TOOLS = Path(__file__).resolve().parent
TESTS = (
    "test_scaleout_rchar_v4_package.py",
    "test_scaleout_rchar_v4_repair_v2.py",
    "test_scaleout_rchar_v4_repair_v3.py",
    "test_scaleout_rchar_v4_upload_prep_v1.py",
    "test_readonly_gpu_status_v2_local.py",
    "test_policy_to_ssh_launch_boundary_v1.py",
)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("usage: run_full_scale_repair_v3_tests.py NEW_EVIDENCE_DIR", file=sys.stderr)
        return 2
    output = Path(argv[0]).resolve()
    if os.path.lexists(output):
        print("REFUSED: evidence directory already exists", file=sys.stderr)
        return 2
    output.mkdir(parents=True, mode=0o700)
    rows = []
    for index, name in enumerate(TESTS, 1):
        test = TOOLS / name
        prefix = "%02d_%s" % (index, test.stem)
        stdout_path = output / (prefix + ".stdout.bin")
        stderr_path = output / (prefix + ".stderr.bin")
        command = [sys.executable, "-I", "-B", str(test)]
        with open(stdout_path, "xb") as stdout, open(stderr_path, "xb") as stderr:
            result = subprocess.run(command, stdin=subprocess.DEVNULL,
                                    stdout=stdout, stderr=stderr,
                                    timeout=900, check=False, shell=False)
        (output / (prefix + ".exit_code.txt")).write_bytes(
            (str(result.returncode) + "\n").encode("ascii"))
        out_raw, err_raw = stdout_path.read_bytes(), stderr_path.read_bytes()
        rows.append({
            "name": name, "test_sha256": digest(test.read_bytes()),
            "returncode": result.returncode,
            "stdout_sha256": digest(out_raw), "stdout_bytes": len(out_raw),
            "stderr_sha256": digest(err_raw), "stderr_bytes": len(err_raw),
            "command": command, "shell": False,
        })
    summary = {
        "schema": "skillformer_full_scale_repair_v3_local_test_summary_v1",
        "status": "PASS" if all(row["returncode"] == 0 for row in rows) else "FAIL",
        "runtime": {"implementation": platform.python_implementation(),
                    "version": platform.python_version(), "platform": sys.platform},
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "server_connection": False, "real_policy_modified": False,
        "real_data_read": False, "mini_read": False, "gpu_query": False,
        "tests": rows,
    }
    (output / "SUMMARY.json").write_bytes(canonical(summary))
    return 0 if summary["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
