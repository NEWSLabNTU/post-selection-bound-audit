# -*- coding: utf-8 -*-
"""Batch authorization before a batch member's preparatory remote calls (241 site profile; amendment v5.2,
RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7).

A batch member's read-only probe and clock measurement are made only through this wrapper:
1. the member is checked by the one validator (check_rerun_approval: batch, spec, code inventory, item, exact plan,
   validity at this time), and the bindings' window and job records must be the spec's;
2. the remaining batch validity must cover the call's longest duration (c.batch_call_window), and the call must
   belong to the item whose turn it is on the ledger: a launch only while amended_state gives NEXT_ATTEMPT(run, k)
   on the current policy with the manifest's view, a readback only while its launch is active and the readback
   entry is not yet in the policy and amended_state gives AWAIT_READBACK(launch, i) (the readback sequence and
   predecessor rule; code review round 1 item 2), the upload only while no bundle entry exists;
3. the call claims its fixed slot BATCH_CALLS/<plan entry>/a1_<kind>/ by exclusive creation: one probe and one clock
   measurement per action invocation (entry, attempt number 1, kind), whatever the label, the bindings folder or the
   member file's path. A slot is never released, replaced or retried: a failed or uncertain call keeps it;
4. validity is checked again immediately before the tool runs; if it fails, RESULT.json says called: false;
5. the unchanged tool (readonly_server_probe_v2 / clock241_v1) runs once; RESULT.json binds its record's SHA.
The executor admits a member's probe and clock only with check_evidence on the slots of its own plan entry.
usage: python -I -B batch_call_v1.py {probe|clock} <bindings folder> <action key> <label>
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402
import clock241_v1 as clock_tool  # noqa: E402
import amended_state_v1 as amended  # noqa: E402
import execute_delegated_action_v14 as ex  # noqa: E402  (its pins, bindings names and coexistence loader)
import readonly_server_probe_v2 as probe_tool  # noqa: E402

CALLS = HERE / "BATCH_CALLS"  # the fixed production ledger of call slots
CALL_SCHEMA = "skillformer_batch_call_slot_v1"
RESULT_SCHEMA = "skillformer_batch_call_result_v1"
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
RESERVE = {"probe": probe_tool.SSH_TIMEOUT + 30, "clock": 120}  # each call's longest duration (clock: 30 s SSH + load)
PLAN_FILES = {"launch": "LAUNCH_FINAL.json", "readback1": "READBACK_R1_FINAL.json",
              "readback2": "READBACK_R2_FINAL.json", "readback3": "READBACK_R3_FINAL.json",
              "upload": "UPLOAD_FINAL.json"}
PRODUCTION = {"probe": (probe_tool.main, lambda label: ex.PROBES / label / "PROBE.json"),
              "clock": (clock_tool.main, lambda label: clock_tool.ROOT / label / "CLOCK_RECORD.json")}


def utcnow():
    return datetime.now(timezone.utc)


def authorize(bindings, key, at):
    """The member, its plan for `key` and the bindings' window and job records, checked as the executor checks them.
    Returns (view, plan, plan pin, member pin)."""
    bindings = Path(bindings).resolve()
    c.require(key in PLAN_FILES, "action key differs")
    member_path = bindings / ex.RERUN_APPROVAL
    member = json.loads(member_path.read_bytes())
    c.require(isinstance(member, dict) and member.get("schema") == c.BATCH_MEMBER_SCHEMA,
              "batch calls are for batch members only")
    plan_pin = ex.pin(bindings / PLAN_FILES[key])
    plan = c.load_plan(plan_pin)
    c.require(c.action_key(plan) == key, "the plan file holds another action")
    view = c.check_rerun_approval(member, plan, plan_pin["sha256"], at=at)
    window_raw = (bindings / ex.WINDOW_FILE).read_bytes()
    records = ex.coexistence_records(json.loads(window_raw), bindings)
    c.check_batch_window(view["batch_spec"], c.digest(window_raw), records)
    return view, plan, plan_pin, ex.pin(member_path)


def turn(policy_path, record_root, plan, key, member):
    """The call belongs to the item whose turn it is on the ledger (amendment v5.2 §1: each item starts only when
    amended_state on the live ledger gives exactly NEXT_ATTEMPT(run, k))."""
    policy, _ = c.read_policy(Path(policy_path))
    if key == "launch":
        manifest = c.json_pin(plan["payload"]["manifest"])
        state = amended.decide(policy_path, record_root)
        c.require(state.get("outcome") == "NEXT_ATTEMPT"
                  and [state.get("run_id"), state.get("k")] == [member["run_id"], member["k"]]
                  and state.get("view_sha256") == manifest["view_sha256"] and plan["entry"] not in policy,
                  "it is not this item's launch turn on the ledger")
    elif key == "upload":
        c.require(c.BUNDLE not in policy, "the bundle entry exists: no upload is due")
    else:
        target = policy.get(plan["payload"]["target_entry"]) or {}
        c.require(target.get("completed_action") == "task-launch" and target.get("remote_occupancy") in c.ACTIVE
                  and plan["entry"] not in policy, "this readback is not due on the ledger")
        state = amended.decide(policy_path, record_root)  # the readback sequence and predecessor rule
        c.require(state.get("outcome") == "AWAIT_READBACK" and state.get("entry") == plan["payload"]["target_entry"]
                  and state.get("readback_index") == int(key[-1]),
                  "the ledger does not await this readback (%s)" % (state.get("reason") or state.get("outcome")))


def slot_dir(root, entry, kind):
    return Path(root) / entry / ("a1_" + kind)


def run(kind, bindings, key, label, *, root, tool, now, policy_path, record_root):
    c.require(kind in RESERVE and isinstance(label, str) and LABEL.fullmatch(label) is not None,
              "call kind or label differs")
    call_tool, record_of = tool
    at = now()
    view, plan, plan_pin, member_pin = authorize(bindings, key, at)
    c.batch_call_window(view, at, RESERVE[kind])
    if policy_path is not None:
        turn(policy_path, record_root, plan, key, view)
    slot = slot_dir(root, plan["entry"], kind)
    slot.parent.mkdir(parents=True, exist_ok=True)
    slot.mkdir(exist_ok=False)  # the fixed slot (entry, attempt 1, kind): an existing slot refuses, whatever its state
    (slot / "CALL.json").write_bytes(c.canonical({
        "schema": CALL_SCHEMA, "slot": [plan["entry"], 1, kind], "kind": kind, "label": label, "action": key,
        "entry": plan["entry"], "member": member_pin, "plan": plan_pin, "batch_approval": view["batch_approval"],
        "authorized_at_utc": at.isoformat(), "batch_valid_until_utc": view["batch_valid_until_utc"]}))
    checked = now()
    try:
        c.batch_call_window(view, checked, RESERVE[kind])  # immediately before the tool's SSH
    except ValueError as exc:
        (slot / "RESULT.json").write_bytes(c.canonical({
            "schema": RESULT_SCHEMA, "called": False, "checked_at_utc": checked.isoformat(), "exit_code": None,
            "error": str(exc), "record": None}))
        raise
    result = {"schema": RESULT_SCHEMA, "called": True, "checked_at_utc": checked.isoformat(), "exit_code": None,
              "error": None, "record": None}
    try:
        result["exit_code"] = call_tool(label)
    except Exception as exc:  # noqa: BLE001  (recorded; the slot stays used, never retried)
        result["error"] = (str(exc) or type(exc).__name__)[:500]
    record = Path(record_of(label))
    if record.is_file():
        result["record"] = ex.pin(record)
    (slot / "RESULT.json").write_bytes(c.canonical(result))
    return 0 if result["exit_code"] == 0 and result["error"] is None else 2


def main(kind, bindings, key, label):
    """Production: the fixed ledger and the unchanged probe and clock tools."""
    c.require(kind in PRODUCTION, "call kind differs")
    return run(kind, bindings, key, label, root=CALLS, tool=PRODUCTION[kind], now=utcnow,
               policy_path=c.LIVE_POLICY, record_root=None)


def test_main(kind, bindings, key, label, *, root, tool, now=utcnow, policy_path=None, record_root=None):
    """Tests only: another ledger and an injected tool (never the production tools on a test ledger). With a policy
    copy (and its record root) the turn check runs on it; unit tests of the slot and validity rules pass none."""
    root = Path(root).resolve()
    c.require(root != CALLS.resolve() and CALLS.resolve() not in root.parents,
              "a test call must not use the production slot ledger")
    c.require(tool[0] not in (probe_tool.main, clock_tool.main), "a test call needs an injected tool")
    c.require(policy_path is None or Path(policy_path).resolve() != c.LIVE_POLICY.resolve(),
              "a test call must not use the live policy")
    return run(kind, bindings, key, label, root=root, tool=tool, now=now, policy_path=policy_path,
               record_root=record_root)


def check_evidence(bindings, plan_pin, kind, label, record_path, root=CALLS):
    """The executor's check: the slot of this plan's entry and kind holds this label, member, plan and a completed
    call whose record is the one the executor reads."""
    bindings = Path(bindings).resolve()
    plan = c.load_plan(plan_pin)
    slot = slot_dir(root, plan["entry"], kind)
    call = json.loads((slot / "CALL.json").read_bytes())
    result = json.loads((slot / "RESULT.json").read_bytes())
    c.require(call.get("schema") == CALL_SCHEMA and call.get("slot") == [plan["entry"], 1, kind]
              and call.get("kind") == kind and call.get("entry") == plan["entry"]
              and call.get("action") == c.action_key(plan) and call.get("label") == label
              and call.get("member") == ex.pin(bindings / ex.RERUN_APPROVAL) and call.get("plan") == plan_pin,
              "the %s slot of this action names another label, member or plan" % kind)
    c.require(result.get("schema") == RESULT_SCHEMA and result.get("called") is True and result.get("exit_code") == 0
              and result.get("error") is None and result.get("record") == ex.pin(record_path),
              "the %s slot holds no completed call with this record" % kind)
    return call


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    try:
        raise SystemExit(main(*sys.argv[1:5]))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
