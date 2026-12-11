"""Open or close a numbered full-stat policy gate with raw-byte preservation."""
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
REVIEW_097_SHA256 = "a8cf410f5f6a5239c1f5095967fe4b9872514731ad1a395dd98b222c21bf1a51"
RUNNER_V2_SHA256 = "588531bff9d976e222a2a6fd418eea43d6948771782c7aa02eb32b85f244ac47"
REQUEST_V2_SHA256 = "a30363733918c50478b79153bfbf5205eaa0421c7e1053537bfb705b43e1686a"
SHA256 = re.compile(r"[0-9a-f]{64}")

DEFAULT_RECORD_ROOT = (
    Path(__file__).resolve().parents[4]
    / "runs"
    / "SF-OBS-BOUNDARY-20261026-v1"
    / "local_engineering_batch3"
    / "POST_REVIEW_091_SCALEOUT_PREPARATION_20261031"
)
RECORD_DIRECTORY_PREFIX = "FULL_STAT_EXECUTE_V2_ATTEMPT"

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
    "full_stat_attempt_number",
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


def validate_attempt_number(value, label):
    require(isinstance(value, int) and not isinstance(value, bool) and value > 0,
            label + " is not a positive integer")
    return value


def record_directory(record_root, attempt_number):
    return record_root / (RECORD_DIRECTORY_PREFIX + str(attempt_number))


def validate_record_directories(record_root, attempt_number):
    require(record_root.is_dir() and not record_root.is_symlink(),
            "record root is not a plain directory")
    previous = record_directory(record_root, attempt_number - 1)
    current = record_directory(record_root, attempt_number)
    require(previous.is_dir() and not previous.is_symlink(),
            "previous full-stat attempt directory is absent or not a plain directory")
    require(not current.exists() and not current.is_symlink(),
            "current full-stat attempt directory already exists")
    return previous, current


def validate_authorization_shape(target):
    present = {key for key in target if key.endswith("_authorized")}
    require(present == set(AUTHORIZATION_SWITCHES),
            "authorization switch set differs from the reviewed target")
    for key in AUTHORIZATION_SWITCHES:
        require(isinstance(target[key], bool), "authorization switch is not boolean: " + key)


def true_authorizations(target):
    return {key for key in AUTHORIZATION_SWITCHES if target[key] is True}


def preparation_copy(target):
    value = target.get("full_stat_v2_preparation")
    require(isinstance(value, dict), "full_stat_v2_preparation is not an object")
    require(isinstance(value.get("status"), str),
            "full_stat_v2_preparation.status is not a string")
    return dict(value)


def open_status(attempt_number):
    return "FULL_STAT_ATTEMPT%d_AUTHORIZED_GATE_OPEN_PENDING_SINGLE_EXECUTION" % attempt_number


def open_review_status(attempt_number):
    return "REVIEW_097_PASS_ATTEMPT%d_GATE_OPEN" % attempt_number


def open_preparation_status(attempt_number):
    return "ATTEMPT%d_AUTHORIZED_GATE_OPEN_PENDING_SINGLE_EXECUTION" % attempt_number


def closed_status(attempt_number):
    return ("FULL_STAT_ATTEMPT%d_GATE_CLOSED_RESULT_PENDING_EVIDENCE_"
            "INTERPRETATION_ALL_OPERATIONAL_SWITCHES_LOCKED") % attempt_number


def closed_review_status(attempt_number):
    return ("REVIEW_097_PASS_ATTEMPT%d_GATE_CLOSED_RESULT_PENDING_"
            "EVIDENCE_INTERPRETATION") % attempt_number


def closed_preparation_status(attempt_number):
    return ("ATTEMPT%d_GATE_CLOSED_RESULT_PENDING_EVIDENCE_"
            "INTERPRETATION") % attempt_number


def approval_key(attempt_number):
    return "full_stat_action3_attempt%d_user_approval_verbatim" % attempt_number


def validate_closed_target(target, attempt_number, record_root):
    validate_authorization_shape(target)
    require(not true_authorizations(target), "policy is not fully closed before open")
    require(target.get("execution_forbidden") is True,
            "execution_forbidden is not true before open")
    previous_number = attempt_number - 1
    require(target.get("full_stat_attempt_limit") == previous_number,
            "full_stat_attempt_limit is not n-1")
    require(target.get("full_stat_attempts_started") == previous_number,
            "full_stat_attempts_started is not n-1")
    require(target.get("full_stat_attempt_number") == previous_number,
            "full_stat_attempt_number is not n-1")
    require(attempt_number == target.get("full_stat_attempts_started") + 1,
            "approval attempt number is not full_stat_attempts_started + 1")
    require(approval_key(attempt_number) not in target,
            "numbered approval key already exists and would be overwritten")
    require(isinstance(target.get("status"), str), "status is not a string")
    require(isinstance(target.get("claude_cross_family_review_status"), str),
            "claude_cross_family_review_status is not a string")
    preparation_copy(target)
    return validate_record_directories(record_root, attempt_number)


