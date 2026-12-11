"""CL825 static input and complete package comparison, exclusive output files."""
from pathlib import Path
import ast
import difflib
import hashlib
import json
import os
import re

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
TASK = ROOT / "cl286_noise_controls_execution"
OLD = TASK / "amendment04_revision09_candidate_r1" / "amendment04"
NEW = TASK / "amendment04_revision10_candidate" / "amendment04"
DISP = OUT / "DISPATCH_CODEX_CONFIRM_REVIEW_REV10.md"
REC = OUT / "records"
TEST = "tests/test_child_exit_revision10.py"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()


def equality(log, label, got, want):
    print(label, "observed=", got, "expected=", want, file=log, flush=True)
    if got != want:
        raise SystemExit("STOP: " + label)


def textlines(p):
    return p.read_text(encoding="utf-8-sig").splitlines()


def files(root):
    result = {}
    for base, dirs, names in os.walk(root):
        for name in dirs + names:
            path = Path(base) / name
            if path.is_symlink() or re.search("sealed|封存|真值|DEV_TRUTH|confirmation", name, re.I):
                raise SystemExit("STOP: unapproved package entry")
        for name in names:
            p = Path(base) / name
            result[p.relative_to(root).as_posix()] = sha(p)
    return result


def main():
    REC.mkdir(exist_ok=True)
    named = {}
    with (REC / "step0.txt").open("x", encoding="utf-8") as log:
        want = "00dca87c3b422590a14e57bc8247fb795c923c9659e13aab33382cbe930f0dee"
        equality(log, "dispatch", sha(DISP), want)
        receipt = textlines(OUT / ("CLAIMS_" + DISP.stem + ".txt"))
        equality(log, "receipt identity", receipt[1], "draft sha256 after fill: " + want)
        equality(log, "receipt final", receipt[-1], "RESULT: PASS")
        for row in textlines(DISP):
            if not re.match(r"^C\d+ \| ", row):
                continue
            key, kind, rel, ref = row.split(" | ", 3)
            p = ROOT / rel[3:]
            named[key] = p
            if kind == "sha":
                equality(log, key + " " + rel, sha(p), ref)
            else:
                line, quote = ref.split(" | contains ", 1)
                actual = textlines(p)[int(line) - 1]
                print(actual, file=log)
                equality(log, key, json.loads(quote) in actual, True)
        old, new = files(OLD), files(NEW)
        for name in sorted(old.keys() | new.keys()):
            print("member", name, "09", old.get(name), "10", new.get(name), file=log)
        equality(log, "removed", sorted(old.keys()-new.keys()), [])
        equality(log, "added", sorted(new.keys()-old.keys()), [TEST])
        equality(log, "changed", sorted(k for k in old.keys() & new.keys() if old[k]!=new[k]), ["cl286_truth.py"])
        equality(log, "new entry digest", new["cl286_truth.py"], "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb")
        print("RESULT: PASS", file=log)
    a, b = (textlines(root / "cl286_truth.py") for root in (OLD, NEW))
    with (REC / "change.diff").open("x", encoding="utf-8") as log:
        log.write("\n".join(difflib.unified_diff(a,b,fromfile="09",tofile="10",lineterm=""))+"\n")
    for k in ("C02","C06","C07","C08","C09","C10","C11","C12","C13","C14","C15","C16","C17","C18","C19","C20","C22","C23","C24"):
        with (REC / (k+".txt")).open("x", encoding="utf-8") as log:
            for i, line in enumerate(textlines(named[k]),1):
                print(f"{i:4} {line}", file=log)
    with (REC / "entry_lines.txt").open("x",encoding="utf-8") as log:
        for i, line in enumerate(b,1):
            print(f"{i:4} {line}",file=log)
    print("Input and tree check passed.",len(old),"baseline members,",len(new),"candidate members.")


if __name__ == "__main__":
    main()
