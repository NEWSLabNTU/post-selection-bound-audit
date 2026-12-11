"""Immutable state-transition ledger for per-parent formal extraction attempts.

Every command writes a new canonical ledger file; an existing ledger is never
edited in place.  A parent may move only NOT_STARTED -> RUNNING and then to
ENGINEERING_ACCEPTED or FAILED_PRESERVED.  Failed or accepted parents are
terminal and retries are not silently represented as a state change.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

from formal_parent_receipt_v1 import Refused, canonical, load_receipt, plain_file, require, valid_sha

CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
MAX_BYTES = 8 << 20
PLAN_KEYS = frozenset({"schema", "contract_id", "role", "freeze_sha256", "parents_sha256",
                       "parents", "created_at_utc"})
TRANSITION_KEYS = frozenset({"schema", "contract_id", "role", "parent_log", "from_state", "to_state",
                             "attempt_id", "occurred_at_utc", "request_sha256", "policy_sha256", "record"})
PIN_KEYS = frozenset({"path", "sha256"})
STATES = {"NOT_STARTED", "RUNNING", "ENGINEERING_ACCEPTED", "FAILED_PRESERVED"}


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


def init(plan_path, plan_sha, output):
    plan, _ = read_canonical(plan_path, plan_sha, "ledger plan")
    require(isinstance(plan, dict) and set(plan) == PLAN_KEYS
            and plan["schema"] == "skillformer_extraction_ledger_plan_v1"
            and plan["contract_id"] == CONTRACT and plan["role"] in {"D0", "V0", "A"},
            "ledger plan schema/role differs")
    parents = plan["parents"]
    require(isinstance(parents, list) and parents
            and parents == sorted(parents) and len(set(parents)) == len(parents)
            and all(PARENT.fullmatch(parent or "") for parent in parents), "ledger parents differ")
    require(valid_sha(plan["freeze_sha256"]) and valid_sha(plan["parents_sha256"])
            and isinstance(plan["created_at_utc"], str) and plan["created_at_utc"],
            "ledger plan bindings differ")
    ledger = {"schema": "skillformer_extraction_ledger_v1", "contract_id": CONTRACT,
              "role": plan["role"], "freeze_sha256": plan["freeze_sha256"],
              "parents_sha256": plan["parents_sha256"], "plan_sha256": plan_sha,
              "revision": 0, "previous_ledger_sha256": None,
              "created_at_utc": plan["created_at_utc"], "updated_at_utc": plan["created_at_utc"],
              "entries": [{"parent_log": parent, "state": "NOT_STARTED", "attempt": None,
                           "terminal_record": None} for parent in parents]}
    output = new_output(output)
    with open(output, "xb") as handle:
        handle.write(canonical(ledger))
    return ledger


def validate_ledger(value):
    expected = {"schema", "contract_id", "role", "freeze_sha256", "parents_sha256", "plan_sha256",
                "revision", "previous_ledger_sha256", "created_at_utc", "updated_at_utc", "entries"}
    require(isinstance(value, dict) and set(value) == expected
            and value["schema"] == "skillformer_extraction_ledger_v1"
            and value["contract_id"] == CONTRACT and value["role"] in {"D0", "V0", "A"}
            and valid_sha(value["freeze_sha256"]) and valid_sha(value["parents_sha256"])
            and valid_sha(value["plan_sha256"]) and type(value["revision"]) is int
            and value["revision"] >= 0, "ledger fields differ")
    require((value["revision"] == 0 and value["previous_ledger_sha256"] is None)
            or (value["revision"] > 0 and valid_sha(value["previous_ledger_sha256"])),
            "ledger previous-revision binding differs")
    entries = value["entries"]
    require(isinstance(entries, list) and entries
            and [row.get("parent_log") for row in entries] == sorted(row.get("parent_log") for row in entries)
            and len({row.get("parent_log") for row in entries}) == len(entries), "ledger entries differ")
    for row in entries:
        require(set(row) == {"parent_log", "state", "attempt", "terminal_record"}
                and PARENT.fullmatch(row["parent_log"] or "") and row["state"] in STATES,
                "ledger entry fields differ")
        if row["state"] == "NOT_STARTED":
            require(row["attempt"] is None and row["terminal_record"] is None,
                    "NOT_STARTED entry contains attempt evidence")
        elif row["state"] == "RUNNING":
            require(isinstance(row["attempt"], dict)
                    and set(row["attempt"]) == {"attempt_id", "started_at_utc", "request_sha256", "policy_sha256"}
                    and valid_sha(row["attempt"]["request_sha256"])
                    and valid_sha(row["attempt"]["policy_sha256"])
                    and row["terminal_record"] is None,
                    "RUNNING entry differs")
        else:
            require(isinstance(row["attempt"], dict)
                    and set(row["attempt"]) == {"attempt_id", "started_at_utc", "request_sha256", "policy_sha256"}
                    and valid_sha(row["attempt"]["request_sha256"])
                    and valid_sha(row["attempt"]["policy_sha256"])
                    and isinstance(row["terminal_record"], dict)
                    and set(row["terminal_record"]) == {"kind", "path", "sha256", "recorded_at_utc"}
                    and valid_sha(row["terminal_record"]["sha256"]),
                    "terminal entry is incomplete")
    return value


def validate_transition(value, ledger):
    require(isinstance(value, dict) and set(value) == TRANSITION_KEYS
            and value["schema"] == "skillformer_extraction_ledger_transition_v1"
            and value["contract_id"] == CONTRACT and value["role"] == ledger["role"]
            and PARENT.fullmatch(value["parent_log"] or "")
            and value["from_state"] in STATES and value["to_state"] in STATES
            and isinstance(value["attempt_id"], str) and value["attempt_id"]
            and isinstance(value["occurred_at_utc"], str) and value["occurred_at_utc"]
            and valid_sha(value["request_sha256"]) and valid_sha(value["policy_sha256"]),
            "transition fields differ")
    return value


def transition(ledger_path, ledger_sha, transition_path, transition_sha, output):
    ledger, _ = read_canonical(ledger_path, ledger_sha, "ledger")
    validate_ledger(ledger)
    change, _ = read_canonical(transition_path, transition_sha, "transition")
    validate_transition(change, ledger)
    found = [row for row in ledger["entries"] if row["parent_log"] == change["parent_log"]]
    require(len(found) == 1, "transition parent is not in the frozen ledger")
    entry = found[0]
    require(entry["state"] == change["from_state"], "transition from-state differs")
    if change["from_state"] == "NOT_STARTED" and change["to_state"] == "RUNNING":
        require(change["record"] is None and entry["attempt"] is None, "RUNNING transition must not carry evidence")
        entry["attempt"] = {"attempt_id": change["attempt_id"], "started_at_utc": change["occurred_at_utc"],
                            "request_sha256": change["request_sha256"],
                            "policy_sha256": change["policy_sha256"]}
        entry["state"] = "RUNNING"
    elif change["from_state"] == "RUNNING" and change["to_state"] == "ENGINEERING_ACCEPTED":
        require(entry["attempt"]["attempt_id"] == change["attempt_id"]
                and entry["attempt"]["request_sha256"] == change["request_sha256"]
                and entry["attempt"]["policy_sha256"] == change["policy_sha256"],
                "accepted transition does not bind the running attempt")
        require(isinstance(change["record"], dict) and set(change["record"]) == PIN_KEYS,
                "accepted transition requires one receipt pin")
        receipt, _ = load_receipt(change["record"]["path"], change["record"]["sha256"])
        require(receipt["role"] == ledger["role"] and receipt["parent_log"] == change["parent_log"]
                and receipt["attempt_id"] == change["attempt_id"]
                and receipt["control_sha256"]["request"] == change["request_sha256"]
                and receipt["control_sha256"]["policy"] == change["policy_sha256"],
                "receipt does not bind the running attempt")
        entry["state"] = "ENGINEERING_ACCEPTED"
        entry["terminal_record"] = {"kind": "parent_receipt", "path": change["record"]["path"],
                                    "sha256": change["record"]["sha256"],
                                    "recorded_at_utc": change["occurred_at_utc"]}
    elif change["from_state"] == "RUNNING" and change["to_state"] == "FAILED_PRESERVED":
        require(entry["attempt"]["attempt_id"] == change["attempt_id"],
                "failed transition does not bind the running attempt")
        require(isinstance(change["record"], dict) and set(change["record"]) == PIN_KEYS,
                "failed transition requires one failure-record pin")
        failure, _ = read_canonical(change["record"]["path"], change["record"]["sha256"], "failure record")
        require(failure.get("schema") == "skillformer_parent_failure_record_v1"
                and failure.get("contract_id") == CONTRACT and failure.get("role") == ledger["role"]
                and failure.get("parent_log") == change["parent_log"]
                and failure.get("attempt_id") == change["attempt_id"]
                and isinstance(failure.get("reason"), str) and failure["reason"],
                "failure record differs")
        entry["state"] = "FAILED_PRESERVED"
        entry["terminal_record"] = {"kind": "failure_record", "path": change["record"]["path"],
                                    "sha256": change["record"]["sha256"],
                                    "recorded_at_utc": change["occurred_at_utc"]}
    else:
        raise Refused("state transition is not permitted; terminal states cannot be retried")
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
                "usage: formal_extraction_ledger_v1.py init PLAN SHA OUT | transition LEDGER SHA CHANGE SHA OUT")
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
