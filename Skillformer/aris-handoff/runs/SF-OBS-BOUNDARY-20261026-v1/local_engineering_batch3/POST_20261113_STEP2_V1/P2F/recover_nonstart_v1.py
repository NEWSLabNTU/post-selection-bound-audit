# -*- coding: utf-8 -*-
"""recover_nonstart_v1 (package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 3, design PASS
CODEX_REVIEW_ATTEMPT42). Legacy recovery for a chain-s2ec launch that the frozen remote v18 refused before any write
but recorded as LAUNCH_UNKNOWN (the b1 incident, E_B1/INCIDENT_E_B1_LAUNCH_V1.md). Local; makes no SSH call: the
probe is an input record (section 3.1 item 4).

Checks (section 3.2; nothing is written before all pass):
- policy entry: status LAUNCH_UNKNOWN, completed_action task-launch, remote_occupancy LAUNCH_UNKNOWN,
  execution_forbidden true, no true switch, no terminal_by_readback, result_summary_sha256 = SHA(SUMMARY.json);
- launch record: chain s2ec runner.record_result reproduces the entry's evidence; summary transport_started true,
  ledger_launch_registered true, status LAUNCH_UNKNOWN; the remote stdout (pinned by the summary) carries one of the
  three errors frozen v18 raises only at batch_controls or the size check right after it, before write_files;
- remote version: the launch plan pins a4_detached_remote_v18.py a0f8f234...;
- readbacks: every <entry>_r* policy entry is READBACK_PASS for this launch (target entry and plan SHA), re-verified by
  chain s2ec runner.record_result with readback_result outcome UNRESOLVED, and its pinned stdout gives reason
  task_root_absent; none open or unused; at least one;
- probe: CLEAR, COMPLETED, read-only, from 241, at most 30 min old, and no process line names the entry or task root;
- ledger rows: through common v26f proven_withdraw (pending for this launch, or already withdrawn by this record).
Writes (section 3.3): E_B1/RECOVERY/NONSTART_RECOVERY.json (write-once); the policy through writer v8 mode
"recover-nonstart" (configured as the gate does); the ledger through proven_withdraw with the record's pin.
Resume (section 3.4): R0 full run; R1 record present, policy unchanged, no writer leftovers (a stale probe is replaced
by a write-once RESUME_<n>.json, the record never changes); R2 policy already released with this record -> ledger
only; R3 rows partly withdrawn -> the rest. S1 (a recovery audit or the writer's pending file left with the policy
unchanged) and S2 (anything else) stop without touching any file.
usage: python -I -B recover_nonstart_v1.py <bindings folder with LAUNCH_FINAL.json> --out <RECOVERY folder>
       --decision <AMENDMENT_REQUEST.md> [--probe-dir <SERVER_PROBES/label>] [--policy P] [--ledger-root L]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
sys.path.insert(0, str(STEP2 / "CHAIN_S2EC"))
import a4_action_common_v26c as c  # noqa: E402  (the launch's own chain: verification and the policy writer)
import a4_action_runner_v26c as runner  # noqa: E402
sys.path.insert(0, str(STEP2 / "CHAIN_S2EF"))
import a4_action_common_v26f as cf  # noqa: E402  (proven_withdraw through ledger v2f)
from a4_action_wire_v3 import require  # noqa: E402

SCHEMA = "skillformer_s2_nonstart_recovery_v1"
RESUME_SCHEMA = "skillformer_s2_nonstart_recovery_resume_v1"
RECORD_NAME = "NONSTART_RECOVERY.json"
MODE = "recover-nonstart"
REMOTE_V18_SHA = "a0f8f2344a75301a25886250714a39c22bda8e9ae0bd05a7e7c696ff6df96c71"
PRE_WRITE_ERRORS = ("step-2 batch control names differ",
                    "step-2 batch controls are not one policy and one request per run",
                    "detached batch control size differs")
PROBE_MAX_AGE = timedelta(minutes=30)
PROBE_HOST = "thsxw@10.4.42.241"
DECISION_SECTION = "2026-11-16 — 用户决定：批次 E 首次发射被拒后的修复与恢复（第 2f 包）"
DECISION_WORDS = "Yes, proceed with 2f"
EVIDENCE_KEYS = ("launch_entry", "launch_plan_sha256", "e_plan_sha256", "summary_sha256", "stdout_sha256",
                 "remote_error", "remote_v18_sha256", "readbacks", "rows")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def pin_of(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": digest(path.read_bytes())}


def write_once(path, raw):
    with open(path, "xb") as handle:
        handle.write(raw)
        handle.flush()


def now_utc():
    return datetime.now(timezone.utc)


def check_probe(probe_dir, name, root, at=None):
    """The probe record (section 3.1 item 4 / 3.2): returns {label, inspection_sha256, probed_at_utc}."""
    probe_dir = Path(probe_dir).resolve()
    probe = json.loads((probe_dir / "PROBE.json").read_bytes())
    inspection_raw = (probe_dir / "INSPECTION.json").read_bytes()
    inspection = json.loads(inspection_raw)
    stdout = (probe_dir / "stdout.txt").read_bytes()
    require(probe.get("read_only") is True and probe.get("outcome") == "COMPLETED" and probe.get("exit_code") == 0
            and probe.get("label") == probe_dir.name and PROBE_HOST in probe.get("argv", []),
            "the probe is not a completed read-only 241 probe")
    require(inspection.get("probe_label") == probe_dir.name and inspection.get("verdict") == "CLEAR"
            and inspection.get("stdout_sha256") == digest(stdout), "the probe inspection is not CLEAR for its stdout")
    finished = datetime.fromisoformat(probe["finished_at_utc"])
    require(finished.tzinfo is not None, "the probe time has no zone")
    age = (at or now_utc()) - finished
    require(timedelta(0) <= age <= PROBE_MAX_AGE, "the probe is older than 30 minutes (or from the future)")
    text = stdout.decode("utf-8", "replace")
    require(name not in text and root not in text, "a server process names the launch entry or its task root")
    return {"label": probe_dir.name, "inspection_sha256": digest(inspection_raw), "probed_at_utc": probe["finished_at_utc"]}


def probe_fresh(probe, at=None):
    finished = datetime.fromisoformat(probe["probed_at_utc"])
    return timedelta(0) <= (at or now_utc()) - finished <= PROBE_MAX_AGE


def stdout_value(record, summary):
    raw = (record / "stdout.bin").read_bytes()
    require(digest(raw) == summary.get("stdout_sha256"), "the remote stdout differs from the summary's pin")
    return raw, json.loads(raw)


def classify_entry(entry, name, plan_pin, plan):
    """E0 (pre-recovery), E1 (released by this tool) or a refusal."""
    require(isinstance(entry, dict) and entry.get("schema") == c.ENTRY_SCHEMA and entry.get("entry") == name
            and entry.get("plan") == plan_pin and entry.get("chain_sha256") == plan["chain_sha256"],
            "policy entry/plan/chain binding differs")
    require(entry.get("status") == "LAUNCH_UNKNOWN" and entry.get("completed_action") == "task-launch"
            and entry.get("execution_forbidden") is True and entry.get("active_action") is None
            and entry.get("active_approval") is None and entry.get("terminal_by_readback") is None
            and not any(value is True for key, value in entry.items() if key.endswith("_authorized")),
            "the launch entry is not a locked LAUNCH_UNKNOWN launch without a terminal readback")
    if entry.get("remote_occupancy") == "LAUNCH_UNKNOWN" and "nonstart_recovery" not in entry:
        return "E0"
    require(entry.get("remote_occupancy") == "RELEASED_NEVER_STARTED" and isinstance(entry.get("nonstart_recovery"), dict),
            "the launch entry is in no state this tool knows (S2)")
    return "E1"


def verify_evidence(plan, plan_pin, name, entry, all_policy, policy_path):
    """Section 3.2 launch, remote and readback checks; returns the evidence fields of the record."""
    require(plan["chain_sha256"].get("a4_detached_remote_v18.py") == REMOTE_V18_SHA,
            "the launch plan does not pin the frozen remote v18")
    record = c.record_path(plan, plan_pin, policy_path)
    summary_path = record / "SUMMARY.json"
    summary_pin = {"path": str(summary_path.resolve()), "sha256": c.sha(summary_path)}
    require(summary_pin["sha256"] == entry.get("result_summary_sha256"), "the summary differs from the recorded one")
    summary = c.json_pin(summary_pin)
    require(summary.get("status") == "LAUNCH_UNKNOWN" and summary.get("transport_started") is True
            and summary.get("ledger_launch_registered") is True, "the summary is not a transported LAUNCH_UNKNOWN launch")
    evidence = runner.record_result(record, plan, plan_pin, summary, target_plan=plan, marker=entry.get("task_marker"),
                                    launch_sha=None)
    require(evidence and all(entry.get(key) == value for key, value in evidence.items()),
            "the re-verified launch record differs from the recorded result")
    stdout_raw, wire = stdout_value(record, summary)
    require(wire.get("outcome") == "LAUNCH_UNKNOWN" and wire.get("entry") == name
            and wire.get("plan_sha256") == plan_pin["sha256"], "the remote launch reply names another launch")
    require(wire.get("error") in PRE_WRITE_ERRORS, "the remote error is not one frozen v18 raises before any write")
    names = sorted(key for key in all_policy if re.fullmatch(re.escape(name) + r"_r[1-9]", key))
    require(names, "the launch has no recorded readback")
    readbacks = []
    for rname in names:
        rentry = all_policy[rname]
        require(rentry.get("status") == "READBACK_PASS" and rentry.get("completed_action") == "task-readback"
                and rentry.get("execution_forbidden") is True, "readback %s is not a closed READBACK_PASS" % rname)
        rplan = c.load_plan(rentry["plan"])
        require(rplan["action"] == "task-readback" and rplan["payload"]["target_entry"] == name
                and rplan["payload"]["target_plan_sha256"] == plan_pin["sha256"],
                "readback %s targets another launch" % rname)
        target = c.readback_plan(rplan)
        require(target["entry"] == name, "readback %s target plan differs" % rname)
        rrecord = c.record_path(rplan, rentry["plan"], policy_path)
        rsummary_path = rrecord / "SUMMARY.json"
        rsummary_pin = {"path": str(rsummary_path.resolve()), "sha256": c.sha(rsummary_path)}
        require(rsummary_pin["sha256"] == rentry.get("result_summary_sha256"), "readback %s summary differs" % rname)
        rsummary = c.json_pin(rsummary_pin)
        revidence = runner.record_result(rrecord, rplan, rentry["plan"], rsummary, target_plan=target,
                                         marker=entry.get("task_marker"), launch_sha=None)
        require(revidence and all(rentry.get(key) == value for key, value in revidence.items())
                and (revidence.get("readback_result") or {}).get("outcome") == "UNRESOLVED",
                "readback %s is not a re-verified UNRESOLVED readback" % rname)
        _, rwire = stdout_value(rrecord, rsummary)
        require(rwire.get("outcome") == "UNRESOLVED" and rwire.get("reason") == "task_root_absent"
                and (rwire.get("target") or {}).get("entry") == name, "readback %s reason is not task_root_absent" % rname)
        readbacks.append({"entry": rname, "summary_sha256": rsummary_pin["sha256"], "outcome": "UNRESOLVED",
                          "reason": "task_root_absent"})
    spec, requests, _ = c.task_config(plan)
    rows = {run["run_id"]: requests[run["run_id"]]["attempt_id"] for run in spec["runs"]}
    e_plans = {request["e_plan"]["sha256"] for request in requests.values()}
    require(len(e_plans) == 1, "requests name different E plans")
    return {"launch_entry": name, "launch_plan_sha256": plan_pin["sha256"], "e_plan_sha256": e_plans.pop(),
            "summary_sha256": summary_pin["sha256"], "stdout_sha256": digest(stdout_raw),
            "remote_error": wire["error"], "remote_v18_sha256": REMOTE_V18_SHA, "readbacks": readbacks, "rows": rows}


def ledger_rows(plan, name, ledger_root):
    """Section 3.2 ledger check before any write: {run_id: None (pending for this launch) | record SHA of an earlier
    launch_withdrawn by this launch's entry}. Anything else refuses (S2)."""
    spec, requests, _ = cf.task_config(plan)
    led = cf.ledger_v2f_for(spec, requests, ledger_root)
    rulings = cf.plan_rulings(plan)
    out = {}
    for run in spec["runs"]:
        rid = run["run_id"]
        row, row_rulings, attempt = cf.batch_row(rid, requests), rulings.get(rid), requests[rid]["attempt_id"]
        history, pending, _ = led.state(row, row_rulings)
        require(all(a["attempt_id"] != attempt for a in history["attempts"]),
                "S2: run %s: the attempt id is already in the history" % rid)
        if pending is not None:
            require(pending["attempt_id"] == attempt and pending["launch_entry"] == name,
                    "S2: run %s: a launch of another attempt or entry is pending" % rid)
            out[rid] = None
        else:
            last = led.last_transition(row, row_rulings)
            require(last["event"] == "launch_withdrawn" and last["attempt_id"] == attempt
                    and last["action_entry"] == name, "S2: run %s: neither pending for this launch nor withdrawn" % rid)
            out[rid] = last["action_record_sha256"]
    return out


def check_decision(path):
    raw = Path(path).read_bytes()
    text = raw.decode("utf-8")
    require(DECISION_SECTION in text and DECISION_WORDS in text, "the user decision on package 2f is not in the file")
    return {"path": str(Path(path).resolve()), "sha256": digest(raw), "section": DECISION_SECTION}


def writer_for(name):
    writer = c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA, "_a4_policy_writer")
    writer.POLICY_ENTRY = name  # configured exactly as gate v26c lines 92-95
    writer.AUDIT_SCHEMA = c.AUDIT_SCHEMA
    writer.AUTHORIZATION_SWITCHES = c.ALL_AUTH
    return writer


