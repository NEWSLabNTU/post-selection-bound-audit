"""Dry walk of execute_delegated_action_v12 itself on copies of the live policy: the real BINDINGS_V11 plan, request and
approval-text bytes, the real clock record, the real v20 gate as a child process, and the real v20 runner (in-process,
because a policy copy requires an injected SSH Popen). Only SSH Popen is replaced. The review is a synthetic PASS whose
request record lists this executor and the copied plans, request documents and approval texts. Each action's VPN input
is written by the real vpn_record_v2 recorder (begin, a transcript standing for the escalated bare rasdial with this
host's connected output, finish), because this walk must not depend on the live VPN or make an escalated call.

The live policy now records the upload and the launched raw task; the copies start from before them (both entries
removed). Each action's clock is a synthetic entry shaped like the existing clock tool's (policy row -> SUMMARY.json ->
clock_measurement.json), so the walk does not depend on the real clock record's age. The readback plan is the reviewed
draft made READY with its target pin set to the copy's launched plan (the real BINDINGS_V7 readback differs only in that
path, which points at BINDINGS_V6).

v11: the gate runs as the real a4_action_gate_v21.py child process and the runner through a4_action_runner_v21 (both
the reviewed v20 files, pinned, with the v21 readback coexistence check). The executed raw launch's authorization is now
too close for a new launch, so the walk launches a test-only plan built by test_launch_plan_v1 (the reviewed draft,
built like the real one, expires_at three days ahead) and reads it back.

v12: every action's quiet-window field is derived from the real bound QUIET_CONFIRMATION.json (the user's "至少4天",
5,760 minutes from 2026-11-08T10:15:00Z), which the synthetic review's request record also lists; R7 checks that the
approval's value is the floor of the remaining window, that the text carries the answer verbatim, and that the real v21
gate accepts it.

Cases (each must leave the live policy bytes unchanged):
  A. upload then raw launch on one copy: PASS, LAUNCHED;
  B. launch whose SSH transport fails after open: the real gate closes and records LAUNCH_UNKNOWN, wrapper exit 2;
  C. the real gate open commits and the wrapper is then told exit 2: re-locked (NOT_RUN_NO_RETRY), runner never invoked;
  D. the probe expires between open and the runner: same re-lock, no runner;
  E. probe refusals (unknown same-account process; GPU below the start rule): no process, no policy change;
  F. KeyboardInterrupt right after the real open commits: re-locked by the real gate, then re-raised;
  G. KeyboardInterrupt inside the real runner after it created its record directory (at SSH Popen): the real gate closes
     with execution started and records UNKNOWN_NO_RETRY, occupancy stays LAUNCH_UNKNOWN, re-raised;
  H. KeyboardInterrupt while finalization prepares the first close (hashing the open audit) after a successful real
     launch: deferred, the real close runs once, record-result records LAUNCHED, then the interrupt is re-raised;
  R1. raw readback after the launch of A, remote COMPLETE: READBACK_PASS, then the real gate's reconcile releases the raw
      occupancy with terminal_by_readback outcome COMPLETE;
  R2. raw readback whose returned prefix curve is altered: READBACK_FAILED, no reconcile, raw occupancy stays LAUNCHED;
  R3. raw readback, remote COMPLETE, where the real reconcile commits and the wrapper is then told exit 2: the method record
      reads reconcile_state COMMITTED_RELEASED and target_state RELEASED / COMPLETE from the policy; wrapper exit 2;
  R4. raw readback whose first probe still sees a task process (watchdog row): refused before any gate step; a later run
      with a new clear probe and VPN check goes through one real gate chain (init, open, runner, close, record-result,
      reconcile) and releases the occupancy;
  R5. two readback runs with different valid inputs; the second starts while the first is about to run the real init:
      the second is refused at INIT_CLAIM before any gate step; the first completes (READBACK_PASS, reconcile, RELEASED)
      and nothing overwrites that registered result;
  R6. a readback whose init is reported failed before the real init ran (nothing committed): a later run with new valid
      inputs is refused at INIT_CLAIM; no second init, the readback entry stays absent and the occupancy LAUNCHED;
  R7. raw readback while the probe shows the other mainline's CL107 (the bound allow-list rows, one on the GPU): the
      approval truthfully says an other-mainline server action and GPU job run and binds the user's decision and the
      relayed reply; the real v21 gate opens, the runner reads back, reconcile releases with COMPLETE; the quiet-window
      field is the remaining window of the bound user confirmation.
"""
from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
import time
import types
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_stabilized_chain_v5 as t  # noqa: E402  (binds chain v20 and the fixtures)
import execute_delegated_action_v12 as ex  # noqa: E402
import probe_fixture_v11 as pf  # noqa: E402
import test_execute_delegated_action_v12 as tx  # noqa: E402  (the clock fixture and CL107 rows)
import test_launch_plan_v1 as tlp  # noqa: E402
import a4_action_runner_v21 as runner_v21  # noqa: E402
import vpn_record_v2 as vpn_tool  # noqa: E402
from a4_action_wire_v3 import digest  # noqa: E402

