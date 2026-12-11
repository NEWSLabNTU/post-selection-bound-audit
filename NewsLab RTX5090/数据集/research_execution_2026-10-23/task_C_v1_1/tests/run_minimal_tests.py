#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    run_id = time.strftime("run_%Y%m%dT%H%M%SZ", time.gmtime())
    out = ROOT / "test_artifacts" / run_id
    out.mkdir(parents=True, exist_ok=False)
    command = [sys.executable, "-m", "unittest", "-v", "test_cross_stage_ledger.py"]
    completed = subprocess.run(command, cwd=ROOT / "tests", text=True, capture_output=True)
    (out / "unittest.stdout.txt").write_text(completed.stdout, encoding="utf-8")
    (out / "unittest.stderr.txt").write_text(completed.stderr, encoding="utf-8")
    result = {
        "schema": "task-c-minimal-test-result-v1",
        "run_id": run_id,
        "test_ledger_scope": "independent TemporaryDirectory instances; production config/ledger untouched",
        "command": command,
        "exit_code": completed.returncode,
        "passed": completed.returncode == 0,
        "coverage": [
            "atomic reservation admission and registration",
            "extension accepted at the disk boundary",
            "extension rejected without mutating the reservation",
            "written bytes not deducted twice from current df",
            "write refused until extension is approved",
            "legacy committed + active reservation + fixed overhead project gate",
            "commit moves reserved occupancy to committed occupancy",
            "HELD close refuses while a process references the residual root",
            "HELD close refuses a changing residual tree",
            "HELD close commits actual residue and releases only unused reservation",
            "HELD close does not delete or modify retained files",
        ],
        "artifacts": {
            "stdout": {"path": str((out / "unittest.stdout.txt").relative_to(ROOT)),
                       "sha256": sha256(out / "unittest.stdout.txt")},
            "stderr": {"path": str((out / "unittest.stderr.txt").relative_to(ROOT)),
                       "sha256": sha256(out / "unittest.stderr.txt")},
        },
    }
    (out / "result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"result": str(out / "result.json"), "passed": result["passed"]}, sort_keys=True))
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
