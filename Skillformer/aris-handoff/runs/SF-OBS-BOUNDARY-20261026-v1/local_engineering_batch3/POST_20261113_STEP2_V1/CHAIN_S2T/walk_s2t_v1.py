# -*- coding: utf-8 -*-
"""Walk of the amendment v6.2 calibration continuation b2 to the SSH boundary (package 2d, PACKAGE2D_TIMELIMIT_DESIGN_V2.md
section 5 item 8; TEST ONLY; policy COPIES; local). Derived from walk_s2_v1 (chain s2): same steps and accounting on
chain s2t, on byte copies of the REAL calibration ledger ce286e9e and the real r1/e1 entries (FIXTURES_P2D restored
into this walk's folder; the authoritative ledger and entries are never touched). The b2 config lists ucal_out_1001
(with the time-limit extension record), ucal_out_1002 and ucal_out_1003 at 36,000 s with the v6.2 pin and entries_root;
W = 14,400 s gives the 124,380 s action window. The plan folder is already uploaded (the live policy's a4_s2u_plan row,
present in the copies); only the bundle upload, the launch and readback 1 are walked.

Predecessor text (walk_s2_v1):

Real: executor v15, gate v25 (child processes, the reviewed policy writer), runner v25 (in process, with an injected
SSH Popen), common v25 (task_config re-runs prepare_step2_v1 and compares bytes; check_bundle; ledger admission), the
attempt ledger, bindings_s2_v1 and prepare_step2_v1. Test-only inputs, all labelled TEST and disclosed: the policy
copies, a synthetic review and per-action user approvals (body-bound tokens), synthetic probes (the bytes of a real
241 probe that shows no process of ours), synthetic VPN and clock records (no server contact at all).
Steps (each its own executor invocation; the injected SSH call exits 255 with a connect timeout):
  U1 upload_plan, U2 upload_bundle on copy A: every pre-check passes, exactly one SSH call each, FAILED_NO_RETRY;
  L1 launch on copy B (copy A's entries replaced by TEST upload PASS rows for both uploads, disclosed): one SSH call,
     LAUNCH_UNKNOWN, every run's ledger launch registered before the call and still pending after it (a launch
     whose call was made is never withdrawn);
  R1 readback1 on copy B: one SSH call, READBACK_FAILED with failure phase transport_connect, the ledger records
     stage1_transport for every pending run (one attempt each, transport true, stage 1 empty).
Accounting per step: injected action SSH calls (must be 1), real probe calls (0: synthetic), real clock calls (0).
The evidence readback needs a released COMPLETE stage-1 readback, which only a real server reply provides; its path
is covered by chain1 (real remote v17 / accept_evidence_v1 / ledger) and is walked after the first real stage 1.
usage: python -I -B walk_s2t_v1.py <label>
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import secrets
import shutil
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v15t as ex  # noqa: E402
import bindings_s2_v1t as bind  # noqa: E402

c = ex.c
import prepare_step2_v1t as prep  # noqa: E402
import attempt_ledger_v1t as L  # noqa: E402
import e_roster_v1 as er  # noqa: E402
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402

FIX = c.STEP2 / "FIXTURES_P2"
EXCERPT = c.P1 / "SERVER_FIXTURES_S2" / "AMENDMENT_V6_ENTRY_EXCERPT_V2.md"
SOURCE_PROBE = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/s241p_p2c2"  # real; no process of ours
CONNECT = b"ssh: connect to host 10.4.42.241 port 22: Connection timed out\r\n"


def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": digest(Path(path).read_bytes())}


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical(value) if not isinstance(value, bytes) else value)
    return pin(path)


def make_config(w, work_root, fxp):
    import p2d_fixture_v1 as fx
    expiry = (now() + timedelta(hours=48)).replace(microsecond=0)
    config = {"schema": prep.CONFIG_SCHEMA, "purpose": prep.PURPOSE,
              "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                           "task": pin(FIX / "task_spec.json")},
              "work_root": work_root, "entry": "a4_s2u_ce286e9e_b2",
              "limits": {"seconds": 36000, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
              "expires_at": expiry.isoformat(),
              "poll_seconds": 60, "max_admissions": 5, "max_parallel": 1,
              "continuation": {"ledger_root": str(fxp["ledger"]),
                               "rows": ["ucal_out_1001", "ucal_out_1002", "ucal_out_1003"],
                               "rulings": {"ucal_out_1001": {"s2_k1_ucal_out_1001": fx.extension()}}},
              "excerpt": pin(EXCERPT), "v62": pin(fxp["v62"]), "entries_root": str(fxp["entries"])}
    return write(w / "config.json", config)


def review_and_approvals(w, b, actions, config_pin):
    files = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__), str(ex.GATE): c.sha(ex.GATE),
             str(ex.RUNNER): c.sha(ex.RUNNER), config_pin["path"]: config_pin["sha256"]}
    for action in actions:
        plan_name, request_name, _ = ex.ACTIONS[action]
        for name in (plan_name, request_name):
            files[str((b / name).resolve())] = c.sha(b / name)
    request_pin = write(w / "review" / "REQUEST_RECORD.json", {"files": files, "reviewer": "TEST WALK"})
    response = ("VERDICT: PASS\n\nTEST WALK synthetic review.\nREVIEWED_REQUEST_SHA256: %s\n" % request_pin["sha256"])
    response_pin = write(w / "review" / "RESPONSE_TEXT.md", response.encode("utf-8"))
    for action in actions:
        plan_name, request_name, _ = ex.ACTIONS[action]
        plan_pin = pin(b / plan_name)
        plan = json.loads((b / plan_name).read_bytes())
        body = ((b / request_name).read_text(encoding="utf-8")
                + "\nREVIEW_RESPONSE_SHA256: %s\nREVIEW_REQUEST_SHA256: %s\nplan %s\n"
                % (response_pin["sha256"], request_pin["sha256"], plan_pin["sha256"]))
        token = c.approval_token(body)
        asked = now() - timedelta(minutes=5)
        write(b / ("USER_APPROVAL_%s.json" % action.upper()), {
            "schema": c.USER_APPROVAL_SCHEMA, "entry": plan["entry"], "action": plan["action"],
            "plan_sha256": plan_pin["sha256"], "request_verbatim": body + c.APPROVAL_MARKER + "请回复：" + token,
            "user_reply_verbatim": token, "requested_at_utc": asked.isoformat(),
            "replied_at_utc": (asked + timedelta(minutes=1)).isoformat(), "review_response": response_pin,
            "review_request": request_pin, "reviewer": "TEST WALK (synthetic)"})
    return response_pin


def synthetic_inputs(w, tag):
    label = "TEST_%s_%s" % (tag, secrets.token_hex(3))
    probe = w / "probes" / label
    stdout = (SOURCE_PROBE / "stdout.txt").read_bytes()
    write(probe / "stdout.txt", stdout)
    write(probe / "PROBE.json", {"label": label, "outcome": "COMPLETED", "exit_code": 0, "read_only": True,
                                 "connections": 1, "retry": False,
                                 "argv": [str(x) for x in ex.probe_tool.transport.ssh_argv(ex.probe_tool.REMOTE)],
                                 "stdout_sha256": digest(stdout), "finished_at_utc": now().isoformat(),
                                 "note": "TEST WALK synthetic probe (bytes of the real s241p_p2c2)"})
    write(probe / "INSPECTION.json", {"probe_label": label, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
                                      "inspected_by": "Claude Opus 5.5 (TEST WALK)"})
    vpn_tool = ex.vpn_tool
    vpn = w / "vpn" / label
    begin = now().replace(microsecond=0)
    text = "已连接\nNEWSLAB442\n命令已成功完成。\n"
    raw = text.encode("utf-8")
    observed = vpn_tool.observed_from(begin.isoformat())
    write(vpn / "BEGIN.json", {"schema": vpn_tool.BEGIN_SCHEMA, "label": label, "begin_at_utc": begin.isoformat()})
    write(vpn / "stdout.txt", raw)
    write(vpn / "METHOD_RECORD.json", {
        "schema": vpn_tool.RECORD_SCHEMA, "label": label, "begin_at_utc": begin.isoformat(), "observed_at_utc": observed,
        "finish_at_utc": (begin + timedelta(seconds=2)).isoformat(), "argv": ["rasdial"], "separate_call": True,
        "escalated_call": sorted(vpn_tool.ESCALATED_CALLS)[0], "exit_code": 0, "newslab442_present": True,
        "vpn_check_pass": True, "reconnect_attempted": False, "credentials_entered": False,
        "server_connection_attempted": False, "method_document_sha256": c.VPN_METHOD_SHA,
        "stdout_sha256": digest(raw), "stdout": text, "note": "TEST WALK synthetic"})
    write(vpn / "VPN_EVIDENCE_V1.json", {"argv": ["rasdial"], "exit_code": 0, "method_sha256": c.VPN_METHOD_SHA,
                                         "require_escalated": True, "stdout": text, "observed_at_utc": observed})
    import clock241_v1 as clock
    measure = clock.load(clock.MEASURE, "_clock_measure_v2", clock.PINNED_MEASURE_SHA)
    transport = clock.load(clock.TRANSPORT, "_site241_transport", clock.transport_sha())
    t = now()
    measurement = {"schema": measure.SCHEMA, "contract_id": c.CONTRACT, "local_before_utc": t.isoformat(),
                   "measured_at_utc": (t + timedelta(seconds=0.5)).isoformat(), "round_trip_seconds": 1.0,
                   "server_clock_offset_seconds": 0, "server_output": "TEST WALK synthetic"}
    m_raw = canonical(measurement)
    folder = w / "clocks" / label
    write(folder / "clock_measurement.json", m_raw)
    write(folder / "CLOCK_RECORD.json", {
        "schema": clock.SCHEMA, "label": label, "argv": [str(x) for x in transport.ssh_argv(measure.REMOTE_COMMAND)],
        "tool_sha256": c.sha(clock.__file__), "measure_sha256": clock.PINNED_MEASURE_SHA,
        "transport_sha256": clock.transport_sha(), "host": transport.HOST, "measurement_sha256": digest(m_raw),
        "note": "TEST WALK synthetic"})
    return label


def step(w, b, policy, action, tag, review):
    label = synthetic_inputs(w, tag)
    calls = []

    def popen(argv, **kwargs):
        calls.append([str(a) for a in argv])
        return subprocess.Popen([sys.executable, "-I", "-c",
                                 "import sys; sys.stdin.buffer.read(); sys.stderr.buffer.write(%r); sys.exit(255)"
                                 % CONNECT], **kwargs)

    def process(argv, capture_output=True, timeout=None, shell=False):
        args = [str(a) for a in argv]
        if str(ex.RUNNER) in args:
            import a4_action_runner_v25t as runner
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = runner.main(args[args.index(str(ex.RUNNER)) + 1:], popen=popen)
            return subprocess.CompletedProcess(argv, code, out.getvalue().encode(), err.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)

    code = ex.main(action, str(review["path"]), label, label, label, policy_path=policy, process=process,
                   out_root=w / "EXECUTION", bindings=b, probe_root=w / "probes", vpn_root=w / "vpn",
                   clock_root=w / "clocks", ledger_root=w / "fx" / "ledger", entries_root=w / "fx" / "entries")
    entry = json.loads(Path(b / ex.ACTIONS[action][0]).read_bytes())["entry"]
    row = c.read_policy(policy)[0].get(entry, {})
    return {"executor_exit": code, "injected_ssh_calls": len(calls), "real_probe_calls": 0, "real_clock_calls": 0,
            "status": row.get("status"), "occupancy": row.get("remote_occupancy")}


def ledger_view(w, b):
    launch = json.loads((b / "LAUNCH_FINAL.json").read_bytes())
    spec, requests, _ = c.task_config(launch)
    led = c.ledger_for(spec, requests, w / "fx" / "ledger")
    rulings = c.plan_rulings(launch)
    out = {}
    for run in spec["runs"]:
        history, pending, n = led.state(c.calibration_row(run["run_id"]), rulings.get(run["run_id"]))
        last = history["attempts"][-1] if history["attempts"] else None
        out[run["run_id"]] = {"pending": None if pending is None else pending["attempt_id"], "versions": n + 1,
                              "attempts": len(history["attempts"]),
                              "last": None if last is None else {"transport_failed": last["transport_failed"],
                                                                 "stage1": last["stage1"]}}
    return out


def main(label):
    import p2d_fixture_v1 as fx
    w = HERE / "test-evidence" / ("ws2t_" + label)
    w.mkdir(parents=True)
    fxp = fx.restore(w / "fx")
    config_pin = make_config(w, c.WORK, fxp)
    b = w / "bindings"
    bind.batch(config_pin["path"], 14400, b)
    actions = ["upload_bundle", "launch", "readback1"]
    review = review_and_approvals(w, b, actions, config_pin)
    policy_a = w / "policy_a.json"
    shutil.copyfile(c.LIVE_POLICY, policy_a)
    result = {"action_seconds": json.loads((b / "LAUNCH_FINAL.json").read_bytes())["limits"]["action_seconds"],
              "ledger_before": ledger_view(w, b)}
    result["U2_upload_bundle"] = step(w, b, policy_a, "upload_bundle", "U2", review)
    launch = json.loads((b / "LAUNCH_FINAL.json").read_bytes())
    policy = json.loads(policy_a.read_bytes())
    for link in (launch["payload"]["bundle"],):  # TEST row, disclosed (the plan folder row is the live one)
        policy[link["entry"]] = {"status": "PASS", "completed_action": "upload", "remote_root": link["root"],
                                 "file_sha256": c.file_shas(link["files"]), "execution_forbidden": True,
                                 "note": "TEST WALK seeded upload PASS (the real upload comes first)"}
    policy_b = w / "policy_b.json"
    policy_b.write_bytes((json.dumps(policy, indent=2, ensure_ascii=False) + chr(10)).encode("utf-8"))  # as walk241
    result["L1_launch"] = step(w, b, policy_b, "launch", "L1", review)
    result["ledger_after_launch"] = ledger_view(w, b)
    result["R1_readback1"] = step(w, b, policy_b, "readback1", "R1", review)
    result["ledger_after_readback"] = ledger_view(w, b)
    write(w / "WALK_RESULT.json", result)
    print(json.dumps(result, indent=1, ensure_ascii=False)[:6000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
