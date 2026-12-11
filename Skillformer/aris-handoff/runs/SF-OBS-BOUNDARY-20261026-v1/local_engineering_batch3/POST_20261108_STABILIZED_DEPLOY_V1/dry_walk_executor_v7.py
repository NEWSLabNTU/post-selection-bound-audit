"""Dry walk of execute_delegated_action_v7 itself on copies of the live policy: the real BINDINGS_V6 plan, request and
approval-text bytes, the real clock record, the real v20 gate as a child process, and the real v20 runner (in-process,
because a policy copy requires an injected SSH Popen). Only SSH Popen is replaced. The review is a synthetic PASS whose
request record lists this executor and the copied plans, request documents and approval texts. Each action's VPN input
is written by the real vpn_record_v2 recorder (begin, a transcript standing for the escalated bare rasdial with this
host's connected output, finish), because this walk must not depend on the live VPN or make an escalated call.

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
     launch: deferred, the real close runs once, record-result records LAUNCHED, then the interrupt is re-raised.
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
import execute_delegated_action_v7 as ex  # noqa: E402
import probe_fixture_v7 as pf  # noqa: E402
import vpn_record_v2 as vpn_tool  # noqa: E402
from a4_action_wire_v3 import digest  # noqa: E402

c, runner = t.c, t.runner
FILES = ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "UPLOAD_REQUEST.md", "RAW_LAUNCH_REQUEST.md",
         "APPROVAL_TEXTS.json")
ACTION_PLAN = {"upload": "UPLOAD_FINAL.json", "raw_launch": "RAW_LAUNCH_FINAL.json"}
CLAUDE_CALL = "claude_code_powershell_tool_call_dangerouslyDisableSandbox_true"
SHIFT = {"seconds": 0}


class Done:
    def __init__(self, code, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = code, stdout, stderr


def bindings(root):
    root.mkdir()
    for name in FILES:
        shutil.copyfile(ex.BINDINGS / name, root / name)
    return root


def review(root, bind):
    rv = root / ("rv_" + bind.name)
    if not rv.exists():
        rv.mkdir()
        (rv / "RESPONSE_TEXT.md").write_bytes(b"VERDICT: PASS\n\nSYNTHETIC DRY WALK ONLY\n")
        files = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__)}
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
                transport_interrupt=False):
    calls = []

    def process(argv, **kwargs):
        assert argv != ["rasdial"], "executor v7 must not run rasdial"
        if argv[3] == str(ex.GATE):
            mode = argv[4]
            calls.append(mode + (":" + argv[argv.index("--execution-started") + 1] if mode == "close" else ""))
            import subprocess
            done = subprocess.run(argv, **kwargs)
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
            response = t.upload_result if plan["action"] == "upload" else t.recording_launch_result
            with patch.multiple(t.fixtures, c=c, runner=runner, remote=t.remote, sup=t.sup):
                raw = response(ns, policy)
            return t.fixtures.legacy.FakePopen(raw, b"", 0, lambda script: None)

        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = runner.main(argv[4:], popen=injected)
        return Done(code, out.getvalue().encode(), err.getvalue().encode())
    return process, calls


def run(action, root, policy, bind, label, out, *, expect_raise=None, **kw):
    SHIFT["seconds"] = 0
    process, calls = process_for(**kw)
    raised, code = None, None
    try:
        code = ex.main(action, str(review(root, bind)), label, vpn(root, "v_" + label), policy_path=policy,
                       process=process, out_root=out, bindings=bind, probe_root=root / "p", vpn_root=root / "vp")
    except BaseException as exc:  # noqa: BLE001
        raised = exc
    assert (type(raised) if raised else None) is expect_raise, (label, raised)
    entry = json.loads((bind / ACTION_PLAN[action]).read_bytes())["entry"]
    method = json.loads((out / entry / "METHOD_RECORD_V1.json").read_bytes())
    assert method["wrapper_success"] is (code == 0), (label, code, method["wrapper_success"])
    assert method["close_invocations"] <= 1 and method["runner_invocations"] <= 1, method
    return code, calls, method


def copy_policy(root, name, raw):
    path = root / name
    path.write_bytes(raw)
    return path


def main():
    root = HERE / "test-evidence" / ("P%03x" % (time.time_ns() % 0xfff))
    root.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    results = {}
    full = ["init", "open", "runner", "ssh_popen_injected", "close:yes", "record-result"]
    real_utcnow = ex.utcnow
    with patch.object(t.template, "c", c), \
            patch.object(ex, "utcnow", lambda: real_utcnow() + timedelta(seconds=SHIFT["seconds"])):
        policy = copy_policy(root, "policy.json", live)
        bind = bindings(root / "b")
        code, calls, method = run("upload", root, policy, bind, pf.write(root / "p", "u1"), root / "o")
        assert code == 0 and method["status"] == "PASS" and calls == full, (calls, method)
        results["A_upload"] = method["status"]
        after_upload = policy.read_bytes()
        code, calls, method = run("raw_launch", root, policy, bind, pf.write(root / "p", "l1"), root / "o")
        assert code == 0 and method["status"] == "LAUNCHED" and calls == full, method
        row = c.read_policy(policy)[0][c.RAW_TASK]
        assert row["remote_occupancy"] == "LAUNCHED" and row["execution_forbidden"] is True
        approval = json.loads((root / "o" / c.RAW_TASK / "APPROVAL_V1.json").read_bytes())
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
            assert code == 2 and calls == [] and method["status"] == "STOPPED" and policy_e.read_bytes() == after_upload
            results["E_probe_refused_" + label] = method["stop"][:140]
    assert c.LIVE_POLICY.read_bytes() == live
    results.update(status="PASS_DRY_WALK", live_policy_sha256=digest(live), root=str(root))
    print(json.dumps(results, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
