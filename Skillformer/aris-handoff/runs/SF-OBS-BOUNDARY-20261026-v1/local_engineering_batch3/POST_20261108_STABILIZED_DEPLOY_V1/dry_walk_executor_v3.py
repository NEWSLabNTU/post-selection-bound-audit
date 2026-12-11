"""Dry walk of execute_delegated_action_v3 itself on copies of the live policy: the real BINDINGS_V2 plan and
request bytes, the real clock record, real no-argument rasdial, the real v20 gate as a child process, and the
real v20 runner (in-process, because a policy copy requires an injected SSH Popen). Only SSH Popen is replaced.

Cases: upload then raw launch on one copy (expected PASS, LAUNCHED); a launch whose SSH transport fails after
open on a second copy (the gate must still close and record LAUNCH_UNKNOWN, the wrapper must fail, occupancy
must stay unresolved); probe refusals (unknown same-account process; GPU below the start rule) with no process
or gate step. The live policy bytes must be unchanged. No network beyond rasdial's local query.
"""
from __future__ import annotations

import contextlib
import io
import json
import shutil
import subprocess
import sys
import time
import types
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_stabilized_chain_v5 as t  # noqa: E402  (binds chain v20 and the fixtures)
import execute_delegated_action_v3 as ex  # noqa: E402
import probe_fixture_v3 as pf  # noqa: E402
from a4_action_wire_v3 import digest  # noqa: E402

c, runner = t.c, t.runner
FILES = ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "UPLOAD_REQUEST.md", "RAW_LAUNCH_REQUEST.md",
         "APPROVAL_TEXTS.json")


class Done:
    def __init__(self, code, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = code, stdout, stderr


def bindings(root):
    root.mkdir()
    for name in FILES:
        shutil.copyfile(ex.BINDINGS / name, root / name)
    return root


def process_for(bind, *, transport_fails=False):
    calls = []

    def process(argv, **kwargs):
        if argv == ["rasdial"]:
            calls.append("rasdial")
            return subprocess.run(argv, **kwargs)
        if argv[3] == str(ex.GATE):
            calls.append(argv[4])
            return subprocess.run(argv, **kwargs)
        assert argv[3] == str(ex.RUNNER), argv
        calls.append("runner")
        plan_path = Path(argv[argv.index("--plan") + 1])
        plan = json.loads(plan_path.read_bytes())
        ns = types.SimpleNamespace(plan=plan, plan_pin={"path": str(plan_path), "sha256": c.sha(plan_path)})
        ns.envelope = types.MethodType(t.template.Case.envelope, ns)

        def injected(ssh_argv, **kw):
            assert ssh_argv[-1] == runner.command(plan) and kw["shell"] is False
            calls.append("ssh_popen_injected")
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


def run(action, root, policy, bind, label, out, **kw):
    process, calls = process_for(bind, **kw)
    code = ex.main(action, str(root / "review.md"), label, policy_path=policy, process=process, out_root=out,
                   bindings=bind, probe_root=root / "p")
    entry = json.loads((bind / ACTION_PLAN[action]).read_bytes())["entry"]
    method = json.loads((out / entry / "METHOD_RECORD_V1.json").read_bytes())
    return code, calls, method


ACTION_PLAN = {"upload": "UPLOAD_FINAL.json", "raw_launch": "RAW_LAUNCH_FINAL.json"}


def main():
    root = HERE / "test-evidence" / ("E%03x" % (time.time_ns() % 0xfff))
    root.mkdir(parents=True)
    (root / "review.md").write_bytes(b"VERDICT: PASS\nSYNTHETIC DRY WALK ONLY\n")
    live = c.LIVE_POLICY.read_bytes()
    results = {}
    with patch.object(t.template, "c", c):
        policy = root / "policy.json"
        policy.write_bytes(live)
        bind = bindings(root / "b")
        code, calls, method = run("upload", root, policy, bind, pf.write(root / "p", "u1"), root / "o")
        assert code == 0 and method["status"] == "PASS" and method["wrapper_success"], method
        assert calls == ["rasdial", "init", "open", "runner", "ssh_popen_injected", "close", "record-result"], calls
        results["upload"] = method["status"]
        after_upload = policy.read_bytes()

        code, calls, method = run("raw_launch", root, policy, bind, pf.write(root / "p", "l1"), root / "o")
        assert code == 0 and method["status"] == "LAUNCHED" and method["wrapper_success"], method
        assert calls == ["rasdial", "init", "open", "runner", "ssh_popen_injected", "close", "record-result"], calls
        row = c.read_policy(policy)[0][c.RAW_TASK]
        assert row["remote_occupancy"] == "LAUNCHED" and row["execution_forbidden"] is True
        approval = json.loads((root / "o" / c.RAW_TASK / "APPROVAL_V1.json").read_bytes())
        results["raw_launch"] = {"status": method["status"], "approval_expires_at": approval["expires_at"],
                                 "server_expires_at": approval["server_expires_at"], "quiet": approval[c.QUIET]}

        policy2 = root / "policy2.json"
        policy2.write_bytes(after_upload)
        bind2 = bindings(root / "c")
        code, calls, method = run("raw_launch", root, policy2, bind2, pf.write(root / "p", "l2"), root / "o2",
                                  transport_fails=True)
        row = c.read_policy(policy2)[0][c.RAW_TASK]
        assert code == 2 and method["status"] == "LAUNCH_UNKNOWN" and not method["wrapper_success"], method
        assert calls[-2:] == ["close", "record-result"] and calls.count("runner") == 1, calls
        assert row["remote_occupancy"] == "LAUNCH_UNKNOWN" and row["execution_forbidden"] is True, row
        results["transport_fails_after_open"] = {"status": row["status"], "occupancy": row["remote_occupancy"]}

        for label, raw in (("unknown", pf.stdout(extra=["3150000 1 3150000 S 00:10 python3 python3 waiter.py"])),
                           ("gpufull", pf.stdout(gpu="25000, 32607, 90"))):
            policy3 = root / ("policy_" + label + ".json")
            policy3.write_bytes(after_upload)
            before = policy3.read_bytes()
            code, calls, method = run("raw_launch", root, policy3, bindings(root / ("x" + label)),
                                      pf.write(root / "p", label, raw=raw), root / ("o_" + label))
            assert code == 2 and calls == [] and method["status"] == "STOPPED" and policy3.read_bytes() == before
            results["probe_refused_" + label] = method["stop"][:160]
    assert c.LIVE_POLICY.read_bytes() == live
    results.update(status="PASS_DRY_WALK", live_policy_sha256=digest(live), root=str(root))
    print(json.dumps(results, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
