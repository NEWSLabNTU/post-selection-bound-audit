"""Verify the received dispatch, exact inputs, and allowed top-level source inventory."""

import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
DISPATCH = T5 / "cl857_cl417_handoff_session_2/gate_cl844/DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md"
EXPECTED = "31b4abe69ab54d1eb5d395c2b1776f182d53ee3fe08f3d0f8126452dca5aaee2"
sys.path.insert(0, str(ROOT))
from amendment01.common import digest, require, write_once


def resolve(raw):
    relative = raw.replace("\\", "/")
    if relative.startswith("T5/"):
        relative = relative[3:]
    path = (T5 / relative).resolve(strict=True)
    require(path.is_relative_to(T5), "input outside named workspace")
    return path


def receipt(path, sha):
    plain = path.with_name("CLAIMS_" + path.stem + ".txt")
    choices = [plain, *[plain.with_name(plain.stem + "_" + str(i) + ".txt") for i in range(2, 5)]]
    matched = []
    for candidate in choices:
        if candidate.is_file():
            lines = candidate.read_text(encoding="utf-8").splitlines()
            if lines and lines[-1] == "RESULT: PASS" and any(line.endswith(": " + sha) and line.startswith("draft sha256")
                                                            for line in lines):
                matched.append(candidate)
    require(bool(matched), "no adjacent matching PASS for " + path.name)
    return [str(path.relative_to(T5)) for path in matched]


def main():
    require(digest(DISPATCH) == EXPECTED, "received dispatch bytes changed")
    result = {"dispatch": str(DISPATCH.relative_to(T5)), "dispatch_sha256": EXPECTED,
              "dispatch_receipts": receipt(DISPATCH, EXPECTED), "claims": [], "source_inventory": []}
    text = DISPATCH.read_text(encoding="utf-8")
    body = text.split("```claims\n", 1)[1].split("```", 1)[0]
    for line in body.splitlines():
        parts = line.split(" | ")
        if len(parts) < 3 or parts[1] == "nocode":
            continue
        code, kind, raw_path = parts[:3]
        path = resolve(raw_path)
        if kind in {"sha", "exec"}:
            expected = parts[3]
            actual = digest(path)
            require(actual == expected, "input digest differs: " + code)
            row = dict(claim=code, type=kind, path=str(path.relative_to(T5)), observed=actual, expected=expected)
        elif kind == "line":
            lineno = int(parts[3])
            needle = parts[4].removeprefix('contains "').removesuffix('"')
            observed = path.read_text(encoding="utf-8").splitlines()[lineno - 1]
            require(needle in observed, "input line differs: " + code)
            row = dict(claim=code, type=kind, path=str(path.relative_to(T5)), line=lineno, observed=observed, expected=needle)
        else:
            continue
        result["claims"].append(row)
        print("INPUT_MATCH", json.dumps(row, sort_keys=True, ensure_ascii=False))
    for suffix in (
        "cl770_cl417_eval_implementation/cl770_resume_01/b_eval",
        "cl173_label_converter/code/cl173",
        "cl131_post_seed2_tools/tools/cl131",
    ):
        directory = T5 / suffix
        for path in sorted(directory.iterdir()):
            # Explicitly authorised program source and the four top-level B descriptions.
            if path.is_file() and (path.suffix == ".py" or
                    suffix.endswith("b_eval") and path.name in {"ACCEPTANCE_CL770_B7.md", "ACCEPTANCE_D5_ORACLE.md",
                                                              "REAL_RELEASE_BINDINGS.md", "UNLOCK_AND_ACCESS_PLAN.md"}):
                path.read_text(encoding="utf-8")
                result["source_inventory"].append(dict(path=str(path.relative_to(T5)), sha256=digest(path)))
    for suffix in ("cl169_seed3_posthoc_replication/cl169_store.py", "cl149_seed2_usability_gate/cl149_gate.py"):
        path = T5 / suffix
        result["source_inventory"].append(dict(path=suffix, sha256=digest(path)))
    for code in ("C04", "C05", "C06", "C16", "C17"):
        row = next(row for row in result["claims"] if row["claim"] == code)
        row["receipts"] = receipt(T5 / row["path"], row["observed"])
    write_once(ROOT / "records/input_bindings.json", result)
    print("INPUT_BINDINGS_PASS", json.dumps(dict(claims=len(result["claims"]), sources=len(result["source_inventory"]))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
