"""Apply the reviewed historical replay occupancy edit, exclusively and locally."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_raw_replay_cleanup_reconcile_v1 as preview
from a4_action_wire_v3 import canonical, digest, now, require

c = preview.c
CLEANUP_REVIEW = preview.attempt2.pin(HERE / "CLAUDE_CLEANUP_SCAN_REVIEW_V1.md",
                                    "a9573c810a6e75eb39931c3f24273c1df565c99390db6f29d098463d3f06981d")
DELIVERY_REVIEW = HERE / "CLAUDE_NONFINITE_ALIGN_REVIEW_V1.md"
LIVE_RECORDS = HERE / "OCCUPANCY_RECONCILE_APPLY_V1"
SCHEMA = "skillformer_replay_cleanup_apply_approval_v1"


def approved_verbatim(before_sha, review_sha):
    return (
        f"I approve the one local occupancy reconciliation for {preview.TARGET} under policy SHA-256 "
        f"{before_sha}, cleanup review SHA-256 {CLEANUP_REVIEW['sha256']}, and delivery review "
        f"SHA-256 {review_sha}. Change only remote_occupancy to RELEASED and add "
        f"{preview.FIELD}. Keep {c.HOLD}. I confirm no other execution_policy.json writer "
        "will run during this edit."
    )


def check_approval(approval_pin, expected_sha, live):
    approval = c.json_pin(approval_pin)
    c.exact(approval, {"schema", "decision", "test_only", "target", "policy_sha256", "cleanup_review",
                       "delivery_review", "user_approval_verbatim"}, "reconcile approval")
    require(approval["schema"] == SCHEMA and approval["decision"] == "AUTHORIZED"
            and approval["test_only"] is (not live) and approval["target"] == preview.TARGET
            and approval["policy_sha256"] == expected_sha and approval["cleanup_review"] == CLEANUP_REVIEW,
            "reconcile approval identity differs")
    c.read_pin(CLEANUP_REVIEW)
    review = approval["delivery_review"]
    if live:
        require(Path(review["path"]).resolve() == DELIVERY_REVIEW.resolve(), "delivery review path differs")
    text = c.read_pin(review).decode("utf-8")
    require(re.search(r"(?im)^\s*#*\s*\**(?:结论|Verdict)\s*[:：]\s*\**PASS\b", text),
            "delivery review lacks an explicit PASS verdict")
    require(approval["user_approval_verbatim"] == approved_verbatim(expected_sha, review["sha256"]),
            "exact separate user approval is required")
    return approval


def write_exclusive(path, data):
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def checked_change(writer, before, after, proof):
    first, second = (raw.decode("utf-8") for raw in (before, after))
    a, _ = writer.find_value_span(first, preview.TARGET)
    b, _ = writer.find_value_span(second, preview.TARGET)
    require(a and b and first[:a[0]] == second[:b[0]] and first[a[1]:] == second[b[1]:],
            "bytes outside the target policy row changed")
    old, new = (json.loads(raw)[preview.TARGET] for raw in (before, after))
    require(old["remote_occupancy"] == "LAUNCHED" and preview.FIELD not in old
            and new == dict(old, remote_occupancy="RELEASED", **{preview.FIELD: proof})
            and preview.attempt2.locked(old) and preview.attempt2.locked(new)
            and new["hold_released_by_gate"] is False and new["active_action"] is None,
            "reconcile changes exceed the two allowed fields or the full lock differs")


def apply(policy_path, record_dir, expected_sha, approval_pin, *, live):
    policy_path, record_dir = policy_path.resolve(strict=True), record_dir.resolve()
    if live:
        require(policy_path == c.LIVE_POLICY.resolve() and record_dir == LIVE_RECORDS.resolve(),
                "live policy or exclusive record path differs")
    else:
        test_root = (HERE / "test-evidence").resolve()
        require(policy_path != c.LIVE_POLICY.resolve() and policy_path.is_relative_to(test_root)
                and record_dir.parent == policy_path.parent, "test mode requires a policy copy under test-evidence")
    approval = check_approval(approval_pin, expected_sha, live)
    lock = policy_path.with_name(policy_path.name + ".raw-replay-cleanup-apply.lock")
    write_exclusive(lock, canonical({"pid": os.getpid(), "started_at": now().isoformat()}))
    try:
        before = c.read_file(policy_path, 16 << 20)
        require(digest(before) == expected_sha, "current policy SHA differs")
        policy = json.loads(before)
        proof = preview.verify_registered(policy)
        writer = c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA,
                              "_replay_cleanup_exact_span")
        text = before.decode("utf-8")
        (start, end), _ = writer.find_value_span(text, preview.TARGET)
        newline = "\r\n" if "\r\n" in text else "\n"
        row = dict(policy[preview.TARGET], remote_occupancy="RELEASED", **{preview.FIELD: proof})
        after = (text[:start] + writer.render(row, newline) + text[end:]).encode("utf-8")
        checked_change(writer, before, after, proof)

        record_dir.mkdir(exist_ok=False)
        snapshot = record_dir / "POLICY_BEFORE.json"
        pending = policy_path.with_name(policy_path.name + ".raw-replay-cleanup-apply.pending")
        write_exclusive(snapshot, before)
        require(snapshot.read_bytes() == before, "exclusive snapshot verification differs")
        audit = {"schema": "skillformer_replay_cleanup_apply_audit_v1", "test_only": not live,
                 "target": preview.TARGET, "policy_path": str(policy_path), "before_sha256": expected_sha,
                 "after_sha256": digest(after), "snapshot": str(snapshot), "snapshot_sha256": digest(before),
                 "approval": approval_pin, "user_approval_verbatim": approval["user_approval_verbatim"],
                 "cleanup_review": CLEANUP_REVIEW, "delivery_review": approval["delivery_review"],
                 "reconcile_tool_sha256": c.sha(Path(__file__)), "proof": proof,
                 "hold_released": False, "server_contacted": False}
        audit_path = record_dir / "AUDIT_PREPARED.json"
        write_exclusive(audit_path, canonical(audit))
        write_exclusive(pending, after)
        require(policy_path.read_bytes() == before, "policy changed before atomic replace")
        os.replace(pending, policy_path)
        actual = policy_path.read_bytes()
        require(actual == after, "policy writeback differs")
        checked_change(writer, snapshot.read_bytes(), actual, proof)
        result = {"status": "APPLIED_TEST_COPY" if not live else "APPLIED",
                  "prepared_audit_sha256": c.sha(audit_path), "policy_after_sha256": digest(actual),
                  "changes": ["remote_occupancy", preview.FIELD], "full_lock": True,
                  "bytes_outside_target_row_equal": True, "hold_released": False}
        write_exclusive(record_dir / "AUDIT_COMMITTED.json", canonical(result))
        return result
    finally:
        lock.unlink()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("apply", "test-copy"))
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--before-sha256", required=True)
    parser.add_argument("--approval", type=Path, required=True)
    parser.add_argument("--approval-sha256", required=True)
    parser.add_argument("--record-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        approval_pin = preview.attempt2.pin(args.approval, args.approval_sha256)
        result = apply(args.policy, args.record_dir, args.before_sha256, approval_pin, live=args.mode == "apply")
        sys.stdout.buffer.write(canonical(result))
        return 0
    except (OSError, ValueError, TypeError, IndexError, KeyError) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
