"""Open or close the full-stat v2 policy gate with one-entry raw preservation."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path


POLICY_ENTRY = "post_review_091_scaleout_preparation_20261031"
REVIEW_095_SHA256 = "141ab79329c0343a07c8c86ef6c5fd32ae59639451745cd378de95f30f6917a4"
RUNNER_V2_SHA256 = "588531bff9d976e222a2a6fd418eea43d6948771782c7aa02eb32b85f244ac47"
REQUEST_V2_SHA256 = "a30363733918c50478b79153bfbf5205eaa0421c7e1053537bfb705b43e1686a"
SHA256 = re.compile(r"[0-9a-f]{64}")

OPEN_TRUE_SWITCHES = frozenset({
    "runner_action_execution_authorized",
    "server_connection_authorized",
    "full_stat_execution_authorized",
    "metadata_identity_read_authorized",
})

AUTHORIZATION_SWITCHES = frozenset({
    "server_connection_authorized",
    "server_write_authorized",
    "runner_action_execution_authorized",
    "tools_upload_authorized",
    "stat_request_upload_authorized",
    "full_stat_execution_authorized",
    "metadata_identity_read_authorized",
    "real_data_content_read_authorized",
    "map_content_read_authorized",
    "real_data_read_authorized",
    "mini_read_authorized",
    "installation_authorized",
    "gpu_authorized",
    "formal_extraction_authorized",
    "loader_execution_authorized",
    "numeric_array_read_authorized",
    "model_execution_authorized",
    "scientific_analysis_authorized",
    "self_review_authorized",
})

APPROVAL_KEYS = frozenset({
    "schema",
    "user_approval_verbatim",
    "other_mainline_server_action_running_user_confirmed",
    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed",
})


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def sha256_file(path):
    return sha256_bytes(path.read_bytes())


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def aggregate_other_entries(value, target):
    rows = []
    for key, item in value.items():
        if key != target:
            rows.append([key, sha256_bytes(canonical(item))])
    return sha256_bytes(canonical(rows))


def read_plain_json(path, label):
    require(path.is_file() and not path.is_symlink(), label + " is not a plain file")
    raw = path.read_bytes()
    value = json.loads(raw.decode("utf-8"))
    require(isinstance(value, dict), label + " root is not an object")
    return value, raw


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
        require(isinstance(key, str), "top-level policy key is not a string")
        position = key_end
        while position < len(text) and text[position].isspace():
            position += 1
        require(position < len(text) and text[position] == ":",
                "top-level policy key lacks colon")
        position += 1
        while position < len(text) and text[position].isspace():
            position += 1
        value_start = position
        _, value_end = decoder.raw_decode(text, value_start)
        if key == wanted:
            require(found is None, "target policy key occurs more than once")
            found = (value_start, value_end)
        position = value_end
    require(found is not None, "target policy key is absent")
    return found


def render_nested_object(value, newline):
    rendered = json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2)
    return rendered.replace("\n", newline + "  ")


def validate_authorization_shape(target):
    present = {key for key in target if key.endswith("_authorized")}
    require(present == set(AUTHORIZATION_SWITCHES),
            "authorization switch set differs from the reviewed target")
    for key in AUTHORIZATION_SWITCHES:
        require(isinstance(target[key], bool), "authorization switch is not boolean: " + key)


def true_authorizations(target):
    return {key for key in AUTHORIZATION_SWITCHES if target[key] is True}


def validate_closed_target(target):
    validate_authorization_shape(target)
    require(not true_authorizations(target), "policy is not fully closed before open")
    require(target.get("execution_forbidden") is True,
            "execution_forbidden is not true before open")
    attempt = target.get("full_stat_attempt_number")
    require(isinstance(attempt, int) and not isinstance(attempt, bool) and attempt == 2,
            "full_stat_attempt_number is not the reviewed value 2")
    require(target.get("full_stat_attempt_limit") == 1
            and target.get("full_stat_attempts_started") == 1,
            "attempt counters do not describe the completed first attempt")


def validate_open_target(target):
    validate_authorization_shape(target)
    require(true_authorizations(target) == set(OPEN_TRUE_SWITCHES),
            "open policy does not have exactly the four reviewed true switches")
    require(target.get("execution_forbidden") is False,
            "execution_forbidden is not false while open")
    require(target.get("approved_runner_sha256") == RUNNER_V2_SHA256,
            "approved runner does not bind v2")
    require(target.get("approved_request_document_sha256") == REQUEST_V2_SHA256
            and target.get("reviewed_request_document_sha256") == REQUEST_V2_SHA256,
            "approved/reviewed request does not bind request v2")
    require(target.get("review_095_response_sha256") == REVIEW_095_SHA256,
            "review 095 is not pinned")
    require(target.get("full_stat_attempt_limit") == 2
            and target.get("full_stat_attempts_started") == 2
            and target.get("full_stat_attempt_number") == 2,
            "second-attempt counters differ")


def read_approval(path):
    value, raw = read_plain_json(path, "approval record")
    require(set(value) == set(APPROVAL_KEYS), "approval record keys differ")
    require(value.get("schema") == "skillformer_full_stat_attempt2_user_approval_v1",
            "approval record schema differs")
    verbatim = value.get("user_approval_verbatim")
    require(isinstance(verbatim, str) and verbatim.strip(), "user approval verbatim is empty")
    require(value.get("other_mainline_server_action_running_user_confirmed") is False,
            "other-mainline running confirmation is not false")
    minutes = value.get(
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")
    require(isinstance(minutes, int) and not isinstance(minutes, bool) and minutes >= 20,
            "other-mainline quiet window is below 20 minutes")
    return value, raw


def make_open_target(before_target, approval):
    validate_closed_target(before_target)
    after_target = dict(before_target)
    for key in OPEN_TRUE_SWITCHES:
        after_target[key] = True
    after_target["execution_forbidden"] = False
    after_target["approved_runner_sha256"] = RUNNER_V2_SHA256
    after_target["approved_request_document_sha256"] = REQUEST_V2_SHA256
    after_target["reviewed_request_document_sha256"] = REQUEST_V2_SHA256
    after_target["review_095_response_sha256"] = REVIEW_095_SHA256
    after_target["full_stat_action3_attempt2_user_approval_verbatim"] = approval[
        "user_approval_verbatim"]
    after_target["other_mainline_server_action_running_user_confirmed"] = approval[
        "other_mainline_server_action_running_user_confirmed"]
    minutes = approval[
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]
    after_target[
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] = minutes
    after_target["other_mainline_next_action_at_least_20_minutes_user_confirmed"] = (
        minutes >= 20)
    after_target["full_stat_attempt_limit"] = 2
    after_target["full_stat_attempts_started"] = 2
    require(after_target.get("full_stat_attempt_number") == 2,
            "full_stat_attempt_number changed while opening")
    validate_open_target(after_target)
    return after_target


def read_open_audit(path, policy_path):
    value, raw = read_plain_json(path, "open audit")
    require(value.get("schema") == "skillformer_policy_keyed_gate_audit_v2"
            and value.get("mode") == "open", "open audit identity differs")
    require(value.get("target_entry") == POLICY_ENTRY, "open audit target differs")
    require(value.get("policy_path") == str(policy_path.resolve()),
            "open audit policy path differs")
    expected = value.get("policy_sha256_after")
    require(isinstance(expected, str) and SHA256.fullmatch(expected) is not None,
            "open audit lacks a valid after SHA-256")
    return value, raw


def make_close_target(before_target):
    validate_open_target(before_target)
    after_target = dict(before_target)
    for key in OPEN_TRUE_SWITCHES:
        after_target[key] = False
    after_target["execution_forbidden"] = True
    validate_authorization_shape(after_target)
    require(not true_authorizations(after_target),
            "an authorization switch remains true after close")
    require(after_target["execution_forbidden"] is True,
            "execution_forbidden is not true after close")
    return after_target


def update_one_entry(policy_path, audit_path, mode, expected_before,
                     approval_path=None, open_audit_path=None):
    require(not audit_path.exists() and not audit_path.is_symlink(),
            "audit output already exists")
    require(isinstance(expected_before, str) and SHA256.fullmatch(expected_before) is not None,
            "expected before SHA-256 is invalid")
    require(policy_path.is_file() and not policy_path.is_symlink(),
            "policy is not a plain file")
    raw_before = policy_path.read_bytes()
    require(sha256_bytes(raw_before) == expected_before, "policy before SHA-256 differs")
    text_before = raw_before.decode("utf-8")
    before = json.loads(text_before)
    require(isinstance(before, dict), "policy root is not an object")
    require(POLICY_ENTRY in before and isinstance(before[POLICY_ENTRY], dict),
            "target policy entry is unavailable")
    before_target = before[POLICY_ENTRY]

    approval_raw = None
    open_audit_raw = None
    if mode == "open":
        require(approval_path is not None and open_audit_path is None,
                "open mode requires approval and forbids open-audit input")
        approval, approval_raw = read_approval(approval_path)
        after_target = make_open_target(before_target, approval)
    elif mode == "close":
        require(open_audit_path is not None and approval_path is None,
                "close mode requires open audit and forbids approval input")
        _, open_audit_raw = read_open_audit(open_audit_path, policy_path)
        after_target = make_close_target(before_target)
    else:
        raise Refused("unknown mode")

    start, end = find_top_level_value_span(text_before, POLICY_ENTRY)
    newline = "\r\n" if "\r\n" in text_before else "\n"
    replacement = render_nested_object(after_target, newline)
    text_after = text_before[:start] + replacement + text_before[end:]
    raw_after = text_after.encode("utf-8")
    after = json.loads(text_after)

    require(list(before) == list(after), "top-level policy key order changed")
    for key in before:
        if key != POLICY_ENTRY:
            require(before[key] == after[key], "non-target policy entry changed: " + key)
    before_other = aggregate_other_entries(before, POLICY_ENTRY)
    after_other = aggregate_other_entries(after, POLICY_ENTRY)
    require(before_other == after_other, "non-target canonical aggregate differs")
    prefix_bytes = text_before[:start].encode("utf-8")
    suffix_bytes = text_before[end:].encode("utf-8")
    replacement_bytes = replacement.encode("utf-8")
    require(raw_after[:len(prefix_bytes)] == prefix_bytes,
            "bytes before target value changed")
    require(raw_after[len(prefix_bytes) + len(replacement_bytes):] == suffix_bytes,
            "bytes after target value changed")

    pending = policy_path.with_name(policy_path.name + ".gate-v2-" + mode + ".pending")
    require(not pending.exists() and not pending.is_symlink(), "policy pending path exists")
    pending.write_bytes(raw_after)
    os.replace(str(pending), str(policy_path))
    written = policy_path.read_bytes()
    require(written == raw_after, "policy writeback differs from validated candidate")
    reread = json.loads(written.decode("utf-8"))
    for key in before:
        if key != POLICY_ENTRY:
            require(before[key] == reread[key],
                    "non-target entry differs after writeback: " + key)

    changed_keys = sorted(
        key for key in set(before_target) | set(after_target)
        if before_target.get(key) != after_target.get(key)
    )
    audit = {
        "schema": "skillformer_policy_keyed_gate_audit_v2",
        "mode": mode,
        "policy_path": str(policy_path.resolve()),
        "target_entry": POLICY_ENTRY,
        "updater_sha256": sha256_file(Path(__file__)),
        "policy_sha256_before": expected_before,
        "policy_sha256_after": sha256_bytes(written),
        "expected_before_sha256_source": (
            "explicit_open_argument" if mode == "open" else "open_audit_policy_sha256_after"),
        "review_095_response_sha256": REVIEW_095_SHA256,
        "top_level_key_order_unchanged": True,
        "non_target_entry_count": len(before) - 1,
        "non_target_entries_equal": True,
        "non_target_canonical_aggregate_sha256_before": before_other,
        "non_target_canonical_aggregate_sha256_after": after_other,
        "raw_prefix_before_target_unchanged": True,
        "raw_suffix_after_target_unchanged": True,
        "changed_target_keys": changed_keys,
        "true_authorization_switches_after": sorted(true_authorizations(reread[POLICY_ENTRY])),
        "execution_forbidden_after": reread[POLICY_ENTRY]["execution_forbidden"],
        "approval_record_sha256": (
            sha256_bytes(approval_raw) if approval_raw is not None else None),
        "open_audit_sha256": (
            sha256_bytes(open_audit_raw) if open_audit_raw is not None else None),
        "server_connection_performed": False,
        "self_review_performed": False,
    }
    encoded_audit = (json.dumps(audit, ensure_ascii=False, sort_keys=True,
                                indent=2, allow_nan=False) + "\n").encode("utf-8")
    with open(audit_path, "xb") as handle:
        handle.write(encoded_audit)
    return audit


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("open", "close"), required=True)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--audit", type=Path, required=True)
    parser.add_argument("--expected-before-sha256")
    parser.add_argument("--approval-json", type=Path)
    parser.add_argument("--open-audit", type=Path)
    return parser.parse_args(argv)


def run(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.mode == "open":
        require(args.expected_before_sha256 is not None,
                "open mode requires --expected-before-sha256")
        require(args.approval_json is not None and args.open_audit is None,
                "open mode requires approval JSON only")
        expected_before = args.expected_before_sha256
    else:
        require(args.expected_before_sha256 is None,
                "close mode must obtain before SHA from the open audit")
        require(args.open_audit is not None and args.approval_json is None,
                "close mode requires open audit only")
        open_audit, _ = read_open_audit(args.open_audit, args.policy)
        expected_before = open_audit["policy_sha256_after"]
    audit = update_one_entry(
        args.policy, args.audit, args.mode, expected_before,
        approval_path=args.approval_json, open_audit_path=args.open_audit)
    print(json.dumps({
        "mode": args.mode,
        "policy_sha256_after": audit["policy_sha256_after"],
        "non_target_entries_equal": audit["non_target_entries_equal"],
        "true_authorization_switches_after": audit["true_authorization_switches_after"],
        "execution_forbidden_after": audit["execution_forbidden_after"],
    }, sort_keys=True))
    return 0


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