def validate_open_target(target, attempt_number):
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
    require(target.get("review_097_response_sha256") == REVIEW_097_SHA256,
            "review 097 is not pinned")
    require(target.get("full_stat_attempt_limit") == attempt_number
            and target.get("full_stat_attempts_started") == attempt_number
            and target.get("full_stat_attempt_number") == attempt_number,
            "attempt counters do not all equal n")
    verbatim = target.get(approval_key(attempt_number))
    require(isinstance(verbatim, str) and verbatim.strip(),
            "numbered approval verbatim is absent or empty")
    require(target.get("status") == open_status(attempt_number),
            "open status text differs")
    require(target.get("claude_cross_family_review_status")
            == open_review_status(attempt_number), "open review status text differs")
    preparation = preparation_copy(target)
    require(preparation.get("status") == open_preparation_status(attempt_number),
            "open preparation status text differs")


def read_approval(path):
    value, raw = read_plain_json(path, "approval record")
    require(set(value) == set(APPROVAL_KEYS), "approval record keys differ")
    require(value.get("schema") == "skillformer_full_stat_numbered_user_approval_v3",
            "approval record schema differs")
    attempt_number = validate_attempt_number(
        value.get("full_stat_attempt_number"), "approval full_stat_attempt_number")
    verbatim = value.get("user_approval_verbatim")
    require(isinstance(verbatim, str) and verbatim.strip(), "user approval verbatim is empty")
    require(value.get("other_mainline_server_action_running_user_confirmed") is False,
            "other-mainline running confirmation is not false")
    minutes = value.get(
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")
    require(isinstance(minutes, int) and not isinstance(minutes, bool) and minutes >= 20,
            "other-mainline quiet window is below 20 minutes")
    return value, raw, attempt_number


def make_open_target(before_target, approval, attempt_number, record_root):
    validate_closed_target(before_target, attempt_number, record_root)
    after_target = dict(before_target)
    for key in OPEN_TRUE_SWITCHES:
        after_target[key] = True
    after_target["execution_forbidden"] = False
    after_target["approved_runner_sha256"] = RUNNER_V2_SHA256
    after_target["approved_request_document_sha256"] = REQUEST_V2_SHA256
    after_target["reviewed_request_document_sha256"] = REQUEST_V2_SHA256
    after_target["review_095_response_sha256"] = REVIEW_095_SHA256
    after_target["review_097_response_sha256"] = REVIEW_097_SHA256
    after_target[approval_key(attempt_number)] = approval["user_approval_verbatim"]
    after_target["other_mainline_server_action_running_user_confirmed"] = approval[
        "other_mainline_server_action_running_user_confirmed"]
    minutes = approval[
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]
    after_target[
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] = minutes
    after_target["other_mainline_next_action_at_least_20_minutes_user_confirmed"] = (
        minutes >= 20)
    after_target["full_stat_attempt_limit"] = attempt_number
    after_target["full_stat_attempts_started"] = attempt_number
    after_target["full_stat_attempt_number"] = attempt_number
    after_target["status"] = open_status(attempt_number)
    after_target["claude_cross_family_review_status"] = open_review_status(attempt_number)
    preparation = preparation_copy(after_target)
    preparation["status"] = open_preparation_status(attempt_number)
    after_target["full_stat_v2_preparation"] = preparation
    validate_open_target(after_target, attempt_number)
    return after_target


def read_open_audit(path, policy_path):
    value, raw = read_plain_json(path, "open audit")
    require(value.get("schema") == "skillformer_policy_keyed_gate_audit_v3"
            and value.get("mode") == "open", "open audit identity differs")
    require(value.get("target_entry") == POLICY_ENTRY, "open audit target differs")
    require(value.get("policy_path") == str(policy_path.resolve()),
            "open audit policy path differs")
    require(value.get("review_097_response_sha256") == REVIEW_097_SHA256,
            "open audit review 097 binding differs")
    expected = value.get("policy_sha256_after")
    require(isinstance(expected, str) and SHA256.fullmatch(expected) is not None,
            "open audit lacks a valid after SHA-256")
    attempt_number = validate_attempt_number(
        value.get("full_stat_attempt_number"), "open audit full_stat_attempt_number")
    record_root = value.get("record_root")
    require(isinstance(record_root, str) and record_root,
            "open audit record root is absent")
    return value, raw, attempt_number, Path(record_root)


def make_close_target(before_target, attempt_number):
    validate_open_target(before_target, attempt_number)
    after_target = dict(before_target)
    for key in OPEN_TRUE_SWITCHES:
        after_target[key] = False
    after_target["execution_forbidden"] = True
    after_target["status"] = closed_status(attempt_number)
    after_target["claude_cross_family_review_status"] = closed_review_status(attempt_number)
    preparation = preparation_copy(after_target)
    preparation["status"] = closed_preparation_status(attempt_number)
    after_target["full_stat_v2_preparation"] = preparation
    validate_authorization_shape(after_target)
    require(not true_authorizations(after_target),
            "an authorization switch remains true after close")
    require(after_target["execution_forbidden"] is True,
            "execution_forbidden is not true after close")
    require(after_target["status"] == closed_status(attempt_number),
            "closed status text differs")
    require(after_target["claude_cross_family_review_status"]
            == closed_review_status(attempt_number), "closed review status text differs")
    require(preparation["status"] == closed_preparation_status(attempt_number),
            "closed preparation status text differs")
    return after_target


def update_one_entry(policy_path, audit_path, mode, expected_before,
                     approval_path=None, open_audit_path=None, record_root=None):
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
        require(record_root is not None, "open mode requires a record root")
        approval, approval_raw, attempt_number = read_approval(approval_path)
        resolved_record_root = record_root.resolve()
        previous_record, current_record = validate_record_directories(
            resolved_record_root, attempt_number)
        after_target = make_open_target(
            before_target, approval, attempt_number, resolved_record_root)
    elif mode == "close":
        require(open_audit_path is not None and approval_path is None,
                "close mode requires open audit and forbids approval input")
        require(record_root is None, "close mode obtains record root from open audit")
        _, open_audit_raw, attempt_number, resolved_record_root = read_open_audit(
            open_audit_path, policy_path)
        previous_record = record_directory(resolved_record_root, attempt_number - 1)
        current_record = record_directory(resolved_record_root, attempt_number)
        after_target = make_close_target(before_target, attempt_number)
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

    pending = policy_path.with_name(policy_path.name + ".gate-v3-" + mode + ".pending")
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
        "schema": "skillformer_policy_keyed_gate_audit_v3",
        "mode": mode,
        "policy_path": str(policy_path.resolve()),
        "target_entry": POLICY_ENTRY,
        "updater_sha256": sha256_file(Path(__file__)),
        "policy_sha256_before": expected_before,
        "policy_sha256_after": sha256_bytes(written),
        "expected_before_sha256_source": (
            "explicit_open_argument" if mode == "open" else "open_audit_policy_sha256_after"),
        "review_095_response_sha256": REVIEW_095_SHA256,
        "review_097_response_sha256": REVIEW_097_SHA256,
        "full_stat_attempt_number": attempt_number,
        "record_root": str(resolved_record_root),
        "previous_record_directory": str(previous_record),
        "previous_record_directory_existed_before_open": (
            True if mode == "open" else None),
        "current_record_directory": str(current_record),
        "current_record_directory_absent_before_open": (
            True if mode == "open" else None),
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
        "status_after": reread[POLICY_ENTRY]["status"],
        "claude_cross_family_review_status_after": reread[POLICY_ENTRY][
            "claude_cross_family_review_status"],
        "full_stat_v2_preparation_status_after": reread[POLICY_ENTRY][
            "full_stat_v2_preparation"]["status"],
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
    parser.add_argument("--record-root", type=Path)
    return parser.parse_args(argv)


def run(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.mode == "open":
        require(args.expected_before_sha256 is not None,
                "open mode requires --expected-before-sha256")
        require(args.approval_json is not None and args.open_audit is None,
                "open mode requires approval JSON only")
        expected_before = args.expected_before_sha256
        record_root = args.record_root if args.record_root is not None else DEFAULT_RECORD_ROOT
    else:
        require(args.expected_before_sha256 is None,
                "close mode must obtain before SHA from the open audit")
        require(args.open_audit is not None and args.approval_json is None,
                "close mode requires open audit only")
        require(args.record_root is None,
                "close mode forbids --record-root")
        open_audit, _, _, _ = read_open_audit(args.open_audit, args.policy)
        expected_before = open_audit["policy_sha256_after"]
        record_root = None
    audit = update_one_entry(
        args.policy, args.audit, args.mode, expected_before,
        approval_path=args.approval_json, open_audit_path=args.open_audit,
        record_root=record_root)
    print(json.dumps({
        "mode": args.mode,
        "full_stat_attempt_number": audit["full_stat_attempt_number"],
        "policy_sha256_after": audit["policy_sha256_after"],
        "non_target_entries_equal": audit["non_target_entries_equal"],
        "true_authorization_switches_after": audit["true_authorization_switches_after"],
        "execution_forbidden_after": audit["execution_forbidden_after"],
        "status_after": audit["status_after"],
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
