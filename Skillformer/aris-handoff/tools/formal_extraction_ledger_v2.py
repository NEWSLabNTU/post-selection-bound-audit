"""Immutable, SHA-linked state ledger for per-parent extraction attempts.

Version 2 validates the complete ``previous_ledger_sha256`` path/hash chain and
adds a single explicit retry transition from ``FAILED_PRESERVED``.  A retry
requires a SHA-pinned user approval record, uses a new attempt ID, and appends
to immutable attempt history rather than replacing the failed attempt.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

from formal_parent_receipt_v2 import Refused, canonical, load_receipt, plain_file, require, valid_sha

CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
MAX_BYTES = 8 << 20
MAX_CHAIN_REVISIONS = 4096
PLAN_KEYS = frozenset({"schema", "contract_id", "role", "freeze_sha256", "parents_sha256",
                       "parents", "created_at_utc"})
TRANSITION_KEYS = frozenset({"schema", "contract_id", "role", "parent_log", "from_state", "to_state",
                             "attempt_id", "occurred_at_utc", "request_sha256", "policy_sha256", "record",
                             "retry_approval"})
PIN_KEYS = frozenset({"path", "sha256"})
RETRY_KEYS = frozenset({"schema", "contract_id", "role", "parent_log", "previous_attempt_id",
                        "new_attempt_id", "decision", "request_sha256", "policy_sha256",
                        "user_decision_reference", "approved_at_utc"})
STATES = {"NOT_STARTED", "RUNNING", "ENGINEERING_ACCEPTED", "FAILED_PRESERVED"}
ATTEMPT_KEYS = frozenset({"attempt_id", "started_at_utc", "request_sha256", "policy_sha256",
                          "retry_approval", "terminal_record"})
TERMINAL_KEYS = frozenset({"kind", "path", "sha256", "recorded_at_utc"})


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_canonical(path, expected_sha, what):
    raw = plain_file(path, what, MAX_BYTES, expected_sha)
    value = json.loads(raw)
    require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def new_output(path):
    path = Path(path)
    require(path.is_absolute() and path.suffix == ".json" and path.parent.is_dir()
            and not os.path.lexists(path), "output must be a new absolute JSON path")
    return path


def valid_pin(value):
    return (isinstance(value, dict) and set(value) == PIN_KEYS
            and isinstance(value.get("path"), str) and Path(value["path"]).is_absolute()
            and valid_sha(value.get("sha256")))


def validate_attempt(value, index, terminal_required):
    require(isinstance(value, dict) and set(value) == ATTEMPT_KEYS
            and isinstance(value["attempt_id"], str) and value["attempt_id"]
            and isinstance(value["started_at_utc"], str) and value["started_at_utc"]
            and valid_sha(value["request_sha256"]) and valid_sha(value["policy_sha256"]),
            "ledger attempt fields differ")
    if index == 0:
        require(value["retry_approval"] is None, "first attempt must not carry retry approval")
    else:
        require(valid_pin(value["retry_approval"]), "retry attempt lacks its approval pin")
    if terminal_required:
        terminal = value["terminal_record"]
        require(isinstance(terminal, dict) and set(terminal) == TERMINAL_KEYS
                and terminal["kind"] in {"parent_receipt", "failure_record"}
                and isinstance(terminal["path"], str) and Path(terminal["path"]).is_absolute()
                and valid_sha(terminal["sha256"])
                and isinstance(terminal["recorded_at_utc"], str) and terminal["recorded_at_utc"],
                "terminal attempt record differs")
    else:
        require(value["terminal_record"] is None, "active attempt already has a terminal record")
    return value


def init(plan_path, plan_sha, output):
    plan, _ = read_canonical(plan_path, plan_sha, "ledger plan")
    require(isinstance(plan, dict) and set(plan) == PLAN_KEYS
            and plan["schema"] == "skillformer_extraction_ledger_plan_v2"
            and plan["contract_id"] == CONTRACT and plan["role"] in {"D0", "V0", "A"},
            "ledger plan schema/role differs")
    parents = plan["parents"]
    require(isinstance(parents, list) and parents
            and parents == sorted(parents) and len(set(parents)) == len(parents)
            and all(PARENT.fullmatch(parent or "") for parent in parents), "ledger parents differ")
    require(valid_sha(plan["freeze_sha256"]) and valid_sha(plan["parents_sha256"])
            and isinstance(plan["created_at_utc"], str) and plan["created_at_utc"],
            "ledger plan bindings differ")
    ledger = {"schema": "skillformer_extraction_ledger_v2", "contract_id": CONTRACT,
              "role": plan["role"], "freeze_sha256": plan["freeze_sha256"],
              "parents_sha256": plan["parents_sha256"], "plan_sha256": plan_sha,
              "revision": 0, "previous_ledger_path": None, "previous_ledger_sha256": None,
              "created_at_utc": plan["created_at_utc"], "updated_at_utc": plan["created_at_utc"],
              "entries": [{"parent_log": parent, "state": "NOT_STARTED", "active_attempt": None,
                           "attempt_history": []} for parent in parents]}
    output = new_output(output)
    with open(output, "xb") as handle:
        handle.write(canonical(ledger))
    return ledger


def validate_ledger(value):
    expected = {"schema", "contract_id", "role", "freeze_sha256", "parents_sha256", "plan_sha256",
                "revision", "previous_ledger_path", "previous_ledger_sha256", "created_at_utc",
                "updated_at_utc", "entries"}
    require(isinstance(value, dict) and set(value) == expected
            and value["schema"] == "skillformer_extraction_ledger_v2"
            and value["contract_id"] == CONTRACT and value["role"] in {"D0", "V0", "A"}
            and valid_sha(value["freeze_sha256"]) and valid_sha(value["parents_sha256"])
            and valid_sha(value["plan_sha256"]) and type(value["revision"]) is int
            and value["revision"] >= 0, "ledger fields differ")
    require((value["revision"] == 0 and value["previous_ledger_path"] is None
             and value["previous_ledger_sha256"] is None)
            or (value["revision"] > 0 and isinstance(value["previous_ledger_path"], str)
                and Path(value["previous_ledger_path"]).is_absolute()
                and valid_sha(value["previous_ledger_sha256"])),
            "ledger previous-revision binding differs")
    entries = value["entries"]
    require(isinstance(entries, list) and entries
            and [row.get("parent_log") for row in entries] == sorted(row.get("parent_log") for row in entries)
            and len({row.get("parent_log") for row in entries}) == len(entries), "ledger entries differ")
    for row in entries:
        require(set(row) == {"parent_log", "state", "active_attempt", "attempt_history"}
                and PARENT.fullmatch(row["parent_log"] or "") and row["state"] in STATES
                and isinstance(row["attempt_history"], list), "ledger entry fields differ")
        history = row["attempt_history"]
        for index, attempt in enumerate(history):
            validate_attempt(attempt, index, True)
            require(index == len(history) - 1 or attempt["terminal_record"]["kind"] == "failure_record",
                    "an accepted attempt cannot precede another attempt")
        ids = [attempt["attempt_id"] for attempt in history]
        require(len(ids) == len(set(ids)), "attempt IDs are duplicated")
        if row["state"] == "NOT_STARTED":
            require(row["active_attempt"] is None and not history,
                    "NOT_STARTED entry contains attempt evidence")
        elif row["state"] == "RUNNING":
            validate_attempt(row["active_attempt"], len(history), False)
            require(row["active_attempt"]["attempt_id"] not in ids,
                    "active attempt ID was already used")
            require(not history or history[-1]["terminal_record"]["kind"] == "failure_record",
                    "RUNNING may only follow NOT_STARTED or a preserved failure")
        else:
            require(row["active_attempt"] is None and history,
                    "terminal ledger entry lacks attempt history")
            kind = "parent_receipt" if row["state"] == "ENGINEERING_ACCEPTED" else "failure_record"
            require(history[-1]["terminal_record"]["kind"] == kind,
                    "terminal state does not match its latest record")
    return value


def validate_ledger_chain(path, expected_sha):
    """Validate every predecessor path/SHA back to revision zero."""
    original, raw = read_canonical(path, expected_sha, "ledger")
    validate_ledger(original)
    current = original
    seen = {digest(raw)}
    depth = 0
    invariant_keys = ("contract_id", "role", "freeze_sha256", "parents_sha256",
                      "plan_sha256", "created_at_utc")
    while current["revision"] > 0:
        depth += 1
        require(depth <= MAX_CHAIN_REVISIONS, "ledger chain exceeds the fixed revision limit")
        previous, previous_raw = read_canonical(current["previous_ledger_path"],
                                                current["previous_ledger_sha256"],
                                                "previous ledger revision")
        validate_ledger(previous)
        previous_digest = digest(previous_raw)
        require(previous_digest not in seen, "ledger chain contains a cycle")
        seen.add(previous_digest)
        require(previous["revision"] + 1 == current["revision"],
                "ledger revision chain is not contiguous")
        require(all(previous[key] == current[key] for key in invariant_keys),
                "ledger invariant changed across revisions")
        require([row["parent_log"] for row in previous["entries"]]
                == [row["parent_log"] for row in current["entries"]],
                "ledger parent set changed across revisions")
        current = previous
    require(current["previous_ledger_path"] is None and current["previous_ledger_sha256"] is None,
            "ledger genesis binding differs")
    return original


def validate_transition(value, ledger):
    require(isinstance(value, dict) and set(value) == TRANSITION_KEYS
            and value["schema"] == "skillformer_extraction_ledger_transition_v2"
            and value["contract_id"] == CONTRACT and value["role"] == ledger["role"]
            and PARENT.fullmatch(value["parent_log"] or "")
            and value["from_state"] in STATES and value["to_state"] in STATES
            and isinstance(value["attempt_id"], str) and value["attempt_id"]
            and isinstance(value["occurred_at_utc"], str) and value["occurred_at_utc"]
            and valid_sha(value["request_sha256"]) and valid_sha(value["policy_sha256"]),
            "transition fields differ")
    require(value["retry_approval"] is None or valid_pin(value["retry_approval"]),
            "transition retry approval pin differs")
    return value


def validate_retry_approval(pin, ledger, entry, change):
    require(valid_pin(pin), "retry requires a SHA-pinned user approval record")
    approval, _ = read_canonical(pin["path"], pin["sha256"], "retry approval")
    previous_attempt = entry["attempt_history"][-1]
    require(isinstance(approval, dict) and set(approval) == RETRY_KEYS
            and approval["schema"] == "skillformer_parent_retry_approval_v1"
            and approval["contract_id"] == CONTRACT and approval["role"] == ledger["role"]
            and approval["parent_log"] == change["parent_log"]
            and approval["previous_attempt_id"] == previous_attempt["attempt_id"]
            and approval["new_attempt_id"] == change["attempt_id"]
            and approval["decision"] == "AUTHORIZE_ONE_RETRY"
            and approval["request_sha256"] == change["request_sha256"]
            and approval["policy_sha256"] == change["policy_sha256"]
            and isinstance(approval["user_decision_reference"], str)
            and approval["user_decision_reference"]
            and isinstance(approval["approved_at_utc"], str) and approval["approved_at_utc"],
            "retry approval identity/decision differs")
    return {"path": pin["path"], "sha256": pin["sha256"]}


def _new_attempt(change, retry_approval):
    return {"attempt_id": change["attempt_id"], "started_at_utc": change["occurred_at_utc"],
            "request_sha256": change["request_sha256"], "policy_sha256": change["policy_sha256"],
            "retry_approval": retry_approval, "terminal_record": None}


def transition(ledger_path, ledger_sha, transition_path, transition_sha, output):
    ledger = validate_ledger_chain(ledger_path, ledger_sha)
    change, _ = read_canonical(transition_path, transition_sha, "transition")
    validate_transition(change, ledger)
    found = [row for row in ledger["entries"] if row["parent_log"] == change["parent_log"]]
    require(len(found) == 1, "transition parent is not in the frozen ledger")
    entry = found[0]
    require(entry["state"] == change["from_state"], "transition from-state differs")
    if change["from_state"] == "NOT_STARTED" and change["to_state"] == "RUNNING":
        require(change["record"] is None and change["retry_approval"] is None,
                "first RUNNING transition must not carry evidence or retry approval")
        entry["active_attempt"] = _new_attempt(change, None)
        entry["state"] = "RUNNING"
    elif change["from_state"] == "FAILED_PRESERVED" and change["to_state"] == "RUNNING":
        require(change["record"] is None and entry["attempt_history"],
                "retry RUNNING transition must not carry a terminal record")
        require(entry["attempt_history"][-1]["terminal_record"]["kind"] == "failure_record",
                "retry may only follow the latest preserved failure")
        require(change["attempt_id"] not in {row["attempt_id"] for row in entry["attempt_history"]},
                "retry must use a new attempt ID")
        approval_pin = validate_retry_approval(change["retry_approval"], ledger, entry, change)
        entry["active_attempt"] = _new_attempt(change, approval_pin)
        entry["state"] = "RUNNING"
    elif change["from_state"] == "RUNNING" and change["to_state"] in {
            "ENGINEERING_ACCEPTED", "FAILED_PRESERVED"}:
        active = entry["active_attempt"]
        require(active["attempt_id"] == change["attempt_id"]
                and active["request_sha256"] == change["request_sha256"]
                and active["policy_sha256"] == change["policy_sha256"]
                and change["retry_approval"] is None,
                "terminal transition does not bind the running attempt")
        require(isinstance(change["record"], dict) and set(change["record"]) == PIN_KEYS,
                "terminal transition requires one record pin")
        if change["to_state"] == "ENGINEERING_ACCEPTED":
            receipt, _ = load_receipt(change["record"]["path"], change["record"]["sha256"])
            require(receipt["role"] == ledger["role"] and receipt["parent_log"] == change["parent_log"]
                    and receipt["attempt_id"] == change["attempt_id"]
                    and receipt["control_sha256"]["request"] == change["request_sha256"]
                    and receipt["control_sha256"]["policy"] == change["policy_sha256"],
                    "receipt does not bind the running attempt")
            kind = "parent_receipt"
        else:
            failure, _ = read_canonical(change["record"]["path"], change["record"]["sha256"],
                                        "failure record")
            require(failure.get("schema") == "skillformer_parent_failure_record_v1"
                    and failure.get("contract_id") == CONTRACT and failure.get("role") == ledger["role"]
                    and failure.get("parent_log") == change["parent_log"]
                    and failure.get("attempt_id") == change["attempt_id"]
                    and isinstance(failure.get("reason"), str) and failure["reason"],
                    "failure record differs")
            kind = "failure_record"
        active["terminal_record"] = {"kind": kind, "path": change["record"]["path"],
                                     "sha256": change["record"]["sha256"],
                                     "recorded_at_utc": change["occurred_at_utc"]}
        entry["attempt_history"].append(active)
        entry["active_attempt"] = None
        entry["state"] = change["to_state"]
    else:
        raise Refused("state transition is not permitted")
    ledger["previous_ledger_path"] = str(Path(ledger_path).resolve())
    ledger["previous_ledger_sha256"] = ledger_sha
    ledger["revision"] += 1
    ledger["updated_at_utc"] = change["occurred_at_utc"]
    output = new_output(output)
    with open(output, "xb") as handle:
        handle.write(canonical(ledger))
    return ledger


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(argv and argv[0] in {"init", "transition"},
                "usage: formal_extraction_ledger_v2.py init PLAN SHA OUT | transition LEDGER SHA CHANGE SHA OUT")
        if argv[0] == "init":
            require(len(argv) == 4, "init requires PLAN SHA OUT")
            ledger = init(argv[1], argv[2], argv[3])
        else:
            require(len(argv) == 6, "transition requires LEDGER SHA CHANGE SHA OUT")
            ledger = transition(argv[1], argv[2], argv[3], argv[4], argv[5])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"role": ledger["role"], "revision": ledger["revision"],
                      "states": {state: sum(row["state"] == state for row in ledger["entries"])
                                 for state in sorted(STATES)}}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
