"""Save the full acceptance identity before starting any acceptance subprocess."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, sort_keys=True, ensure_ascii=False)
        stream.write("\n")


def snapshot():
    paths = [ROOT / "ACCEPTANCE_FIXES.md", ROOT / "run_acceptance.py", ROOT / "entry.py"]
    for folder in ("amendment01", "synthetic", "tests"):
        paths.extend(sorted((ROOT / folder).glob("*.py")))
    return {path.relative_to(ROOT).as_posix(): sha(path) for path in paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True)
    args = parser.parse_args()
    target = ROOT / "records" / args.record
    assert target.parent == ROOT / "records" and target.name == args.record
    target.mkdir()
    before = snapshot()
    tests = ("test_statistics.py", "test_fix_evidence.py", "test_fix_reporting.py", "test_same_arm_v2.py", "test_fix_workflow.py")
    prefix = [sys.executable, "-I", "-B", "-X", "utf8"]
    commands = []
    for name in tests:
        command = prefix + [str(ROOT / "tests" / name)]
        if name == "test_statistics.py":
            command += ["--plan", str(ROOT / "ACCEPTANCE_FIXES.md"), "--plan-sha256", sha(ROOT / "ACCEPTANCE_FIXES.md")]
        elif name == "test_fix_reporting.py":
            command += ["--plan", str(ROOT / "ACCEPTANCE_REPORTING.md"), "--plan-sha256", sha(ROOT / "ACCEPTANCE_REPORTING.md"),
                        "--out", str(target / "reporting_report.json")]
        else:
            command += ["--out", str(target / name.removesuffix(".py"))]
        commands.append(command)
    save(target / "pre_run.json", dict(files=before, commands=commands))
    print("PRE_RUN", sha(target / "pre_run.json"), flush=True)
    results = []
    for i, command in enumerate(commands):
        with (target / f"{i:02d}.stdout.txt").open("xb") as out, (target / f"{i:02d}.stderr.txt").open("xb") as err:
            result = subprocess.run(command, stdout=out, stderr=err, stdin=subprocess.DEVNULL)
        row = dict(test=tests[i], rc=result.returncode, stdout_sha256=sha(target / f"{i:02d}.stdout.txt"),
                   stderr_sha256=sha(target / f"{i:02d}.stderr.txt"))
        results.append(row)
        print("TEST", json.dumps(row, sort_keys=True), flush=True)
        if result.returncode:
            break
    after = snapshot()
    outcome = dict(status="PASS" if before == after and len(results) == len(tests) and all(row["rc"] == 0 for row in results) else "FAIL",
                   pre_run_sha256=sha(target / "pre_run.json"), before_after_sources_equal=before == after, results=results)
    save(target / "RESULTS.json", outcome)
    print("ACCEPTANCE", outcome["status"], flush=True)
    return 0 if outcome["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