c, runner = t.c, t.runner
FILES = ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "RAW_READBACK_FINAL.json", "UPLOAD_REQUEST.md",
         "RAW_LAUNCH_REQUEST.md", "RAW_READBACK_REQUEST.md", "APPROVAL_TEXTS.json", "COEXISTENCE_DECISION_V1.json",
         "OTHER_MAINLINE_REPLY_V1.md", "COEXISTENCE_PROCESSES.json", "QUIET_CONFIRMATION.json")
LAUNCHES = {}
READBACK_RESPONSE = {"mutate": None}
ACTION_PLAN = {"upload": "UPLOAD_FINAL.json", "raw_launch": "RAW_LAUNCH_FINAL.json",
               "raw_readback": "RAW_READBACK_FINAL.json"}
CLAUDE_CALL = "claude_code_powershell_tool_call_dangerouslyDisableSandbox_true"
SHIFT = {"seconds": 0}


class Done:
    def __init__(self, code, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = code, stdout, stderr


def bindings(root):
    root.mkdir()
    for name in FILES:
        shutil.copyfile(ex.BINDINGS / name, root / name)
    raw, _ = tlp.make(root / "lc")  # test-only launch plan (the executed one's authorization is too close)
    (root / "RAW_LAUNCH_FINAL.json").write_bytes(raw)
    return root


def review(root, bind):
    rv = root / ("rv_" + bind.name)
    if not rv.exists():
        rv.mkdir()
        (rv / "RESPONSE_TEXT.md").write_bytes(b"VERDICT: PASS\n\nSYNTHETIC DRY WALK ONLY\n")
        files = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__),
                 **{str(p.resolve()): c.sha(p) for p in (ex.GATE, ex.RUNNER, ex.COEXIST)}}
        for name in FILES:
            files[str((bind / name).resolve())] = c.sha(bind / name)
        (rv / "REQUEST_RECORD.json").write_text(json.dumps({"files": files}), encoding="utf-8")
    return rv / "RESPONSE_TEXT.md"


def vpn(root, label):
    with contextlib.redirect_stdout(io.StringIO()):
        vpn_tool.begin(label, root=root / "vp")
        transcript = root / "vp" / (label + ".transcript.txt")
        transcript.write_bytes("已连接\nNEWSLAB442\n命令已完成。\n".encode("utf-8"))
        assert vpn_tool.finish(label, CLAUDE_CALL, 0, transcript, root=root / "vp") == 0
    return label


