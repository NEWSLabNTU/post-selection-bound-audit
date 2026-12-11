"""Gate post-review-100 evidence actions and record their reviewed outcomes.

The action-to-switch mapping is compiled into this file.  ``open`` and
``close`` only operate an already reviewed, separately approved action.
``record-result`` binds a closed attempt to its runner summary, acceptance
report and review response.  A failed map city can be reopened only after the
separate ``approve-retry`` transition records the user's verbatim decision.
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


POLICY_ENTRY = "post_review_099_scaleout_evidence_actions_20261031"
ENTRY_SCHEMA = "skillformer_post_review_100_scaleout_evidence_actions_v2"
AUDIT_SCHEMA = "skillformer_policy_evidence_gate_audit_v5"
APPROVAL_SCHEMA = "skillformer_scaleout_evidence_user_approval_v5"
RETRY_APPROVAL_SCHEMA = "skillformer_scaleout_evidence_retry_approval_v5"
SUMMARY_SCHEMA = "skillformer_scaleout_evidence_runner_summary_v2"
REVIEW_099_SHA256 = "12196dc4e0511dab40b3b1b7be3b4198a37ef6cc6028674377f5735c3c466e98"
REVIEW_100_SHA256 = "ac3dbf6d5424ac33ce2cb62814be5d340aa0009718f9a8466cc3a98aab2eb5f5"
SHA256 = re.compile(r"[0-9a-f]{64}")
CITY_ORDER = ("singapore", "boston", "pittsburgh", "las_vegas")
ACTION_ORDER = ("stat-report-upload", "map-recheck", "map-reports-readback")
RECORD_PREFIX = {
    "stat-report-upload": "SCALEOUT_EVIDENCE_STAT_REPORT_UPLOAD_ATTEMPT",
    "map-recheck": "SCALEOUT_EVIDENCE_MAP_RECHECK_ATTEMPT",
    "map-reports-readback": "SCALEOUT_EVIDENCE_MAP_REPORTS_READBACK_ATTEMPT",
}
QUIET_WINDOW_MINUTES = {
    "stat-report-upload": 20,
    "map-recheck": 35,
    "map-reports-readback": 20,
}
SUCCESS_SUMMARY_STATUS = {
    "stat-report-upload": "TRANSPORT_PASS_PENDING_REQUEST_ACCEPTANCE",
    "map-recheck": "MAP_ENGINEERING_GATE_PASS_PENDING_REQUEST_ACCEPTANCE",
    "map-reports-readback": "MAP_REPORT_TRIPLE_SHA_PASS_PENDING_REQUEST_ACCEPTANCE",
}
SERVER_WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
DEFAULT_RECORD_ROOT = Path(__file__).resolve().parent
MAX_EVIDENCE_BYTES = 16 << 20
MAX_SUMMARY_BYTES = 4 << 20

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
RETRY_APPROVAL_KEYS = frozenset({"schema", "action", "city", "user_approval_verbatim"})


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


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


def read_plain_file(path, label, max_bytes):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), label + " is not a plain file")
    size = path.stat().st_size
    require(0 < size <= max_bytes, label + " byte count is outside the fixed limit")
    raw = path.read_bytes()
    require(len(raw) == size, label + " byte count changed while read")
    return raw


def read_plain_json(path, label, max_bytes=MAX_SUMMARY_BYTES):
    raw = read_plain_file(path, label, max_bytes)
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


def require_fully_locked(entry):
    require(not true_authorizations(entry) and entry.get("execution_forbidden") is True,
            "policy is not fully closed")
    require(entry.get("active_action") is None and entry.get("active_city") is None,
            "a prior action remains active")


def validate_registry(entry):
    require(entry.get("schema") == ENTRY_SCHEMA, "policy entry schema differs")
    require(entry.get("review_099_response_sha256") == REVIEW_099_SHA256,
            "review 099 binding differs")
    require(entry.get("review_100_response_sha256") == REVIEW_100_SHA256,
            "review 100 binding differs")
    require(entry.get("approved_gate_sha256") == sha256_file(Path(__file__)),
            "gate bytes are not approved")
    require(entry.get("minimum_quiet_window_minutes") == QUIET_WINDOW_MINUTES,
            "quiet-window registry differs")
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
                and isinstance(row.get("not_run_history"), list)
                and isinstance(row.get("result_history"), list),
                "action history fields differ")
        require(valid_sha(row.get("request_document_sha256")),
                "action request document is not pinned")
    cities = entry.get("map_recheck_cities")
    require(isinstance(cities, dict) and tuple(cities) == CITY_ORDER,
            "map city registry/order differs")
    for city in CITY_ORDER:
        require(isinstance(cities[city].get("retry_approval_history"), list),
                "city retry history differs")
    return actions, cities


def first_pending_city(cities):
    for city in CITY_ORDER:
        if cities[city].get("status") != "PASS":
            return city
    return None


def require_last_consumed_result_recorded(state):
    pending = [row for row in state["attempt_history"]
               if row.get("attempt_consumed") is True
               and row.get("result_status") == "PENDING_EVIDENCE_INTERPRETATION"]
    require(not pending and state.get("result_status") != "PENDING_EVIDENCE_INTERPRETATION",
            "the previous consumed attempt result is not recorded")


def read_approval(path):
    value, raw = read_plain_json(path, "approval record")
    require(set(value) == set(APPROVAL_KEYS),
            "approval record keys differ; switch names are forbidden")
    require(value.get("schema") == APPROVAL_SCHEMA, "approval schema differs")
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
    minimum = QUIET_WINDOW_MINUTES[action]
    require(type(minutes) is int and minutes >= minimum,
            "other-mainline quiet-window confirmation is below %d minutes" % minimum)
    require(valid_sha(value.get("request_document_sha256"))
            and valid_sha(value.get("runner_sha256"))
            and valid_sha(value.get("review_response_sha256"))
            and value.get("review_status") == "PASS",
            "approval bindings/review PASS differ")
    return value, raw, action, attempt, city


def read_retry_approval(path):
    value, raw = read_plain_json(path, "retry approval record")
    require(set(value) == set(RETRY_APPROVAL_KEYS), "retry approval record keys differ")
    require(value.get("schema") == RETRY_APPROVAL_SCHEMA,
            "retry approval schema differs")
    require(value.get("action") == "map-recheck", "retry action must be map-recheck")
    require(value.get("city") in CITY_ORDER, "retry city differs")
    require(isinstance(value.get("user_approval_verbatim"), str)
            and value["user_approval_verbatim"].strip(),
            "retry user approval verbatim is empty")
    return value, raw


def validate_closed_entry(entry, action, attempt, city, record_root, approval):
    actions, cities = validate_registry(entry)
    require_fully_locked(entry)
    state = actions[action]
    require_last_consumed_result_recorded(state)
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
    if action == "stat-report-upload":
        require(state.get("result_status") != "PASS",
                "stat report upload already PASS; reopening is forbidden")
    elif action == "map-recheck":
        require(actions["stat-report-upload"].get("result_status") == "PASS",
                "stat report upload is not PASS")
        require(city == first_pending_city(cities)
                and cities[city].get("status") in {"NOT_STARTED", "RETRY_APPROVED"},
                "map city is not the first runnable city")
    else:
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
    require(value.get("schema") == AUDIT_SCHEMA and value.get("mode") == "open",
            "open audit identity differs")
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
    if execution_started:
        require(current.is_dir() and not current.is_symlink(),
                "execution-started yes requires the action record directory")
    else:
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
    cities = entry["map_recheck_cities"]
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
        state["result_status"] = "PENDING_EVIDENCE_INTERPRETATION"
        state["status"] = "GATE_CLOSED_RESULT_PENDING_EVIDENCE_INTERPRETATION"
        if action == "map-recheck":
            cities[city]["status"] = "RESULT_PENDING"
    else:
        state["not_run_history"].append(history_row)
        state["attempt_limit"] = attempt - 1
        state["attempts_started"] = attempt - 1
        state["attempt_number"] = attempt - 1
        state["status"] = "CLOSED_WITHOUT_EXECUTION_REOPEN_ALLOWED"
    state["active_approval"] = None
    require_fully_locked(entry)
    return entry, current, history_row


def find_pending_history_row(state, attempt):
    matches = [row for row in state["attempt_history"]
               if row.get("attempt_number") == attempt]
    require(len(matches) == 1, "consumed attempt history row is absent or duplicated")
    row = matches[0]
    require(row.get("execution_started") is True
            and row.get("attempt_consumed") is True
            and row.get("result_status") == "PENDING_EVIDENCE_INTERPRETATION",
            "attempt is not awaiting result recording")
    return row


def validate_map_pass_result(value, city, attempt):
    require(isinstance(value, dict), "map summary result is absent")
    require(value.get("schema") == "skillformer_map_recheck_transport_summary_v2"
            and value.get("city") == city
            and value.get("aligned_by_precommitted_rule") is True
            and value.get("supervisor_status") == "completed"
            and value.get("retry_performed") is False
            and value.get("final_output_bytes") == 0,
            "map PASS summary result differs")
    expected_remote = "%s/runs/map_recheck_v4_%s_attempt%d/report.json" % (
        SERVER_WORK, city, attempt)
    require(value.get("report_remote_path") == expected_remote,
            "map report remote path differs")
    require(valid_sha(value.get("report_sha256"))
            and valid_sha(value.get("receipt_sha256")),
            "map report/receipt SHA is absent")
    return expected_remote


def make_record_result_entry(before_entry, action, attempt, result_status,
                             summary_status, summary_sha256, acceptance_report,
                             review_response, review_response_sha256, record_root):
    actions, cities = validate_registry(before_entry)
    require_fully_locked(before_entry)
    require(action in ACTION_ORDER, "result action differs")
    validate_attempt_number(attempt, "result attempt")
    require(result_status in {"PASS", "FAILED"}, "result must be PASS or FAILED")
    require(isinstance(summary_status, str) and summary_status,
            "summary status is empty")
    require(valid_sha(summary_sha256) and valid_sha(review_response_sha256),
            "summary or review SHA is invalid")
    state = actions[action]
    require(state.get("attempt_number") == attempt
            and state.get("attempts_started") == attempt
            and state.get("attempt_limit") == attempt,
            "result attempt counters differ")
    pending_row = find_pending_history_row(state, attempt)
    expected_record = record_directory(record_root, action, attempt)
    require(expected_record.is_dir() and not expected_record.is_symlink(),
            "result record directory is absent")
    require(Path(pending_row["record_directory"]).resolve() == expected_record.resolve(),
            "history record directory differs")
    summary_path = expected_record / "SUMMARY.json"
    summary, summary_raw = read_plain_json(summary_path, "runner SUMMARY")
    require(sha256_bytes(summary_raw) == summary_sha256,
            "runner SUMMARY SHA-256 differs")
    require(summary.get("schema") == SUMMARY_SCHEMA
            and summary.get("action") == action
            and summary.get("status") == summary_status,
            "runner SUMMARY identity/status differs")
    acceptance_raw = read_plain_file(acceptance_report, "acceptance report", MAX_EVIDENCE_BYTES)
    review_raw = read_plain_file(review_response, "review response", MAX_EVIDENCE_BYTES)
    require(sha256_bytes(review_raw) == review_response_sha256,
            "review response SHA-256 differs")
    if result_status == "PASS":
        require(summary_status == SUCCESS_SUMMARY_STATUS[action],
                "PASS requires the fixed successful runner summary status")

    entry = json.loads(json.dumps(before_entry))
    state = entry["actions"][action]
    row = find_pending_history_row(state, attempt)
    city = row.get("city")
    result = summary.get("result")
    if result_status == "PASS" and action == "map-recheck":
        require(city in CITY_ORDER and entry["map_recheck_cities"][city].get("status") == "RESULT_PENDING",
                "map city is not awaiting its result")
        remote = validate_map_pass_result(result, city, attempt)
        city_row = entry["map_recheck_cities"][city]
        city_row["status"] = "PASS"
        city_row["map_attempt_number"] = attempt
        city_row["report_remote_path"] = remote
        city_row["report_sha256"] = result["report_sha256"]
        city_row["receipt_sha256"] = result["receipt_sha256"]
    elif result_status == "FAILED" and action == "map-recheck":
        require(city in CITY_ORDER and entry["map_recheck_cities"][city].get("status") == "RESULT_PENDING",
                "map city is not awaiting its failed result")
        entry["map_recheck_cities"][city]["status"] = "FAILED"
    state["result_status"] = result_status
    state["status"] = "RESULT_%s_RECORDED" % result_status
    result_record = {
        "action": action, "attempt_number": attempt, "city": city,
        "result_status": result_status, "summary_status": summary_status,
        "summary_path": str(summary_path.resolve()),
        "summary_sha256": summary_sha256,
        "acceptance_report_path": str(Path(acceptance_report).resolve()),
        "acceptance_report_sha256": sha256_bytes(acceptance_raw),
        "review_response_path": str(Path(review_response).resolve()),
        "review_response_sha256": review_response_sha256,
        "recorded_at_utc": utc_now(),
    }
    row.update(result_record)
    state["result_history"].append(result_record)
    state["review_response_sha256"] = review_response_sha256
    entry["status"] = ("ACTION_%s_ATTEMPT%d_RESULT_%s_RECORDED_ALL_OPERATIONAL_SWITCHES_LOCKED"
                       % (action.upper().replace("-", "_"), attempt, result_status))
    entry["cross_family_review_status"] = "RESULT_%s_REVIEW_%s" % (
        result_status, review_response_sha256)
    require_fully_locked(entry)
    return entry, expected_record, result_record


def make_retry_entry(before_entry, retry_approval, retry_raw):
    actions, cities = validate_registry(before_entry)
    require_fully_locked(before_entry)
    require_last_consumed_result_recorded(actions["map-recheck"])
    city = retry_approval["city"]
    require(city == first_pending_city(cities), "retry city is not the first non-PASS city")
    require(cities[city].get("status") == "FAILED",
            "only a FAILED map city can receive retry approval")
    require(actions["map-recheck"].get("result_status") == "FAILED",
            "map action does not have a recorded FAILED result")
    entry = json.loads(json.dumps(before_entry))
    city_row = entry["map_recheck_cities"][city]
    row = {
        "city": city,
        "user_approval_verbatim": retry_approval["user_approval_verbatim"],
        "approval_record_sha256": sha256_bytes(retry_raw),
        "approved_at_utc": utc_now(),
    }
    city_row["retry_approval_history"].append(row)
    city_row["status"] = "RETRY_APPROVED"
    entry["actions"]["map-recheck"]["result_status"] = "RETRY_APPROVED"
    entry["actions"]["map-recheck"]["status"] = "FAILED_CITY_RETRY_APPROVED"
    entry["status"] = ("MAP_RECHECK_%s_RETRY_APPROVED_ALL_OPERATIONAL_SWITCHES_LOCKED"
                       % city.upper())
    require_fully_locked(entry)
    return entry, row


def write_target_entry(policy_path, audit_path, expected_before, mode,
                       approval_path=None, open_audit_path=None, record_root=None,
                       execution_started=None, action=None, attempt=None,
                       result_status=None, summary_status=None, summary_sha256=None,
                       acceptance_report=None, review_response=None,
                       review_response_sha256=None, retry_approval_path=None):
    require(not audit_path.exists() and not audit_path.is_symlink(), "audit path already exists")
    require(valid_sha(expected_before), "expected before SHA-256 is invalid")
    require(policy_path.is_file() and not policy_path.is_symlink(), "policy is not a plain file")
    raw_before = policy_path.read_bytes()
    require(sha256_bytes(raw_before) == expected_before, "policy before SHA-256 differs")
    text_before = raw_before.decode("utf-8")
    before = json.loads(text_before)
    require(isinstance(before.get(POLICY_ENTRY), dict), "target policy entry is unavailable")
    before_entry = before[POLICY_ENTRY]

    context = {"action": action, "attempt_number": attempt, "city": None,
               "record_root": None, "current_record_directory": None,
               "execution_started": execution_started, "attempt_consumed": None,
               "approval_record_sha256": None, "open_audit_sha256": None,
               "result_record": None, "retry_approval_record": None}
    if mode == "open":
        approval, approval_raw, action, attempt, city = read_approval(approval_path)
        resolved_root = record_root.resolve()
        after_entry, previous, current = make_open_entry(
            before_entry, approval, action, attempt, city, resolved_root)
        context.update({"action": action, "attempt_number": attempt, "city": city,
                        "record_root": str(resolved_root),
                        "previous_record_directory": str(previous) if previous else None,
                        "current_record_directory": str(current),
                        "approval_record_sha256": sha256_bytes(approval_raw)})
    elif mode == "close":
        open_audit, open_audit_raw = read_open_audit(open_audit_path, policy_path)
        action, attempt, city = (open_audit["action"], open_audit["attempt_number"],
                                 open_audit.get("city"))
        resolved_root = Path(open_audit["record_root"])
        after_entry, current, history_row = make_close_entry(
            before_entry, open_audit, execution_started)
        context.update({"action": action, "attempt_number": attempt, "city": city,
                        "record_root": str(resolved_root),
                        "current_record_directory": str(current),
                        "execution_started": execution_started,
                        "attempt_consumed": execution_started,
                        "approval_record_sha256": open_audit["approval_record_sha256"],
                        "open_audit_sha256": sha256_bytes(open_audit_raw),
                        "close_history_row": history_row})
    elif mode == "record-result":
        resolved_root = record_root.resolve()
        after_entry, current, result_record = make_record_result_entry(
            before_entry, action, attempt, result_status, summary_status,
            summary_sha256, acceptance_report, review_response,
            review_response_sha256, resolved_root)
        context.update({"action": action, "attempt_number": attempt,
                        "city": result_record.get("city"),
                        "record_root": str(resolved_root),
                        "current_record_directory": str(current),
                        "result_record": result_record})
    elif mode == "approve-retry":
        retry_approval, retry_raw = read_retry_approval(retry_approval_path)
        after_entry, retry_record = make_retry_entry(before_entry, retry_approval, retry_raw)
        context.update({"action": "map-recheck", "city": retry_approval["city"],
                        "retry_approval_record": retry_record,
                        "approval_record_sha256": sha256_bytes(retry_raw)})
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
    require(raw_after[len(prefix) + len(replacement_bytes):] == suffix,
            "raw suffix changed")

    pending = policy_path.with_name(policy_path.name + ".gate-v5-" + mode + ".pending")
    require(not pending.exists() and not pending.is_symlink(), "policy pending path exists")
    pending.write_bytes(raw_after)
    os.replace(str(pending), str(policy_path))
    written = policy_path.read_bytes()
    require(written == raw_after, "policy writeback differs")

    audit = {
        "schema": AUDIT_SCHEMA, "mode": mode,
        "policy_path": str(policy_path.resolve()), "target_entry": POLICY_ENTRY,
        "updater_sha256": sha256_file(Path(__file__)),
        "review_099_response_sha256": REVIEW_099_SHA256,
        "review_100_response_sha256": REVIEW_100_SHA256,
        "policy_sha256_before": expected_before,
        "policy_sha256_after": sha256_bytes(written),
        **context,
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
    parser.add_argument("--mode", choices=("open", "close", "record-result", "approve-retry"),
                        required=True)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--audit", type=Path, required=True)
    parser.add_argument("--expected-before-sha256")
    parser.add_argument("--approval-json", type=Path)
    parser.add_argument("--open-audit", type=Path)
    parser.add_argument("--record-root", type=Path)
    parser.add_argument("--execution-started", choices=("yes", "no"))
    parser.add_argument("--action", choices=ACTION_ORDER)
    parser.add_argument("--attempt-number", type=int)
    parser.add_argument("--result", choices=("PASS", "FAILED"))
    parser.add_argument("--summary-status")
    parser.add_argument("--summary-sha256")
    parser.add_argument("--acceptance-report", type=Path)
    parser.add_argument("--review-response", type=Path)
    parser.add_argument("--review-response-sha256")
    parser.add_argument("--retry-approval-json", type=Path)
    return parser.parse_args(argv)


def run(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    kwargs = {}
    if args.mode == "open":
        require(args.expected_before_sha256 is not None and args.approval_json is not None
                and args.open_audit is None and args.execution_started is None,
                "open mode requires expected SHA and approval only")
        root = args.record_root if args.record_root is not None else DEFAULT_RECORD_ROOT
        kwargs.update(approval_path=args.approval_json, record_root=root)
        expected = args.expected_before_sha256
    elif args.mode == "close":
        require(args.expected_before_sha256 is None and args.open_audit is not None
                and args.approval_json is None and args.record_root is None
                and args.execution_started is not None,
                "close mode requires open audit and execution-started only")
        open_audit, _ = read_open_audit(args.open_audit, args.policy)
        expected = open_audit["policy_sha256_after"]
        kwargs.update(open_audit_path=args.open_audit,
                      execution_started=args.execution_started == "yes")
    elif args.mode == "record-result":
        require(args.expected_before_sha256 is not None and args.action is not None
                and args.attempt_number is not None and args.result is not None
                and args.summary_status is not None and args.summary_sha256 is not None
                and args.acceptance_report is not None and args.review_response is not None
                and args.review_response_sha256 is not None,
                "record-result arguments are incomplete")
        root = args.record_root if args.record_root is not None else DEFAULT_RECORD_ROOT
        expected = args.expected_before_sha256
        kwargs.update(record_root=root, action=args.action, attempt=args.attempt_number,
                      result_status=args.result, summary_status=args.summary_status,
                      summary_sha256=args.summary_sha256,
                      acceptance_report=args.acceptance_report,
                      review_response=args.review_response,
                      review_response_sha256=args.review_response_sha256)
    else:
        require(args.expected_before_sha256 is not None
                and args.retry_approval_json is not None,
                "approve-retry requires expected SHA and retry approval JSON")
        expected = args.expected_before_sha256
        kwargs.update(retry_approval_path=args.retry_approval_json)
    audit = write_target_entry(args.policy, args.audit, expected, args.mode, **kwargs)
    print(json.dumps({key: audit.get(key) for key in (
        "mode", "action", "attempt_number", "city", "policy_sha256_after",
        "execution_started", "attempt_consumed", "true_authorization_switches_after",
        "execution_forbidden_after", "status_after")}, sort_keys=True))
    return 0


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError, UnicodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
