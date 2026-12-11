# -*- coding: utf-8 -*-
"""walk_p2h_v1 (package 2h, 2026-11-17; PACKAGE2H_WATCHDOG_PENDING_DESIGN_V3.md section 2.7; LOCAL, TEST ONLY,
COPIES; no server contact, no live write).

The recovery tool P2H/recover_watchdog_pending_v1.py runs as a CLI in its own process on COPIES of the REAL inputs:
E_B2/bindings (top-level files; the plans' PREP pins stay the live, read-only files), the r1 record
CHAIN_S2EF/A4_ACTIONS/<r1>/ATTEMPT1, the live policy (b2 and r1 plan pins pointing at the copies, same SHAs), the live
ledger LEDGER_S2, an empty entries root, a chain root mirroring the live EXECUTION_V16F / A4_ACTIONS folder names, and
TEST probe records made from the bytes of the real probe e2r1g_p2 (no b2 command line). The look record is the real
E_B2/TASKROOT_LOOK2_b2l2 (read-only) unless a case needs an edited copy.
Why local (disclosed deviation from "241 CPU" in design 2.7): the real b2 and r1 plans pin Windows absolute paths
(bindings, PREP, prepare config, E plan and U files); the frozen task_config re-runs prepare from those pins, so the
real-data acceptance can only run where those paths exist. Same arrangement as package 2f's T5 (walk_s2ef_v1).
Cases (design 2.7):
- A accepted: S0 -> DONE; P1/P2 entries as design 2.4; DONE equals the gate's own ledger_step("stage1", ...) on a
  second copy (entry files and ledger files byte for byte); C7 plan from bindings v2f evidence on the copy passes
  evidence_target and check_evidence_admission; every pin resolves; original stdout/SUMMARY/O unchanged; rerun on
  DONE writes only a RUN record;
- B every state: for each step R1..P1, a fresh copy stopped right after it (exit 3), checked for its real fields,
  then resumed to DONE equal to A;
- C mid-group: torn and differing files in R and E, an extra file in RETURNED -> refuse;
- D exclusivity at S0, P-E and P-L3: r2 entry, r2 approval, A4_ACTIONS r2 claim, EXECUTION_V16F r2 folder, e1 entry
  -> refuse;
- G gates before release (P-L6): C7 refused by evidence_target; a b1-plan launch refused by conflict; r2 init
  permitted by check_readback_sequence there and refused after P1;
- F refusals before any write (nothing changes).
usage: python -I -B walk_p2h_v1.py <label>
"""
from __future__ import annotations

import json
import os
import secrets
import shutil
import subprocess
import sys
import time
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
CHAIN = STEP2 / "CHAIN_S2EF"
sys.path.insert(0, str(CHAIN))
import a4_action_common_v26f as c  # noqa: E402
import a4_action_gate_v26f as gate  # noqa: E402
import bindings_s2_v2f as bind  # noqa: E402
import step2_entries_v1 as E  # noqa: E402
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402

TOOL = HERE / "recover_watchdog_pending_v1.py"
B2 = "a4_s2e_b99548f5_b2"
R1 = B2 + "_r1"
E_B2 = STEP2 / "E_B2"
REAL_RECORD = CHAIN / "A4_ACTIONS" / R1 / "ATTEMPT1"
REAL_LOOK = E_B2 / "TASKROOT_LOOK2_b2l2"
PROBES = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1" / "SERVER_PROBES"
CLEAN_PROBE, B2_PROBE = PROBES / "e2r1g_p2", PROBES / "e2m_171222"  # real: no b2 line / b2 lines (batch running)
B1_LAUNCH = STEP2 / "E_B1" / "bindings" / "LAUNCH_FINAL.json"
LOW = 0x00004000 if os.name == "nt" else 0  # BELOW_NORMAL_PRIORITY_CLASS
TIMES = []


def jload(path):
    return json.loads(Path(path).read_bytes())


