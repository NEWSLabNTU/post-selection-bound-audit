"""Render or verify a K-only preregistration candidate. This CLI cannot install it."""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v1 as c
from a4_action_wire_v1 import canonical, digest, instant, new_file, read_file, require

CONFIG = c.TOOLS.parent / "config"
PREREG = CONFIG / "preregistration.json"
READINESS = HERE.parent / "POST_20261106_A4_CODEC1_READINESS_V1/DRAFT_V1"
BEFORE_SHA = "d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04"
BASIS_SHA = "b8f375cc5f2e78191738c54d58da309848fce703ac3254c82dabf69d3815cadc"
PROOF_SHA = "4611729436356246af324782dccde3d7b222b1f49bd681324bd06de93e515026"
KEY = "K_E_K_M_K_N_n_min_and_input_only_selection"
VALUES = {"K_E": 4, "K_M": 2, "K_N": 2, "n_min": 30}
SCHEMA = "skillformer_preregistration_k_write_user_approval_v1"
AUTHORIZED = "AUTHORIZE_K_ITEM_WRITE_ONLY"
EXPECTED_RECORD = HERE / "PREREG_APPROVAL_V1/USER_PREREG_K_WRITE_APPROVAL_RECORD_V1.json"


def approval_template():
    return {"schema": SCHEMA, "contract_id": c.CONTRACT, "decision": "DRAFT_NOT_AUTHORIZED",
            "preregistration_before_sha256": BEFORE_SHA, "reviewed_basis_proposal_sha256": BASIS_SHA,
            "entry_path": "unresolved." + KEY, "values": VALUES,
            "user_write_approval_verbatim": None, "user_approved_at_utc": None,
            "delivery_review_response": None}


def basis():
    candidate = c.read_pin({"path": str(READINESS / "PREREGISTRATION_K_FREEZE_PROPOSED_V1.json"),
                            "sha256": BASIS_SHA})
    proof = c.json_pin({"path": str(READINESS / "PREREGISTRATION_BYTE_CHECK_V1.json"), "sha256": PROOF_SHA})
    require(proof["current_sha256"] == BEFORE_SHA and proof["candidate"]["sha256"] == BASIS_SHA
            and proof["entry_path"] == "unresolved." + KEY, "prior byte proof differs")
    return candidate, proof


def evidence_reference(path, approval_sha):
    require(path.is_relative_to(HERE), "K write approval record must be local to this delivery")
    return {"path": Path(os.path.relpath(path, CONFIG)).as_posix(), "sha256": approval_sha}


def frozen_by(reference):
    return ("经用户委托，由 Claude Opus 5.5 按 V3 决定冻结。"
            "预注册写入经用户批准（批准记录 " + reference["path"] + "）。")


def verify_approval(path, expected):
    require(path == EXPECTED_RECORD or path.is_relative_to(HERE / "test-evidence"),
            "K write approval record path differs")
    approval = c.json_pin({"path": str(path), "sha256": expected}, canonical_required=False)
    defaults = approval_template()
    c.exact(approval, defaults, "K write approval")
    require(all(approval[key] == defaults[key] for key in (
        "schema", "contract_id", "preregistration_before_sha256", "reviewed_basis_proposal_sha256",
        "entry_path", "values")) and approval["decision"] == AUTHORIZED
        and isinstance(approval["user_write_approval_verbatim"], str)
        and approval["user_write_approval_verbatim"].strip(), "exact K-only user write approval absent")
    instant(approval["user_approved_at_utc"])
    review = c.read_pin(approval["delivery_review_response"])
    require(re.search(rb"(?im)^\s*\*{0,2}VERDICT\s*:\s*\*{0,2}PASS\b", review),
            "K write requires a pinned PASS delivery review")


def render(original, approval_path, approval_sha):
    require(digest(original) == BEFORE_SHA, "preregistration baseline SHA differs")
    verify_approval(approval_path, approval_sha)
    prior, proof = basis()
    a, b = proof["original_entry_span"]
    x, y = proof["proposed_entry_span"]
    require(original[:a] == prior[:x] and original[b:] == prior[y:], "prior candidate changed other bytes")
    for old in json.loads(prior[x:y])["evidence"]:
        path = (CONFIG / old["path"]).resolve()
        require(path.is_relative_to(c.TOOLS.parent), "K evidence path is outside handoff")
        c.read_pin({"path": str(path), "sha256": old["sha256"]}, 32 << 20)
    item = json.loads(prior[x:y])
    reference = evidence_reference(approval_path, approval_sha)
    item["frozen_by"] = frozen_by(reference)
    item["evidence"].append(reference)
    require(item["status"] == "FROZEN" and item["value"] == VALUES, "proposed K values differ")
    newline = b"\r\n" if b"\r\n" in prior[x:y] else b"\n"
    prefix, separator, _ = prior[x:y].partition(newline + b'      "frozen_by":')
    require(separator and prior[x:y].endswith(newline + b"    }"), "prior K item span differs")
    tail = json.dumps({key: item[key] for key in ("frozen_by", "evidence")},
                      ensure_ascii=False, indent=2).splitlines()[1:-1]
    replacement = prefix + newline + newline.join(("    " + line).encode() for line in tail) + newline + b"    }"
    require(json.loads(replacement) == item, "K item serialization differs")
    end = a + len(replacement)
    result = original[:a] + replacement + original[b:]
    decoded = json.loads(original)
    decoded["unresolved"][KEY] = item
    require(json.loads(result) == decoded, "preregistration differs outside K item")
    return result, {"before_sha256": BEFORE_SHA, "after_sha256": digest(result),
                    "approval_record": reference, "old_entry_span": [a, b], "new_entry_span": [a, end],
                    "outside_entry_byte_equal": original[:a] == result[:a] and original[b:] == result[end:],
                    "outside_prefix_sha256": digest(original[:a]), "outside_suffix_sha256": digest(original[b:])}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=("prepare", "verify"))
    p.add_argument("--baseline", type=Path, required=True)
    p.add_argument("--approval-record", type=Path, required=True)
    p.add_argument("--approval-record-sha256", required=True)
    p.add_argument("--output", type=Path)
    p.add_argument("--actual", type=Path)
    args = p.parse_args(argv)
    try:
        original = read_file(args.baseline.resolve())
        result, proof = render(original, args.approval_record.resolve(), args.approval_record_sha256)
        if args.mode == "prepare":
            out = args.output.resolve()
            require(out.is_relative_to(HERE) and not out.exists(), "prepare requires a new delivery subdirectory")
            out.mkdir()
            diff = "".join(difflib.unified_diff(original.decode().splitlines(keepends=True),
                                                result.decode().splitlines(keepends=True),
                                                fromfile="preregistration_before", tofile="K_WRITE_CANDIDATE.json"))
            new_file(out / "K_WRITE_CANDIDATE.json", result)
            new_file(out / "K_WRITE_ONLY.diff", diff.encode())
            new_file(out / "K_WRITE_BYTE_PROOF.json", canonical(proof))
        else:
            actual = read_file(args.actual.resolve())
            require(actual == result, "post-write preregistration bytes differ from the exact K-only candidate")
        print(json.dumps(proof, sort_keys=True))
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
