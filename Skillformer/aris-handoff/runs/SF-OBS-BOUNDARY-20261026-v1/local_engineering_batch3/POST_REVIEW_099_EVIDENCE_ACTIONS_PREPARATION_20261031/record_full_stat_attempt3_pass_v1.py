"""Record review-099 acceptance in exactly one existing policy entry.

This is a one-purpose, raw-byte-preserving local updater.  It changes only
three keys in ``post_review_091_scaleout_preparation_20261031`` and refuses
unless the reviewed before-image and the fully locked authorization state are
present.  It performs no process launch or network operation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path


TARGET = "post_review_091_scaleout_preparation_20261031"
EXPECTED_BEFORE_SHA256 = "a4f0f8797bf70e51cfc6bfa92696b611d9ef94d1adfa8582bfcb243235dd670b"
REVIEW_099_SHA256 = "12196dc4e0511dab40b3b1b7be3b4198a37ef6cc6028674377f5735c3c466e98"
OLD_STATUS = (
    "FULL_STAT_ATTEMPT3_GATE_CLOSED_RESULT_PENDING_EVIDENCE_"
    "INTERPRETATION_ALL_OPERATIONAL_SWITCHES_LOCKED"
)
NEW_STATUS = "FULL_STAT_ATTEMPT3_ENGINEERING_ACCEPTED_ALL_OPERATIONAL_SWITCHES_LOCKED"
OLD_FULL_STAT_STATUS = "FAILED_CLOSED_AT_SERVER_PREFLIGHT_NO_STAT_TOOL_EXECUTION"
NEW_FULL_STAT_STATUS = "PASS_ATTEMPT3_REQUEST_V2_SECTION6_ACCEPTED"
SHA256 = re.compile(r"[0-9a-f]{64}")


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def find_top_level_value_span(text, wanted):
    decoder = json.JSONDecoder()
    position = 0
    while position < len(text) and text[position].isspace():
        position += 1
    require(position < len(text) and text[position] == "{", "policy root is not an object")
    position += 1
    found = None
    while True:
        while position < len(text) and (text[position].isspace() or text[position] == ","):
            position += 1
        if position < len(text) and text[position] == "}":
            break
        key, key_end = decoder.raw_decode(text, position)
        require(isinstance(key, str), "top-level key is not a string")
        position = key_end
        while position < len(text) and text[position].isspace():
            position += 1
        require(position < len(text) and text[position] == ":", "top-level key lacks colon")
        position += 1
        while position < len(text) and text[position].isspace():
            position += 1
        start = position
        _, end = decoder.raw_decode(text, start)
        if key == wanted:
            require(found is None, "target occurs more than once")
            found = (start, end)
        position = end
    require(found is not None, "target is absent")
    return found


def aggregate_other_entries(value):
    rows = [[key, sha256_bytes(canonical(item))]
            for key, item in value.items() if key != TARGET]
    return sha256_bytes(canonical(rows))


def authorization_switches(target):
    return {key: value for key, value in target.items() if key.endswith("_authorized")}


def run(policy_path, audit_path):
    require(policy_path.is_file() and not policy_path.is_symlink(), "policy is not a plain file")
    require(not audit_path.exists() and not audit_path.is_symlink(), "audit path already exists")
    raw_before = policy_path.read_bytes()
    require(sha256_bytes(raw_before) == EXPECTED_BEFORE_SHA256, "policy before SHA-256 differs")
    text_before = raw_before.decode("utf-8")
    before = json.loads(text_before)
    require(isinstance(before, dict) and len(before) == 46, "policy top-level shape differs")
    require(isinstance(before.get(TARGET), dict), "target entry is absent")
    before_target = before[TARGET]
    require(before_target.get("status") == OLD_STATUS, "old status differs")
    require(before_target.get("full_stat_status") == OLD_FULL_STAT_STATUS,
            "old full-stat status differs")
    require("review_099_response_sha256" not in before_target,
            "review 099 was already recorded")
    switches = authorization_switches(before_target)
    require(len(switches) == 19 and all(value is False for value in switches.values()),
            "all 19 authorization switches are not false")
    require(before_target.get("execution_forbidden") is True,
            "execution_forbidden is not true")

    after_target = dict(before_target)
    after_target["full_stat_status"] = NEW_FULL_STAT_STATUS
    after_target["status"] = NEW_STATUS
    after_target["review_099_response_sha256"] = REVIEW_099_SHA256

    start, end = find_top_level_value_span(text_before, TARGET)
    newline = "\r\n" if "\r\n" in text_before else "\n"
    replacement = json.dumps(after_target, ensure_ascii=False, allow_nan=False, indent=2)
    replacement = replacement.replace("\n", newline + "  ")
    text_after = text_before[:start] + replacement + text_before[end:]
    raw_after = text_after.encode("utf-8")
    after = json.loads(text_after)

    require(list(before) == list(after), "top-level key order changed")
    changed_other = [key for key in before if key != TARGET and before[key] != after[key]]
    require(not changed_other, "non-target entries changed")
    before_other = aggregate_other_entries(before)
    after_other = aggregate_other_entries(after)
    require(before_other == after_other, "non-target aggregate differs")
    prefix = text_before[:start].encode("utf-8")
    suffix = text_before[end:].encode("utf-8")
    replacement_bytes = replacement.encode("utf-8")
    require(raw_after[:len(prefix)] == prefix, "raw prefix changed")
    require(raw_after[len(prefix) + len(replacement_bytes):] == suffix, "raw suffix changed")
    require(authorization_switches(after_target) == switches, "authorization switches changed")
    require(after_target["execution_forbidden"] is True, "execution lock changed")

    pending = policy_path.with_name(policy_path.name + ".review099-pass.pending")
    require(not pending.exists() and not pending.is_symlink(), "pending path already exists")
    pending.write_bytes(raw_after)
    os.replace(str(pending), str(policy_path))
    written = policy_path.read_bytes()
    require(written == raw_after, "written policy differs")

    changed_keys = sorted(key for key in set(before_target) | set(after_target)
                          if before_target.get(key) != after_target.get(key))
    require(changed_keys == ["full_stat_status", "review_099_response_sha256", "status"],
            "changed target keys differ")
    audit = {
        "schema": "skillformer_full_stat_attempt3_pass_policy_audit_v1",
        "policy_path": str(policy_path.resolve()),
        "target_entry": TARGET,
        "updater_sha256": sha256_bytes(Path(__file__).read_bytes()),
        "review_099_response_sha256": REVIEW_099_SHA256,
        "policy_sha256_before": EXPECTED_BEFORE_SHA256,
        "policy_sha256_after": sha256_bytes(written),
        "top_level_entries_before": 46,
        "top_level_entries_after": 46,
        "other_entry_count": 45,
        "other_45_entries_equal": True,
        "other_entries_aggregate_sha256_before": before_other,
        "other_entries_aggregate_sha256_after": after_other,
        "raw_bytes_before_target_value_unchanged": True,
        "raw_bytes_after_target_value_unchanged": True,
        "changed_target_keys": changed_keys,
        "authorization_switches_unchanged": True,
        "true_authorization_switches_after": [],
        "execution_forbidden_after": True,
        "server_connection_performed": False,
        "process_started": False,
        "self_review_performed": False,
    }
    with open(audit_path, "xb") as handle:
        handle.write((json.dumps(audit, ensure_ascii=False, sort_keys=True,
                                 indent=2, allow_nan=False) + "\n").encode("utf-8"))
    return audit


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--audit", type=Path, required=True)
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    try:
        audit = run(args.policy, args.audit)
        print(json.dumps(audit, sort_keys=True))
        return 0
    except (Refused, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
