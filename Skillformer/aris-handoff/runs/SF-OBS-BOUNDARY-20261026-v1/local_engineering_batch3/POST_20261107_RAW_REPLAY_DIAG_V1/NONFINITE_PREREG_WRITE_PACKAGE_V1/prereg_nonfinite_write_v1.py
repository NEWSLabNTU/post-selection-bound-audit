"""Prepare, verify, or separately authorize the exact contract-v1 preregistration edit."""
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
PATCH = HERE.parent / "NONFINITE_ALIGN_PREREG_DIFF_DRAFT_V1.patch"
BASIS_REVIEW = HERE.parent / "CLAUDE_NONFINITE_ALIGN_REVIEW_V1.md"
WRITE_REVIEW = HERE / "CLAUDE_NONFINITE_PREREG_WRITE_PACKAGE_REVIEW_V1.md"
APPROVAL = HERE / "USER_NONFINITE_PREREG_WRITE_APPROVAL_V1.json"
RECORD = HERE / "WRITE_RECORD_V1"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SCHEMA = "skillformer_nonfinite_preregistration_write_approval_v1"
BEFORE = "d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809"
AFTER = "b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6"
PATCH_SHA = "3714a3f82b02f5629ae1a628f785f5e1c6cd14148d2f9e8a72c9a0a00dbe9e0e"
BASIS_SHA = "892379917fe5c5aea96688a6a3e6b6726bbede71cbb6baf5faf88749bd7bdeb9"
PARTS = ("unresolved", "training_updates_optimizer_scheduler_precision", "decision")
KEY = "nonfinite_step_handling"
POINTER = "/" + "/".join((*PARTS, KEY))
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
    expected, offset, inserted = render(before)
    require(after == expected and sha(after) == AFTER, "candidate/writeback bytes or SHA differ")
    remainder = after.replace(CRLF, b"")
    require(b"\r" not in remainder and b"\n" not in remainder, "candidate has a non-CRLF line ending")
    old, new = (json.loads(raw) for raw in (before, after))
    require(KEY not in decision(old), "nonfinite rule is already registered")
    fields = decision(new).pop(KEY)
    require(old == new, "a JSON field outside the insertion changed")
    end = offset + len(inserted)
    require(before[:offset] == after[:offset] and before[offset:] == after[end:],
            "bytes outside the insertion changed")
    return {"preregistration_before_sha256": BEFORE, "preregistration_after_sha256": AFTER,
            "change": {"operation": "add", "path": POINTER, "before": "ABSENT", "after": fields},
            "added_fields": [{"path": f"{POINTER}/{key}", "before": "ABSENT", "after": value}
                             for key, value in fields.items()],
            "unchanged_sibling_fields": list(decision(old)), "all_other_json_fields_equal": True,
            "insertion_byte_span": [offset, end], "insertion_bytes": len(inserted),
            "prefix_sha256": sha(before[:offset]), "suffix_sha256": sha(before[offset:]),
            "outside_insertion_bytes_equal": True, "line_ending": "CRLF",
            "crlf_lines_before": before.count(CRLF), "crlf_lines_after": after.count(CRLF)}


def render(before):
    require(sha(before) == BEFORE, "preregistration baseline SHA differs")
    patch = read(PATCH)
    require(sha(patch) == PATCH_SHA, "reviewed patch SHA differs")
    lines = [line[1:] for line in patch.split(b"\n") if line.startswith(b"+") and not line.startswith(b"+++ ")]
    anchor = b'        "gradient_clip": 5.0,' + CRLF
    context = anchor + b'        "precision": "fp32",' + CRLF
    require(before.count(context) == 1 and len(lines) == 9, "reviewed insertion context differs")
    offset = before.index(context) + len(anchor)
    inserted = CRLF.join(lines) + CRLF
    result = before[:offset] + inserted + before[offset:]
    require(sha(result) == AFTER, "candidate SHA differs")
    return result, offset, inserted


def approval_template():
    return {"schema": SCHEMA, "contract_id": CONTRACT, "decision": "DRAFT_NOT_AUTHORIZED", "test_only": False,
            "preregistration_before_sha256": BEFORE, "preregistration_after_sha256": AFTER,
            "patch_sha256": PATCH_SHA, "entry_path": POINTER, "basis_review_sha256": BASIS_SHA,
            "delivery_review_response": None, "user_approved_at_utc": None, "user_write_approval_verbatim": None}


def verbatim(review_sha):
    return (f"I authorize one local write to aris-handoff/config/preregistration.json within {CONTRACT}, "
            f"from SHA-256 {BEFORE} to {AFTER}, using patch SHA-256 {PATCH_SHA} and write-package review "
            f"SHA-256 {review_sha}. Insert only {POINTER} and preserve CRLF. "
            "I confirm no other preregistration writer will run during this edit.")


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
    require(sha(read(BASIS_REVIEW)) == BASIS_SHA, "nonfinite rule review SHA differs")
    review = approval["delivery_review_response"]
    require(set(review) == {"path", "sha256"}, "write-package review pin differs")
    review_path = Path(review["path"]).resolve(strict=True)
    if live:
        require(review_path == WRITE_REVIEW.resolve(), "write-package review path differs")
    review_raw = read(review_path)
    require(sha(review_raw) == review["sha256"] and
            re.search(r"(?im)^\s*#*\s*\**(?:Verdict|结论)\s*[:：]\s*\**PASS\b", review_raw.decode("utf-8")),
            "pinned write-package PASS required")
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
    lock = target.with_name(target.name + ".nonfinite-write.lock")
    exclusive(lock, canonical({"pid": os.getpid()}))
    try:
        before = read(target)
        candidate, _, _ = render(before)
        proof = verify(before, candidate)
        record.mkdir()
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        snapshot = record / f"preregistration_before_nonfinite_{stamp}.json"
        pending = target.with_name(target.name + ".nonfinite-write.pending")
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
        verify(before, read(pending))
        require(read(target) == before, "preregistration changed before atomic replace")
        os.replace(pending, target)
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
                candidate, _, _ = render(before)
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