def process_for(*, transport_fails=False, open_reports_failure=False, shift_after_open=0, open_interrupt=False,
                transport_interrupt=False, reconcile_reports_failure=False, before_init=None, init_fails=False):
    calls = []

    def process(argv, **kwargs):
        assert argv != ["rasdial"], "executor v12 must not run rasdial"
        if argv[3] == str(ex.GATE):
            mode = argv[4]
            calls.append(mode + (":" + argv[argv.index("--execution-started") + 1] if mode == "close" else ""))
            import subprocess
            if mode == "init" and before_init:
                before_init()  # an interleaving run, before the real init writes anything
            if mode == "init" and init_fails:
                return Done(2, b"", b"SYNTHETIC: init failed before committing")  # the real gate is not run
            done = subprocess.run(argv, **kwargs)
            if mode == "reconcile" and done.returncode == 0 and reconcile_reports_failure:
                return Done(2, done.stdout, done.stderr + b"SYNTHETIC: exit reported as 2 after commit")
            if mode == "open" and done.returncode == 0:
                SHIFT["seconds"] = shift_after_open
                if open_reports_failure:  # the real open committed; the caller is told it failed
                    return Done(2, done.stdout, done.stderr + b"SYNTHETIC: exit reported as 2 after commit")
                if open_interrupt:  # the real open committed; Ctrl+C arrives before the result is returned
                    raise KeyboardInterrupt()
            return done
        assert argv[3] == str(ex.RUNNER), argv
        calls.append("runner")
        plan_path = Path(argv[argv.index("--plan") + 1])
        plan = json.loads(plan_path.read_bytes())
        ns = types.SimpleNamespace(plan=plan, plan_pin={"path": str(plan_path), "sha256": c.sha(plan_path)})
        ns.envelope = types.MethodType(t.template.Case.envelope, ns)

        def injected(ssh_argv, **kw):
            assert ssh_argv[-1] == runner.command(plan) and kw["shell"] is False
            calls.append("ssh_popen_injected")
            if transport_interrupt:
                raise KeyboardInterrupt()
            if transport_fails:
                raise OSError("SYNTHETIC transport failure after open")
            policy = c.read_policy(Path(argv[argv.index("--policy") + 1]))[0]
            with patch.multiple(t.fixtures, c=c, runner=runner, remote=t.remote, sup=t.sup):
                if plan["action"] == "upload":
                    raw = t.upload_result(ns, policy)
                elif plan["action"] == "task-launch":
                    raw = t.recording_launch_result(ns, policy)
                    LAUNCHES[ns.plan_pin["sha256"]] = ns  # by plan SHA: each bindings copy has its own test plan
                else:
                    raw = t.completed(ns, policy, LAUNCHES[plan["payload"]["target_plan_sha256"]],
                                      mutate=READBACK_RESPONSE["mutate"])
            return t.fixtures.legacy.FakePopen(raw, b"", 0, lambda script: None)

        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = runner_v21.main(argv[4:], popen=injected)
        return Done(code, out.getvalue().encode(), err.getvalue().encode())
    return process, calls


def run(action, root, policy, bind, label, out, *, expect_raise=None, clock=None, **kw):
    SHIFT["seconds"] = 0
    process, calls = process_for(**kw)
    raised, code = None, None
    entry_dir = out / json.loads((bind / ACTION_PLAN[action]).read_bytes())["entry"]
    earlier = set(tx.runs_of(entry_dir)) if entry_dir.is_dir() else set()
    try:
        code = ex.main(action, str(review(root, bind)), label, vpn(root, "v_" + label),
                       clock or clock_for(root, policy, label),
                       policy_path=policy, process=process, out_root=out, bindings=bind, probe_root=root / "p",
                       vpn_root=root / "vp", clock_root=root / "ck")
    except BaseException as exc:  # noqa: BLE001
        raised = exc
    assert (type(raised) if raised else None) is expect_raise, (label, raised)
    entry = json.loads((bind / ACTION_PLAN[action]).read_bytes())["entry"]
    mine = [path for path in tx.runs_of(out / entry) if path not in earlier]
    method = json.loads((mine[0] / "METHOD_RECORD_V1.json").read_bytes())  # this call's own (first new) run directory
    assert method["wrapper_success"] is (code == 0), (label, code, method["wrapper_success"])
    assert method["close_invocations"] <= 1 and method["runner_invocations"] <= 1, method
    return code, calls, method


def clock_for(root, policy, label):
    """A fresh synthetic clock entry in this policy copy (the existing tool's record shape)."""
    value = json.loads(policy.read_bytes())
    name = tx.make_clock(root / "ck", value, "c_" + label)
    policy.write_text(json.dumps(value), encoding="utf-8")
    return name