def recover(bindings, out, decision, probe_dir=None, policy_path=None, ledger_root=None, at=None):
    policy_path = Path(policy_path or c.LIVE_POLICY).resolve()
    if policy_path == c.LIVE_POLICY.resolve():
        require(ledger_root is None, "the live policy uses the project ledger")
        ledger_root = c.LEDGER_ROOT
    else:
        require(ledger_root is not None, "a policy copy needs its own ledger root")
        ledger_root = Path(ledger_root).resolve()
    out = Path(out).resolve()
    require(out.is_dir(), "the recovery folder is missing")
    launch_path = (Path(bindings) / "LAUNCH_FINAL.json").resolve()
    plan_pin = {"path": str(launch_path), "sha256": c.sha(launch_path)}
    plan = c.load_plan(plan_pin)  # validate_plan: chain s2ec only
    require(plan["action"] == "task-launch", "the recovery takes a task-launch plan")
    name = c.entry_name(plan["entry"])
    all_policy, policy_sha = c.read_policy(policy_path)
    entry = all_policy.get(name)
    state = classify_entry(entry, name, plan_pin, plan)
    pending = policy_path.with_name(policy_path.name + ".gate-v8-" + MODE + ".pending")
    require(not pending.exists(), "S1: the policy writer's pending file is left over (stop and report)")
    audits = sorted(out.glob("AUDIT_" + MODE + "*.json"))
    if state == "E0":
        require(not audits, "S1: a recovery audit exists while the policy is unchanged (stop and report)")
    evidence = verify_evidence(plan, plan_pin, name, entry, all_policy, policy_path)
    rows_found = ledger_rows(plan, name, ledger_root)
    require(set(rows_found) == set(evidence["rows"]), "S2: the ledger rows differ from the launch's runs")
    record_path = out / RECORD_NAME
    tool_sha = digest(Path(__file__).read_bytes())
    resume_pin = None
    if not record_path.exists():
        require(state == "E0", "S2: the policy is released but the recovery record is missing")
        require(all(value is None for value in rows_found.values()),
                "S2: a row is already withdrawn but no recovery record exists")
        require(probe_dir is not None, "a fresh probe record is required")
        record = dict(evidence, schema=SCHEMA, probe=check_probe(probe_dir, name, plan["remote_root"], at),
                      tool_sha256=tool_sha, user_decision=check_decision(decision),
                      created_at_utc=(at or now_utc()).isoformat())
        write_once(record_path, c.canonical(record))
    raw = record_path.read_bytes()
    record = json.loads(raw)
    require(raw == c.canonical(record) and record.get("schema") == SCHEMA, "the recovery record form differs")
    require(all(record.get(key) == evidence[key] for key in EVIDENCE_KEYS) and record.get("tool_sha256") == tool_sha,
            "S2: the recovery record does not match the current evidence or tool")
    record_pin = {"path": str(record_path), "sha256": digest(raw)}
    require(all(value in (None, record_pin["sha256"]) for value in rows_found.values()),
            "S2: a row was withdrawn by another record (neither pending nor withdrawn by this recovery record)")
    steps = []
    if state == "E0":
        resumes = sorted(out.glob("RESUME_*.json"), key=lambda p: int(p.stem.split("_")[1]))
        latest = None
        if resumes:
            latest = json.loads(resumes[-1].read_bytes())
            require(latest.get("schema") == RESUME_SCHEMA and latest.get("record_sha256") == record_pin["sha256"],
                    "S2: a resume record names another recovery record")
        probe = (latest or record)["probe"]
        audit_name = "AUDIT_" + MODE + ".json"
        if not probe_fresh(probe, at):
            require(probe_dir is not None, "R1: the recorded probe is stale; a fresh probe record is required")
            n = len(resumes) + 1
            resume = {"schema": RESUME_SCHEMA, "record_sha256": record_pin["sha256"],
                      "probe": check_probe(probe_dir, name, plan["remote_root"], at),
                      "created_at_utc": (at or now_utc()).isoformat()}
            resume_path = out / ("RESUME_%d.json" % n)
            write_once(resume_path, c.canonical(resume))
            resume_pin = pin_of(resume_path)
            audit_name = "AUDIT_%s_%d.json" % (MODE, n)
        elif resumes:
            resume_pin = pin_of(resumes[-1])
            audit_name = "AUDIT_%s_%d.json" % (MODE, len(resumes))
        marker = {"record": record_pin, "resume": resume_pin}
        writer = writer_for(name)

        def build(before):
            require(before == entry, "the launch entry changed during the recovery")
            after = dict(before, remote_occupancy="RELEASED_NEVER_STARTED", nonstart_recovery=marker)
            return after, {"record_directory": str(out), "action": "nonstart-recovery", "result_status": "LAUNCH_UNKNOWN",
                           "occupancy_released": True, "recovery_record_sha256": record_pin["sha256"]}

        try:
            writer.write_entry(policy_path, out / audit_name, policy_sha, MODE, build)
        except writer.Refused as exc:
            raise ValueError(str(exc)) from exc
        steps.append("policy_released")
    else:
        marker = entry["nonstart_recovery"]
        require(set(marker) == {"record", "resume"} and marker["record"] == record_pin,
                "S2: the released entry pins another recovery record")
        if marker["resume"] is not None:
            require(pin_of(marker["resume"]["path"]) == marker["resume"], "S2: the pinned resume record changed")
            resume = json.loads(Path(marker["resume"]["path"]).read_bytes())
            require(resume.get("schema") == RESUME_SCHEMA and resume.get("record_sha256") == record_pin["sha256"]
                    and Path(marker["resume"]["path"]).parent == out, "S2: the pinned resume record differs")
        steps.append("policy_already_released")
    result = cf.proven_withdraw(plan, name, record_pin["sha256"], record_pin, ledger_root)
    return {"schema": "skillformer_s2_nonstart_recovery_result_v1", "entry": name, "state_found": state,
            "record": record_pin, "resume": resume_pin, "steps": steps, "withdrawn": result["withdrawn"],
            "already_done": result["already_done"], "policy": str(policy_path), "ledger_root": str(ledger_root)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bindings", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--decision", type=Path, required=True)
    parser.add_argument("--probe-dir", type=Path)
    parser.add_argument("--policy", type=Path)
    parser.add_argument("--ledger-root", type=Path)
    args = parser.parse_args(argv)
    try:
        out = recover(args.bindings, args.out, args.decision, args.probe_dir, args.policy, args.ledger_root)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"refused": str(exc) or type(exc).__name__}, sort_keys=True, ensure_ascii=False))
        return 2
    print(c.canonical(out).decode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
