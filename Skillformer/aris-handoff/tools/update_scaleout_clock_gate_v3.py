"""Reusable keyed gate for one-shot server-clock measurement entries.

Each use supplies a new, constrained entry name and its exact evidence root.
The approval cannot choose switches.  The tool only edits the policy path
explicitly supplied by the caller and never connects to a server.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASE_GATE = HERE / "update_execution_policy_gate_v8.py"
BASE_GATE_SHA256 = "febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6"
RUNNER = HERE / "scaleout_clock_runner_v4.py"
DRIVER = HERE / "formal_scaleout_driver_v13.py"
DRIVER_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_V1")
REQUEST = PACKAGE / "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V1.md"
RECORDS_BASE = PACKAGE / "REUSABLE_CLOCK_RECORDS"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


if digest(BASE_GATE.read_bytes()) != BASE_GATE_SHA256:
    raise RuntimeError("pinned keyed-policy utility SHA-256 differs")
SPEC = importlib.util.spec_from_file_location("reusable_clock_gate_v3_base", BASE_GATE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load keyed policy update utilities")
base = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)

ENTRY_NAME = re.compile(r"scaleout_clock_remeasure_[a-z0-9][a-z0-9_]{0,63}")
WINDOW_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}")
ENTRY_SCHEMA = "skillformer_reusable_clock_measurement_action_v1"
INIT_SCHEMA = "skillformer_reusable_clock_measurement_init_v1"
APPROVAL_SCHEMA = "skillformer_reusable_clock_measurement_user_approval_v1"
AUDIT_SCHEMA = "skillformer_reusable_clock_measurement_gate_audit_v1"
SUMMARY_SCHEMA = "skillformer_scaleout_clock_runner_summary_v1"
AUTH = frozenset({"runner_action_execution_authorized", "server_connection_authorized",
                  "clock_measure_authorized"})
INIT_KEYS = frozenset({
    "schema", "entry_name", "record_root", "approved_gate_sha256",
    "approved_runner_sha256", "approved_clock_tool_sha256",
    "approved_driver_formula_source_sha256", "approved_request_document_sha256",
})
APPROVAL_KEYS = frozenset({
    "schema", "entry_name", "record_root", "attempt_number",
    "user_approval_verbatim", "occupancy_window_id",
    "occupancy_hold_user_guaranteed", "occupancy_released_user_confirmed",
    "other_mainline_server_action_running_user_confirmed",
    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed",
    "vpn_connected_user_confirmed", "local_awake_user_confirmed",
    "t7_coexistence_user_verbatim", "t7_coexistence_reply_sha256",
    "request_document_sha256", "runner_sha256", "clock_tool_sha256",
    "driver_formula_source_sha256", "review_response_sha256", "review_status",
})
T7_COEXISTENCE_USER_VERBATIM = (
    "我决定接受 SkillFormer 的 CPU 提取和时钟测量与另一主线 T7 重叠，并接受这些代价："
    "T7 运行期的吞吐读数会被污染，内存争用无法排除。"
)
T7_COEXISTENCE_REPLY_SHA256 = (
    "a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c"
)

Refused = base.Refused
require = base.require
valid_sha = base.valid_sha
sha256_file = base.sha256_file
read_json = base.read_json


def configure(entry_name, record_root):
    require(ENTRY_NAME.fullmatch(entry_name or "") is not None,
            "reusable clock entry name differs")
    supplied = Path(record_root)
    require(supplied.is_absolute(), "reusable clock record root is not absolute")
    wanted = RECORDS_BASE / entry_name
    require(supplied.resolve(strict=False) == wanted.resolve(strict=False),
            "reusable clock record root is not the entry's fixed directory")
    base.POLICY_ENTRY = entry_name
    base.RECORD_ROOT = supplied
    base.AUTHORIZATION_SWITCHES = AUTH
    base.true_switches = true_switches
    base.AUDIT_SCHEMA = AUDIT_SCHEMA
    base.__file__ = __file__
    return supplied, supplied / "CLOCK_MEASURE_ATTEMPT1"


def true_switches(entry):
    present = {key for key in entry if key.endswith("_authorized")}
    require(present == set(AUTH) and all(type(entry[key]) is bool for key in present),
            "reusable clock authorization switch set differs")
    return {key for key in present if entry[key]}


def require_locked(entry):
    require(not true_switches(entry) and entry.get("execution_forbidden") is True
            and entry.get("active_action") is None,
            "reusable clock entry is not fully closed")


def validate_entry(entry, entry_name, record_root, require_closed=True):
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA
            and entry.get("bound_entry_name") == entry_name
            and Path(entry.get("bound_record_root", "")).resolve(strict=False)
                == record_root.resolve(strict=False)
            and entry.get("approved_gate_sha256") == sha256_file(__file__),
            "reusable clock entry identity/binding differs")
    if require_closed:
        require_locked(entry)
    return entry


def initial_entry(init):
    entry = {key: False for key in sorted(AUTH)}
    entry.update({
        "schema": ENTRY_SCHEMA, "bound_entry_name": init["entry_name"],
        "bound_record_root": init["record_root"],
        "status": "ALL_OPERATIONAL_SWITCHES_LOCKED",
        "execution_forbidden": True, "active_action": None,
        "attempts_started": 0, "result_status": "NOT_STARTED",
        "active_approval": None, "attempt_history": [], "not_run_history": [],
        "result_history": [],
        "approved_gate_sha256": init["approved_gate_sha256"],
        "approved_runner_sha256": init["approved_runner_sha256"],
        "approved_clock_tool_sha256": init["approved_clock_tool_sha256"],
        "approved_driver_formula_source_sha256":
            init["approved_driver_formula_source_sha256"],
        "approved_request_document_sha256": init["approved_request_document_sha256"],
    })
    return entry


def validate_mainline(value):
    running = value["other_mainline_server_action_running_user_confirmed"]
    require(type(running) is bool, "other-mainline running confirmation is not boolean")
    if running is False:
        require(value["t7_coexistence_user_verbatim"] is None
                and value["t7_coexistence_reply_sha256"] is None,
                "coexistence evidence must be null when no other-mainline action runs")
    else:
        require(value["t7_coexistence_user_verbatim"] == T7_COEXISTENCE_USER_VERBATIM
                and value["t7_coexistence_reply_sha256"]
                    == T7_COEXISTENCE_REPLY_SHA256,
                "T7 coexistence evidence differs")


def read_approval(path, entry_name, record_root):
    value, raw = read_json(path, "reusable clock approval")
    require(set(value) == set(APPROVAL_KEYS) and value["schema"] == APPROVAL_SCHEMA,
            "reusable clock approval fields differ")
    require(value["entry_name"] == entry_name
            and Path(value["record_root"]).resolve(strict=False)
                == record_root.resolve(strict=False)
            and value["attempt_number"] == 1
            and isinstance(value["user_approval_verbatim"], str)
            and value["user_approval_verbatim"].strip()
            and isinstance(value["occupancy_window_id"], str)
            and WINDOW_ID.fullmatch(value["occupancy_window_id"]) is not None
            and value["occupancy_hold_user_guaranteed"] is True
            and value["occupancy_released_user_confirmed"] is False
            and type(value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]) is int
            and value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and value["vpn_connected_user_confirmed"] is True
            and value["local_awake_user_confirmed"] is True,
            "reusable clock approval/active-hold facts differ")
    validate_mainline(value)
    require(all(valid_sha(value[key]) for key in (
        "request_document_sha256", "runner_sha256", "clock_tool_sha256",
        "driver_formula_source_sha256", "review_response_sha256"))
        and value["review_status"] == "PASS",
        "reusable clock approval bindings/review differ")
    return value, raw


def make_open(before, approval, entry_name, record_root, record):
    validate_entry(before, entry_name, record_root)
    require(before["attempts_started"] == 0 and before["result_status"] == "NOT_STARTED",
            "reusable clock entry was already consumed")
    require(approval["runner_sha256"] == before["approved_runner_sha256"]
            and approval["clock_tool_sha256"] == before["approved_clock_tool_sha256"]
            and approval["driver_formula_source_sha256"]
                == before["approved_driver_formula_source_sha256"]
            and approval["request_document_sha256"]
                == before["approved_request_document_sha256"],
            "reusable clock approval bytes differ")
    require(not os.path.lexists(record), "reusable clock record directory already exists")
    entry = json.loads(json.dumps(before))
    for key in AUTH:
        entry[key] = True
    entry.update({
        "execution_forbidden": False, "active_action": "clock-measure",
        "status": "GATE_OPEN_SINGLE_EXECUTION", "attempts_started": 1,
        "active_approval": dict(approval), "result_status": "PENDING_EXECUTION",
    })
    return entry, {"action": "clock-measure", "attempt_number": 1,
                   "occupancy_window_id": approval["occupancy_window_id"],
                   "record_root": str(record_root.resolve()),
                   "current_record_directory": str(record.resolve())}


def make_close(before, open_audit, started, entry_name, record_root, record):
    validate_entry(before, entry_name, record_root, require_closed=False)
    require(true_switches(before) == set(AUTH)
            and before.get("execution_forbidden") is False
            and before.get("active_action") == "clock-measure"
            and before.get("attempts_started") == 1,
            "reusable clock policy is not in the audited open state")
    require(open_audit.get("record_root") == str(record_root.resolve()),
            "reusable clock open audit root differs")
    if started:
        require(record.is_dir() and not record.is_symlink(),
                "execution-started yes requires the record directory")
    else:
        require(not os.path.lexists(record), "cannot mark not-run after a record appeared")
    entry = json.loads(json.dumps(before))
    for key in AUTH:
        entry[key] = False
    entry.update({"execution_forbidden": True, "active_action": None,
                  "status": "ALL_OPERATIONAL_SWITCHES_LOCKED",
                  "active_approval": None})
    history = {"attempt_number": 1,
               "approval_sha256": open_audit["approval_record_sha256"],
               "execution_started": started, "record_directory": str(record.resolve()),
               "occupancy_window_id": open_audit["occupancy_window_id"]}
    if started:
        entry["attempt_history"].append(history)
        entry["result_status"] = "EVIDENCE_PENDING_INTERPRETATION"
    else:
        entry["not_run_history"].append(history)
        entry["attempts_started"] = 0
        entry["result_status"] = "NOT_STARTED"
    require_locked(entry)
    return entry, {"action": "clock-measure", "attempt_number": 1,
                   "execution_started": started,
                   "occupancy_window_id": open_audit["occupancy_window_id"],
                   "record_root": str(record_root.resolve()),
                   "current_record_directory": str(record.resolve())}


def make_result(before, args, entry_name, record_root, record):
    validate_entry(before, entry_name, record_root)
    require(before["attempts_started"] == 1
            and before["result_status"] == "EVIDENCE_PENDING_INTERPRETATION",
            "reusable clock attempt is not awaiting a result")
    summary, summary_raw = read_json(record / "SUMMARY.json", "clock SUMMARY")
    require(base.digest(summary_raw) == args.summary_sha256
            and summary.get("schema") == SUMMARY_SCHEMA
            and summary.get("status") == args.summary_status,
            "reusable clock SUMMARY identity/SHA differs")
    if args.result == "PASS":
        require(args.summary_status == "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE"
                and (record / "clock_measurement.json").is_file(),
                "clock PASS requires fixed success status and measurement")
    acceptance = base.read_plain(args.acceptance_report, "clock acceptance report")
    review = base.read_plain(args.review_response, "clock review response")
    require(base.digest(review) == args.review_response_sha256,
            "clock review response SHA-256 differs")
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
    return entry, {"action": "clock-measure", "attempt_number": 1,
                   "result_record": row}


def run(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("init", "open", "close", "record-result"),
                        required=True)
    parser.add_argument("--entry", required=True)
    parser.add_argument("--record-root", required=True)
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
    record_root, record = configure(args.entry, args.record_root)
    if args.mode == "init":
        init, _ = read_json(args.init_json, "reusable clock init")
        require(set(init) == set(INIT_KEYS) and init["schema"] == INIT_SCHEMA
                and init["entry_name"] == args.entry
                and Path(init["record_root"]).resolve(strict=False)
                    == record_root.resolve(strict=False)
                and init["approved_gate_sha256"] == sha256_file(__file__)
                and all(valid_sha(init[key]) for key in INIT_KEYS
                        if key not in {"schema", "entry_name", "record_root"}),
                "reusable clock init fields differ")
        build = lambda _before: (initial_entry(init),
                                 {"init_record_sha256": sha256_file(args.init_json)})
        expected = args.expected_before_sha256
    elif args.mode == "open":
        approval, raw = read_approval(args.approval_json, args.entry, record_root)

        def build(before):
            entry, context = make_open(before, approval, args.entry, record_root, record)
            context["approval_record_sha256"] = base.digest(raw)
            return entry, context

        expected = args.expected_before_sha256
    elif args.mode == "close":
        open_audit, _ = read_json(args.open_audit, "reusable clock open audit")
        require(open_audit.get("schema") == AUDIT_SCHEMA
                and open_audit.get("mode") == "open"
                and open_audit.get("target_entry") == args.entry,
                "reusable clock open audit identity differs")
        require(args.execution_started is not None, "close requires execution-started")
        started = args.execution_started == "yes"
        build = lambda before: make_close(before, open_audit, started,
                                          args.entry, record_root, record)
        expected = open_audit["policy_sha256_after"]
    else:
        require(None not in (args.result, args.summary_status, args.summary_sha256,
                             args.acceptance_report, args.review_response,
                             args.review_response_sha256),
                "record-result arguments are incomplete")
        build = lambda before: make_result(before, args, args.entry, record_root, record)
        expected = args.expected_before_sha256
    audit = base.write_entry(args.policy, args.audit, expected, args.mode, build)
    print(json.dumps({
        "mode": audit["mode"], "policy_sha256_after": audit["policy_sha256_after"],
        "true_authorization_switches_after": audit["true_authorization_switches_after"],
        "execution_forbidden_after": audit["execution_forbidden_after"],
    }, sort_keys=True))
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
