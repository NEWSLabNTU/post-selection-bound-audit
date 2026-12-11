"""Keyed policy gate for the one separately approved calib08 GPU-status read.

Only the ``calib08_gpu_status`` top-level entry may change.  The action has one
attempt, enables exactly three fixed switches, and can be closed whether or not
the runner actually started.  This tool performs no server connection.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("policy_gate_v8_utilities", HERE / "update_execution_policy_gate_v8.py")
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load keyed policy update utilities")
base = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)

ENTRY = "calib08_gpu_status"
ENTRY_SCHEMA = "skillformer_gpu_status_action_v1"
INIT_SCHEMA = "skillformer_gpu_status_init_v1"
APPROVAL_SCHEMA = "skillformer_gpu_status_user_approval_v1"
AUTH = frozenset({"runner_action_execution_authorized", "server_connection_authorized",
                  "gpu_status_read_authorized"})
CALIB08 = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031" / "calib08")
RECORD = CALIB08 / "GPU_STATUS_ATTEMPT1"
INIT_KEYS = frozenset({"schema", "approved_gate_sha256", "approved_runner_sha256", "approved_script_sha256",
                       "approved_request_document_sha256"})
APPROVAL_KEYS = frozenset({
    "schema", "attempt_number", "user_approval_verbatim",
    "other_mainline_server_action_running_user_confirmed",
    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed",
    "request_document_sha256", "runner_sha256", "script_sha256",
    "review_response_sha256", "review_status",
})

Refused = base.Refused
require = base.require
valid_sha = base.valid_sha
sha256_file = base.sha256_file
read_json = base.read_json


def true_switches(entry):
    present = {key for key in entry if key.endswith("_authorized")}
    require(present == set(AUTH) and all(type(entry[key]) is bool for key in present),
            "GPU-status authorization switch set differs")
    return {key for key in present if entry[key]}


def require_locked(entry):
    require(not true_switches(entry) and entry.get("execution_forbidden") is True
            and entry.get("active_action") is None,
            "GPU-status policy entry is not fully closed")


def initial_entry(init):
    entry = {key: False for key in sorted(AUTH)}
    entry.update({"schema": ENTRY_SCHEMA, "status": "ALL_OPERATIONAL_SWITCHES_LOCKED",
                  "execution_forbidden": True, "active_action": None,
                  "attempts_started": 0, "result_status": "NOT_STARTED",
                  "active_approval": None, "attempt_history": [], "not_run_history": [],
                  "approved_gate_sha256": init["approved_gate_sha256"],
                  "approved_runner_sha256": init["approved_runner_sha256"],
                  "approved_script_sha256": init["approved_script_sha256"],
                  "approved_request_document_sha256": init["approved_request_document_sha256"]})
    return entry


def validate_entry(entry):
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA,
            "GPU-status entry schema differs")
    require(entry.get("approved_gate_sha256") == sha256_file(__file__),
            "GPU-status gate bytes are not approved")
    require_locked(entry)
    return entry


def read_approval(path):
    value, raw = read_json(path, "GPU-status approval")
    require(set(value) == set(APPROVAL_KEYS) and value["schema"] == APPROVAL_SCHEMA,
            "GPU-status approval fields differ")
    require(value["attempt_number"] == 1
            and isinstance(value["user_approval_verbatim"], str)
            and value["user_approval_verbatim"].strip()
            and value["other_mainline_server_action_running_user_confirmed"] is False
            and type(value["other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]) is int
            and value["other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20,
            "GPU-status approval facts differ")
    require(all(valid_sha(value[key]) for key in (
        "request_document_sha256", "runner_sha256", "script_sha256",
        "review_response_sha256")) and value["review_status"] == "PASS",
        "GPU-status approval bindings/review differ")
    return value, raw


def make_open(before, approval):
    validate_entry(before)
    require(before["attempts_started"] == 0 and before["result_status"] == "NOT_STARTED",
            "GPU-status action was already consumed")
    require(approval["runner_sha256"] == before["approved_runner_sha256"]
            and approval["script_sha256"] == before["approved_script_sha256"]
            and approval["request_document_sha256"] == before["approved_request_document_sha256"],
            "GPU-status approval bytes differ")
    require(not os.path.lexists(RECORD), "GPU-status record directory already exists")
    entry = json.loads(json.dumps(before))
    for key in AUTH:
        entry[key] = True
    entry.update({"execution_forbidden": False, "active_action": "gpu-status",
                  "status": "GATE_OPEN_SINGLE_EXECUTION", "attempts_started": 1,
                  "active_approval": dict(approval), "result_status": "PENDING_EXECUTION"})
    return entry, {"action": "gpu-status", "attempt_number": 1,
                   "record_root": str(CALIB08.resolve()),
                   "current_record_directory": str(RECORD.resolve())}


def make_close(before, open_audit, started):
    require(isinstance(before, dict) and before.get("schema") == ENTRY_SCHEMA,
            "GPU-status entry schema differs")
    require(true_switches(before) == set(AUTH)
            and before.get("execution_forbidden") is False
            and before.get("active_action") == "gpu-status"
            and before.get("attempts_started") == 1,
            "GPU-status policy is not in the audited open state")
    if started:
        require(RECORD.is_dir() and not RECORD.is_symlink(),
                "execution-started yes requires the record directory")
    else:
        require(not os.path.lexists(RECORD), "cannot mark not-run after a record appeared")
    entry = json.loads(json.dumps(before))
    for key in AUTH:
        entry[key] = False
    entry.update({"execution_forbidden": True, "active_action": None,
                  "status": "ALL_OPERATIONAL_SWITCHES_LOCKED", "active_approval": None})
    history = {"attempt_number": 1,
               "approval_sha256": open_audit["approval_record_sha256"],
               "execution_started": started, "record_directory": str(RECORD.resolve())}
    if started:
        entry["attempt_history"].append(history)
        entry["result_status"] = "EVIDENCE_PENDING_INTERPRETATION"
    else:
        entry["not_run_history"].append(history)
        entry["attempts_started"] = 0
        entry["result_status"] = "NOT_STARTED"
    require_locked(entry)
    return entry, {"action": "gpu-status", "attempt_number": 1,
                   "execution_started": started, "record_root": str(CALIB08.resolve()),
                   "current_record_directory": str(RECORD.resolve())}


def configure_base():
    base.POLICY_ENTRY = ENTRY
    base.RECORD_ROOT = CALIB08
    base.AUTHORIZATION_SWITCHES = AUTH
    base.true_switches = true_switches
    base.AUDIT_SCHEMA = "skillformer_gpu_status_gate_audit_v1"
    base.__file__ = __file__


def run(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("init", "open", "close"), required=True)
    parser.add_argument("--policy", required=True)
    parser.add_argument("--audit", required=True)
    parser.add_argument("--expected-before-sha256")
    parser.add_argument("--init-json")
    parser.add_argument("--approval-json")
    parser.add_argument("--open-audit")
    parser.add_argument("--execution-started", choices=("yes", "no"))
    args = parser.parse_args(argv)
    configure_base()
    if args.mode == "init":
        init, _ = read_json(args.init_json, "GPU-status init")
        require(set(init) == set(INIT_KEYS) and init["schema"] == INIT_SCHEMA
                and all(valid_sha(init[key]) for key in INIT_KEYS if key != "schema"),
                "GPU-status init fields differ")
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
    else:
        open_audit, _ = read_json(args.open_audit, "GPU-status open audit")
        require(open_audit.get("schema") == base.AUDIT_SCHEMA
                and open_audit.get("mode") == "open"
                and open_audit.get("target_entry") == ENTRY,
                "GPU-status open audit identity differs")
        require(args.execution_started is not None, "close requires execution-started")
        started = args.execution_started == "yes"
        build = lambda before: make_close(before, open_audit, started)
        expected = open_audit["policy_sha256_after"]
    audit = base.write_entry(args.policy, args.audit, expected, args.mode, build)
    print(json.dumps({"mode": audit["mode"],
                      "policy_sha256_after": audit["policy_sha256_after"],
                      "true_authorization_switches_after": audit["true_authorization_switches_after"],
                      "execution_forbidden_after": audit["execution_forbidden_after"]}, sort_keys=True))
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