def put(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def write_policy(path, policy):
    Path(path).write_bytes((json.dumps(policy, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


def make_copy(d):
    d.mkdir(parents=True)
    b = d / "b"
    b.mkdir()
    for p in sorted((E_B2 / "bindings").iterdir()):
        if p.is_file():
            shutil.copyfile(p, b / p.name)
    shutil.copytree(REAL_RECORD, d / "rec")
    policy = jload(c.LIVE_POLICY)
    for name, fname in ((B2, "LAUNCH_FINAL.json"), (R1, "READBACK_R1_FINAL.json")):
        assert policy[name]["plan"]["sha256"] == digest((b / fname).read_bytes())
        policy[name] = dict(policy[name], plan={"path": str((b / fname).resolve()), "sha256": policy[name]["plan"]["sha256"]})
    write_policy(d / "policy.json", policy)
    shutil.copytree(c.LEDGER_ROOT, d / "led")
    (d / "ent").mkdir()
    for sub in ("EXECUTION_V16F", "A4_ACTIONS"):
        for child in sorted((CHAIN / sub).iterdir()):
            (d / "ch" / sub / child.name).mkdir(parents=True)
    return d


def make_probe(d, *, minutes_ago=0, src=CLEAN_PROBE):
    label = "TEST_%s" % secrets.token_hex(3)
    folder = d / "probes" / label
    stdout = (src / "stdout.txt").read_bytes()
    record = jload(src / "PROBE.json")
    record.update(label=label, finished_at_utc=(now() - timedelta(minutes=minutes_ago)).isoformat(),
                  note="TEST WALK probe (bytes of the real %s)" % src.name)
    put(folder / "stdout.txt", stdout)
    put(folder / "PROBE.json", canonical(record))
    put(folder / "INSPECTION.json", canonical({"probe_label": label, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
                                               "inspected_by": "Claude Opus 5.5 (TEST WALK)"}))
    return folder


def tool(d, *, stop=None, look=None, probe=None):
    argv = [sys.executable, "-I", "-B", str(TOOL), "--probe-dir", str(probe or make_probe(d)),
            "--policy", str(d / "policy.json"), "--ledger-root", str(d / "led"), "--entries-root", str(d / "ent"),
            "--bindings", str(d / "b"), "--record-root", str(d / "rec"), "--out", str(d / "out"),
            "--chain-root", str(d / "ch")]
    if look is not None:
        argv += ["--look-dir", str(look)]
    if stop is not None:
        argv += ["--stop-after", stop]
    t0 = time.monotonic()
    proc = subprocess.run(argv, capture_output=True, timeout=900, creationflags=LOW)
    TIMES.append(round(time.monotonic() - t0, 1))
    lines = proc.stdout.decode("utf-8", "replace").strip().splitlines()
    res = json.loads(lines[-1]) if lines else {"stderr": proc.stderr.decode("utf-8", "replace")[-1500:]}
    return proc.returncode, res


def tree_digest(root):
    root = Path(root)
    if not root.exists():
        return None
    return digest(canonical({str(p.relative_to(root)): digest(p.read_bytes())
                             for p in sorted(root.rglob("*")) if p.is_file()}))


def snapshot(d):
    out = d / "out"
    listing = sorted(str(p.relative_to(out)) for p in out.rglob("*")) if out.exists() else None
    return (digest((d / "policy.json").read_bytes()), tree_digest(d / "led"), tree_digest(d / "ent"), listing,
            tree_digest(out))  # code review ATTEMPT53 NB5: the recovery folder's bytes too


def edit_policy(d, name, **fields):
    policy = jload(d / "policy.json")
    policy[name] = dict(policy[name], **fields)
    write_policy(d / "policy.json", policy)


def strip_pins(entry):
    """An entry without the copy-specific pins (compare copies with A). The record's bytes name the copy's input paths,
    so its SHA differs per copy: each record pin is first checked against its own copy's file, then dropped."""
    entry = json.loads(json.dumps(entry))
    entry.pop("plan", None)
    pins = []
    if "watchdog_pending_recovery" in entry:
        pins.append(entry["watchdog_pending_recovery"].pop("record"))
    if isinstance(entry.get("terminal_by_readback"), dict) and "recovered_by" in entry["terminal_by_readback"]:
        pins.append(entry["terminal_by_readback"].pop("recovered_by"))
    for pin_ in pins:
        assert digest(Path(pin_["path"]).read_bytes()) == pin_["sha256"], "a record pin does not resolve"
    return entry


def outcome_of(d):
    policy = jload(d / "policy.json")
    record = jload(d / "out" / "WATCHDOG_PENDING_RECOVERY.json")
    record.pop("inputs")  # copy paths; every other record field must equal A's
    return {"r1": strip_pins(policy[R1]), "b2": strip_pins(policy[B2]), "record": record, "ent": tree_digest(d / "ent"),
            "led": tree_digest(d / "led"),
            "out": tree_digest_without_runs_audits(d / "out")}


def tree_digest_without_runs_audits(out):
    return digest(canonical({str(p.relative_to(out)): digest(p.read_bytes()) for p in sorted(out.rglob("*"))
                             if p.is_file() and not p.name.startswith(("RUN_", "AUDIT_"))
                             and p.name != "WATCHDOG_PENDING_RECOVERY.json"}))


def steps_of(a):
    r = 2 + len(list((a / "out" / "RETURNED").iterdir()))
    e = 1 + len(list((a / "ent" / R1 / "completion").iterdir()))
    return ["R%d" % n for n in range(1, r + 1)] + ["E%d" % n for n in range(1, e + 1)] + ["L%d" % n for n in range(1, 7)] + ["P1"]


# ------------------------------------------------------------------------------------------------ A
def case_a(w):
    out = {}
    a = make_copy(w / "a")
    code, res = tool(a)
    assert code == 0 and res["state_found"] == "S0" and res["done"], res
    out["S0_to_DONE"] = {"exit": code, "steps": len(res["steps_written"])}
    live = jload(c.LIVE_POLICY)
    policy = jload(a / "policy.json")
    r1, b2 = policy[R1], policy[B2]
    rec_pin = res["record"]
    assert r1["readback_result_as_returned"] == live[R1]["readback_result"]
    assert r1["readback_result"]["outcome"] == "COMPLETE" and r1["readback_result"]["evidence_sha256"] == \
        live[R1]["readback_result"]["evidence_sha256"]
    assert r1["watchdog_pending_recovery"] == {"record": rec_pin, "kind": "local recovery certification"}
    assert {k: v for k, v in r1.items() if k not in ("readback_result", "readback_result_as_returned",
                                                      "watchdog_pending_recovery", "plan")} == \
        {k: v for k, v in live[R1].items() if k not in ("readback_result", "plan")}
    exp_term = dict({"readback_entry": R1, "summary_sha256": live[R1]["result_summary_sha256"]}, **r1["readback_result"])
    exp_term["recovered_by"] = rec_pin
    assert b2["remote_occupancy"] == "RELEASED" and b2["terminal_by_readback"] == exp_term
    assert {k: v for k, v in b2.items() if k not in ("remote_occupancy", "terminal_by_readback", "plan")} == \
        {k: v for k, v in live[B2].items() if k not in ("remote_occupancy", "plan")}
    out["entries_as_design_2_4"] = True
    # every pin resolves
    for pin_ in (rec_pin, b2["terminal_by_readback"]["recovered_by"], r1["plan"], b2["plan"]):
        assert digest(Path(pin_["path"]).read_bytes()) == pin_["sha256"]
    record = jload(rec_pin["path"])
    for name, item in record["inputs"].items():
        if isinstance(item, dict):
            assert digest(Path(item["path"]).read_bytes()) == item["sha256"], name
    assert digest((a / "out" / "WATCHDOG_PENDING.json").read_bytes()) == record["pending"]["sha256"] == \
        "77154ed84d25d9c66faedd4b9d7f1cd4906f96f64d8ff55f26cbbd77f826817e"
    out["pins_resolve"] = True
    # originals unchanged
    assert tree_digest(a / "rec") == tree_digest(REAL_RECORD)
    out["original_record_unchanged"] = True
    # reconcile reference: the gate's own ledger_step on a second copy
    ref = make_copy(w / "ref")
    b2plan = jload(a / "b" / "LAUNCH_FINAL.json")
    gate.ledger_step(("stage1", b2plan, r1["readback_result"], a / "out"), jload(a / "b" / "READBACK_R1_FINAL.json"),
                     {"path": str(a / "b" / "READBACK_R1_FINAL.json"), "sha256": r1["plan"]["sha256"]}, R1,
                     ref / "led", ref / "ent")
    assert tree_digest(ref / "ent") == tree_digest(a / "ent"), "stage-1 entry differs from the gate reference"
    assert tree_digest(ref / "led") == tree_digest(a / "led"), "ledger differs from the gate reference"
    out["equals_gate_ledger_step_reference"] = True
    # C7 admission on the copy
    spec, requests, _ = c.task_config(b2plan)
    rids = [run["run_id"] for run in spec["runs"]]
    e_pin = bind.evidence(a / "b", 1, R1, rids, policy_path=a / "policy.json", entries_root=a / "ent")
    e_plan = c.load_plan(e_pin)
    c.evidence_target(c.read_policy(a / "policy.json")[0], e_plan)
    c.check_evidence_admission(e_plan, a / "led", a / "ent")
    out["c7_admission_after_done"] = "PASS"
    # conflict for another launch passes once b2 is released (if no other occupancy is active)
    try:
        c.conflict(c.read_policy(a / "policy.json")[0], jload(B1_LAUNCH))
        out["other_launch_conflict_after_done"] = "PASS"
    except ValueError as exc:
        out["other_launch_conflict_after_done"] = "REFUSED " + str(exc)[:80]
    # rerun on DONE: only a RUN record
    before = (snapshot(a)[:3], tree_digest_without_runs_audits(a / "out"))
    code, res2 = tool(a)
    assert code == 0 and res2["state_found"] == "DONE" and res2["steps_written"] == [], res2
    assert (snapshot(a)[:3], tree_digest_without_runs_audits(a / "out")) == before
    out["rerun_on_DONE"] = "RUN record only"
    return a, out, e_pin


# ------------------------------------------------------------------------------------------------ B
STATE_AFTER = {"P1": "P-P1", "L6": "P-L6"}


def expected_state(step, steps):
    if step in STATE_AFTER:
        return STATE_AFTER[step]
    kind, n = step[0], int(step[1:])
    total = sum(1 for s in steps if s[0] == kind)
    if kind == "L":
        return "P-L%d" % n
    return ("P-%s" % kind) if n == total else ("P-%s(%d)" % (kind, n))


def case_b(w, a):
    out = {}
    target = outcome_of(a)
    steps = steps_of(a)
    for step in steps:
        d = make_copy(w / ("b" + step))
        code, res = tool(d, stop=step)
        assert code == 3 and res["stopped_after"] == step, (step, res)
        policy = jload(d / "policy.json")
        if step != "P1":  # the real fields through P-L6 (B1): r1 untouched, no recovery key
            assert "readback_result_as_returned" not in policy[R1] and "watchdog_pending_recovery" not in policy[R1]
            assert policy[R1]["readback_result"]["outcome"] == "UNRESOLVED"
        else:
            assert policy[R1]["readback_result"]["outcome"] == "COMPLETE" and "readback_result_as_returned" in policy[R1]
        assert policy[B2]["remote_occupancy"] == "LAUNCHED" and "terminal_by_readback" not in policy[B2]
        code, res = tool(d)
        assert code == 0 and res["state_found"] == expected_state(step, steps), (step, res)
        got = outcome_of(d)
        assert got == target, (step, {k: got[k] == target[k] for k in got})
        out[step] = res["state_found"] + " -> DONE"
    return out


# ------------------------------------------------------------------------------------------------ C, D, F helpers
def refused(d, tag, contains=None, **kw):
    before = snapshot(d)
    code, res = tool(d, **kw)
    assert code == 2, (tag, res)
    assert snapshot(d) == before, (tag, "files changed")
    text = res.get("refused", "")
    assert contains is None or contains in text, (tag, text)
    return text[:110]


def stopped(w, tag, step):
    d = make_copy(w / tag)
    code, res = tool(d, stop=step)
    assert code == 3, (tag, res)
    return d


def case_c(w):
    out = {}
    d = stopped(w, "c1", "R3")
    rid_dir = sorted((d / "out" / "RETURNED").iterdir())[1]
    f = rid_dir / "completion.json"
    raw = f.read_bytes()
    f.write_bytes(raw[: len(raw) // 2])
    out["R_torn_last_file"] = refused(d, "c1", "differs")
    d = stopped(w, "c2", "R3")
    f = sorted((d / "out" / "RETURNED").iterdir())[1] / "completion.json"
    f.write_bytes(f.read_bytes().replace(b'"status"', b'"Status"', 1))
    out["R_differing_completion"] = refused(d, "c2", "differs")
    d = stopped(w, "c3", "R3")
    put(d / "out" / "RETURNED" / "extra.json", b"{}")
    out["R_extra_file"] = refused(d, "c3", "unexpected")
    d = stopped(w, "c4", "E2")
    f = sorted((d / "ent" / R1 / "completion").iterdir())[0]
    f.write_bytes(f.read_bytes()[:-5])
    out["E_torn_last_file"] = refused(d, "c4", "differs")
    return out


def r2_entry(d):
    policy = jload(d / "policy.json")
    row = dict(policy[R1], entry=R1[:-1] + "2", status="LOCKED_NOT_STARTED", attempts_started=0)
    for key in ("result_summary_sha256", "completed_action", "hold_released_by_gate", "readback_result"):
        row.pop(key, None)
    policy[R1[:-1] + "2"] = row
    write_policy(d / "policy.json", policy)


def case_d(w):
    out = {}
    for at in ("S0", "E7", "L3"):
        for tag, prep in (
                ("r2_entry", r2_entry),
                ("r2_approval", lambda d: put(d / "b" / "USER_APPROVAL_READBACK2.json", b"{}")),
                ("r2_claim", lambda d: (d / "ch" / "A4_ACTIONS" / (B2 + "_r2") / "ATTEMPT1").mkdir(parents=True)),
                ("r2_exec_folder", lambda d: (d / "ch" / "EXECUTION_V16F" / (B2 + "_r2")).mkdir(parents=True)),
                ("e1_entry", lambda d: _add_entry(d, B2 + "_e1"))):
            name = "d%s_%s" % (at, tag)
            d = make_copy(w / name) if at == "S0" else stopped(w, name, at)
            prep(d)
            out[name] = refused(d, name, "exclusivity")
    return out


def _add_entry(d, name):
    policy = jload(d / "policy.json")
    policy[name] = {"schema": c.ENTRY_SCHEMA, "entry": name, "status": "LOCKED_NOT_STARTED"}
    write_policy(d / "policy.json", policy)


# ------------------------------------------------------------------------------------------------ G
def case_g(w, e_pin):
    out = {}
    d = stopped(w, "g", "L6")
    policy = c.read_policy(d / "policy.json")[0]
    e_plan = c.load_plan(e_pin)
    try:
        c.evidence_target(policy, e_plan)
        raise AssertionError("C7 admitted before release")
    except ValueError as exc:
        out["C7_before_release"] = "REFUSED " + str(exc)[:80]
    try:
        c.conflict(policy, jload(B1_LAUNCH))
        raise AssertionError("another launch admitted before release")
    except ValueError as exc:
        out["other_launch_before_release"] = "REFUSED " + str(exc)[:80]
    r2plan = c.load_plan({"path": str(d / "b" / "READBACK_R2_FINAL.json"),
                          "sha256": digest((d / "b" / "READBACK_R2_FINAL.json").read_bytes())})
    view = dict(policy, **{B2: dict(policy[B2], plan=r2plan["payload"]["target_plan"])})  # same SHA, live path
    c.check_readback_sequence(view, r2plan, "init", d / "ch" / "A4_ACTIONS")
    out["r2_init_at_P_L6"] = "PERMITTED by the frozen gate (operator rule 2.4a needed)"
    code, res = tool(d, stop="P1")
    assert code == 3, res
    try:
        after = c.read_policy(d / "policy.json")[0]
        after = dict(after, **{B2: dict(after[B2], plan=r2plan["payload"]["target_plan"])})
        c.check_readback_sequence(after, r2plan, "init", d / "ch" / "A4_ACTIONS")
        raise AssertionError("r2 permitted after P1")
    except ValueError as exc:
        out["r2_init_after_P1"] = "REFUSED " + str(exc)[:80]
    return out


# ------------------------------------------------------------------------------------------------ F
def look_copy(d, edit=None, *, fix_digest=True):
    """An edited look-record copy; `edit` maps the stdout bytes; LOOK.json's digest follows if fix_digest."""
    lk = d / "lk" / "TASKROOT_LOOK2_b2l2"
    shutil.copytree(REAL_LOOK, lk)
    if edit is not None:
        raw = edit((lk / "stdout.txt").read_bytes())
        (lk / "stdout.txt").write_bytes(raw)
        if fix_digest:
            look = jload(lk / "LOOK.json")
            look["stdout_sha256"] = digest(raw)
            (lk / "LOOK.json").write_bytes((json.dumps(look, indent=1) + "\n").encode("utf-8"))
    return lk


def resigned(doc_edit=None, body_edit=None):
    """A stdout edit replacing the pending document and re-signing its sha256sum and size lines (self-consistent)."""
    def edit(raw):
        mark, tail = b"===CONTENT\n", b"\n===WDJSON\nABSENT\n===END\n"
        at = raw.index(mark)
        body = raw[at + len(mark):-len(tail)]
        if doc_edit is not None:
            doc = json.loads(body)
            doc_edit(doc)
            new = canonical(doc)
        else:
            new = body_edit(body)
        head_lines = raw[:at].split(b"\n")
        old_sha = head_lines[2].split(b"  ")[0]
        head_lines[2] = head_lines[2].replace(old_sha, digest(new).encode())
        head_lines[1] = head_lines[1].replace(b" %d " % len(body), b" %d " % len(new), 1)
        return b"\n".join(head_lines) + mark + new + tail
    return edit


def resign_wire(d, change):
    """A self-consistent r1 record whose wire is changed by `change` (stdout, SUMMARY and the policy pin re-signed)."""
    rec = d / "rec"
    wire = jload(rec / "stdout.bin")
    change(wire)
    raw = canonical(wire)
    if not (rec / "stdout.bin").read_bytes().endswith(b"\n"):
        raw = raw[:-1]
    (rec / "stdout.bin").write_bytes(raw)
    summary = jload(rec / "SUMMARY.json")
    summary["stdout_sha256"] = digest(raw)
    summary["streams"]["stdout"] = {"bytes": len(raw), "captured": True, "sha256": digest(raw)}
    (rec / "SUMMARY.json").write_bytes(canonical(summary))
    edit_policy(d, R1, result_summary_sha256=digest((rec / "SUMMARY.json").read_bytes()))


def case_f(w):
    out = {}

    def case(tag, prep, contains=None, at=None, **kw):
        d = make_copy(w / ("f_" + tag)) if at is None else stopped(w, "f_" + tag, at)
        extra = prep(d) or {}
        out[tag] = refused(d, tag, contains, **dict(kw, **extra))

    case("pending_bytes_edited", lambda d: {"look": look_copy(d, lambda r: r.replace(b'"NOT_NEEDED"', b'"NOT_NEEDEE"'))},
         "server's SHA-256")
    case("look_stdout_edited", lambda d: {"look": look_copy(d, lambda r: r + b" ", fix_digest=False)}, "recorded SHA")

    def argv_edit(d):
        lk = look_copy(d)
        look = jload(lk / "LOOK.json")
        look["argv"] = look["argv"][:-1] + [look["argv"][-1].replace("a4_s2e_b99548f5_b2", "a4_s2e_b99548f5_b1")]
        (lk / "LOOK.json").write_bytes((json.dumps(look, indent=1) + "\n").encode("utf-8"))
        return {"look": lk}
    case("look_argv_root_differs", argv_edit, "argv")

    def tool_sha(d):
        lk = look_copy(d)
        look = jload(lk / "LOOK.json")
        look["tool_sha256"] = "0" * 64
        (lk / "LOOK.json").write_bytes((json.dumps(look, indent=1) + "\n").encode("utf-8"))
        return {"look": lk}
    case("look_tool_sha_differs", tool_sha, "look tool")
    case("pending_not_canonical",
         lambda d: {"look": look_copy(d, resigned(body_edit=lambda b: b.replace(b'":', b'": ', 1)))}, "canonical")
    case("proof_other_marker", lambda d: {"look": look_copy(d, resigned(
        lambda doc: doc.update(marker=doc["marker"][:-4] + "0000")))})
    case("proof_other_plan", lambda d: {"look": look_copy(d, resigned(lambda doc: doc.update(plan_sha256="0" * 64)))})
    case("status_other", lambda d: {"look": look_copy(d, resigned(lambda doc: doc.update(status="CANCEL_FAILED")))})
    case("written_monotonic_outside_budget",
         lambda d: {"look": look_copy(d, resigned(lambda doc: doc.update(written_monotonic=doc["written_monotonic"] + 1e7)))},
         "budget")

    def summary_edit(d):
        f = d / "rec" / "SUMMARY.json"
        f.write_bytes(f.read_bytes().replace(b'"READBACK_PASS"', b'"READBACK_PASX"'))
    case("r1_summary_edited", summary_edit, "summary differs")

    def stdout_edit(d):
        f = d / "rec" / "stdout.bin"
        raw = f.read_bytes()
        f.write_bytes(raw[:-2] + (b"0" if raw[-2:-1] != b"0" else b"1") + raw[-1:])
    case("r1_stdout_edited", stdout_edit)
    case("other_launch_ack", lambda d: edit_policy(d, B2, launch_result=dict(jload(d / "policy.json")[B2]["launch_result"],
                                                                           launch_sha256="0" * 64)))
    case("state_not_complete", lambda d: resign_wire(d, lambda wv: wv["state"].update(status="RUNNING")), "COMPLETE terminal")
    case("census_not_clear", lambda d: resign_wire(d, lambda wv: wv["census"].update(unknown=1)))
    case("probe_names_b2", lambda d: {"probe": make_probe(d, src=B2_PROBE)}, "names b2")
    case("probe_stale", lambda d: {"probe": make_probe(d, minutes_ago=45)}, "older")

    def p1_result_edit(d):
        policy = jload(d / "policy.json")
        policy[R1]["readback_result"] = dict(policy[R1]["readback_result"], batch_status="PAUSED_AFTER_FAILURE")
        write_policy(d / "policy.json", policy)
    case("P1_readback_result_differs", p1_result_edit, "P1 entry", at="P1")

    def p1_returned_edit(d):
        policy = jload(d / "policy.json")
        policy[R1]["readback_result_as_returned"] = dict(policy[R1]["readback_result_as_returned"],
                                                         evidence_sha256={})
        write_policy(d / "policy.json", policy)
    case("P1_as_returned_differs", p1_returned_edit, at="P1")

    def one_key(d):
        policy = jload(d / "policy.json")
        del policy[R1]["watchdog_pending_recovery"]
        write_policy(d / "policy.json", policy)
    case("r1_one_recovery_key", one_key, "only one recovery key", at="P1")

    def other_stage1(d):
        b2plan = jload(d / "b" / "LAUNCH_FINAL.json")
        spec, requests, _ = c.task_config(b2plan)
        rid = spec["runs"][0]["run_id"]
        led = c.ledger_for(spec, requests, d / "led")
        led.stage1(c.batch_row(rid, requests), requests[rid]["attempt_id"],
                   {"status": "UNKNOWN", "readback_entry": R1, "summary_sha256": "e" * 64}, R1, "e" * 64,
                   c.plan_rulings(b2plan).get(rid))
    case("row_with_other_stage1", other_stage1, "stage1 other")

    def b2_released(d):
        edit_policy(d, B2, remote_occupancy="RELEASED", terminal_by_readback={"recovered_by": {}})
    case("b2_released_r1_original", b2_released)
    case("writer_pending_file", lambda d: put(d / "policy.json.gate-v8-recover-watchdog-pending.pending", b"{}"),
         "pending file")

    def changed_stage1(d):
        f = d / "ent" / R1 / "STAGE1_SUMMARY.json"
        f.write_bytes(f.read_bytes().replace(b"ALL_RUNS_ENDED", b"ALL_RUNS_ENDEX"))
    case("changed_stage1_file", changed_stage1, "differs", at="E7")

    def changed_record(d):
        f = d / "out" / "WATCHDOG_PENDING_RECOVERY.json"
        f.write_bytes(f.read_bytes().replace(b"local recovery", b"local Recovery"))
    case("changed_recovery_record", changed_record, "differs", at="R8")
    def rows_out_of_order(d):
        b2plan = jload(d / "b" / "LAUNCH_FINAL.json")
        spec, requests, _ = c.task_config(b2plan)
        s1_raw = (d / "ent" / R1 / E.STAGE1_NAME).read_bytes()
        rid = spec["runs"][1]["run_id"]  # the second row, while the first is still pending
        led = c.ledger_for(spec, requests, d / "led")
        led.stage1(c.batch_row(rid, requests), requests[rid]["attempt_id"],
                   {"status": json.loads(s1_raw)["runs"][rid]["status"], "readback_entry": R1,
                    "summary_sha256": digest(s1_raw)}, R1, digest(s1_raw), c.plan_rulings(b2plan).get(rid))
    case("rows_out_of_spec_order", rows_out_of_order, "out of spec order", at="E7")

    def rows_missing(d):
        shutil.rmtree(d / "led")
        shutil.copytree(c.LEDGER_ROOT, d / "led")  # every row pending again
    case("r1_changed_rows_missing", rows_missing, "ledger rows are missing", at="P1")
    case("audit_with_policy_unchanged", lambda d: put(d / "out" / "AUDIT_P1.json", b"{}"), "audit exists", at="L6")
    return out


def main(label, *only):
    w = CHAIN / "test-evidence" / ("h2" + label)
    w.mkdir(parents=True)
    t0 = time.monotonic()
    result = {}
    a, result["A"], e_pin = case_a(w)
    for name, fn in (("G", lambda: case_g(w, e_pin)), ("C", lambda: case_c(w)), ("F", lambda: case_f(w)),
                     ("D", lambda: case_d(w)), ("B", lambda: case_b(w, a))):
        if not only or name in only:
            result[name] = fn()
    result["cases_run"] = ["A"] + [n for n in "GCFDB" if not only or n in only]
    result["tool_invocations"] = len(TIMES)
    result["seconds"] = round(time.monotonic() - t0)
    put(w / "WALK_RESULT.json", canonical(result))
    print(json.dumps(result, indent=1, ensure_ascii=False)[:12000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
