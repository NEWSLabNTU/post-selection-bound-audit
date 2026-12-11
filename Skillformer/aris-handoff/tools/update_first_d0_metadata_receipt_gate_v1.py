"""Fixed one-shot policy gate for the historical first-D0 metadata receipt."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASE_GATE = HERE / "update_execution_policy_gate_v8.py"
BASE_GATE_SHA256 = "febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_V1")
REQUEST = PACKAGE / "FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V2.md"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "FIRST_D0_METADATA_RECEIPT_ATTEMPT1"
ENTRY = "first_d0_metadata_receipt_v1_20261102"
ENTRY_SCHEMA = "skillformer_first_d0_metadata_receipt_action_v1"
INIT_SCHEMA = "skillformer_first_d0_metadata_receipt_init_v1"
APPROVAL_SCHEMA = "skillformer_first_d0_metadata_receipt_user_approval_v1"
AUDIT_SCHEMA = "skillformer_first_d0_metadata_receipt_gate_audit_v1"
SUMMARY_SCHEMA = "skillformer_first_d0_metadata_receipt_runner_summary_v1"
AUTH = frozenset({
    "runner_action_execution_authorized", "server_connection_authorized",
    "server_write_authorized", "metadata_identity_read_authorized",
    "metadata_receipt_authorized",
})
WINDOW_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


if digest(BASE_GATE.read_bytes()) != BASE_GATE_SHA256:
    raise RuntimeError("pinned keyed-policy utility SHA-256 differs")
SPEC = importlib.util.spec_from_file_location("first_d0_metadata_gate_base", BASE_GATE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load keyed policy update utilities")
base = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)

Refused = base.Refused
require = base.require
valid_sha = base.valid_sha
sha256_file = base.sha256_file
read_json = base.read_json
INIT_KEYS = frozenset({
    "schema", "approved_gate_sha256", "approved_runner_sha256",
    "approved_receipt_tool_sha256", "approved_receipt_spec_sha256",
    "approved_acceptance_decision_sha256", "approved_request_document_sha256",
})
APPROVAL_KEYS = frozenset({
    "schema", "attempt_number", "user_approval_verbatim", "occupancy_window_id",
    "occupancy_hold_user_guaranteed", "occupancy_released_user_confirmed",
    "other_mainline_server_action_running_user_confirmed",
    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed",
    "vpn_connected_user_confirmed", "local_awake_user_confirmed",
    "request_document_sha256", "runner_sha256", "receipt_tool_sha256",
    "receipt_spec_sha256", "acceptance_decision_sha256",
    "review_response_sha256", "review_status",
})


def configure_base():
    base.POLICY_ENTRY = ENTRY
    base.RECORD_ROOT = RECORD_ROOT
    base.AUTHORIZATION_SWITCHES = AUTH
    base.true_switches = true_switches
    base.AUDIT_SCHEMA = AUDIT_SCHEMA
    base.__file__ = __file__


def true_switches(entry):
    present = {key for key in entry if key.endswith("_authorized")}
    require(present == set(AUTH) and all(type(entry[key]) is bool for key in present),
            "metadata-receipt authorization switch set differs")
    return {key for key in present if entry[key]}


def require_locked(entry):
    require(not true_switches(entry) and entry.get("execution_forbidden") is True
            and entry.get("active_action") is None,
            "metadata-receipt entry is not fully closed")


def initial_entry(init):
    entry = {key: False for key in sorted(AUTH)}
    entry.update({
        "schema": ENTRY_SCHEMA, "status": "ALL_OPERATIONAL_SWITCHES_LOCKED",
        "execution_forbidden": True, "active_action": None,
        "attempts_started": 0, "result_status": "NOT_STARTED",
        "active_approval": None, "attempt_history": [], "not_run_history": [],
        "result_history": [],
        "approved_gate_sha256": init["approved_gate_sha256"],
        "approved_runner_sha256": init["approved_runner_sha256"],
        "approved_receipt_tool_sha256": init["approved_receipt_tool_sha256"],
        "approved_receipt_spec_sha256": init["approved_receipt_spec_sha256"],
        "approved_acceptance_decision_sha256":
            init["approved_acceptance_decision_sha256"],
        "approved_request_document_sha256": init["approved_request_document_sha256"],
    })
    return entry


def validate_entry(entry, closed=True):
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA
            and entry.get("approved_gate_sha256") == sha256_file(__file__),
            "metadata-receipt entry identity differs")
    if closed:
        require_locked(entry)


def read_approval(path):
    value, raw = read_json(path, "metadata-receipt approval")
    require(set(value) == set(APPROVAL_KEYS) and value["schema"] == APPROVAL_SCHEMA,
            "metadata-receipt approval fields differ")
    require(value["attempt_number"] == 1
            and isinstance(value["user_approval_verbatim"], str)
            and value["user_approval_verbatim"].strip()
            and isinstance(value["occupancy_window_id"], str)
            and WINDOW_ID.fullmatch(value["occupancy_window_id"]) is not None
            and value["occupancy_hold_user_guaranteed"] is True
            and value["occupancy_released_user_confirmed"] is False
            and value["other_mainline_server_action_running_user_confirmed"] is False
            and type(value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]) is int
            and value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and value["vpn_connected_user_confirmed"] is True
            and value["local_awake_user_confirmed"] is True,
            "metadata-receipt approval/active-hold facts differ")
    require(all(valid_sha(value[key]) for key in (
        "request_document_sha256", "runner_sha256", "receipt_tool_sha256",
        "receipt_spec_sha256", "acceptance_decision_sha256",
        "review_response_sha256")) and value["review_status"] == "PASS",
        "metadata-receipt approval bindings/review differ")
    return value, raw


def make_open(before, approval):
    validate_entry(before)
    require(before["attempts_started"] == 0 and before["result_status"] == "NOT_STARTED",
            "metadata-receipt action was already consumed")
    require(approval["runner_sha256"] == before["approved_runner_sha256"]
            and approval["receipt_tool_sha256"] == before["approved_receipt_tool_sha256"]
            and approval["receipt_spec_sha256"] == before["approved_receipt_spec_sha256"]
            and approval["acceptance_decision_sha256"]
                == before["approved_acceptance_decision_sha256"]
            and approval["request_document_sha256"]
                == before["approved_request_document_sha256"],
            "metadata-receipt approval bytes differ")
    require(not os.path.lexists(RECORD), "metadata-receipt record directory exists")
    entry = json.loads(json.dumps(before))
    for key in AUTH:
        entry[key] = True
    entry.update({"execution_forbidden": False, "active_action": "metadata-receipt",
                  "status": "GATE_OPEN_SINGLE_EXECUTION", "attempts_started": 1,
                  "active_approval": dict(approval), "result_status": "PENDING_EXECUTION"})
    return entry, {"action": "metadata-receipt", "attempt_number": 1,
                   "approval_record_sha256": None,
                   "occupancy_window_id": approval["occupancy_window_id"],
                   "record_root": str(RECORD_ROOT.resolve()),
                   "current_record_directory": str(RECORD.resolve())}


def make_close(before, open_audit, started):
    validate_entry(before, closed=False)
    require(true_switches(before) == set(AUTH)
            and before.get("execution_forbidden") is False
            and before.get("active_action") == "metadata-receipt"
            and before.get("attempts_started") == 1,
            "metadata-receipt entry is not in the audited open state")
    if started:
        require(RECORD.is_dir() and not RECORD.is_symlink(),
                "execution-started yes requires the record directory")
    else:
        require(not os.path.lexists(RECORD), "cannot mark not-run after record appeared")
    entry = json.loads(json.dumps(before))
    for key in AUTH:
        entry[key] = False
    entry.update({"execution_forbidden": True, "active_action": None,
                  "status": "ALL_OPERATIONAL_SWITCHES_LOCKED", "active_approval": None})
    history = {"attempt_number": 1,
               "approval_sha256": open_audit["approval_record_sha256"],
               "execution_started": started, "record_directory": str(RECORD.resolve()),
               "occupancy_window_id": open_audit["occupancy_window_id"]}
    if started:
        entry["attempt_history"].append(history)
        entry["result_status"] = "EVIDENCE_PENDING_INTERPRETATION"
    else:
        entry["not_run_history"].append(history)
        entry["attempts_started"] = 0
        entry["result_status"] = "NOT_STARTED"
    require_locked(entry)
    return entry, {"action": "metadata-receipt", "attempt_number": 1,
                   "execution_started": started, "record_root": str(RECORD_ROOT.resolve()),
                   "current_record_directory": str(RECORD.resolve())}


def make_result(before, args):
    validate_entry(before)
    require(before["attempts_started"] == 1
            and before["result_status"] == "EVIDENCE_PENDING_INTERPRETATION",
            "metadata-receipt attempt is not awaiting a result")
    summary, raw = read_json(RECORD / "SUMMARY.json", "metadata-receipt SUMMARY")
    require(base.digest(raw) == args.summary_sha256
            and summary.get("schema") == SUMMARY_SCHEMA
            and summary.get("status") == args.summary_status,
            "metadata-receipt SUMMARY identity/SHA differs")
    if args.result == "PASS":
        require(args.summary_status == "METADATA_RECEIPT_PASS_PENDING_ACCEPTANCE"
                and (RECORD / "parent_receipt.json").is_file()
                and summary.get("numeric_arrays_read_by_receipt") is False
                and summary.get("scientific_conclusion") is False,
                "metadata-receipt PASS boundary differs")
    acceptance = base.read_plain(args.acceptance_report, "acceptance report")
    review = base.read_plain(args.review_response, "review response")
    require(base.digest(review) == args.review_response_sha256,
            "review response SHA-256 differs")
    entry = json.loads(json.dumps(before))
    entry["result_status"] = args.result
    entry["status"] = "RESULT_%s_RECORDED" % args.result
    row = {"attempt_number": 1, "result_status": args.result,
           "summary_status": args.summary_status, "summary_sha256": args.summary_sha256,
           "acceptance_report_sha256": base.digest(acceptance),
           "review_response_sha256": args.review_response_sha256,
           "recorded_at_utc": base.utc_now()}
    entry["result_history"].append(row)
    require_locked(entry)
    return entry, {"action": "metadata-receipt", "attempt_number": 1,
                   "result_record": row}


def run(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("init", "open", "close", "record-result"),
                        required=True)
    parser.add_argument("--policy", required=True)
    parser.add_argument("--audit", required=True)
    parser.add_argument("--expected-before-sha256")
    parser.add_argument("--init-json")
    parser.add_argument("--approval-json")
    parser.add_argument("--open-audit")
    parser.add_argument("--execution-started", choices=("yes", "no"))
    parser.add_argument("--result", choices=("PASS", "FAILED"))
    parser.add_argument("--summary-status")
    parser.add_argument("--summary-sha256")
    parser.add_argument("--acceptance-report")
    parser.add_argument("--review-response")
    parser.add_argument("--review-response-sha256")
    args = parser.parse_args(argv)
    configure_base()
    if args.mode == "init":
        init, _ = read_json(args.init_json, "metadata-receipt init")
        require(set(init) == set(INIT_KEYS) and init["schema"] == INIT_SCHEMA
                and init["approved_gate_sha256"] == sha256_file(__file__)
                and all(valid_sha(init[key]) for key in INIT_KEYS if key != "schema"),
                "metadata-receipt init fields differ")
        build = lambda _before: (initial_entry(init),
                                 {"init_record_sha256": sha256_file(args.init_json)})
        expected = args.expected_before_sha256
    elif args.mode == "open":
        approval, raw = read_approval(args.approval_json)

        def build(before):
            entry, context = make_open(before, approval)
            context["approval_record_sha256"] = base.digest(raw)
            return entry, context

        expected = args.expected_before_sha256
    elif args.mode == "close":
        open_audit, _ = read_json(args.open_audit, "metadata-receipt open audit")
        require(open_audit.get("schema") == AUDIT_SCHEMA
                and open_audit.get("mode") == "open"
                and open_audit.get("target_entry") == ENTRY,
                "metadata-receipt open audit identity differs")
        require(args.execution_started is not None, "close requires execution-started")
        started = args.execution_started == "yes"
        build = lambda before: make_close(before, open_audit, started)
        expected = open_audit["policy_sha256_after"]
    else:
        require(None not in (args.result, args.summary_status, args.summary_sha256,
                             args.acceptance_report, args.review_response,
                             args.review_response_sha256),
                "record-result arguments are incomplete")
        build = lambda before: make_result(before, args)
        expected = args.expected_before_sha256
    audit = base.write_entry(args.policy, args.audit, expected, args.mode, build)
    print(json.dumps({"mode": audit["mode"],
                      "policy_sha256_after": audit["policy_sha256_after"],
                      "true_authorization_switches_after":
                          audit["true_authorization_switches_after"],
                      "execution_forbidden_after": audit["execution_forbidden_after"]},
                     sort_keys=True))
    return 0


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