def ready_readback(bind, launch_bind):
    """The reviewed draft, READY, target pin = the copy's launched plan; written into this bindings copy."""
    draft = c.json_pin(c.json_pin({"path": str((HERE / "DEPLOY_DRAFTS_V5/MANIFEST_V1.json").resolve()),
                                   "sha256": c.sha(HERE / "DEPLOY_DRAFTS_V5/MANIFEST_V1.json")})["plans"]["raw_readback"])
    target = {"path": str((launch_bind / "RAW_LAUNCH_FINAL.json").resolve()),
              "sha256": c.sha(launch_bind / "RAW_LAUNCH_FINAL.json")}
    plan = dict(draft, status="READY_FOR_SEPARATE_USER_APPROVAL")
    plan["payload"] = dict(draft["payload"], target_plan=target, target_plan_sha256=target["sha256"])
    c.validate_plan(plan)
    (bind / "RAW_READBACK_FINAL.json").write_bytes(c.canonical(plan))


def copy_policy(root, name, raw):
    path = root / name
    path.write_bytes(raw)
    return path


def main():
    root = HERE / "test-evidence" / ("F%03x" % (time.time_ns() % 0xfff))
    root.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    before = json.loads(live)
    before.pop(c.BUNDLE)
    before.pop(c.RAW_TASK)  # the copies start from before today's upload and launch
    start = json.dumps(before).encode("utf-8")
    results = {}
    full = ["init", "open", "runner", "ssh_popen_injected", "close:yes", "record-result"]
    real_utcnow = ex.utcnow
    with patch.object(t.template, "c", c), \
            patch.object(ex, "utcnow", lambda: real_utcnow() + timedelta(seconds=SHIFT["seconds"])):
        policy = copy_policy(root, "policy.json", start)
        bind = bindings(root / "b")
        code, calls, method = run("upload", root, policy, bind, pf.write(root / "p", "u1"), root / "o")
        assert code == 0 and method["status"] == "PASS" and calls == full, (calls, method)
        results["A_upload"] = method["status"]
        after_upload = policy.read_bytes()
        code, calls, method = run("raw_launch", root, policy, bind, pf.write(root / "p", "l1"), root / "o")
        assert code == 0 and method["status"] == "LAUNCHED" and calls == full, method
        row = c.read_policy(policy)[0][c.RAW_TASK]
        assert row["remote_occupancy"] == "LAUNCHED" and row["execution_forbidden"] is True
        approval = json.loads((tx.last_run(root / "o" / c.RAW_TASK) / "APPROVAL_V1.json").read_bytes())
        assert "VPN v_l1:" in approval["user_approval_verbatim"] and CLAUDE_CALL in approval["user_approval_verbatim"]
        results["A_raw_launch"] = {"status": method["status"], "approval_expires_at": approval["expires_at"],
                                   "server_expires_at": approval["server_expires_at"], "quiet": approval[c.QUIET]}

        bind_b = bindings(root / "c")
        policy_b = copy_policy(root, "policy_b.json", after_upload)
        code, calls, method = run("raw_launch", root, policy_b, bind_b, pf.write(root / "p", "l2"), root / "ob",
                                  transport_fails=True)
        row = c.read_policy(policy_b)[0][c.RAW_TASK]
        assert code == 2 and method["status"] == "LAUNCH_UNKNOWN" and calls[-2:] == ["close:yes", "record-result"]
        assert row["remote_occupancy"] == "LAUNCH_UNKNOWN" and row["execution_forbidden"] is True, row
        results["B_transport_fails_after_open"] = {"status": row["status"], "occupancy": row["remote_occupancy"]}

        relock = ["init", "open", "close:no", "record-result"]
        for case, kw, raise_type in (
                ("C_open_committed_then_reported_failure", {"open_reports_failure": True}, None),
                ("D_probe_expires_after_open", {"shift_after_open": 900}, None),
                ("F_interrupt_after_open_commit", {"open_interrupt": True}, KeyboardInterrupt)):
            bind_x = bindings(root / ("k" + case[0].lower()))
            policy_x = copy_policy(root, "policy_%s.json" % case[0], after_upload)
            code, calls, method = run("raw_launch", root, policy_x, bind_x, pf.write(root / "p", case[0]),
                                      root / ("o" + case[0]), expect_raise=raise_type, **kw)
            row = c.read_policy(policy_x)[0][c.RAW_TASK]
            assert calls == relock, (case, calls)
            assert row["status"] == "NOT_RUN_NO_RETRY" and row["execution_forbidden"] is True, row
            assert not any(v is True for k, v in row.items() if k.endswith("_authorized")), row
            assert method["gate_left_open"] is False and method["interrupted"] is (raise_type is not None)
            results[case] = {"status": row["status"], "occupancy": row.get("remote_occupancy"),
                             "stop": method["stop"][:120]}

        bind_g = bindings(root / "kg")
        policy_g = copy_policy(root, "policy_G.json", after_upload)
        code, calls, method = run("raw_launch", root, policy_g, bind_g, pf.write(root / "p", "G"), root / "oG",
                                  expect_raise=KeyboardInterrupt, transport_interrupt=True)
        row = c.read_policy(policy_g)[0][c.RAW_TASK]
        assert calls == full and row["status"] == "UNKNOWN_NO_RETRY" and row["remote_occupancy"] == "LAUNCH_UNKNOWN"
        assert row["execution_forbidden"] is True and method["runner_invocations"] == 1 and method["interrupted"]
        results["G_interrupt_inside_runner_after_record_dir"] = {"status": row["status"],
                                                                 "occupancy": row["remote_occupancy"]}

        bind_h = bindings(root / "kh")
        policy_h = copy_policy(root, "policy_H.json", after_upload)
        real_sha, hits = ex.c.sha, {"n": 0}

        def sha_interrupt_once(path, *a, **k):
            if Path(path).name == "POLICY_OPEN_AUDIT_V1.json" and hits["n"] == 0:
                hits["n"] += 1
                raise KeyboardInterrupt()
            return real_sha(path, *a, **k)
        with patch.object(ex.c, "sha", sha_interrupt_once):
            code, calls, method = run("raw_launch", root, policy_h, bind_h, pf.write(root / "p", "H"), root / "oH",
                                      expect_raise=KeyboardInterrupt)
        row = c.read_policy(policy_h)[0][c.RAW_TASK]
        assert hits["n"] == 1 and calls == full and row["status"] == "LAUNCHED" and row["execution_forbidden"] is True
        assert method["close_invocations"] == 1 and method["deferred_during_close_preparation"], method
        assert method["interrupted"] is True, method["interrupted"]
        results["H_interrupt_while_preparing_close"] = {"status": row["status"], "close_invocations": 1,
                                                        "final_check": method["final_check"]}

        for label, raw in (("unknown", pf.stdout(extra=["3150000 1 3150000 S 00:10 python3 python3 waiter.py"])),
                           ("gpufull", pf.stdout(gpu="25000, 32607, 90"))):
            policy_e = copy_policy(root, "policy_" + label + ".json", after_upload)
            code, calls, method = run("raw_launch", root, policy_e, bindings(root / ("x" + label)),
                                      pf.write(root / "p", label, raw=raw), root / ("o_" + label))
            assert code == 2 and calls == [] and method["status"] == "STOPPED"
            results["E_probe_refused_" + label] = method["stop"][:140]

        after_launch = policy.read_bytes()  # A: the bundle PASS and the raw task LAUNCHED
        rb_full = ["init", "open", "runner", "ssh_popen_injected", "close:yes", "record-result"]
        for case, mutate in (("R1_readback_complete_reconciled", None),
                             ("R2_readback_bad_curve_failed", lambda f: f.__setitem__(
                                 t.art.CURVE, f[t.art.CURVE].replace(b'"V0_ADE":1.0', b'"V0_ADE":0.5')))):
            bind_r = bindings(root / ("q" + case[:2].lower()))
            ready_readback(bind_r, bind)
            policy_r = copy_policy(root, "policy_%s.json" % case[:2], after_launch)
            READBACK_RESPONSE["mutate"] = mutate
            code, calls, method = run("raw_readback", root, policy_r, bind_r, pf.write(root / "p", case[:2]),
                                      root / ("o" + case[:2]))
            target = c.read_policy(policy_r)[0][c.RAW_TASK]
            readback = c.read_policy(policy_r)[0][c.RAW_READBACK]
            if mutate is None:
                assert code == 0 and calls == rb_full + ["reconcile"] and method["status"] == "READBACK_PASS", method
                assert target["remote_occupancy"] == "RELEASED" and target["terminal_by_readback"]["outcome"] == "COMPLETE"
                assert target["terminal_by_readback"]["readback_entry"] == c.RAW_READBACK
            else:
                assert code == 2 and calls == rb_full and readback["status"] == "READBACK_FAILED", (calls, readback)
                assert target["remote_occupancy"] == "LAUNCHED" and "terminal_by_readback" not in target
            results[case] = {"readback_status": readback["status"], "target_occupancy": target["remote_occupancy"],
                             "outcome": (target.get("terminal_by_readback") or {}).get("outcome"),
                             "wrapper_success": method["wrapper_success"]}
        READBACK_RESPONSE["mutate"] = None

        bind_r3 = bindings(root / "qr3")
        ready_readback(bind_r3, bind)
        policy_r3 = copy_policy(root, "policy_R3.json", after_launch)
        code, calls, method = run("raw_readback", root, policy_r3, bind_r3, pf.write(root / "p", "R3"), root / "oR3",
                                  reconcile_reports_failure=True)
        target = c.read_policy(policy_r3)[0][c.RAW_TASK]
        assert code == 2 and calls == rb_full + ["reconcile"] and not method["wrapper_success"], (calls, method)
        assert target["remote_occupancy"] == "RELEASED" and target["terminal_by_readback"]["outcome"] == "COMPLETE"
        assert method["reconcile_state"] == "COMMITTED_RELEASED", method["reconcile_state"]
        assert method["target_state"]["remote_occupancy"] == "RELEASED"
        assert method["target_state"]["terminal_by_readback"] == target["terminal_by_readback"]
        results["R3_reconcile_committed_then_reported_failure"] = {"reconcile_state": method["reconcile_state"],
                                                                   "target_occupancy": target["remote_occupancy"]}

        bind_r4 = bindings(root / "qr4")
        ready_readback(bind_r4, bind)
        policy_r4 = copy_policy(root, "policy_R4.json", after_launch)
        watchdog_row = ("3300000 1 3300000 S 02:00 python3 /usr/bin/python3 -I -B a4_detached_supervisor_v13.py "
                        "watchdog a4_raw_task_20261108_v1")
        code, calls, method = run("raw_readback", root, policy_r4, bind_r4,
                                  pf.write(root / "p", "R4busy", raw=pf.stdout(extra=[watchdog_row])), root / "oR4")
        state = c.read_policy(policy_r4)[0]  # run() adds a synthetic clock entry; the A4 entries must be untouched
        assert code == 2 and calls == [] and c.RAW_READBACK not in state, (calls, method["stop"])
        assert state[c.RAW_TASK] == json.loads(after_launch)[c.RAW_TASK]
        code, calls, method = run("raw_readback", root, policy_r4, bind_r4, pf.write(root / "p", "R4clear"),
                                  root / "oR4")
        target = c.read_policy(policy_r4)[0][c.RAW_TASK]
        assert code == 0 and calls == rb_full + ["reconcile"] and target["remote_occupancy"] == "RELEASED", (calls, method)
        assert len(tx.runs_of(root / "oR4" / c.RAW_READBACK)) == 2
        results["R4_busy_probe_refused_then_clear_one_gate_chain"] = {"first": "refused before any gate step",
                                                                       "second": method["status"],
                                                                       "target_occupancy": target["remote_occupancy"]}

        bind_r5 = bindings(root / "qr5")
        ready_readback(bind_r5, bind)
        policy_r5 = copy_policy(root, "policy_R5.json", after_launch)
        clock_a, clock_b = clock_for(root, policy_r5, "R5a"), clock_for(root, policy_r5, "R5b")  # both before A starts
        seen = {}

        def interleave():  # reads only: an interleaving run writes nothing to the policy before its own init
            seen["b"] = run("raw_readback", root, policy_r5, bind_r5, pf.write(root / "p", "R5b"), root / "oR5",
                            clock=clock_b)
        code, calls, method = run("raw_readback", root, policy_r5, bind_r5, pf.write(root / "p", "R5a"), root / "oR5",
                                  before_init=interleave, clock=clock_a)
        first = json.loads((tx.runs_of(root / "oR5" / c.RAW_READBACK)[0] / "METHOD_RECORD_V1.json").read_bytes())
        code_b, calls_b, method_b = seen["b"]
        state = c.read_policy(policy_r5)[0]
        assert code_b == 2 and calls_b == [] and "already claimed" in method_b["stop"], (calls_b, method_b["stop"])
        assert first["wrapper_success"] and first["status"] == "READBACK_PASS", first.get("stop")
        assert state[c.RAW_READBACK]["status"] == "READBACK_PASS" and state[c.RAW_TASK]["remote_occupancy"] == "RELEASED"
        assert state[c.RAW_TASK]["terminal_by_readback"]["outcome"] == "COMPLETE"
        results["R5_interleaved_second_run_refused_first_completes"] = {
            "second": method_b["stop"][:60], "first": first["status"],
            "target_occupancy": state[c.RAW_TASK]["remote_occupancy"]}

        bind_r6 = bindings(root / "qr6")
        ready_readback(bind_r6, bind)
        policy_r6 = copy_policy(root, "policy_R6.json", after_launch)
        clock_a, clock_b = clock_for(root, policy_r6, "R6a"), clock_for(root, policy_r6, "R6b")
        code, calls, method = run("raw_readback", root, policy_r6, bind_r6, pf.write(root / "p", "R6a"), root / "oR6",
                                  init_fails=True, clock=clock_a)
        assert code == 2 and calls == ["init"] and c.RAW_READBACK not in c.read_policy(policy_r6)[0], (calls, method)
        code, calls, method = run("raw_readback", root, policy_r6, bind_r6, pf.write(root / "p", "R6b"), root / "oR6",
                                  clock=clock_b)
        state = c.read_policy(policy_r6)[0]
        assert code == 2 and calls == [] and "already claimed" in method["stop"], (calls, method["stop"])
        assert c.RAW_READBACK not in state and state[c.RAW_TASK]["remote_occupancy"] == "LAUNCHED"
        results["R6_failed_init_no_second_init"] = {"second": method["stop"][:60],
                                                    "target_occupancy": state[c.RAW_TASK]["remote_occupancy"]}

        bind_r7 = bindings(root / "qr7")
        ready_readback(bind_r7, bind)
        policy_r7 = copy_policy(root, "policy_R7.json", after_launch)
        quiet = json.loads((bind_r7 / "QUIET_CONFIRMATION.json").read_bytes())
        assert quiet["user_answer_verbatim"] == "至少4天" and quiet["minutes"] == 5760
        quiet_start = ex.utc(quiet["window_start_utc"])
        high = int((5760 * 60 - (ex.utcnow() - quiet_start).total_seconds()) // 60)
        code, calls, method = run("raw_readback", root, policy_r7, bind_r7, tx.cl107_probe(root / "p", "R7"), root / "oR7")
        low = int((5760 * 60 - (ex.utcnow() - quiet_start).total_seconds()) // 60)
        state = c.read_policy(policy_r7)[0]
        approval = json.loads((tx.runs_of(root / "oR7" / c.RAW_READBACK)[0] / "APPROVAL_V1.json").read_bytes())
        assert code == 0 and calls == rb_full + ["reconcile"] and method["wrapper_success"], (calls, method.get("stop"))
        assert approval[c.RUNNING] is True and approval[c.GPU_QUIET] is True
        assert approval["coexistence_decision_sha256"] == c.sha(bind_r7 / "COEXISTENCE_DECISION_V1.json")
        assert state[c.RAW_TASK]["remote_occupancy"] == "RELEASED"
        assert state[c.RAW_TASK]["terminal_by_readback"]["outcome"] == "COMPLETE"
        assert low <= approval[c.QUIET] <= high, (low, approval[c.QUIET], high)
        assert ('answer verbatim "至少4天", covers 5760 minutes from 2026-11-08T10:15:00+00:00' in
                approval["user_approval_verbatim"]), approval["user_approval_verbatim"][-500:]
        results["R7_readback_alongside_cl107_real_v21_gate"] = {
            "approval_running": approval[c.RUNNING], "approval_gpu_job": approval[c.GPU_QUIET],
            "approval_quiet_minutes": approval[c.QUIET], "quiet_bounds": [low, high],
            "readback": method["status"], "target_occupancy": state[c.RAW_TASK]["remote_occupancy"]}
    assert c.LIVE_POLICY.read_bytes() == live
    results.update(status="PASS_DRY_WALK", live_policy_sha256=digest(live), root=str(root))
    print(json.dumps(results, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
