"""Recheck the signed dispatch and stage the exact previous local code."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
PREVIOUS = ROOT.with_name("cl770_amendment01_fix_01")
GATE = T5 / "cl857_cl417_handoff_session_2/gate_cl844"
AUDIT = GATE / "gate_cl770_fix01"
SUPPLEMENT = AUDIT / "SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_02.md"
SUPPLEMENT_SHA = "a8aefcffb47ee37749e4c3e42aaf215fa8a92c0717c703994ad2c7b7dc9f6697"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(label, observed, expected):
    print(json.dumps({"label": label, "observed": observed, "expected": expected}, ensure_ascii=False), flush=True)
    if observed != expected:
        raise ValueError(label)


def receipt(path, expected, *, suffix=""):
    adjacent = path.with_name("CLAIMS_" + path.stem + suffix + ".txt")
    lines = adjacent.read_text(encoding="utf-8-sig").splitlines()
    check(str(adjacent.relative_to(T5)) + ":result", lines[-1], "RESULT: PASS")
    check(str(adjacent.relative_to(T5)) + ":filled", lines[1], "draft sha256 after fill: " + expected)
    return {"path": adjacent.relative_to(T5).as_posix(), "sha256": digest(adjacent)}


def save(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, sort_keys=True, ensure_ascii=False, indent=2)
        stream.write("\n")


def main():
    check("supplement_sha256", digest(SUPPLEMENT), SUPPLEMENT_SHA)
    receipts = [receipt(SUPPLEMENT, SUPPLEMENT_SHA)]
    inputs = {}
    bound = SUPPLEMENT.read_text(encoding="utf-8")
    named_receipts = {"C03": "", "C04": "", "C05": "", "C10": "_2", "C11": "_2"}
    for claim, relative, expected in re.findall(r"^(C\d+) \| sha \| ([^|]+?) \| ([a-f0-9]{64})$", bound, re.M):
        path = T5 / relative
        check(claim + ":" + relative, digest(path), expected)
        inputs[claim] = {"path": relative, "sha256": expected}
        if claim in named_receipts:
            receipts.append(receipt(path, expected, suffix=named_receipts[claim]))
    check("sha_claim_ids", sorted(inputs), ["C01", "C02", "C03", "C04", "C05", "C06", "C07", "C10", "C11"])
    line_checks = {}
    for claim, relative, location, substring in re.findall(r'^(C\d+) \| line \| ([^|]+?) \| (\d+) \| contains "(.*)"$', bound, re.M):
        line = (T5 / relative).read_text(encoding="utf-8").splitlines()[int(location) - 1]
        check(claim + ":" + relative, substring in line, True)
        line_checks[claim] = {"path": relative, "line": int(location), "observed": line, "expected_substring": substring}
    check("line_claim_ids", sorted(line_checks), ["C08", "C09", "C12"])
    reviewer = json.loads((AUDIT / "AUDIT_RESULT_UTF8_v2.json").read_bytes())
    finding = next(row["observed"] for row in reviewer if row["label"] == "experiment_second_f3_fail")
    check("review_failure_reason_corroborated", [finding["public"], finding["f3"], finding["second_scored"],
        {q: data["branch"] for q, data in finding["Q"].items()}],
        [{"append": True}, {"M_X": "fail", "M_Y": "pass"}, {"M_X": False, "M_Y": False},
         {"J": "provisional", "H": "provisional", "Hdel": "provisional"}])
    lock = json.loads((PREVIOUS / "IMPLEMENTATION_LOCK_FIX01.json").read_bytes())
    source_pins = {"amendment01/" + name: sha for name, sha in lock["implementation_files"].items()}
    source_pins.update(lock["synthetic_providers"])
    source_pins.update(lock["tests"])
    source_pins[lock["entry"]["path"]] = lock["entry"]["sha256"]
    for relative, expected in sorted(source_pins.items()):
        check("copy:" + relative, digest(PREVIOUS / relative), expected)
    for source in lock["original_sources"]:
        check("upstream:" + source["path"], digest(T5 / source["path"]), source["sha256"])
    for relative, expected in sorted(source_pins.items()):
        path = ROOT / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as handle:
            handle.write((PREVIOUS / relative).read_bytes())
        check("landed:" + relative, digest(path), expected)
    before = ROOT / "records/baseline_sources"
    before.mkdir()
    for name in ("workflow.py", "evidence.py"):
        source = ROOT / "amendment01" / name
        with (before / name).open("xb") as handle:
            handle.write(source.read_bytes())
    save(ROOT / "records/input_bindings.json", {"supplement_sha256": SUPPLEMENT_SHA, "input_claims": inputs,
         "line_claims": line_checks, "final_receipts": receipts, "baseline_sources": source_pins,
         "upstream_sources": lock["original_sources"], "reviewer_case": finding})
    print("STEP0_PASS", len(inputs), len(line_checks), len(receipts), len(source_pins), len(lock["original_sources"]), flush=True)


if __name__ == "__main__":
    main()
