"""Open or close one hard-coded post-review-099 evidence-action gate.

Approval records select an action (and, where applicable, one city); they can
never supply authorization-switch names.  The allowed switch set is compiled
into this tool.  A close without process launch rolls the counter back and
records ``not run``, so the same numbered attempt may be opened later.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path


POLICY_ENTRY = "post_review_099_scaleout_evidence_actions_20261031"
REVIEW_099_SHA256 = "12196dc4e0511dab40b3b1b7be3b4198a37ef6cc6028674377f5735c3c466e98"
SHA256 = re.compile(r"[0-9a-f]{64}")
CITY_ORDER = ("singapore", "boston", "pittsburgh", "las_vegas")
ACTION_ORDER = ("stat-report-upload", "map-recheck", "map-reports-readback")
RECORD_PREFIX = {
    "stat-report-upload": "SCALEOUT_EVIDENCE_STAT_REPORT_UPLOAD_ATTEMPT",
    "map-recheck": "SCALEOUT_EVIDENCE_MAP_RECHECK_ATTEMPT",
    "map-reports-readback": "SCALEOUT_EVIDENCE_MAP_REPORTS_READBACK_ATTEMPT",
}
DEFAULT_RECORD_ROOT = Path(__file__).resolve().parent

AUTHORIZATION_SWITCHES = frozenset({
    "runner_action_execution_authorized", "server_connection_authorized",
    "server_write_authorized", "metadata_identity_read_authorized",
    "real_data_content_read_authorized", "map_content_read_authorized",
    "stat_report_upload_authorized", "map_recheck_authorized",
    "map_reports_readback_authorized", "real_data_read_authorized",
    "mini_read_authorized", "installation_authorized", "gpu_authorized",
    "formal_extraction_authorized", "loader_execution_authorized",
    "numeric_array_read_authorized", "model_execution_authorized",
    "scientific_analysis_authorized", "self_review_authorized",
    "automatic_retry_authorized", "automatic_cleanup_authorized",
})
ACTION_TRUE_SWITCHES = {
    "stat-report-upload": frozenset({
        "runner_action_execution_authorized", "server_connection_authorized",
        "server_write_authorized", "metadata_identity_read_authorized",
        "stat_report_upload_authorized",
    }),
    "map-recheck": frozenset({
        "runner_action_execution_authorized", "server_connection_authorized",
        "server_write_authorized", "metadata_identity_read_authorized",
        "real_data_content_read_authorized", "map_content_read_authorized",
        "map_recheck_authorized",
    }),
    "map-reports-readback": frozenset({
        "runner_action_execution_authorized", "server_connection_authorized",
        "metadata_identity_read_authorized", "map_reports_readback_authorized",
    }),
}
APPROVAL_KEYS = frozenset({
    "schema", "action", "attempt_number", "city", "user_approval_verbatim",
    "other_mainline_server_action_running_user_confirmed",
    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed",
    "request_document_sha256", "runner_sha256", "review_response_sha256",
    "review_status",
})


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def sha256_file(path):
    return sha256_bytes(Path(path).read_bytes())


def valid_sha(value):
    return isinstance(value, str) and SHA256.fullmatch(value) is not None


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def aggregate_other_entries(value):
    rows = [[key, sha256_bytes(canonical(item))]
            for key, item in value.items() if key != POLICY_ENTRY]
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
        require(position < len(text) and text[position] == ":", "top-level key lacks colon")
        position += 1
        while position < len(text) and text[position].isspace():
            position += 1
        start = position
        _, end = decoder.raw_decode(text, start)
        if key == wanted:
            require(found is None, "target policy key occurs more than once")
            found = (start, end)
        position = end
    require(found is not None, "target policy entry is absent")
    return found


def render_nested_object(value, newline):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2).replace(
        "\n", newline + "  ")


def validate_attempt_number(value, label):
    require(type(value) is int and value > 0, label + " is not a positive integer")
    return value


def record_directory(record_root, action, attempt_number):
    return record_root / (RECORD_PREFIX[action] + str(attempt_number))


def validate_record_directories(record_root, action, attempt_number):
    require(record_root.is_dir() and not record_root.is_symlink(),
            "record root is not a plain directory")
    current = record_directory(record_root, action, attempt_number)
    require(not current.exists() and not current.is_symlink(),
            "current action record directory already exists")
    previous = None
    if attempt_number > 1:
        previous = record_directory(record_root, action, attempt_number - 1)
        require(previous.is_dir() and not previous.is_symlink(),
                "previous consumed attempt directory is absent")
    return previous, current


def validate_authorization_shape(entry):
    present = {key for key in entry if key.endswith("_authorized")}
    require(present == set(AUTHORIZATION_SWITCHES), "authorization switch set differs")
    require(all(isinstance(entry[key], bool) for key in present),
            "an authorization switch is not boolean")


def true_authorizations(entry):
    validate_authorization_shape(entry)
    return {key for key in AUTHORIZATION_SWITCHES if entry[key] is True}


def validate_registry(entry):
    require(entry.get("schema") == "skillformer_post_review_099_scaleout_evidence_actions_v1",
            "policy entry schema differs")
    require(entry.get("review_099_response_sha256") == REVIEW_099_SHA256,
            "review 099 binding differs")
    actions = entry.get("actions")
    require(isinstance(actions, dict) and tuple(actions) == ACTION_ORDER,
            "action registry/order differs")
    for name in ACTION_ORDER:
        row = actions[name]
        require(isinstance(row, dict), "action state is not an object")
        for key in ("attempt_limit", "attempts_started", "attempt_number"):
            require(type(row.get(key)) is int and row[key] >= 0,
                    "action counter is invalid: " + name + "." + key)
        require(isinstance(row.get("attempt_history"), list)
                and isinstance(row.get("not_run_history"), list),
                "action history fields differ")
        require(valid_sha(row.get("request_document_sha256")),
                "action request document is not pinned")
    cities = entry.get("map_recheck_cities")
    require(isinstance(cities, dict) and tuple(cities) == CITY_ORDER,
            "map city registry/order differs")
    return actions, cities


def first_pending_city(cities):
    for city in CITY_ORDER:
        if cities[city].get("status") != "PASS":
            return city
    return None


def read_approval(path):
    value, raw = read_plain_json(path, "approval record")
    require(set(value) == set(APPROVAL_KEYS),
            "approval record keys differ; switch names are forbidden")
    require(value.get("schema") == "skillformer_scaleout_evidence_user_approval_v4",
            "approval schema differs")
    action = value.get("action")
    require(action in ACTION_TRUE_SWITCHES, "approval action is unknown")
    attempt = validate_attempt_number(value.get("attempt_number"), "approval attempt_number")
    city = value.get("city")
    if action == "stat-report-upload":
        require(city is None, "stat upload approval must not name a city")
    else:
        require(city in CITY_ORDER, "map approval city differs")
    verbatim = value.get("user_approval_verbatim")
    require(isinstance(verbatim, str) and verbatim.strip(), "user approval verbatim is empty")
    require(value.get("other_mainline_server_action_running_user_confirmed") is False,
            "other-mainline running confirmation is not false")
    minutes = value.get(
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")
    require(type(minutes) is int and minutes >= 20,
            "other-mainline quiet-window confirmation is below 20 minutes")
    require(valid_sha(value.get("request_document_sha256"))
            and valid_sha(value.get("runner_sha256"))
            and valid_sha(value.get("review_response_sha256"))
            and value.get("review_status") == "PASS",
            "approval bindings/review PASS differ")
    return value, raw, action, attempt, city


def validate_closed_entry(entry, action, attempt, city, record_root, approval):
    actions, cities = validate_registry(entry)
    require(not true_authorizations(entry) and entry.get("execution_forbidden") is True,
            "policy is not fully closed")
    require(entry.get("active_action") is None and entry.get("active_city") is None,
            "a prior action remains active")
    state = actions[action]
    previous = state["attempts_started"]
    require(attempt == previous + 1
            and state["attempt_limit"] == previous
            and state["attempt_number"] == previous,
            "approval attempt is not the next action number")
    require(state.get("active_approval") is None, "action approval remains active")
    require(approval["request_document_sha256"] == state["request_document_sha256"],
            "approval request document differs from policy binding")
    require(approval["runner_sha256"] == entry.get("approved_runner_sha256"),
            "approval runner differs from policy binding")
    if action == "map-recheck":
        require(actions["stat-report-upload"].get("result_status") == "PASS",
                "stat report upload is not PASS")
        require(city == first_pending_city(cities)
                and cities[city].get("status") in {"NOT_STARTED", "RETRY_APPROVED"},
                "map city is not the first runnable city")
    elif action == "map-reports-readback":
        row = cities[city]
        require(row.get("status") == "PASS" and valid_sha(row.get("report_sha256"))
                and type(row.get("map_attempt_number")) is int
                and row["map_attempt_number"] > 0,
                "readback city lacks a pinned PASS report")
    return validate_record_directories(record_root, action, attempt)


def open_status(action, attempt, review_sha):
    return ("REVIEW_%s_ACTION_%s_ATTEMPT%d_GATE_OPEN_PENDING_SINGLE_EXECUTION"
            % (review_sha[:12].upper(), action.upper().replace("-", "_"), attempt))


def close_status(action, attempt, review_sha, execution_started):
    suffix = ("GATE_CLOSED_RESULT_PENDING_EVIDENCE_INTERPRETATION"
              if execution_started else "CLOSED_WITHOUT_EXECUTION_REOPEN_ALLOWED")
    return ("REVIEW_%s_ACTION_%s_ATTEMPT%d_%s_ALL_OPERATIONAL_SWITCHES_LOCKED"
            % (review_sha[:12].upper(), action.upper().replace("-", "_"), attempt, suffix))


def make_open_entry(before_entry, approval, action, attempt, city, record_root):
    previous, current = validate_closed_entry(
        before_entry, action, attempt, city, record_root, approval)
    entry = json.loads(json.dumps(before_entry))
    for key in ACTION_TRUE_SWITCHES[action]:
        entry[key] = True
    entry["execution_forbidden"] = False
    entry["active_action"] = action
    entry["active_city"] = city
    entry["status"] = open_status(action, attempt, approval["review_response_sha256"])
    entry["cross_family_review_status"] = "PASS_" + approval["review_response_sha256"]
    state = entry["actions"][action]
    state["attempt_limit"] = attempt
    state["attempts_started"] = attempt
    state["attempt_number"] = attempt
    state["active_approval"] = dict(approval)
    state["status"] = "GATE_OPEN_PENDING_SINGLE_EXECUTION"
    require(true_authorizations(entry) == set(ACTION_TRUE_SWITCHES[action]),
            "computed open authorization set differs")
    return entry, previous, current


def read_open_audit(path, policy_path):
    value, raw = read_plain_json(path, "open audit")
    require(value.get("schema") == "skillformer_policy_evidence_gate_audit_v4"
            and value.get("mode") == "open", "open audit identity differs")
    require(value.get("target_entry") == POLICY_ENTRY, "open audit target differs")
    require(value.get("policy_path") == str(policy_path.resolve()),
            "open audit policy path differs")
    require(valid_sha(value.get("policy_sha256_after")), "open audit after SHA is invalid")
    require(value.get("action") in ACTION_TRUE_SWITCHES, "open audit action differs")
    validate_attempt_number(value.get("attempt_number"), "open audit attempt")
    require(isinstance(value.get("record_root"), str) and value["record_root"],
            "open audit record root is absent")
    return value, raw


def make_close_entry(before_entry, open_audit, execution_started):
    action = open_audit["action"]
    attempt = open_audit["attempt_number"]
    city = open_audit.get("city")
    actions, _ = validate_registry(before_entry)
    require(true_authorizations(before_entry) == set(ACTION_TRUE_SWITCHES[action])
            and before_entry.get("execution_forbidden") is False,
            "policy is not in the audited open state")
    require(before_entry.get("active_action") == action
            and before_entry.get("active_city") == city,
            "active action/city differs from open audit")
    state = actions[action]
    require(state.get("attempt_limit") == attempt
            and state.get("attempts_started") == attempt
            and state.get("attempt_number") == attempt
            and isinstance(state.get("active_approval"), dict),
            "open action counters/approval differ")
    approval = dict(state["active_approval"])
    review_sha = approval["review_response_sha256"]
    record_root = Path(open_audit["record_root"])
    current = record_directory(record_root, action, attempt)
    if not execution_started:
        require(not current.exists() and not current.is_symlink(),
                "cannot mark not-run after an action record appeared")

    entry = json.loads(json.dumps(before_entry))
    for key in ACTION_TRUE_SWITCHES[action]:
        entry[key] = False
    entry["execution_forbidden"] = True
    entry["active_action"] = None
    entry["active_city"] = None
    entry["status"] = close_status(action, attempt, review_sha, execution_started)
    entry["cross_family_review_status"] = "PASS_" + review_sha
    state = entry["actions"][action]
    history_row = {
        "attempt_number": attempt, "city": city,
        "approval_sha256": open_audit["approval_record_sha256"],
        "review_response_sha256": review_sha,
        "execution_started": execution_started,
        "attempt_consumed": execution_started,
        "record_directory": str(current),
        "record_directory_exists_at_close": current.is_dir() and not current.is_symlink(),
        "result_status": "PENDING_EVIDENCE_INTERPRETATION" if execution_started else "NOT_RUN",
    }
    if execution_started:
        state["attempt_history"].append(history_row)
        state["status"] = "GATE_CLOSED_RESULT_PENDING_EVIDENCE_INTERPRETATION"
    else:
        state["not_run_history"].append(history_row)
        state["attempt_limit"] = attempt - 1
        state["attempts_started"] = attempt - 1
        state["attempt_number"] = attempt - 1
        state["status"] = "CLOSED_WITHOUT_EXECUTION_REOPEN_ALLOWED"
    state["active_approval"] = None
    require(not true_authorizations(entry) and entry["execution_forbidden"] is True,
            "close did not restore the full lock")
    return entry, current, history_row


def replace_entry(policy_path, audit_path, expected_before, mode,
                  approval_path=None, open_audit_path=None, record_root=None,
                  execution_started=None):
    require(not audit_path.exists() and not audit_path.is_symlink(), "audit path already exists")
    require(valid_sha(expected_before), "expected before SHA-256 is invalid")
    require(policy_path.is_file() and not policy_path.is_symlink(), "policy is not a plain file")
    raw_before = policy_path.read_bytes()
    require(sha256_bytes(raw_before) == expected_before, "policy before SHA-256 differs")
    text_before = raw_before.decode("utf-8")
    before = json.loads(text_before)
    require(isinstance(before.get(POLICY_ENTRY), dict), "target policy entry is unavailable")
    before_entry = before[POLICY_ENTRY]

    approval_raw = None
    open_audit_raw = None
    if mode == "open":
        require(approval_path is not None and open_audit_path is None
                and execution_started is None, "open arguments differ")
        approval, approval_raw, action, attempt, city = read_approval(approval_path)
        resolved_root = record_root.resolve()
        after_entry, previous, current = make_open_entry(
            before_entry, approval, action, attempt, city, resolved_root)
        history_row = None
    elif mode == "close":
        require(open_audit_path is not None and approval_path is None
                and execution_started in {True, False}, "close arguments differ")
        open_audit, open_audit_raw = read_open_audit(open_audit_path, policy_path)
        action, attempt, city = (open_audit["action"], open_audit["attempt_number"],
                                 open_audit.get("city"))
        resolved_root = Path(open_audit["record_root"])
        previous = (record_directory(resolved_root, action, attempt - 1)
                    if attempt > 1 else None)
        after_entry, current, history_row = make_close_entry(
            before_entry, open_audit, execution_started)
    else:
        raise Refused("unknown mode")

    start, end = find_top_level_value_span(text_before, POLICY_ENTRY)
    newline = "\r\n" if "\r\n" in text_before else "\n"
    replacement = render_nested_object(after_entry, newline)
    text_after = text_before[:start] + replacement + text_before[end:]
    raw_after = text_after.encode("utf-8")
    after = json.loads(text_after)
    require(list(before) == list(after), "top-level key order changed")
    for key in before:
        if key != POLICY_ENTRY:
            require(before[key] == after[key], "non-target entry changed: " + key)
    before_other = aggregate_other_entries(before)
    after_other = aggregate_other_entries(after)
    require(before_other == after_other, "non-target aggregate differs")
    prefix = text_before[:start].encode("utf-8")
    suffix = text_before[end:].encode("utf-8")
    replacement_bytes = replacement.encode("utf-8")
    require(raw_after[:len(prefix)] == prefix, "raw prefix changed")
    require(raw_after[len(prefix) + len(replacement_bytes):] == suffix, "raw suffix changed")

    pending = policy_path.with_name(policy_path.name + ".gate-v4-" + mode + ".pending")
    require(not pending.exists() and not pending.is_symlink(), "policy pending path exists")
    pending.write_bytes(raw_after)
    os.replace(str(pending), str(policy_path))
    written = policy_path.read_bytes()
    require(written == raw_after, "policy writeback differs")

    audit = {
        "schema": "skillformer_policy_evidence_gate_audit_v4",
        "mode": mode, "policy_path": str(policy_path.resolve()),
        "target_entry": POLICY_ENTRY, "updater_sha256": sha256_file(Path(__file__)),
        "review_099_response_sha256": REVIEW_099_SHA256,
        "policy_sha256_before": expected_before, "policy_sha256_after": sha256_bytes(written),
        "action": action, "attempt_number": attempt, "city": city,
        "record_root": str(resolved_root),
        "previous_record_directory": str(previous) if previous is not None else None,
        "current_record_directory": str(current),
        "execution_started": execution_started if mode == "close" else None,
        "attempt_consumed": execution_started if mode == "close" else None,
        "not_run_reopen_allowed": (not execution_started) if mode == "close" else None,
        "not_run_record": history_row if mode == "close" and not execution_started else None,
        "approval_record_sha256": (sha256_bytes(approval_raw)
                                    if approval_raw is not None else
                                    open_audit.get("approval_record_sha256")),
        "open_audit_sha256": (sha256_bytes(open_audit_raw)
                               if open_audit_raw is not None else None),
        "top_level_key_order_unchanged": True,
        "non_target_entry_count": len(before) - 1,
        "non_target_entries_equal": True,
        "non_target_aggregate_sha256_before": before_other,
        "non_target_aggregate_sha256_after": after_other,
        "raw_prefix_before_target_unchanged": True,
        "raw_suffix_after_target_unchanged": True,
        "true_authorization_switches_after": sorted(true_authorizations(after_entry)),
        "execution_forbidden_after": after_entry["execution_forbidden"],
        "status_after": after_entry["status"],
        "server_connection_performed": False,
        "self_review_performed": False,
    }
    with open(audit_path, "xb") as handle:
        handle.write((json.dumps(audit, ensure_ascii=False, sort_keys=True,
                                 indent=2, allow_nan=False) + "\n").encode("utf-8"))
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
    parser.add_argument("--execution-started", choices=("yes", "no"))
    return parser.parse_args(argv)


def run(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.mode == "open":
        require(args.expected_before_sha256 is not None
                and args.approval_json is not None and args.open_audit is None
                and args.execution_started is None,
                "open mode requires expected SHA and approval only")
        expected = args.expected_before_sha256
        root = args.record_root if args.record_root is not None else DEFAULT_RECORD_ROOT
        started = None
    else:
        require(args.expected_before_sha256 is None and args.open_audit is not None
                and args.approval_json is None and args.record_root is None
                and args.execution_started is not None,
                "close mode requires open audit and execution-started only")
        open_audit, _ = read_open_audit(args.open_audit, args.policy)
        expected = open_audit["policy_sha256_after"]
        root = None
        started = args.execution_started == "yes"
    audit = replace_entry(args.policy, args.audit, expected, args.mode,
                          approval_path=args.approval_json,
                          open_audit_path=args.open_audit,
                          record_root=root, execution_started=started)
    print(json.dumps({key: audit[key] for key in (
        "mode", "action", "attempt_number", "city", "policy_sha256_after",
        "execution_started", "attempt_consumed", "not_run_reopen_allowed",
        "true_authorization_switches_after", "execution_forbidden_after")},
        sort_keys=True))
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
