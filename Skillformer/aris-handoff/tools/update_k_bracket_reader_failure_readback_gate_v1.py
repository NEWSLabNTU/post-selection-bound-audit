"""One-shot policy gate for the fixed K reader failure-evidence readback."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
HANDOFF = HERE.parent
PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1" /
           "K_BRACKET_READER_FAILURE_READBACK_V1")
RECORD = PACKAGE / "READBACK_ATTEMPT1"
SOURCE_RECORD = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                 "local_engineering_batch3" / "KBS1" /
                 "k_bracket_real_v1_read_reapply1" / "ATTEMPT1")
SOURCE_ENTRY = "k_bracket_real_v1_read_reapply1"
SOURCE_STATUS = "FAILED_NO_RETRY"
SOURCE_SUMMARY_SHA256 = "2740e0d37613ec74c589116f2aa3cfa27163e9d5bf2a13582d4fc199fd914ba0"
SOURCE_STDOUT_SHA256 = "c624c2b758e163581487143695f33eb7c946299cb1760b6b4512bc7a01a94b33"
REMOTE_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106"
ENTRY = "k_bracket_reader_failure_readback_v1"
ENTRY_SCHEMA = "skillformer_k_bracket_reader_failure_readback_action_v1"
INIT_SCHEMA = "skillformer_k_bracket_reader_failure_readback_init_v1"
APPROVAL_SCHEMA = "skillformer_k_bracket_reader_failure_readback_user_approval_v1"
AUDIT_SCHEMA = "skillformer_k_bracket_reader_failure_readback_gate_audit_v1"
ACTION = "reader-failure-readback"
AUTH = frozenset({
    "runner_action_execution_authorized",
    "server_connection_authorized",
    "failure_evidence_read_authorized",
})
WINDOW_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}")
SHA256 = re.compile(r"[0-9a-f]{64}")
BASE_SHA256 = "febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
REPLY_BASENAME = "OTHER_MAINLINE_REPLY_V1.md"
INIT_KEYS = frozenset({
    "schema", "approved_gate_sha256", "approved_runner_sha256",
    "approved_script_sha256", "approved_request_document_sha256",
    "source_entry", "source_summary_sha256", "source_stdout_sha256",
    "remote_root",
})
APPROVAL_KEYS_BASE = frozenset({
    "schema", "attempt_number", "user_approval_verbatim",
    "occupancy_window_id", "occupancy_hold_user_guaranteed",
    "occupancy_released_user_confirmed", "vpn_connected_user_confirmed",
    "local_machine_awake_user_confirmed",
    "k_mainline_mutex_released_user_confirmed",
    "other_mainline_server_action_running_user_confirmed",
    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed",
    "request_document_sha256", "runner_sha256", "script_sha256",
    "review_response_sha256", "review_status",
})


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path):
    return digest(Path(path).read_bytes())


def valid_sha(value):
    return isinstance(value, str) and SHA256.fullmatch(value) is not None


def load_exact(path, wanted_sha, name):
    raw = Path(path).read_bytes()
    require(digest(raw) == wanted_sha, "pinned dependency SHA differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


base = load_exact(HERE / "update_execution_policy_gate_v8.py", BASE_SHA256,
                  "k_reader_readback_policy_writer_v1")
evidence = load_exact(HERE / "generic_coexistence_evidence_v1.py", EVIDENCE_SHA256,
                      "k_reader_readback_coexistence_v1")
APPROVAL_KEYS = frozenset(set(APPROVAL_KEYS_BASE) | set(evidence.APPROVAL_FIELDS))


def read_json(path, label):
    raw = Path(path).read_bytes()
    try:
        value = json.loads(raw.decode("utf-8"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise Refused(label + " is not UTF-8 JSON") from exc
    require(isinstance(value, dict), label + " is not an object")
    return value, raw


def validate_source_files():
    summary = SOURCE_RECORD / "SUMMARY.json"
    stdout = SOURCE_RECORD / "stdout.bin"
    require(summary.is_file() and not summary.is_symlink()
            and sha256_file(summary) == SOURCE_SUMMARY_SHA256,
            "source failure summary differs")
    require(stdout.is_file() and not stdout.is_symlink()
            and sha256_file(stdout) == SOURCE_STDOUT_SHA256,
            "source failure stdout differs")
    value = json.loads(summary.read_bytes())
    require(value.get("status") == SOURCE_STATUS,
            "source failure summary status differs")


def validate_coexistence(value):
    try:
        decision = evidence.validate_approval_fields(value)
        if decision is not None:
            reply = Path(value["coexistence_decision_path"]).with_name(REPLY_BASENAME)
            require(reply.is_file() and not reply.is_symlink()
                    and 0 < reply.stat().st_size <= 1 << 20,
                    "coexistence reply file missing/non-plain/over cap")
            require(sha256_file(reply) == decision["other_mainline_reply_sha256"],
                    "actual coexistence reply SHA differs")
        return decision
    except evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc


def read_approval(path):
    value, raw = read_json(path, "reader failure readback approval")
    require(set(value) == set(APPROVAL_KEYS)
            and value.get("schema") == APPROVAL_SCHEMA,
            "reader failure readback approval fields differ")
    require(value.get("attempt_number") == 1
            and isinstance(value.get("user_approval_verbatim"), str)
            and value["user_approval_verbatim"].strip()
            and isinstance(value.get("occupancy_window_id"), str)
            and WINDOW_ID.fullmatch(value["occupancy_window_id"]) is not None
            and value.get("occupancy_hold_user_guaranteed") is True
            and value.get("occupancy_released_user_confirmed") is False
            and value.get("vpn_connected_user_confirmed") is True
            and value.get("local_machine_awake_user_confirmed") is True
            and value.get("k_mainline_mutex_released_user_confirmed") is True
            and type(value.get(
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")) is int
            and value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and value.get("review_status") == "PASS"
            and all(valid_sha(value.get(key)) for key in (
                "request_document_sha256", "runner_sha256", "script_sha256",
                "review_response_sha256")),
            "reader failure readback approval/hold/bindings differ")
    validate_coexistence(value)
    return value, raw


def true_switches(entry):
    present = {key for key in entry if key.endswith("_authorized")}
    require(present == set(AUTH) and all(type(entry[key]) is bool for key in present),
            "reader failure readback authorization switch set differs")
    return {key for key in present if entry[key]}


def require_locked(entry):
    require(not true_switches(entry)
            and entry.get("execution_forbidden") is True
            and entry.get("active_action") is None,
            "reader failure readback entry is not fully locked")


def initial_entry(init):
    return {
        **{key: False for key in sorted(AUTH)},
        "schema": ENTRY_SCHEMA,
        "status": "ALL_OPERATIONAL_SWITCHES_LOCKED",
        "execution_forbidden": True,
        "active_action": None,
        "attempts_started": 0,
        "result_status": "NOT_STARTED",
        "active_approval": None,
        "attempt_history": [],
        "not_run_history": [],
        **{key: init[key] for key in INIT_KEYS if key != "schema"},
    }


def validate_entry(entry):
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA,
            "reader failure readback entry schema differs")
    require(entry.get("approved_gate_sha256") == sha256_file(__file__)
            and entry.get("source_entry") == SOURCE_ENTRY
            and entry.get("source_summary_sha256") == SOURCE_SUMMARY_SHA256
            and entry.get("source_stdout_sha256") == SOURCE_STDOUT_SHA256
            and entry.get("remote_root") == REMOTE_ROOT,
            "reader failure readback entry binding differs")
    require_locked(entry)


def configure_base():
    base.POLICY_ENTRY = ENTRY
    base.RECORD_ROOT = PACKAGE
    base.AUTHORIZATION_SWITCHES = AUTH
    base.true_switches = true_switches
    base.AUDIT_SCHEMA = AUDIT_SCHEMA
    base.__file__ = __file__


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
    args = parser.parse_args(argv)
    configure_base()
    all_policy = json.loads(Path(args.policy).read_bytes())

    if args.mode == "init":
        init, _ = read_json(args.init_json, "reader failure readback init")
        require(set(init) == set(INIT_KEYS) and init.get("schema") == INIT_SCHEMA
                and init.get("approved_gate_sha256") == sha256_file(__file__)
                and all(valid_sha(init[key]) for key in (
                    "approved_gate_sha256", "approved_runner_sha256",
                    "approved_script_sha256", "approved_request_document_sha256",
                    "source_summary_sha256", "source_stdout_sha256"))
                and init.get("source_entry") == SOURCE_ENTRY
                and init.get("source_summary_sha256") == SOURCE_SUMMARY_SHA256
                and init.get("source_stdout_sha256") == SOURCE_STDOUT_SHA256
                and init.get("remote_root") == REMOTE_ROOT,
                "reader failure readback init differs")
        validate_source_files()
        source = all_policy.get(SOURCE_ENTRY)
        require(isinstance(source, dict) and source.get("status") == SOURCE_STATUS,
                "source K read policy status differs")
        build = lambda _before: (initial_entry(init), {
            "record_directory": str(RECORD.resolve()),
            "source_entry": SOURCE_ENTRY,
        })
        expected = args.expected_before_sha256
    elif args.mode == "open":
        approval, raw = read_approval(args.approval_json)

        def build(before):
            validate_entry(before)
            validate_source_files()
            source = all_policy.get(SOURCE_ENTRY)
            require(isinstance(source, dict) and source.get("status") == SOURCE_STATUS,
                    "source K read policy status differs")
            require(not any(
                name != ENTRY and name.startswith(("k_", "k_read"))
                and isinstance(value, dict)
                and value.get("execution_forbidden") is False
                for name, value in all_policy.items()),
                "another K/read action is open")
            require(before.get("attempts_started") == 0
                    and before.get("result_status") == "NOT_STARTED"
                    and before.get("status") == "ALL_OPERATIONAL_SWITCHES_LOCKED"
                    and not os.path.lexists(RECORD),
                    "reader failure readback was already consumed")
            require(approval["runner_sha256"] == before["approved_runner_sha256"]
                    and approval["script_sha256"] == before["approved_script_sha256"]
                    and approval["request_document_sha256"]
                        == before["approved_request_document_sha256"],
                    "reader failure readback approval bytes differ")
            entry = json.loads(json.dumps(before))
            entry.update({key: True for key in AUTH})
            entry.update({
                "execution_forbidden": False,
                "active_action": ACTION,
                "status": "GATE_OPEN_SINGLE_EXECUTION",
                "attempts_started": 1,
                "active_approval": dict(approval),
                "result_status": "PENDING_EXECUTION",
            })
            return entry, {
                "action": ACTION,
                "attempt_number": 1,
                "approval_record_sha256": digest(raw),
                "occupancy_window_id": approval["occupancy_window_id"],
                "record_directory": str(RECORD.resolve()),
            }

        expected = args.expected_before_sha256
    elif args.mode == "close":
        open_audit, _ = read_json(args.open_audit, "reader failure readback open audit")
        require(open_audit.get("schema") == AUDIT_SCHEMA
                and open_audit.get("mode") == "open"
                and open_audit.get("target_entry") == ENTRY,
                "reader failure readback open audit differs")
        require(args.execution_started is not None, "close requires execution-started")
        started = args.execution_started == "yes"

        def build(before):
            require(isinstance(before, dict) and before.get("schema") == ENTRY_SCHEMA
                    and true_switches(before) == set(AUTH)
                    and before.get("execution_forbidden") is False
                    and before.get("active_action") == ACTION
                    and before.get("attempts_started") == 1,
                    "reader failure readback is not in audited open state")
            require((RECORD.is_dir() and not RECORD.is_symlink()) == started,
                    "reader failure readback started fact differs")
            entry = json.loads(json.dumps(before))
            entry.update({key: False for key in AUTH})
            entry.update({
                "execution_forbidden": True,
                "active_action": None,
                "active_approval": None,
                "status": ("CLOSED_PENDING_RESULT" if started
                           else "ALL_OPERATIONAL_SWITCHES_LOCKED"),
                "result_status": ("EVIDENCE_PENDING_INTERPRETATION" if started
                                  else "NOT_STARTED"),
            })
            history = {
                "attempt_number": 1,
                "execution_started": started,
                "record_directory": str(RECORD.resolve()),
                "occupancy_window_id": open_audit["occupancy_window_id"],
            }
            if started:
                entry["attempt_history"].append(history)
            else:
                entry["not_run_history"].append(history)
                entry["attempts_started"] = 0
            require_locked(entry)
            return entry, {"action": ACTION, **history}

        expected = open_audit["policy_sha256_after"]
    else:
        def build(before):
            validate_entry(before)
            require(before.get("status") == "CLOSED_PENDING_RESULT"
                    and before.get("result_status") == "EVIDENCE_PENDING_INTERPRETATION",
                    "record-result requires a closed started action")
            summary_path = RECORD / "SUMMARY.json"
            require(summary_path.is_file() and not summary_path.is_symlink(),
                    "reader failure readback summary missing")
            summary = json.loads(summary_path.read_bytes())
            require(summary.get("schema")
                    == "skillformer_k_reader_failure_readback_summary_v1"
                    and summary.get("entry") == ENTRY
                    and summary.get("source_entry") == SOURCE_ENTRY
                    and summary.get("source_summary_sha256") == SOURCE_SUMMARY_SHA256
                    and summary.get("source_stdout_sha256") == SOURCE_STDOUT_SHA256
                    and summary.get("remote_root") == REMOTE_ROOT
                    and summary.get("runner_sha256") == before["approved_runner_sha256"]
                    and summary.get("script_sha256") == before["approved_script_sha256"]
                    and summary.get("request_document_sha256")
                        == before["approved_request_document_sha256"],
                    "reader failure readback summary binding differs")
            status = summary.get("status")
            require(status in {"FAILURE_EVIDENCE_READ_PASS", "FAILED_NO_RETRY"},
                    "reader failure readback result status differs")
            if status == "FAILURE_EVIDENCE_READ_PASS":
                path = RECORD / "reader.stderr"
                require(path.is_file() and not path.is_symlink()
                        and sha256_file(path) == summary["reader_stderr_sha256"]
                        and path.stat().st_size == summary["reader_stderr_bytes"],
                        "reader stderr local evidence binding differs")
            entry = json.loads(json.dumps(before))
            entry.update({
                "status": status,
                "result_status": status,
                "result_summary_sha256": sha256_file(summary_path),
            })
            require_locked(entry)
            return entry, {
                "action": ACTION,
                "result_status": status,
                "record_directory": str(RECORD.resolve()),
            }

        expected = args.expected_before_sha256

    audit = base.write_entry(args.policy, args.audit, expected, args.mode, build)
    print(json.dumps({
        "mode": audit["mode"],
        "policy_sha256_after": audit["policy_sha256_after"],
        "true_authorization_switches_after": audit["true_authorization_switches_after"],
        "execution_forbidden_after": audit["execution_forbidden_after"],
    }, sort_keys=True))
    return 0


def main():
    try:
        return run()
    except (Refused, base.Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
