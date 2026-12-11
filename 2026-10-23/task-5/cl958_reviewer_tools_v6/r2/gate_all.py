"""Single PC entry for reviewer checks. See README_v6.md for invocation and rules."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def explain(rule):
    for line in (HERE / "README_v6.md").read_text(encoding="utf-8").splitlines():
        if line.startswith(rule + " — "):
            print(line, flush=True)
            return
    raise RuntimeError("Missing README rule " + rule)

def stage(script, args, rule, root):
    run = subprocess.run([sys.executable, "-B", str(script), *map(str, args)],
                         env={**os.environ, "T5_ROOT": str(root), "PYTHONIOENCODING": "utf-8"},
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")
    if run.returncode:
        rules = re.findall(r"^(P\d+)(?:[: ]|$)", run.stdout, re.M) if rule == "COMMIT" else []
        for label in dict.fromkeys(rules or [rule]):
            explain(label)
    print(run.stdout, end="", flush=True)
    return run.returncode

def frozen(a, f):
    required = (a.candidate, a.candidate_receipt, a.push_report, a.receipt_dir, a.expect_sha,
                a.candidate_sha, a.frozen_start, a.candidate_start)
    if not all(required):
        raise ValueError("Frozen checks require both identities, both start lines, candidate, PASS receipt, push report and receipt directory")
    dest = a.receipt_dir.resolve()
    if dest == f.parent or f.parent in dest.parents:
        raise ValueError("receipt directory must be outside the frozen directory")
    c = a.candidate
    receipt = a.candidate_receipt.read_text(encoding="utf-8").splitlines()
    original = f.read_bytes().splitlines(keepends=True)
    candidate = c.read_bytes().splitlines(keepends=True)
    sha_f, sha_c = digest(f), digest(c)
    checks = [
        ("frozen sha", sha_f, a.expect_sha), ("candidate sha", sha_c, a.candidate_sha),
        ("candidate receipt", receipt[-1] if receipt else "", "RESULT: PASS"),
        ("receipt digest", f"draft sha256 after fill: {sha_c}" in receipt, True),
        ("byte suffix", 1 <= a.frozen_start <= len(original) and 1 <= a.candidate_start <= len(candidate)
         and original[a.frozen_start-1:] == candidate[a.candidate_start-1:], True),
        ("push report exists", a.push_report.is_file(), True)]
    passed = all(x == y for _, x, y in checks)
    lines = [f"frozen identity {f}", f"draft sha256 after fill: {sha_f}",
             *(f"{name}: observed {actual} expected {wanted}" for name, actual, wanted in checks),
             "RESULT: " + ("PASS" if passed else "REFUSE")]
    dest.mkdir(parents=True, exist_ok=True)
    for n in range(1, sys.maxsize):
        path = dest / ("CLAIMS_" + f.stem + ("" if n == 1 else f"_{n}") + ".txt")
        try:
            with path.open("x", encoding="utf-8") as out:
                out.write("\n".join(lines) + "\n")
            break
        except FileExistsError:
            continue
    if not passed:
        explain("P7")
    print("\n".join(lines))
    print("receipt:", path)
    if passed:
        print(f, sha_f, sep="\n")
    return int(not passed)

def main():
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("draft", type=Path)
    p.add_argument("--t5", type=Path, default=Path(os.environ.get("T5_ROOT", ROOT)))
    p.add_argument("--expect-sha", required=True)
    for opt in ("candidate", "candidate-receipt", "push-report", "receipt-dir"):
        p.add_argument("--"+opt, type=Path)
    p.add_argument("--candidate-sha")
    p.add_argument("--frozen-start", type=int)
    p.add_argument("--candidate-start", type=int)
    a = p.parse_args()
    f, root = a.draft.resolve(), a.t5.resolve()
    text = f.read_text(encoding="utf-8")
    prose = text.split(chr(96)*3 + "claims\n", 1)[0]
    acc = ROOT / "cl834_reviewer_dispatch_conflict_check"
    if (re.search("^" + chr(96)*3 + r"access\s*$", prose, re.M) or
            re.search(r"^\s*Action:\s*(?:run|approve|release|launch)\b", prose, re.M)):
        code = stage(acc / "access_block_check.py", ["--t5", root, f], "ACCESS", root)
        if code:
            return code
    code = stage(ROOT / "cl836_reviewer_superseded_check/superseded_check.py", ["--t5", root, f], "SUPERSEDED", root)
    if code:
        return code
    if "FROZEN" in f.name.upper():
        try:
            return frozen(a, f)
        except (ValueError, OSError) as exc:
            explain("P7")
            print(exc)
            return 1
    code = stage(HERE / "commit_gate.py", [f, "--expect-sha", a.expect_sha], "COMMIT", root)
    if code:
        return code
    return stage(acc / "handover_digest.py", [root, f.relative_to(root)], "DIGEST", root)

if __name__ == "__main__":
    sys.exit(main())
