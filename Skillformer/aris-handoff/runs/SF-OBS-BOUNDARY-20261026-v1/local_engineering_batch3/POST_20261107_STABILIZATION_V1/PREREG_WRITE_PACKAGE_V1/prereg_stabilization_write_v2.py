"""Prepare, verify, or separately authorize the exact contract-v1 stabilization preregistration edit.

Adapted from the reviewed and executed prereg_nonfinite_write_v1.py: the same lock, snapshot,
prepared/committed audits, atomic replace, post-write verification and verbatim approval gate.
Only the rendering changes: the written bytes are the whole pinned candidate file
(PREREGISTRATION_CANDIDATE_V1.json, SHA-256 AFTER). The verifier requires that, relative to the
baseline, only four keys of the training decision object change (initialization added;
nonfinite_step_handling, updates_U, validation replaced), all other JSON is equal, byte changes
stay inside the decision region, and line endings are CRLF only. The review gate requires that the
review contain exactly one verdict declaration (see is_verdict_declaration) and that it be the
standalone line 'VERDICT: PASS'.

If a run reports REFUSED after the atomic replace (during post-write verification or while
writing AUDIT_COMMITTED.json), the target may already hold the candidate bytes. Do not assume no
write occurred: compare the target SHA with BEFORE and AFTER, inspect AUDIT_PREPARED.json and the
snapshot, and refer the outcome to the user.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "aris-handoff/config/preregistration.json").is_file())
PREREG = ROOT / "aris-handoff/config/preregistration.json"
CANDIDATE = HERE.parent / "PREREGISTRATION_CANDIDATE_V1.json"
BASIS_REVIEW = HERE.parent / "REVIEW2_FIXES_V1.md"
WRITE_REVIEW = HERE / "WRITE_PACKAGE_REVIEW_V1.md"
APPROVAL = HERE / "USER_STABILIZATION_PREREG_WRITE_APPROVAL_V1.json"
RECORD = HERE / "WRITE_RECORD_V1"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SCHEMA = "skillformer_stabilization_preregistration_write_approval_v1"
BEFORE = "b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6"
AFTER = "0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524"
BASIS_SHA = "4d44166d3ce6846efdb2c0c343c8fe410142229457f7d832395a4d065fc4a5c9"
PARTS = ("unresolved", "training_updates_optimizer_scheduler_precision", "decision")
KEYS = ("initialization", "nonfinite_step_handling", "updates_U", "validation")
POINTER = "/" + "/".join(PARTS)
CRLF = b"\r\n"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read(path):
    with path.open("rb") as stream:
        raw = stream.read((1 << 20) + 1)
    require(len(raw) <= 1 << 20, f"file exceeds local control limit: {path.name}")
    return raw


def canonical(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("ascii")


def exclusive(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())


def decision(value):
    for key in PARTS:
        value = value[key]
    return value


def verify(before, after):
    expected = render(before)
    require(after == expected and sha(after) == AFTER, "candidate/writeback bytes or SHA differ")
    remainder = after.replace(CRLF, b"")
    require(b"\r" not in remainder and b"\n" not in remainder, "candidate has a non-CRLF line ending")
    old, new = (json.loads(raw) for raw in (before, after))
    old_d, new_d = decision(old), decision(new)
    changed = sorted(k for k in set(old_d) | set(new_d) if old_d.get(k) != new_d.get(k))
    require(changed == sorted(KEYS) and "initialization" not in old_d, "decision keys changed differ")
    stripped_old, stripped_new = json.loads(before), json.loads(after)
    decision(stripped_old).clear()
    decision(stripped_new).clear()
    require(stripped_old == stripped_new, "a JSON field outside the decision object changed")
    prefix = len(_common_prefix(before, after))
    suffix = len(_common_prefix(before[::-1], after[::-1]))
    region_start = before.index(b'        "nonfinite_step_handling": {')
    region_end = before.index(b'        "seed_and_selection_controls":')
    require(prefix >= region_start and len(before) - suffix <= region_end,
            "bytes outside the training decision region changed")
    return {"preregistration_before_sha256": BEFORE, "preregistration_after_sha256": AFTER,
            "decision_path": POINTER, "changed_keys": changed,
            "changes": [{"key": k, "before": old_d.get(k, "ABSENT"), "after": new_d[k]} for k in changed],
            "unchanged_sibling_fields": sorted(k for k in old_d if k not in KEYS),
            "all_other_json_fields_equal": True, "line_ending": "CRLF",
            "crlf_lines_before": before.count(CRLF), "crlf_lines_after": after.count(CRLF),
            "common_prefix_bytes": prefix, "common_suffix_bytes": suffix}


def _common_prefix(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return a[:n]


def render(before):
    require(sha(before) == BEFORE, "preregistration baseline SHA differs")
    candidate = read(CANDIDATE)
    require(sha(candidate) == AFTER, "reviewed candidate SHA differs")
    return candidate


def approval_template():
    return {"schema": SCHEMA, "contract_id": CONTRACT, "decision": "DRAFT_NOT_AUTHORIZED", "test_only": False,
            "preregistration_before_sha256": BEFORE, "preregistration_after_sha256": AFTER,
            "candidate_sha256": AFTER, "decision_path": POINTER, "basis_review_sha256": BASIS_SHA,
            "delivery_review_response": None, "user_approved_at_utc": None, "user_write_approval_verbatim": None}


def verbatim(review_sha):
    return (f"I authorize one local write to aris-handoff/config/preregistration.json within {CONTRACT}, "
            f"from SHA-256 {BEFORE} to {AFTER}, using the reviewed candidate and write-package review "
            f"SHA-256 {review_sha}. Change only initialization, nonfinite_step_handling, updates_U and "
            f"validation under {POINTER}, and preserve CRLF. "
            "I confirm no other preregistration writer will run during this edit.")


_LEADING_NON_TEXT = re.compile(r"^[^A-Za-z一-鿿]*")
_LABEL_WITH_COLON = re.compile(r"(?:verdict|结论)\s*[:：]", re.IGNORECASE)


def is_verdict_declaration(line):
    """A line declares a verdict if either holds:

    1. after removing every leading non-letter character (digits, punctuation, Markdown heading,
       list, numbering, quote, emphasis and code markers, whitespace, BOM) it starts with
       'VERDICT' (any case) or '结论'; or
    2. anywhere in the line, 'verdict' or '结论' is followed by optional spaces and a colon
       (ASCII ':' or full-width '：'), e.g. 'Final verdict: BLOCK'.

    Ordinary prose that only mentions the word ('The verdict gate is fine.') is not a declaration.
    The rule errs towards counting; an extra counted line can only make the gate refuse.
    """
    rest = _LEADING_NON_TEXT.sub("", line)
    return (rest.upper().startswith("VERDICT") or rest.startswith("结论")
            or _LABEL_WITH_COLON.search(line) is not None)


def verdict_is_pass(review_raw):
    """True only if the review has exactly one verdict declaration and that line, with surrounding
    whitespace removed, is exactly 'VERDICT: PASS'. Every other form (conditional PASS, PASS split
    across lines, BLOCK, any decorated or Chinese second declaration) makes this False.
    """
    lines = review_raw.decode("utf-8-sig").splitlines()
    declarations = [line.strip() for line in lines if is_verdict_declaration(line)]
    return declarations == ["VERDICT: PASS"]


def verify_approval(path, expected_sha, live):
    raw = read(path)
    require(sha(raw) == expected_sha, "approval SHA differs")
    approval = json.loads(raw)
    fixed = approval_template()
    mutable = {"decision", "test_only", "delivery_review_response", "user_approved_at_utc",
               "user_write_approval_verbatim"}
    require(set(approval) == set(fixed) and all(approval[key] == fixed[key] for key in fixed.keys() - mutable)
            and raw == canonical(approval), "approval bindings differ")
    require(approval["decision"] == "AUTHORIZED" and approval["test_only"] is (not live),
            "separate write approval required")
    require(sha(read(BASIS_REVIEW)) == BASIS_SHA, "stabilization fix record SHA differs")
    review = approval["delivery_review_response"]
    require(set(review) == {"path", "sha256"}, "write-package review pin differs")
    review_path = Path(review["path"]).resolve(strict=True)
    if live:
        require(review_path == WRITE_REVIEW.resolve(), "write-package review path differs")
    review_raw = read(review_path)
    require(sha(review_raw) == review["sha256"], "pinned write-package review SHA differs")
    require(verdict_is_pass(review_raw), "pinned write-package review needs exactly one standalone 'VERDICT: PASS' line")
    approved_at = datetime.fromisoformat(approval["user_approved_at_utc"].replace("Z", "+00:00"))
    require(approved_at.tzinfo is not None and approved_at.utcoffset() == timezone.utc.utcoffset(None),
            "approval timestamp must be UTC")
    require(approval["user_write_approval_verbatim"] == verbatim(review["sha256"]),
            "exact user write approval text required")
    return approval


def apply(target, record, approval_path, approval_sha, *, live):
    if live:
        require(target == PREREG.resolve() and record == RECORD.resolve() and approval_path == APPROVAL.resolve(),
                "real write requires the exact target, record directory and approval path")
    else:
        require(target != PREREG.resolve() and target.is_relative_to((HERE / "test-evidence").resolve())
                and record.parent == target.parent, "test write requires a copy and sibling audit directory")
    approval = verify_approval(approval_path, approval_sha, live)
    lock = target.with_name(target.name + ".stabilization-write.lock")
    exclusive(lock, canonical({"pid": os.getpid()}))
    try:
        before = read(target)
        candidate = render(before)
        proof = verify(before, candidate)
        record.mkdir()
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        snapshot = record / f"preregistration_before_stabilization_{stamp}.json"
        pending = target.with_name(target.name + ".stabilization-write.pending")
        exclusive(snapshot, before)
        require(read(snapshot) == before, "snapshot bytes differ")
        check_path = record / "FIELD_CHECK.json"
        exclusive(check_path, canonical(proof))
        prepared = record / "AUDIT_PREPARED.json"
        exclusive(prepared, canonical({"status": "PREPARED", "test_only": not live, "target": str(target),
            "before_sha256": BEFORE, "expected_after_sha256": AFTER, "snapshot": str(snapshot),
            "snapshot_sha256": sha(read(snapshot)), "field_check_sha256": sha(read(check_path)),
            "tool_sha256": sha(read(Path(__file__))), "approval_path": str(approval_path),
            "approval_sha256": approval_sha, "approval": approval}))
        exclusive(pending, candidate)
        try:
            verify(before, read(pending))
            require(read(target) == before, "preregistration changed before atomic replace")
            os.replace(pending, target)
        except BaseException:
            if pending.exists():  # nothing was replaced; leave no stale pending file behind
                pending.unlink()
            raise
        proof = verify(read(snapshot), read(target))
        result = {"status": "APPLIED" if live else "APPLIED_TEST_COPY", "before_sha256": BEFORE,
                  "after_sha256": AFTER, "prepared_audit_sha256": sha(read(prepared)),
                  "field_check_sha256": sha(canonical(proof)), "verify_exit": 0}
        exclusive(record / "AUDIT_COMMITTED.json", canonical(result))
        return result
    finally:
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "verify", "apply", "test-copy"))
    for flag in ("baseline", "actual", "out", "target", "record", "approval"):
        parser.add_argument("--" + flag, type=Path)
    parser.add_argument("--approval-sha256")
    args = parser.parse_args()
    try:
        if args.mode in ("prepare", "verify"):
            before = read(args.baseline.resolve(strict=True))
            if args.mode == "prepare":
                candidate = render(before)
                result = verify(before, candidate)
                out = args.out.resolve()
                require(out.is_relative_to(HERE), "prepare requires a new package subdirectory")
                out.mkdir()
                exclusive(out / "PREREGISTRATION_CANDIDATE.json", candidate)
                exclusive(out / "FIELD_CHECK.json", canonical(result))
            else:
                result = verify(before, read(args.actual.resolve(strict=True)))
        else:
            result = apply(args.target.resolve(strict=True), args.record.resolve(),
                           args.approval.resolve(strict=True), args.approval_sha256, live=args.mode == "apply")
        sys.stdout.buffer.write(canonical(result))
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
