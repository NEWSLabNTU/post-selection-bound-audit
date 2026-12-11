# -*- coding: utf-8 -*-
"""recover_watchdog_pending_v1 (package 2h, 2026-11-17; PACKAGE2H_WATCHDOG_PENDING_DESIGN_V3.md section 2, design PASS
CODEX_REVIEW_ATTEMPT52). Local recovery certification of batch b2's stage 1 from the complete pending watchdog proof
(E_B2/INCIDENT_E_B2_R1_UNRESOLVED_V1.md). No SSH call: the look record and a fresh probe record are inputs.

Every invocation, before any write (design 2.2, 2.4a):
- the original result O, selected by the r1 entry's phase: readback_result while r1 carries neither recovery key,
  readback_result_as_returned when it carries both (then readback_result and watchdog_pending_recovery must equal the
  recomputed P1 values); one key alone stops. O must be UNRESOLVED and equal to chain s2ef runner.record_result of the
  r1 record (b2 marker, b2's acknowledged launch SHA), exactly as gate reconcile calls it;
- the look record E_B2/TASKROOT_LOOK2_b2l2 as stored on disk: COMPLETED, exit 0, read-only, one connection, no retry,
  the pinned tool and transport SHAs, argv equal to the pinned tool's transport.ssh_argv(REMOTE) for exactly b2's
  task root, stdout SHA; the pending bytes parsed from the stdout must match the server's sha256sum and listed size
  and be canonical JSON; watchdog.json ABSENT;
- the wire: watchdog None, outcome UNRESOLVED, state COMPLETE, a terminal. The derived copy changes exactly
  watchdog (= the pending document) and outcome (= state.status, remote v18f's rule for NOT_NEEDED/CLEARED with a
  terminal); the frozen accept v17f verify_wire must return COMPLETE; run classes and completion bytes are its own;
- exclusivity: no b2-series policy entry other than b2, b2_bundle, b2_r1, no other entry naming b2, no r2/r3 or other
  b2-series approval file, no b2-series execution or claim folder, no policy writer pending file;
- a fresh read-only probe (<= 30 min, CLEAR) whose stdout names neither b2 nor its marker (supplementary);
- the state (design 2.5): S0, P-R(i), P-R, P-E(i), P-E, P-Lk, P-L6, P-P1 or DONE; anything else stops.
Writes from the found state on (design 2.4): R (WATCHDOG_PENDING.json, RETURNED/<run>/completion.json, the immutable
record WATCHDOG_PENDING_RECOVERY.json), E (ENTRIES_S2/<r1>/STAGE1_SUMMARY.json, completion/<run>.json), L1..L6 (ledger
stage1 per row, as gate ledger_step), P1 (r1 entry), P2 (b2 entry: release, last). Each invocation ends with a
write-once RUN_<n>.json (probe, state found, steps written). --stop-after <step> is a TEST aid (exit 3).
usage: python -I -B recover_watchdog_pending_v1.py --probe-dir <SERVER_PROBES/label>
       [--policy P --ledger-root L --entries-root N --bindings B --record-root R --out O --chain-root C]
       [--look-dir D] [--decision AMENDMENT_REQUEST.md] [--stop-after STEP]
Exit 0: DONE; 3: stopped after the named step; 2: stopped. A refusal during validation (before the first write)
changes nothing; a failure after a write leaves a partial state that the next invocation's state check classifies or
refuses (inspect and report).
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
CHAIN = STEP2 / "CHAIN_S2EF"
sys.path.insert(0, str(CHAIN))
import a4_action_common_v26f as c  # noqa: E402
import a4_action_runner_v26f as runner  # noqa: E402
import a4_detached_accept_v17f as accept  # noqa: E402
import step2_entries_v1 as E  # noqa: E402
from a4_action_wire_v3 import require  # noqa: E402

B2 = "a4_s2e_b99548f5_b2"
R1 = B2 + "_r1"
ALLOWED = (B2, B2 + "_bundle", R1)
B2_SERIES = re.compile(re.escape(B2) + r"(?:_[A-Za-z0-9]+)?")
E_B2 = STEP2 / "E_B2"
LIVE_OUT = E_B2 / "RECOVERY_R1"
LIVE_BINDINGS = E_B2 / "bindings"
LOOK_DIR = E_B2 / "TASKROOT_LOOK2_b2l2"
LOOK_LABEL = "b2l2"
LOOK_TOOL = E_B2 / "taskroot_look_v2.py"
LOOK_TOOL_SHA = "895763afe5875e39536ecfb5f93777f316aa5481b8d9b81819f99db7a6e540ed"
LOOK_TRANSPORT_SHA = "6af123c0de240ba80638fd156e4c18b806a65d50aae1b1a45b75b244784fa224"
DECISION = c.TOOLS.parent / "AMENDMENT_REQUEST.md"
DECISION_SECTION = ("2026-11-17 — 用户决定：第 2h 包，凭 pending 的 watchdog 证明认定 b2 第一阶段，并修正证明写入期限"
                    "（工程，已决定）")
DECISION_WORDS = "Yes, start 2h"
MODE = "recover-watchdog-pending"
KIND = "local recovery certification"
SCHEMA = "skillformer_s2_watchdog_pending_recovery_v1"
RUN_SCHEMA = "skillformer_s2_watchdog_pending_recovery_run_v1"
RECORD_NAME = "WATCHDOG_PENDING_RECOVERY.json"
PENDING_NAME = "WATCHDOG_PENDING.json"
AUDIT = {"P1": "AUDIT_P1.json", "P2": "AUDIT_P2.json"}
RUN_RE = re.compile(r"RUN_([1-9][0-9]*)\.json")
PROBE_MAX_AGE = timedelta(minutes=30)
PROBE_HOST = "thsxw@10.4.42.241"
LOOK_TAIL = b"\n===WDJSON\nABSENT\n===END\n"
NOT_NEEDED_OR_CLEARED = ("NOT_NEEDED", "CLEARED")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin_of(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": sha(path.read_bytes())}


def write_new(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())


def now_utc():
    return datetime.now(timezone.utc)


# ------------------------------------------------------------------------------------------------ inputs
def check_probe(probe_dir, needles, at=None):
    """The fresh probe (design 2.2, supplementary): {label, inspection_sha256, probed_at_utc}."""
    probe_dir = Path(probe_dir).resolve()
    probe = json.loads((probe_dir / "PROBE.json").read_bytes())
    inspection_raw = (probe_dir / "INSPECTION.json").read_bytes()
    inspection = json.loads(inspection_raw)
    stdout = (probe_dir / "stdout.txt").read_bytes()
    require(probe.get("read_only") is True and probe.get("outcome") == "COMPLETED" and probe.get("exit_code") == 0
            and probe.get("label") == probe_dir.name and PROBE_HOST in probe.get("argv", []),
            "the probe is not a completed read-only 241 probe")
    require(inspection.get("probe_label") == probe_dir.name and inspection.get("verdict") == "CLEAR"
            and inspection.get("stdout_sha256") == sha(stdout), "the probe inspection is not CLEAR for its stdout")
    finished = datetime.fromisoformat(probe["finished_at_utc"])
    require(finished.tzinfo is not None, "the probe time has no zone")
    age = (at or now_utc()) - finished
    require(timedelta(0) <= age <= PROBE_MAX_AGE, "the probe is older than 30 minutes (or from the future)")
    text = stdout.decode("utf-8", "replace")
    require(not any(n in text for n in needles), "a server command line names b2, its roots or its marker")
    return {"label": probe_dir.name, "inspection_sha256": sha(inspection_raw), "probed_at_utc": probe["finished_at_utc"]}


def check_decision(path):
    text = Path(path).read_bytes().decode("utf-8")
    require("## " + DECISION_SECTION in text and DECISION_WORDS in text, "the user decision on package 2h is not in the file")
    return {"file": Path(path).name, "section": DECISION_SECTION, "words": DECISION_WORDS}


def look_pending(look_dir, root):
    """(pending document, pending bytes, input pins) from the stored look record (design 2.2 look record, NB3)."""
    look_dir = Path(look_dir).resolve()
    look_raw = (look_dir / "LOOK.json").read_bytes()
    look = json.loads(look_raw)
    stdout = (look_dir / "stdout.txt").read_bytes()
    require(look_dir.name == "TASKROOT_LOOK2_" + LOOK_LABEL and look.get("label") == LOOK_LABEL,
            "the look record is not b2l2")
    require(look.get("outcome") == "COMPLETED" and look.get("exit_code") == 0 and look.get("read_only") is True
            and look.get("connections") == 1 and look.get("retry") is False and look.get("error") is None,
            "the look is not a completed read-only single connection")
    require(look.get("tool_sha256") == LOOK_TOOL_SHA and sha(LOOK_TOOL.read_bytes()) == LOOK_TOOL_SHA,
            "the look tool differs from the pinned one")
    tool = c.load_exact(LOOK_TOOL, LOOK_TOOL_SHA, "_p2h_taskroot_look_v2")
    require(sha(Path(tool.transport.__file__).read_bytes()) == LOOK_TRANSPORT_SHA, "the look transport differs")
    require(tool.R == root, "the look tool reads another task root")
    require(look.get("argv") == [str(item) for item in tool.transport.ssh_argv(tool.REMOTE)],
            "the recorded look argv differs from the pinned tool's command")
    require(look.get("stdout_sha256") == sha(stdout), "the look stdout differs from its recorded SHA")
    server_path = (root + "/watchdog.json.pending").encode()
    head, mark = b"===PENDING\n", b"===CONTENT\n"
    require(stdout.startswith(head) and stdout.count(mark) == 1 and stdout.endswith(LOOK_TAIL)
            and stdout.count(b"===WDJSON") == 1, "the look stdout layout differs")
    at = stdout.index(mark)
    lines = stdout[len(head):at].split(b"\n")
    require(len(lines) == 3 and lines[2] == b"", "the look listing differs")
    listing, sumline = lines[0], lines[1]
    match = re.fullmatch(rb"([0-9a-f]{64})  " + re.escape(server_path), sumline)
    fields = listing.split()
    require(match is not None and listing.endswith(b" " + server_path) and len(fields) >= 5 and fields[4].isdigit(),
            "the look sha256sum or listing names another file")
    body = stdout[at + len(mark):-len(LOOK_TAIL)]
    require(sha(body) == match.group(1).decode() and len(body) == int(fields[4]) and len(body) < 65536,
            "the pending bytes differ from the server's SHA-256 or size")
    doc = json.loads(body)
    require(isinstance(doc, dict) and c.canonical(doc) == body, "the pending proof is not canonical JSON")
    pins = {"look_record": pin_of(look_dir / "LOOK.json"), "look_stdout": pin_of(look_dir / "stdout.txt"),
            "look_tool": pin_of(LOOK_TOOL), "look_transport_sha256": LOOK_TRANSPORT_SHA}
    return doc, body, pins


def phase_r1(entry):
    keys = ("readback_result_as_returned" in entry, "watchdog_pending_recovery" in entry)
    require(keys in ((False, False), (True, True)), "the r1 entry carries only one recovery key (foreign state)")
    if keys == (False, False):
        return "original", entry["readback_result"], dict(entry)
    original = {k: v for k, v in entry.items() if k not in ("readback_result_as_returned", "watchdog_pending_recovery")}
    original["readback_result"] = entry["readback_result_as_returned"]
    return "P1", entry["readback_result_as_returned"], original


def phase_b2(entry):
    if "terminal_by_readback" not in entry and entry.get("remote_occupancy") == "LAUNCHED":
        return "original", dict(entry)
    require(entry.get("remote_occupancy") == "RELEASED" and isinstance(entry.get("terminal_by_readback"), dict)
            and "recovered_by" in entry["terminal_by_readback"], "the b2 entry is in no state this tool knows")
    original = {k: v for k, v in entry.items() if k != "terminal_by_readback"}
    original["remote_occupancy"] = "LAUNCHED"
    return "P2", original


def no_true_switch(entry):
    return not any(value is True for key, value in entry.items() if key.endswith("_authorized"))


def authenticate(p, policy):
    """Design 2.2 and X (design 2.5): every expected file, ledger transition and policy entry."""
    b2_plan_pin, r1_plan_pin = pin_of(p["bindings"] / "LAUNCH_FINAL.json"), pin_of(p["bindings"] / "READBACK_R1_FINAL.json")
    require(B2 in policy and R1 in policy, "the b2 or r1 entry is missing")
    r1_phase, original, r1_orig = phase_r1(policy[R1])
    b2_phase, b2_orig = phase_b2(policy[B2])
    for name, entry, plan_pin in ((B2, b2_orig, b2_plan_pin), (R1, r1_orig, r1_plan_pin)):
        require(entry.get("schema") == c.ENTRY_SCHEMA and entry.get("entry") == name
                and entry.get("plan", {}).get("sha256") == plan_pin["sha256"]
                and (not p["live"] or entry["plan"] == plan_pin), "%s: the policy plan pin differs" % name)
    b2plan, r1plan = c.load_plan(b2_plan_pin), c.load_plan(r1_plan_pin)
    require(b2plan["entry"] == B2 and b2plan["action"] == "task-launch" and r1plan["entry"] == R1
            and r1plan["action"] == "task-readback" and r1plan["payload"]["target_entry"] == B2
            and r1plan["payload"]["target_plan_sha256"] == b2_plan_pin["sha256"], "the plans name another batch")
    marker = b2_orig.get("task_marker")
    known = (b2_orig.get("launch_result") or {}).get("launch_sha256")
    require(b2_orig.get("status") == "LAUNCHED" and b2_orig.get("completed_action") == "task-launch"
            and b2_orig.get("execution_forbidden") is True and b2_orig.get("active_action") is None
            and b2_orig.get("attempts_started") == 1 and no_true_switch(b2_orig)
            and isinstance(marker, str) and marker.startswith(B2 + ":1:") and c.valid_sha(known),
            "the b2 entry is not the locked LAUNCHED launch with a marker and a launch SHA")
    require(r1_orig.get("status") == "READBACK_PASS" and r1_orig.get("completed_action") == "task-readback"
            and r1_orig.get("execution_forbidden") is True and r1_orig.get("active_action") is None
            and no_true_switch(r1_orig) and isinstance(original, dict) and original.get("outcome") == "UNRESOLVED",
            "the r1 entry is not a closed READBACK_PASS with an UNRESOLVED original result")
    record = p["record"]
    summary_pin = pin_of(record / "SUMMARY.json")
    require(summary_pin["sha256"] == r1_orig.get("result_summary_sha256"), "the r1 summary differs from the recorded one")
    summary = c.json_pin(summary_pin)
    evidence = runner.record_result(record, r1plan, r1_plan_pin, summary, target_plan=b2plan, marker=marker,
                                    launch_sha=known)
    require(evidence == {"readback_result": original}, "record_result does not reproduce the original r1 result")
    wire_raw = (record / "stdout.bin").read_bytes()
    require(sha(wire_raw) == summary["stdout_sha256"], "the r1 stdout differs from the summary's pin")
    wire = json.loads(wire_raw)
    state = wire.get("state") or {}
    require(wire.get("watchdog") is None and wire.get("outcome") == "UNRESOLVED" and state.get("status") == "COMPLETE"
            and wire.get("terminal") is not None and wire.get("terminal_sha256") == state.get("result_sha256"),
            "the wire is not a COMPLETE terminal without a watchdog proof")
    census = wire.get("census") or {}
    require(census.get("matches") == [] and census.get("unknown") == 0 and census.get("unreadable") == 0,
            "the wire census is not clear")
    doc, body, look_pins = look_pending(p["look"], b2plan["remote_root"])
    require(doc.get("status") in NOT_NEEDED_OR_CLEARED, "the pending proof status is not NOT_NEEDED or CLEARED")
    derived = copy.deepcopy(wire)
    derived["watchdog"] = doc
    derived["outcome"] = state["status"]
    changed = sorted(k for k in set(wire) | set(derived) if (k in wire) != (k in derived) or wire.get(k) != derived.get(k))
    require(changed == ["outcome", "watchdog"], "the derived wire changes more than watchdog and outcome")
    derived_raw = c.canonical(derived)
    identity = runner.target_identity(r1plan, b2plan, r1_plan_pin["sha256"], marker)
    verified, data = accept.verify_wire(derived_raw, r1plan, r1_plan_pin["sha256"], identity, b2plan, 0, launch_sha=known)
    require(verified.get("outcome") == "COMPLETE" and verified.get("launch_sha256") == known,
            "the frozen acceptor does not certify COMPLETE for the acknowledged launch")
    recovered = dict(verified, evidence_sha256=original["evidence_sha256"])
    spec, requests, _ = c.task_config(b2plan)
    rids = [run["run_id"] for run in spec["runs"]]
    completions = {}
    for rid in rids:
        if verified["runs"][rid].get("completion_sha256") is not None:
            raw = data[rid + "/completion.json"]
            require(sha(raw) == verified["runs"][rid]["completion_sha256"], "a completion receipt differs: " + rid)
            completions[rid] = raw
    s1_raw = E.dumps(accept.stage1_summary(recovered, b2plan, R1))
    s1_sha = sha(s1_raw)
    out = p["out"]
    record_doc = {
        "schema": SCHEMA, "kind": KIND, "batch_entry": B2, "readback_entry": R1,
        "inputs": dict({"b2_plan": b2_plan_pin, "r1_plan": r1_plan_pin, "r1_summary": summary_pin,
                        "r1_stdout": pin_of(record / "stdout.bin")}, **look_pins),
        "original_result_sha256": sha(c.canonical(original)),
        "pending": {"copy": PENDING_NAME, "sha256": sha(body), "bytes": len(body), "status": doc["status"],
                    "server_path": b2plan["remote_root"] + "/watchdog.json.pending"},
        "derived_wire_sha256": sha(derived_raw), "derived_wire_changed_keys": changed,
        "recovered_result_sha256": sha(c.canonical(recovered)), "recovered_outcome": verified["outcome"],
        "run_classes": {rid: verified["runs"][rid]["class"] for rid in rids},
        "completions": {rid: sha(raw) for rid, raw in completions.items()},
        "stage1_summary_sha256": s1_sha, "tool_sha256": sha(Path(__file__).read_bytes()),
        "user_decision": check_decision(p["decision"])}
    record_raw = c.canonical(record_doc)
    record_pin = {"path": str((out / RECORD_NAME).resolve()), "sha256": sha(record_raw)}
    group_r = ([(out / PENDING_NAME, body)] + [(out / "RETURNED" / rid / "completion.json", raw)
                                              for rid, raw in completions.items()] + [(out / RECORD_NAME, record_raw)])
    folder = p["entries"] / R1
    group_e = [(folder / E.STAGE1_NAME, s1_raw)] + [(E.completion_path(folder, rid), raw) for rid, raw in completions.items()]
    stage1_rows = {rid: {"status": json.loads(s1_raw)["runs"][rid]["status"], "readback_entry": R1, "summary_sha256": s1_sha}
                   for rid in rids}
    marker_doc = {"record": record_pin, "kind": KIND}
    x_p1 = dict(r1_orig, readback_result=recovered, readback_result_as_returned=original,
                watchdog_pending_recovery=marker_doc)
    terminal = dict({"readback_entry": R1, "summary_sha256": summary_pin["sha256"]}, **recovered)
    terminal["recovered_by"] = record_pin
    x_p2 = dict(b2_orig, remote_occupancy="RELEASED", terminal_by_readback=terminal)
    if r1_phase == "P1":
        require(policy[R1] == x_p1, "the r1 entry differs from this recovery's P1 entry")
    if b2_phase == "P2":
        require(policy[B2] == x_p2, "the b2 entry differs from this recovery's P2 entry")
    return {"b2plan": b2plan, "b2_plan_pin": b2_plan_pin, "marker": marker, "spec": spec, "requests": requests,
            "rids": rids, "group_r": group_r, "group_e": group_e, "stage1_rows": stage1_rows, "s1_sha": s1_sha,
            "recovered": recovered, "completions": completions, "record_pin": record_pin, "x_p1": x_p1,
            "x_p2": x_p2, "r1_orig": r1_orig, "b2_orig": b2_orig, "r1_phase": r1_phase, "b2_phase": b2_phase}


# ------------------------------------------------------------------------------------------------ exclusivity (2.4a)
def exclusivity(policy, policy_path, bindings, chain_root, b2_plan_sha, marker):
    found = []
    for name, entry in policy.items():
        if name in ALLOWED:
            continue
        if name.startswith(B2):
            found.append("policy entry " + name)
            continue
        text = json.dumps(entry, sort_keys=True, ensure_ascii=False)
        if B2 in text or b2_plan_sha in text or marker in text:
            found.append("policy entry %s names b2" % name)
    for path in sorted(Path(bindings).glob("USER_APPROVAL_*")):
        if path.name in ("USER_APPROVAL_READBACK2.json", "USER_APPROVAL_READBACK3.json"):
            found.append("approval file " + path.name)
            continue
        names = set(B2_SERIES.findall(path.read_bytes().decode("utf-8", "replace")))
        if names - set(ALLOWED):
            found.append("approval file %s names %s" % (path.name, sorted(names - set(ALLOWED))))
    for sub in ("EXECUTION_V16F", "EXECUTION_V16G", "A4_ACTIONS"):
        folder = Path(chain_root) / sub
        if folder.is_dir():
            for child in sorted(folder.iterdir()):
                if child.name.startswith(B2) and child.name not in ALLOWED:
                    found.append("%s/%s" % (sub, child.name))
    for path in sorted(policy_path.parent.glob(policy_path.name + ".gate-v8-*.pending")):
        found.append("policy writer pending file " + path.name)
    require(not found, "exclusivity (design 2.4a): " + "; ".join(found))


# ------------------------------------------------------------------------------------------------ state (2.5)
def prefix(group, label):
    present = [path.exists() or path.is_symlink() for path, _ in group]
    i = 0
    while i < len(group) and present[i]:
        i += 1
    require(not any(present[i:]), "%s: a later file exists while an earlier one is missing" % label)
    for path, raw in group[:i]:
        require(path.is_file() and not path.is_symlink() and path.read_bytes() == raw,
                "%s: %s differs from this recovery's bytes (torn, changed or foreign)" % (label, path.name))
    return i


def only_listed(root, allowed, label):
    """Every file under root is listed in allowed (a set of resolved paths); directories only on their way."""
    if not root.exists():
        return
    require(root.is_dir() and not root.is_symlink(), "%s: the folder is not a plain directory" % label)
    for path in root.rglob("*"):
        if path.is_dir() and not path.is_symlink():
            require(any(str(a).startswith(str(path) + os.sep) for a in allowed), "%s: unexpected folder %s" % (label, path))
        else:
            require(path.resolve() in allowed, "%s: unexpected file %s" % (label, path))


def ledger_rows(x, ledger_root):
    led = c.ledger_v2f_for(x["spec"], x["requests"], ledger_root)
    rulings = c.plan_rulings(x["b2plan"])
    done = []
    for rid in x["rids"]:
        row, row_rulings, attempt = c.batch_row(rid, x["requests"]), rulings.get(rid), x["requests"][rid]["attempt_id"]
        history, pending, _ = led.state(row, row_rulings)
        last = led.last_transition(row, row_rulings)
        if pending is not None:
            require(pending["attempt_id"] == attempt and pending["launch_entry"] == B2
                    and last["event"] == "register_launch" and last["attempt_id"] == attempt
                    and all(a["attempt_id"] != attempt for a in history["attempts"]),
                    "run %s: the pending launch is not b2's" % rid)
            done.append(False)
            continue
        item = history["attempts"][-1] if history["attempts"] else {}
        require(item.get("attempt_id") == attempt and item.get("stage1") == x["stage1_rows"][rid]
                and item.get("transport_failed") is False and item.get("stage2") is None
                and last["event"] == "stage1" and last["attempt_id"] == attempt and last["action_entry"] == R1
                and last["action_record_sha256"] == x["s1_sha"], "run %s: a stage1 other than this recovery's" % rid)
        done.append(True)
    k = 0
    while k < len(done) and done[k]:
        k += 1
    require(not any(done[k:]), "the ledger rows are recorded out of spec order")
    return k


def audit_matches(path, target, x, policy_path):
    audit = json.loads(path.read_bytes())
    return (audit.get("mode") == MODE and audit.get("target_entry") == target
            and audit.get("recovery_record_sha256") == x["record_pin"]["sha256"]
            and audit.get("policy_path") == str(policy_path))


def find_state(p, x):
    out = p["out"]
    runs_allowed = {path.resolve() for path in out.glob("RUN_*.json") if RUN_RE.fullmatch(path.name)}
    allowed_out = {path.resolve() for path, _ in x["group_r"]} | runs_allowed | {(out / a).resolve() for a in AUDIT.values()}
    only_listed(out, allowed_out, "recovery folder")
    only_listed(p["entries"] / R1, {path.resolve() for path, _ in x["group_e"]}, "stage-1 entry folder")
    i = prefix(x["group_r"], "group R")
    j = prefix(x["group_e"], "group E")
    k = ledger_rows(x, p["ledger"])
    r1_changed, b2_changed = x["r1_phase"] == "P1", x["b2_phase"] == "P2"
    for step, changed, target in (("P1", r1_changed, R1), ("P2", b2_changed, B2)):
        audit = out / AUDIT[step]
        if changed:
            require(audit.is_file() and audit_matches(audit, target, x, p["policy"]),
                    "%s: the policy entry changed without this recovery's audit" % step)
        else:
            require(not audit.exists(), "%s: an audit exists while the policy entry is unchanged (stop and report)" % step)
    nr, ne = len(x["group_r"]), len(x["group_e"])
    require(i == nr or (j == 0 and k == 0), "stage-1 files or ledger rows exist before group R is complete")
    require(j == ne or k == 0, "ledger rows exist before group E is complete")
    require(k == 6 or not r1_changed, "the r1 entry changed but ledger rows are missing")
    require(r1_changed or not b2_changed, "b2 is released while the r1 entry is original")
    require(len(x["rids"]) == 6, "the batch does not have six runs")
    if b2_changed:
        return "DONE", None
    if r1_changed:
        return "P-P1", "P2"
    if k == 6:
        return "P-L6", "P1"
    if k:
        return "P-L%d" % k, "L%d" % (k + 1)
    if j == ne:
        return "P-E", "L1"
    if j:
        return "P-E(%d)" % j, "E%d" % (j + 1)
    if i == nr:
        return "P-R", "E1"
    if i:
        return "P-R(%d)" % i, "R%d" % (i + 1)
    return "S0", "R1"


# ------------------------------------------------------------------------------------------------ writes (2.4)
def step_names(x):
    return (["R%d" % n for n in range(1, len(x["group_r"]) + 1)] + ["E%d" % n for n in range(1, len(x["group_e"]) + 1)]
            + ["L%d" % n for n in range(1, 7)] + ["P1", "P2"])


def writer_for(name):
    writer = c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA, "_a4_policy_writer")
    writer.POLICY_ENTRY = name  # configured exactly as gate v26f lines 97-100
    writer.AUDIT_SCHEMA = c.AUDIT_SCHEMA
    writer.AUTHORIZATION_SWITCHES = c.ALL_AUTH
    return writer


def policy_step(p, x, step):
    target, expected = (R1, x["x_p1"]) if step == "P1" else (B2, x["x_p2"])
    policy, before_sha = c.read_policy(p["policy"])
    before_expected = x["r1_orig"] if step == "P1" else x["b2_orig"]
    writer = writer_for(target)

    def build(before):
        require(before == before_expected, "%s: the entry changed during the recovery" % target)
        return expected, {"record_directory": str(p["out"]), "action": "watchdog-pending-recovery",
                          "result_status": x["recovered"]["outcome"], "occupancy_released": step == "P2",
                          "recovery_record_sha256": x["record_pin"]["sha256"]}

    try:
        writer.write_entry(p["policy"], p["out"] / AUDIT[step], before_sha, MODE, build)
    except writer.Refused as exc:
        raise ValueError(str(exc)) from exc
    require(c.read_policy(p["policy"])[0][target] == expected, "%s: the written entry differs" % step)


def do_step(p, x, step):
    kind, n = step[0], int(step[1:])
    if kind == "R":
        path, raw = x["group_r"][n - 1]
        write_new(path, raw)
    elif kind == "E":
        if n == 1:  # the frozen helper reads group R's completions and must agree with X
            require(accept.stage1_completions(p["out"], x["recovered"]) == x["completions"],
                    "the frozen stage1_completions differs from this recovery's completions")
        path, raw = x["group_e"][n - 1]
        write_new(path, raw)
    elif kind == "L":
        rid = x["rids"][n - 1]
        led = c.ledger_for(x["spec"], x["requests"], p["ledger"])
        rulings = c.plan_rulings(x["b2plan"]).get(rid)
        led.stage1(c.batch_row(rid, x["requests"]), x["requests"][rid]["attempt_id"], dict(x["stage1_rows"][rid]),
                   R1, x["s1_sha"], rulings)
    else:
        policy_step(p, x, step)


def paths(args):
    policy = Path(args.policy or c.LIVE_POLICY).resolve()
    live = policy == c.LIVE_POLICY.resolve()
    given = [args.ledger_root, args.entries_root, args.bindings, args.record_root, args.out, args.chain_root]
    if live:
        require(all(item is None for item in given), "the live policy uses only the live roots")
        r1plan = json.loads((LIVE_BINDINGS / "READBACK_R1_FINAL.json").read_bytes())
        p = {"ledger": c.LEDGER_ROOT, "entries": c.ENTRIES_ROOT, "bindings": LIVE_BINDINGS,
             "record": c.record_path(r1plan, pin_of(LIVE_BINDINGS / "READBACK_R1_FINAL.json"), policy),
             "out": LIVE_OUT, "chain": CHAIN}
    else:
        require(all(item is not None for item in given), "a policy copy needs every root given explicitly")
        p = {"ledger": args.ledger_root, "entries": args.entries_root, "bindings": args.bindings,
             "record": args.record_root, "out": args.out, "chain": args.chain_root}
        p = {k: Path(v).resolve() for k, v in p.items()}
        require(p["ledger"] != c.LEDGER_ROOT.resolve() and p["entries"] != c.ENTRIES_ROOT.resolve()
                and p["out"] != LIVE_OUT.resolve(), "a policy copy never writes the live ledger, entries or record")
    p = {k: Path(v).resolve() for k, v in p.items()}
    p.update(policy=policy, live=live, look=Path(args.look_dir or LOOK_DIR).resolve(),
             decision=Path(args.decision or DECISION).resolve())
    require(not live or (args.look_dir is None and args.decision is None), "the live run reads the pinned look record")
    return p


def run_record(p, x, probe, found, written, stopped):
    out = p["out"]
    out.mkdir(parents=True, exist_ok=True)
    numbers = [int(RUN_RE.fullmatch(q.name).group(1)) for q in out.glob("RUN_*.json") if RUN_RE.fullmatch(q.name)]
    n = max(numbers, default=0) + 1
    doc = {"schema": RUN_SCHEMA, "n": n, "tool_sha256": sha(Path(__file__).read_bytes()),
           "record_sha256": x["record_pin"]["sha256"], "probe": probe, "state_found": found,
           "steps_written": written, "stopped_after": stopped, "finished_at_utc": now_utc().isoformat()}
    path = out / ("RUN_%d.json" % n)
    write_new(path, c.canonical(doc))
    return pin_of(path)


def recover(args, at=None):
    p = paths(args)
    policy, _ = c.read_policy(p["policy"])
    x = authenticate(p, policy)
    exclusivity(policy, p["policy"], p["bindings"], p["chain"], x["b2_plan_pin"]["sha256"], x["marker"])
    probe = check_probe(args.probe_dir, (B2, x["marker"]), at)
    found, nxt = find_state(p, x)
    steps = step_names(x)
    require(args.stop_after is None or args.stop_after in steps, "unknown --stop-after step")
    todo =[] if nxt is None else steps[steps.index(nxt):]
    written, stopped = [], None
    for step in todo:
        do_step(p, x, step)
        written.append(step)
        if args.stop_after == step:
            stopped = step
            break
    run_pin = run_record(p, x, probe, found, written, stopped)
    return {"schema": "skillformer_s2_watchdog_pending_recovery_result_v1", "state_found": found,
            "steps_written": written, "stopped_after": stopped, "record": x["record_pin"], "run": run_pin,
            "done": stopped is None, "policy": str(p["policy"])}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe-dir", type=Path, required=True)
    for flag in ("policy", "ledger-root", "entries-root", "bindings", "record-root", "out", "chain-root", "look-dir",
                 "decision"):
        parser.add_argument("--" + flag, type=Path)
    parser.add_argument("--stop-after")
    args = parser.parse_args(argv)
    try:
        result = recover(args)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        print(json.dumps({"refused": str(exc) or type(exc).__name__}, sort_keys=True, ensure_ascii=False))
        return 2
    print(c.canonical(result).decode("utf-8"))
    return 3 if result["stopped_after"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
