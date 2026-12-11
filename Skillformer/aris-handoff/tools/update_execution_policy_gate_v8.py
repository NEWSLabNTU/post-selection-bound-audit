"""Gate the two server actions of one scale-out batch and record their reviewed outcomes.

``init`` adds one locked policy entry for the batch, bound to its plan, driver, ledger tool,
runner and role.  ``control-upload`` puts the batch's control files on the server.
``batch-extract`` reads real data, so it needs a passed control upload and a longer window.
Each action has exactly one attempt: a failed batch stays failed, and any later try is a new
batch with its own approval.  Every approval must carry the other mainline's hold confirmation.
Only the target entry changes, and every other policy byte stays the same.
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


POLICY_ENTRY = None  # Set once in run() from --entry.
RECORD_ROOT = None
ENTRY_NAME = re.compile(r"scaleout_batch_([a-z0-9][a-z0-9_]{0,40})")
ENTRY_SCHEMA = "skillformer_scaleout_batch_actions_v1"
AUDIT_SCHEMA = "skillformer_policy_batch_gate_audit_v1"
APPROVAL_SCHEMA = "skillformer_scaleout_batch_user_approval_v1"
SHA256 = re.compile(r"[0-9a-f]{64}")
ACTION_ORDER = ("control-upload", "batch-extract")
QUIET_WINDOW_MINUTES = {"control-upload": 20, "batch-extract": 60}
RECORD_PREFIX = {"control-upload": "CONTROL_UPLOAD_ATTEMPT", "batch-extract": "BATCH_EXTRACT_ATTEMPT"}
SUMMARY_NAME = {"control-upload": "SUMMARY.json", "batch-extract": "batch_summary.json"}
SUMMARY_SCHEMA = {"control-upload": "skillformer_scaleout_batch_control_summary_v1",
                  "batch-extract": "skillformer_scaleout_batch_driver_summary_v6"}
SUCCESS_STATUS = {"control-upload": "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE",
                  "batch-extract": "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"}
ROLES = frozenset({"D0", "V0", "A"})
AUTHORIZATION_SWITCHES = frozenset({
    "runner_action_execution_authorized", "server_connection_authorized", "server_write_authorized",
    "control_upload_authorized", "batch_driver_execution_authorized", "formal_extraction_authorized",
    "real_data_read_authorized", "B_access_authorized", "mini_read_authorized", "installation_authorized",
    "gpu_authorized", "loader_execution_authorized", "numeric_array_read_authorized", "model_execution_authorized",
    "scientific_analysis_authorized", "self_review_authorized", "automatic_retry_authorized",
    "automatic_cleanup_authorized",
})
ACTION_TRUE_SWITCHES = {
    "control-upload": frozenset({"runner_action_execution_authorized", "server_connection_authorized",
                                 "server_write_authorized", "control_upload_authorized"}),
    "batch-extract": frozenset({"runner_action_execution_authorized", "server_connection_authorized",
                                "server_write_authorized", "batch_driver_execution_authorized",
                                "formal_extraction_authorized", "real_data_read_authorized"}),
}
APPROVAL_KEYS = frozenset({
    "schema", "batch_id", "action", "attempt_number", "user_approval_verbatim",
    "other_mainline_hold_until_release_verbatim", "other_mainline_server_action_running_user_confirmed",
    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed",
    "request_document_sha256", "runner_sha256", "plan_sha256", "review_response_sha256", "review_status",
})
INIT_KEYS = frozenset({"schema", "batch_id", "approved_gate_sha256", "approved_runner_sha256", "approved_plan_sha256",
                       "approved_driver_sha256", "approved_ledger_v2_sha256", "approved_role",
                       "approved_upload_manifest_sha256", "request_document_sha256"})
BATCHES_ROOT = (Path(__file__).resolve().parents[1] / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
MAX_BYTES = 16 << 20


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path):
    return digest(Path(path).read_bytes())


def valid_sha(value):
    return isinstance(value, str) and SHA256.fullmatch(value) is not None


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def read_plain(path, label):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), label + " is not a plain file")
    raw = path.read_bytes()
    require(0 < len(raw) <= MAX_BYTES, label + " byte count is outside the limit")
    return raw


def read_json(path, label):
    raw = read_plain(path, label)
    value = json.loads(raw.decode("utf-8"))
    require(isinstance(value, dict), label + " root is not an object")
    return value, raw


def find_value_span(text, wanted):
    decoder = json.JSONDecoder()
    position = text.index("{") + 1
    found = None
    while True:
        while text[position].isspace() or text[position] == ",":
            position += 1
        if text[position] == "}":
            return found, position
        key, position = decoder.raw_decode(text, position)
        while text[position].isspace():
            position += 1
        require(text[position] == ":", "top-level key lacks a colon")
        position += 1
        while text[position].isspace():
            position += 1
        start = position
        _, position = decoder.raw_decode(text, start)
        if key == wanted:
            require(found is None, "target key occurs more than once")
            found = (start, position)


def render(value, newline):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2).replace("\n", newline + "  ")


def true_switches(entry):
    present = {key for key in entry if key.endswith("_authorized")}
    require(present == set(AUTHORIZATION_SWITCHES), "authorization switch set differs")
    require(all(type(entry[key]) is bool for key in present), "a switch is not boolean")
    return {key for key in present if entry[key]}


def require_locked(entry):
    require(not true_switches(entry) and entry.get("execution_forbidden") is True
            and entry.get("active_action") is None, "policy entry is not fully closed")


def configure(name):
    global POLICY_ENTRY, RECORD_ROOT
    match = ENTRY_NAME.fullmatch(name or "")
    require(match is not None, "batch entry name differs")
    POLICY_ENTRY, RECORD_ROOT = name, BATCHES_ROOT / match.group(1)


def validate_entry(entry):
    require(entry.get("schema") == ENTRY_SCHEMA, "policy entry schema differs")
    require(entry.get("approved_role") in ROLES, "approved role differs; B is never runnable")
    require(entry.get("approved_gate_sha256") == sha256_file(__file__), "gate bytes are not approved")
    actions = entry.get("actions")
    require(isinstance(actions, dict) and tuple(actions) == ACTION_ORDER, "action registry differs")
    return actions


def initial_entry(init):
    entry = {key: False for key in sorted(AUTHORIZATION_SWITCHES)}
    entry.update({key: init[key] for key in INIT_KEYS if key.startswith("approved_") or key == "batch_id"})
    entry.update({
        "schema": ENTRY_SCHEMA, "status": "ALL_OPERATIONAL_SWITCHES_LOCKED", "execution_forbidden": True,
        "active_action": None,
        "actions": {name: {"attempts_started": 0, "status": "NOT_STARTED", "result_status": "NOT_STARTED",
                           "request_document_sha256": init["request_document_sha256"],
                           "active_approval": None, "attempt_history": [], "not_run_history": [],
                           "result_history": []} for name in ACTION_ORDER},
    })
    return entry


def read_approval(path):
    value, raw = read_json(path, "approval record")
    require(set(value) == set(APPROVAL_KEYS), "approval record keys differ; switch names are forbidden")
    require(value["schema"] == APPROVAL_SCHEMA, "approval schema differs")
    require(value["action"] in ACTION_ORDER, "approval action is unknown")
    require(type(value["attempt_number"]) is int and value["attempt_number"] > 0, "attempt number differs")
    require(isinstance(value["user_approval_verbatim"], str) and value["user_approval_verbatim"].strip(),
            "user approval verbatim is empty")
    require(isinstance(value["other_mainline_hold_until_release_verbatim"], str)
            and value["other_mainline_hold_until_release_verbatim"].strip(),
            "the other mainline's hold confirmation is empty")
    require(value["other_mainline_server_action_running_user_confirmed"] is False,
            "other-mainline running confirmation is not false")
    minutes = value["other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]
    require(type(minutes) is int and minutes >= QUIET_WINDOW_MINUTES[value["action"]],
            "other-mainline quiet-window confirmation is too short")
    require(valid_sha(value["request_document_sha256"]) and valid_sha(value["runner_sha256"])
            and valid_sha(value["plan_sha256"]) and valid_sha(value["review_response_sha256"])
            and value["review_status"] == "PASS",
            "approval bindings/review PASS differ")
    return value, raw


def record_directory(root, action, attempt):
    return Path(root) / (RECORD_PREFIX[action] + str(attempt))


def make_open(before, approval):
    actions = validate_entry(before)
    require_locked(before)
    action, attempt = approval["action"], approval["attempt_number"]
    state = actions[action]
    require(approval["batch_id"] == before["batch_id"], "approval belongs to another batch")
    require(attempt == 1 and state["attempts_started"] == 0, "each batch action has exactly one attempt")
    require(approval["plan_sha256"] == before["approved_plan_sha256"], "plan differs")
    require(approval["request_document_sha256"] == state["request_document_sha256"], "request document differs")
    require(approval["runner_sha256"] == before["approved_runner_sha256"], "runner differs")
    if action == "batch-extract":
        require(actions["control-upload"]["result_status"] == "PASS", "extraction needs the uploaded control files")
    current = record_directory(RECORD_ROOT, action, attempt)
    require(not os.path.lexists(current), "record directory already exists")
    entry = json.loads(json.dumps(before))
    for key in ACTION_TRUE_SWITCHES[action]:
        entry[key] = True
    entry["execution_forbidden"] = False
    entry["active_action"] = action
    entry["status"] = "ACTION_%s_ATTEMPT%d_GATE_OPEN" % (action.upper().replace("-", "_"), attempt)
    row = entry["actions"][action]
    row["attempts_started"] = attempt
    row["active_approval"] = dict(approval)
    row["status"] = "GATE_OPEN_PENDING_SINGLE_EXECUTION"
    return entry, {"action": action, "attempt_number": attempt, "record_root": str(RECORD_ROOT.resolve()),
                   "current_record_directory": str(current)}


def make_close(before, open_audit, started):
    actions = validate_entry(before)
    action, attempt = open_audit["action"], open_audit["attempt_number"]
    require(true_switches(before) == set(ACTION_TRUE_SWITCHES[action]) and before["execution_forbidden"] is False
            and before["active_action"] == action, "policy is not in the audited open state")
    state = actions[action]
    require(state["attempts_started"] == attempt and isinstance(state["active_approval"], dict),
            "open counters or approval differ")
    require(open_audit["record_root"] == str(RECORD_ROOT.resolve()), "open audit record root differs")
    current = record_directory(RECORD_ROOT, action, attempt)
    if started:
        require(current.is_dir() and not current.is_symlink(), "execution-started yes requires the record directory")
    else:
        require(not os.path.lexists(current), "cannot mark not-run after a record appeared")
    entry = json.loads(json.dumps(before))
    for key in ACTION_TRUE_SWITCHES[action]:
        entry[key] = False
    entry["execution_forbidden"] = True
    entry["active_action"] = None
    entry["status"] = "ALL_OPERATIONAL_SWITCHES_LOCKED"
    row = entry["actions"][action]
    history = {"attempt_number": attempt, "approval_sha256": open_audit["approval_record_sha256"],
               "execution_started": started, "record_directory": str(current)}
    if started:
        row["attempt_history"].append(history)
        row["status"] = "GATE_CLOSED_RESULT_PENDING"
        row["result_status"] = "PENDING_EVIDENCE_INTERPRETATION"
    else:
        row["not_run_history"].append(history)
        row["attempts_started"] = attempt - 1
        row["status"] = "CLOSED_WITHOUT_EXECUTION_REOPEN_ALLOWED"
    row["active_approval"] = None
    require_locked(entry)
    return entry, {"action": action, "attempt_number": attempt, "execution_started": started,
                   "record_root": open_audit["record_root"], "current_record_directory": str(current)}


def make_result(before, args):
    actions = validate_entry(before)
    require_locked(before)
    action, attempt = args.action, args.attempt_number
    state = actions[action]
    require(state["attempts_started"] == attempt and state["result_status"] == "PENDING_EVIDENCE_INTERPRETATION",
            "attempt is not awaiting a result")
    current = record_directory(RECORD_ROOT, action, attempt)
    summary, raw = read_json(current / SUMMARY_NAME[action], "runner SUMMARY")
    require(digest(raw) == args.summary_sha256, "runner SUMMARY SHA-256 differs")
    require(summary.get("schema") == SUMMARY_SCHEMA[action] and summary.get("status") == args.summary_status,
            "runner SUMMARY identity differs")
    if action == "batch-extract":
        require(summary.get("plan_sha256") == before["approved_plan_sha256"]
                and summary.get("role") == before["approved_role"], "driver summary belongs to another plan")
    if args.result == "PASS":
        require(args.summary_status == SUCCESS_STATUS[action], "PASS requires the fixed success status")
    acceptance = read_plain(args.acceptance_report, "acceptance report")
    review = read_plain(args.review_response, "review response")
    require(digest(review) == args.review_response_sha256, "review response SHA-256 differs")
    entry = json.loads(json.dumps(before))
    row = entry["actions"][action]
    row["result_status"] = args.result
    row["status"] = "RESULT_%s_RECORDED" % args.result
    record = {"attempt_number": attempt, "result_status": args.result, "summary_status": args.summary_status,
              "summary_sha256": args.summary_sha256, "acceptance_report_sha256": digest(acceptance),
              "review_response_sha256": args.review_response_sha256, "recorded_at_utc": utc_now()}
    row["result_history"].append(record)
    require_locked(entry)
    return entry, {"action": action, "attempt_number": attempt, "result_record": record}


def write_audit(path, raw):
    with open(path, "xb") as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())


def write_entry(policy_path, audit_path, expected_before, mode, build):
    policy_path, audit_path = Path(policy_path), Path(audit_path)
    require(audit_path.parent.is_dir(), "audit directory is missing")
    require(not os.path.lexists(audit_path), "audit path already exists")
    require(valid_sha(expected_before), "expected before SHA-256 is invalid")
    raw_before = read_plain(policy_path, "policy")
    require(digest(raw_before) == expected_before, "policy before SHA-256 differs")
    text = raw_before.decode("utf-8")
    before = json.loads(text)
    span, closing = find_value_span(text, POLICY_ENTRY)
    newline = "\r\n" if "\r\n" in text else "\n"
    if mode == "init":
        require(span is None, "policy entry already exists")
        entry, context = build(None)
        body = text[:closing].rstrip()
        text_after = (body + "," + newline + "  " + json.dumps(POLICY_ENTRY) + ": " + render(entry, newline)
                      + newline + text[closing:])
    else:
        require(span is not None, "policy entry is absent")
        entry, context = build(before[POLICY_ENTRY])
        text_after = text[:span[0]] + render(entry, newline) + text[span[1]:]
    raw_after = text_after.encode("utf-8")
    after = json.loads(text_after)
    others_before = {key: value for key, value in before.items() if key != POLICY_ENTRY}
    others_after = {key: value for key, value in after.items() if key != POLICY_ENTRY}
    require(others_before == others_after and list(others_before) == list(others_after),
            "a non-target entry or the key order changed")
    require(after[POLICY_ENTRY] == entry, "written entry differs")
    pending = policy_path.with_name(policy_path.name + ".gate-v8-" + mode + ".pending")
    require(not os.path.lexists(pending), "policy pending path exists")
    audit = {"schema": AUDIT_SCHEMA, "mode": mode, "policy_path": str(policy_path.resolve()),
             "target_entry": POLICY_ENTRY, "updater_sha256": sha256_file(__file__),
             "policy_sha256_before": expected_before, "policy_sha256_after": digest(raw_after),
             "non_target_entry_count": len(others_before), "non_target_entries_equal": True,
             "true_authorization_switches_after": sorted(true_switches(entry)),
             "execution_forbidden_after": entry["execution_forbidden"], "server_connection_performed": False,
             "recorded_at_utc": utc_now(), **context}
    # What close needs is complete on disk before the policy changes.  An audit left by a
    # later failure cannot close anything: its after-SHA does not match the unchanged policy.
    write_audit(audit_path, canonical(audit))
    pending.write_bytes(raw_after)
    os.replace(str(pending), str(policy_path))
    require(policy_path.read_bytes() == raw_after, "policy writeback differs")
    return audit


def run(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("init", "open", "close", "record-result"), required=True)
    parser.add_argument("--policy", required=True)
    parser.add_argument("--audit", required=True)
    parser.add_argument("--expected-before-sha256")
    parser.add_argument("--init-json")
    parser.add_argument("--approval-json")
    parser.add_argument("--open-audit")
    parser.add_argument("--execution-started", choices=("yes", "no"))
    parser.add_argument("--action", choices=ACTION_ORDER)
    parser.add_argument("--attempt-number", type=int)
    parser.add_argument("--result", choices=("PASS", "FAILED"))
    parser.add_argument("--summary-status")
    parser.add_argument("--summary-sha256")
    parser.add_argument("--acceptance-report")
    parser.add_argument("--review-response")
    parser.add_argument("--review-response-sha256")
    parser.add_argument("--entry", required=True)
    args = parser.parse_args(argv)
    configure(args.entry)
    if args.mode == "init":
        init, _ = read_json(args.init_json, "init record")
        require(set(init) == set(INIT_KEYS) and init["schema"] == "skillformer_scaleout_batch_init_v1"
                and init["approved_gate_sha256"] == sha256_file(__file__)
                and POLICY_ENTRY == "scaleout_batch_" + str(init["batch_id"])
                and init["approved_role"] in ROLES
                and all(valid_sha(init[key]) for key in ("approved_runner_sha256", "approved_plan_sha256",
                                                         "approved_driver_sha256", "approved_ledger_v2_sha256",
                                                         "approved_upload_manifest_sha256", "request_document_sha256")),
                "init record differs")
        build = lambda _before: (initial_entry(init), {"init_record_sha256": sha256_file(args.init_json)})
        expected = args.expected_before_sha256
    elif args.mode == "open":
        approval, raw = read_approval(args.approval_json)
        def build(before):
            entry, context = make_open(before, approval)
            context["approval_record_sha256"] = digest(raw)
            return entry, context
        expected = args.expected_before_sha256
    elif args.mode == "close":
        open_audit, raw = read_json(args.open_audit, "open audit")
        require(open_audit.get("schema") == AUDIT_SCHEMA and open_audit.get("mode") == "open"
                and open_audit.get("target_entry") == POLICY_ENTRY, "open audit identity differs")
        require(args.execution_started is not None, "close requires execution-started")
        started = args.execution_started == "yes"
        build = lambda before: make_close(before, open_audit, started)
        expected = open_audit["policy_sha256_after"]
    else:
        require(None not in (args.action, args.attempt_number, args.result, args.summary_status, args.summary_sha256,
                             args.acceptance_report, args.review_response, args.review_response_sha256),
                "record-result arguments are incomplete")
        build = lambda before: make_result(before, args)
        expected = args.expected_before_sha256
    audit = write_entry(args.policy, args.audit, expected, args.mode, build)
    print(json.dumps({key: audit.get(key) for key in ("mode", "action", "attempt_number", "policy_sha256_after",
                                                     "true_authorization_switches_after", "execution_forbidden_after")},
                     sort_keys=True))
    return 0


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError, json.JSONDecodeError, UnicodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
