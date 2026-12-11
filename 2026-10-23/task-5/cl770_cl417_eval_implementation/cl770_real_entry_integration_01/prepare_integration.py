"""Validate the dispatch and copy hash-bound source bytes into the isolated integration root."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
GATE = T5 / "cl857_cl417_handoff_session_2/gate_cl844/release_integration_01"
DISPATCH = GATE / "DISPATCH_CL770_REAL_ENTRY_INTEGRATION_01.md"
EXPECTED = "415ac051131f7f416656b47648951b18a6e5ea151d4f1cfde6fddee674219c2a"
FIX = ROOT.with_name("cl770_amendment01_fix_02")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(label, observed, expected):
    print(json.dumps(dict(label=label, observed=observed, expected=expected), ensure_ascii=False), flush=True)
    if observed != expected:
        raise ValueError(label)


def receipt(path, expected, required=True):
    candidates = [c for c in path.parent.glob("CLAIMS_" + path.stem + "*.txt")
                  if c.stem == "CLAIMS_" + path.stem or re.fullmatch(re.escape("CLAIMS_" + path.stem) + r"_\d+", c.stem)]
    for candidate in sorted(candidates):
        lines = candidate.read_text(encoding="utf-8-sig").splitlines()
        if lines[-1:] == ["RESULT: PASS"] and lines[1:2] == ["draft sha256 after fill: " + expected]:
            check(path.name + ":receipt", lines[-1], "RESULT: PASS")
            return {"path": candidate.relative_to(T5).as_posix(), "sha256": sha(candidate)}
    if required:
        raise ValueError("matching final PASS receipt missing for " + path.name)
    return None


def copy(source, dest, expected):
    check(source.relative_to(T5).as_posix(), sha(source), expected)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("xb") as out:
        out.write(source.read_bytes())
    check(dest.relative_to(ROOT).as_posix(), sha(dest), expected)


def main():
    check("dispatch_sha256", sha(DISPATCH), EXPECTED)
    receipts = {"dispatch": receipt(DISPATCH, EXPECTED)}
    wording = DISPATCH.read_text(encoding="utf-8")
    admitted = {}
    requested_receipts = {"C03", "C04", "C06", "C07", "C08", "C10", "C11", "C12", "C13",
                          "C16", "C17", "C18", "C30", "C31", "C32", "C33"}
    for claim, relative, expected in re.findall(r"^(C\d+) \| sha \| ([^|]+?) \| ([a-f0-9]{64})$", wording, re.M):
        path = T5 / relative
        check(claim, sha(path), expected)
        admitted[claim] = {"path": relative, "sha256": expected}
        if claim in requested_receipts:
            receipts[claim] = receipt(path, expected)
    check("sha_claims", len(admitted), 33)
    claims = {}
    for claim, relative, number, snippet in re.findall(r'^(C\d+) \| line \| ([^|]+?) \| (\d+) \| contains "(.*)"$', wording, re.M):
        line = (T5 / relative).read_text(encoding="utf-8").splitlines()[int(number) - 1]
        check(claim, snippet in line, True)
        claims[claim] = {"path": relative, "line": int(number), "snippet": snippet}
    check("line_claims", len(claims), 9)
    lock = json.loads((FIX / "IMPLEMENTATION_LOCK_FIX02.json").read_bytes())
    for name, expect in lock["implementation_files"].items():
        relative = Path("amendment01") / name
        copy(FIX / relative, ROOT / relative, expect)
    vendor = {}
    for source in lock["original_sources"]:
        path, expect = source["path"].replace("\\", "/"), source["sha256"]
        check("upstream:" + path, sha(T5 / path), expect)
        if path.endswith(".py"):
            copy(T5 / path, ROOT / "upstream" / path, expect)
            vendor[path] = {"source": path, "sha256": expect}
    for claim, dest in (("C20", "ego_scorer.py"), ("C21", "reference_predictors.py"), ("C22", "eligibility_v1_0_1.py")):
        source = admitted[claim]
        path = "cl100_f3_scorer/" + dest
        copy(T5 / source["path"], ROOT / "upstream" / path, source["sha256"])
        vendor[path] = {"source": source["path"], "sha256": source["sha256"]}
    with (ROOT / "records/input_bindings.json").open("x", encoding="utf-8", newline="\n") as out:
        json.dump({"dispatch_sha256": EXPECTED, "sha_claims": admitted, "line_claims": claims, "receipts": receipts,
                   "copied_fix02": lock["implementation_files"], "dependency_copies": vendor,
                   "fixed_entry_note": "FIX02 accepted local synthetic mode; no previous real load or protected read is credited."},
                  out, indent=2, sort_keys=True)
        out.write("\n")
    print("STEP0_PASS", len(admitted), len(claims), len(receipts), len(lock["implementation_files"]), len(vendor), flush=True)


if __name__ == "__main__":
    main()
