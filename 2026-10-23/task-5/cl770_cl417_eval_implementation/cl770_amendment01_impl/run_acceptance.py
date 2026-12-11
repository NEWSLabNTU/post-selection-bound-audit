"""Freeze the local acceptance plan and execute saved synthetic test entries."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from amendment01.common import digest, load, require, write_once


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", default="parent_acceptance_01")
    args = parser.parse_args()
    record = ROOT / "records" / args.record
    require(record.parent == ROOT / "records" and not record.exists(), "acceptance record occupied")
    record.mkdir()
    plan = ROOT / "ACCEPTANCE_IMPLEMENTATION.md"
    paths = [plan, Path(__file__)]
    paths.extend(sorted((ROOT / "amendment01").glob("*.py")))
    paths.extend(ROOT / "tests" / name for name in ("test_release.py", "test_statistics.py", "test_same_arm_v2.py"))
    locked = {str(path.relative_to(ROOT)): digest(path) for path in paths}
    stats_plan = ROOT / "ACCEPTANCE_STATISTICS.md"
    commands = [
        [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "tests/test_statistics.py"),
         "--plan", str(stats_plan), "--plan-sha256", digest(stats_plan)],
        [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "tests/test_same_arm_v2.py"),
         "--out", str(record / "same_arm_synthetic")],
        [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "tests/test_release.py"),
         "--out", str(record / "release_synthetic")],
    ]
    freeze = dict(created_at=datetime.now(timezone.utc).isoformat(), files=locked, argv=commands,
                  inputs_sha256=digest(ROOT / "records/input_bindings.json"))
    write_once(record / "pre_run.json", freeze)
    print("ACCEPTANCE_PREFROZEN", digest(record / "pre_run.json"), flush=True)
    outcomes = []
    for i, argv in enumerate(commands):
        out, err = record / f"{i:02d}.stdout.txt", record / f"{i:02d}.stderr.txt"
        with out.open("xb") as stdout, err.open("xb") as stderr:
            result = subprocess.run(argv, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr)
        item = dict(stage=i, rc=result.returncode, stdout_sha256=digest(out), stderr_sha256=digest(err))
        outcomes.append(item)
        print("ACCEPTANCE_STAGE", json.dumps(item), flush=True)
        if result.returncode != 0:
            break
    unchanged = all(digest(ROOT / name) == sha for name, sha in locked.items())
    report = dict(status="PASS" if unchanged and len(outcomes) == 3 and all(row["rc"] == 0 for row in outcomes) else "FAIL",
                  code_unchanged=unchanged, outcomes=outcomes)
    write_once(record / "RESULTS.json", report)
    print("PARENT_ACCEPTANCE_" + report["status"], flush=True)
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
