"""Record exact code and expectations before baseline reproduction or acceptance."""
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
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write("\n")


def snapshot():
    paths = [ROOT / name for name in ("entry.py", "run_acceptance_fix02.py", "ACCEPTANCE_FIX02.md", "records/input_bindings.json")]
    for directory in ("amendment01", "synthetic", "tests"):
        paths.extend((ROOT / directory).glob("*.py"))
    return {path.relative_to(ROOT).as_posix(): sha(path) for path in sorted(paths)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True)
    parser.add_argument("--expect-plan-sha", required=True)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    target = ROOT / "records" / args.record
    assert target.parent == ROOT / "records" and target.name == args.record
    target.mkdir()
    before = snapshot()
    plan_sha = before["ACCEPTANCE_FIX02.md"]
    assert plan_sha == args.expect_plan_sha, "predeclared acceptance plan differs"
    if args.baseline:
        locked = json.loads((ROOT / "records/input_bindings.json").read_bytes())["baseline_sources"]
        assert all(before[relative] == expected for relative, expected in locked.items()), "baseline program differs"
    prefix = [sys.executable, "-I", "-B", "-X", "utf8"]
    commands = [prefix + [str(ROOT / "tests/test_fix02_f3_terminal.py"), "--out", str(target / "cases")]
                + (["--baseline"] if args.baseline else [])]
    if not args.baseline:
        commands.append(prefix + [str(ROOT / "tests/test_fix_evidence.py"), "--out", str(target / "evidence_cases")])
    pre_run = target / "pre_run.json"
    save(pre_run, {"files": before, "commands": commands, "plan_sha256": plan_sha, "baseline": args.baseline})
    print("PRE_RUN", sha(pre_run), flush=True)
    observations = []
    for i, command in enumerate(commands):
        stdout = target / f"{i:02d}.stdout.txt"
        stderr = target / f"{i:02d}.stderr.txt"
        with stdout.open("xb") as out, stderr.open("xb") as err:
            process = subprocess.run(command, stdin=subprocess.DEVNULL, stdout=out, stderr=err)
        facts = {"test": Path(command[5]).name, "rc": process.returncode,
                 "stdout_sha256": sha(stdout), "stderr_sha256": sha(stderr), "stderr_bytes": stderr.stat().st_size}
        observations.append(facts)
        print("SUBPROCESS", json.dumps(facts, sort_keys=True), flush=True)
        if process.returncode != 0:
            break
    sources_equal = before == snapshot()
    good = sources_equal and len(observations) == len(commands) and all(
        row["rc"] == 0 and row["stderr_bytes"] == 0 for row in observations)
    save(target / "RESULTS.json", {"status": ("BASELINE_REPRODUCED" if args.baseline else "PASS") if good else "FAIL",
          "pre_run_sha256": sha(pre_run), "before_after_sources_equal": sources_equal, "results": observations})
    print("ACCEPTANCE_RUN", "BASELINE_REPRODUCED" if args.baseline and good else "PASS" if good else "FAIL", flush=True)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
