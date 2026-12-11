# -*- coding: utf-8 -*-
"""Integrated walk of the rerun chain on 241 (site profile RERUN_V1_241; derived from walk_rerun_v3 by
derive_site241_v1.py): the probe, the clock measurement (clock241_v1), the VPN check and the monitor calls are real,
taken on 241 right before each executor call; the window lists CL125 with the user's reply record.

v3 notes follow. Integrated walk of the rerun chain with real server outputs (test only; policy COPY; code review rounds 1-2).

v3 (round 2): `_r1` uses the design's window-end route (no monitor): the test launch record says the launch started
21 h before preparation, beyond its approved action window; `_r2` and `_r3` each follow a REAL read-only monitor call
(monitor_rerun_v1, through its own authorization and cadence checks, 30 min apart) of the test task; the approval
request is finalized after the synthetic review (body-bound token); the window reply uses the required format; the
check adds a contradictory not-started attestation through wire acceptance.

One identity, NEXT_ATTEMPT(qout1003, 3) = `a4_dr_qout1003_k3`, goes through the real executor v14, gate v24 (child
processes), runner v24, accept v15, classifier and amended_state for three readbacks:
  r1 -> UNRESOLVED (task root absent), r2 -> RUNNING_BY_READBACK, r3 -> COMPLETE (terminal, NOT_STARTED_DEADLINE),
with occupancy retained after r1 and r2 and released by r3, which also recovers the launch SHA (lost ack).
Only the SSH hop is replaced: the injected Popen runs a stand-in that saves the exact stdin payload and the remote
command into RERUN_V1/SERVER_FIXTURES/PLAN.json and waits for the reply; server_replay_rerun_v1.py (suite
`drreplay`) runs that payload unchanged on the server and the reply is the fetched stdout/stderr/exit code.
Test-only inputs (all under test-evidence/walk3_<label>/, labelled TEST, disclosed):
- the policy copy: the original readback READBACK_PASS/COMPLETE and the original task RELEASED (the real readback
  has not happened yet); reservations a4_dr_qout1003 and _k2 as locked no-SSH entries; the bundle entry PASS;
- the launch is registered directly as LAUNCH_UNKNOWN (acknowledgement lost) with a synthetic launch record; its
  payload is built by the real runner (config_for/payload_for/command) from the real preparer's plan whose run
  authorization expires 1 h after preparation, so the server guard stops before any admission, GPU use or
  training (a launch through the executor would need >= 20 h of authorization and could start training);
- synthetic probe (prr_1215 without our processes), clock, review, approval (with the token reply) and window
  confirmation; the VPN check and the two monitor calls are real.
usage: python -I -B walk_rerun_v3.py prepare <label>
       python -I -B walk_rerun_v3.py run <label> <i> <vpn_label>        (i = 1, 2, 3; waits for the reply)
       python -I -B walk_rerun_v3.py reply <label> <i> <server_test_label>
       python -I -B walk_rerun_v3.py check <label>
"""
from __future__ import annotations

import base64
import contextlib
import hashlib
import io
import json
import secrets
import subprocess
import sys
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v14 as ex  # noqa: E402
import prepare_rerun_v1 as prep  # noqa: E402

c, coexist = ex.c, ex.coexist
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402

RUN, K = "qout1003", 3
ENTRY = "a4_dr_qout1003_k3"
FIXTURE = HERE / "SERVER_FIXTURES" / "PLAN.json"
SOURCE_PROBE = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/prr_1215"
SERVER_TESTS = HERE.parent / "SERVER_TESTS"
STUB = r'''
import base64, hashlib, json, os, sys, time
template, payload_path, fixture, reply_path = sys.argv[1:5]
raw = sys.stdin.buffer.read()
open(payload_path, "wb").write(raw)
t = json.load(open(template, encoding="utf-8"))
t["steps"].append({"name": t.pop("readback_name"), "command": t.pop("readback_command"),
                   "payload_b64": base64.b64encode(raw).decode("ascii"), "payload_sha256": hashlib.sha256(raw).hexdigest()})
open(fixture, "w", encoding="utf-8").write(json.dumps(t))
deadline = time.time() + 1700
while time.time() < deadline and not os.path.exists(reply_path):
    time.sleep(2)
if not os.path.exists(reply_path):
    sys.stderr.write("TEST WALK: no server reply in time\n")
    sys.exit(255)
reply = json.load(open(reply_path, encoding="utf-8"))
sys.stdout.buffer.write(open(reply["stdout_file"], "rb").read())
sys.stdout.flush()
sys.stderr.buffer.write(open(reply["stderr_file"], "rb").read())
sys.stderr.flush()
sys.exit(reply["exit"])
'''


def folder(label):
    return HERE / "test-evidence" / ("w241_" + label)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value if isinstance(value, bytes) else canonical(value))
    return {"path": str(path.resolve()), "sha256": digest(path.read_bytes())}


def save_policy(w, policy):
    (w / "policy.json").write_bytes((json.dumps(policy, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


def prepare(label):
    import a4_action_runner_v24 as runner
    w = folder(label)
    w.mkdir(parents=True, exist_ok=False)
    policy, _ = c.read_policy(c.LIVE_POLICY)
    policy[c.ORIGINAL_READBACK] = {"status": "READBACK_PASS", "completed_action": "task-readback",
                                   "execution_forbidden": True, "readback_result": {"outcome": "COMPLETE"},
                                   "TEST_WALK_SYNTHETIC": True}
    policy[c.ORIGINAL_TASK] = dict(policy[c.ORIGINAL_TASK], remote_occupancy="RELEASED")
    for k in (1, 2):
        policy[c.rerun_identity(RUN, k, c.WORK)["entry"]] = {"status": "LOCKED_NOT_STARTED", "attempts_started": 0,
                                                             "execution_forbidden": True, "TEST_WALK_SYNTHETIC": True}
    save_policy(w, policy)
    state = {"outcome": "NEXT_ATTEMPT", "run_id": RUN, "k": K, "view_sha256": c.ledger_view_sha(policy),
             "note": "TEST WALK synthetic amended_state output"}
    write(w / "state.json", state)
    auth = (now() + timedelta(hours=1)).replace(microsecond=0)  # TEST: the server guard must stop (needs T + 660 s)
    prep.main([str(w / "state.json"), "4", auth.isoformat(), "--out=" + str(w / "bindings")])
    b = w / "bindings"
    launch_pin = {"path": str((b / "LAUNCH_FINAL.json").resolve()), "sha256": c.sha(b / "LAUNCH_FINAL.json")}
    launch = c.load_plan(launch_pin)
    bundle = launch["payload"]["bundle"]
    policy[c.BUNDLE] = {"status": "PASS", "completed_action": "upload", "remote_root": bundle["root"],
                        "file_sha256": c.file_shas(bundle["files"]), "execution_forbidden": True,
                        "TEST_WALK_SYNTHETIC": True}
    marker = ENTRY + ":1:" + secrets.token_hex(16)
    record = b / "A4_ACTIONS" / ENTRY / "ATTEMPT1"
    t = (now() - timedelta(hours=21)).isoformat()  # TEST: beyond the launch window, so _r1 may go without a monitor
    summary = write(record / "SUMMARY.json", {
        "schema": c.SUMMARY_SCHEMA, "entry": ENTRY, "plan_sha256": launch_pin["sha256"],
        "runner_sha256": c.sha(runner.__file__), "marker": marker, "status": "LAUNCH_UNKNOWN", "ssh_exit": None,
        "error": "TEST WALK: acknowledgement treated as lost; the payload is replayed by server_replay_rerun_v1",
        "verified": {}, "stdout_sha256": None, "local_started_at": t, "local_finished_at": t,
        "server_started_at": None, "server_finished_at": None, "transport_errors": None,
        "streams": {n: {"captured": False, "bytes": None, "sha256": None} for n in ("stdout", "stderr")},
        "hold_released": False, "TEST_WALK_SYNTHETIC": True})
    policy[ENTRY] = {
        "schema": c.ENTRY_SCHEMA, "entry": ENTRY, "plan": launch_pin,
        "request": {"path": str((b / "LAUNCH_REQUEST.md").resolve()), "sha256": c.sha(b / "LAUNCH_REQUEST.md")},
        "chain_sha256": launch["chain_sha256"], "status": "LAUNCH_UNKNOWN", "attempts_started": 1,
        "remote_root": launch["remote_root"], "execution_forbidden": True, "active_action": None,
        "active_approval": None, "planned_action": "task-launch", **{k: False for k in c.ALL_AUTH},
        "task_marker": marker, "remote_occupancy": "LAUNCH_UNKNOWN", "result_summary_sha256": summary["sha256"],
        "completed_action": "task-launch", "hold_released_by_gate": False, "TEST_WALK_SYNTHETIC": True}
    save_policy(w, policy)
    cutoff = now() + timedelta(days=2)
    script = runner.payload_for(launch, runner.config_for(launch, launch_pin["sha256"], cutoff, launch, marker))
    write(w / "payloads" / "LAUNCH_payload.bin", script)
    write(w / "payloads" / "LAUNCH_command.txt", runner.command(launch).encode("utf-8"))
    cl125 = "task_CL125_formal_s20261007"
    reply_raw = (c.B3 / "POST_20261110_SITE241_V1" / "CL125_COEXISTENCE_USER_REPLY_V1.md").read_bytes()
    write(b / ("COEXISTENCE_%s_REPLY.md" % cl125), reply_raw)
    write(b / ("COEXISTENCE_%s_DECISION.json" % cl125), {
        "schema": coexist.RECORD_SCHEMA, "job_key": cl125, "other_mainline_reply_sha256": coexist.sha(reply_raw),
        "decided_by": "the user, answering for the other mainline (verbatim in the reply record)",
        "authorizes": "processes of job task_CL125_formal_s20261007 running and holding GPU memory on 241 (GPU1)"})
    window = {"schema": coexist.WINDOW_SCHEMA, "question_verbatim": coexist.window_question([cl125]),
              "user_answer_verbatim": "168小时", "minutes": 7 * 24 * 60,
              "window_start_utc": (now() - timedelta(minutes=1)).isoformat(), "listed_gpu_jobs": [cl125]}
    write(b / ex.WINDOW_FILE, window)
    records = ex.coexistence_records(window, b)
    required = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__),
                str((b / ex.WINDOW_FILE).resolve()): c.sha(b / ex.WINDOW_FILE),
                **{str(p.resolve()): c.sha(p) for p in (ex.GATE, ex.RUNNER)},
                **{item[k]["path"]: item[k]["sha256"] for item in records.values() for k in ("decision", "reply")}}
    for name in ("LAUNCH", "READBACK_R1", "READBACK_R2", "READBACK_R3"):
        for suffix in ("_FINAL.json", "_REQUEST.md"):
            p = (b / (name + suffix)).resolve()
            required[str(p)] = c.sha(p)
    manifest = json.loads((b / "MANIFEST.json").read_bytes())
    required[str((b / "MANIFEST.json").resolve())] = c.sha(b / "MANIFEST.json")
    required[manifest["amended_state"]["path"]] = manifest["amended_state"]["sha256"]
    review = w / "review"
    write(review / "REQUEST_RECORD.json", {"files": required, "note": "TEST WALK synthetic review"})
    review_pin = write(review / "RESPONSE_TEXT.md", b"VERDICT: PASS\n\nREVIEWED_REQUEST_SHA256: "  # round 3 item 3
                       + c.sha(review / "REQUEST_RECORD.json").encode() + b"\n\nTEST WALK synthetic review (not a real review).\n")
    request_pin = {"path": str((review / "REQUEST_RECORD.json").resolve()), "sha256": c.sha(review / "REQUEST_RECORD.json")}
    prep.finalize(b, review)
    text = (b / "APPROVAL_REQUEST_TEXT.md").read_text(encoding="utf-8")
    shas = {k: c.sha(b / f) for k, f in (("launch", "LAUNCH_FINAL.json"), ("readback1", "READBACK_R1_FINAL.json"),
                                         ("readback2", "READBACK_R2_FINAL.json"), ("readback3", "READBACK_R3_FINAL.json"))}
    manifest_sha = c.sha(b / "MANIFEST.json")
    asked = now() - timedelta(minutes=2)
    write(b / ex.RERUN_APPROVAL, {
        "schema": c.RERUN_APPROVAL_SCHEMA, "run_id": RUN, "k": K, "manifest_sha256": manifest_sha,
        "plan_sha256": shas, "request_verbatim": text,
        "user_reply_verbatim": c.approval_token(c.approval_body(text)), "requested_at_utc": asked.isoformat(),
        "replied_at_utc": (asked + timedelta(seconds=30)).isoformat(), "review_response": review_pin,
        "review_request": request_pin,
        "reviewer": "TEST WALK synthetic"})
    print(json.dumps({"walk": str(w), "plans": shas, "marker": marker, "auth_expires_at": auth.isoformat(),
                      "launch_payload_sha256": digest(script)}, indent=1))


def synthetic_probe(w, label):
    target = w / "probes" / label
    target.mkdir(parents=True)
    lines = (SOURCE_PROBE / "stdout.txt").read_text(encoding="utf-8").splitlines()
    kept = [line for line in lines if "skillformer_obs_boundary_v1" not in line and " sleep 120" not in line]
    stdout = ("\n".join(kept) + "\n").encode("utf-8")
    (target / "stdout.txt").write_bytes(stdout)
    write(target / "PROBE.json", {"label": label, "outcome": "COMPLETED", "exit_code": 0, "read_only": True,
                                  "connections": 1, "retry": False,
                                  "argv": [str(x) for x in ex.probe_tool.transport.ssh_argv(ex.probe_tool.REMOTE)],
                                  "stdout_sha256": digest(stdout), "finished_at_utc": now().isoformat(),
                                  "note": "TEST WALK synthetic probe from prr_1215 without our processes"})
    write(target / "INSPECTION.json", {"probe_label": label, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
                                       "inspected_by": "Claude Opus 5.5 (TEST WALK)"})
    return target.parent


def synthetic_clock(w, label):
    root = w / "clocks"
    attempt = root / label / "CLOCK_MEASURE_ATTEMPT1"
    t = now()
    measurement = {"contract_id": c.CONTRACT, "local_before_utc": t.isoformat(),
                   "measured_at_utc": (t + timedelta(seconds=0.5)).isoformat(), "round_trip_seconds": 1.0,
                   "schema": "skillformer_server_clock_offset_measurement_v1", "server_clock_offset_seconds": -161,
                   "server_output": "TEST"}
    write(attempt / "clock_measurement.json", measurement)
    summary = write(attempt / "SUMMARY.json", {"status": "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE", "result": measurement})
    policy = json.loads((w / "policy.json").read_bytes())
    policy[label] = {"schema": "skillformer_reusable_clock_measurement_action_v1", "bound_entry_name": label,
                     "bound_record_root": str((root / label).resolve()), "status": "RESULT_PASS_RECORDED",
                     "result_status": "PASS", "execution_forbidden": True, "attempts_started": 1,
                     "result_history": [{"result_status": "PASS", "summary_sha256": summary["sha256"]}]}
    save_policy(w, policy)
    return root


def synthetic_monitor(w, label):
    identity = c.task_entry_identity(ENTRY)
    target = w / "monitors" / ENTRY / label
    stdout = b'{"status": "RUNNING", "note": "TEST WALK synthetic monitor output"}\n{"runs": {}}\n'
    write(target / "stdout.txt", stdout)
    write(target / "MONITOR.json", {
        "schema": c.MONITOR_SCHEMA, "label": label, "task_entry": ENTRY,
        "remote_command": "/usr/bin/timeout -k 5 60 /bin/cat %s/state.json %s/batch/batch_state.json"
                          % (identity["task_root"], identity["task_root"]),
        "argv": ["TEST WALK synthetic"], "read_only": True, "connections": 1, "retry": False, "outcome": "COMPLETED",
        "exit_code": 0, "error": None, "stdout_truncated": False, "started_at_utc": now().isoformat(),
        "finished_at_utc": now().isoformat(), "stdout_bytes": len(stdout), "stdout_sha256": digest(stdout)})
    return w / "monitors"


def walk_transport():
    """The walk's own monitor transport (code review round 4, item 2: the chain's monitor refuses the real transport
    with any policy or ledger override). It runs one call only when the argv is exactly the monitor call of the walk's
    own test task and the live policy holds no entry of that name; then it starts the process."""
    expected = [str(a) for a in c.monitor_argv(c.task_entry_identity(ENTRY))]
    live, _ = c.read_policy(c.LIVE_POLICY)
    c.require(ENTRY not in live, "walk transport: the live policy holds the walk's entry")

    def popen(argv, **kwargs):
        c.require([str(a) for a in argv] == expected, "walk transport: only the walk's own test task")
        return subprocess.Popen(argv, **kwargs)
    return popen


def run(label, i, vpn_label, probe_label, clock_label):
    i = int(i)
    w = folder(label)
    tag = "R%d" % i
    payloads = w / "payloads"
    probe_root, clock_root = ex.PROBES, ex.CLOCKS  # real 241 probe and clock records
    monitor_root = w / "monitors"
    monitor_label = None
    if i >= 2:  # a REAL monitor call through monitor_rerun_v1's own checks (approval, active target, cadence)
        import monitor_rerun_v1 as monitor
        monitor_label = "MON_R%d" % i
        if not (monitor_root / ENTRY / monitor_label).is_dir():  # 241 walk: an executor attempt refused before gate
            # init (for example by its probe check) is repeated with the same completed monitor call (30 min cadence)
            code = monitor.test_main(w / "bindings", monitor_label, policy_path=w / "policy.json", root=monitor_root,
                                     popen=walk_transport())
            c.require(code == 0, "monitor call did not complete")
    launch = json.loads((w / "bindings" / "LAUNCH_FINAL.json").read_bytes())
    policy = json.loads((w / "policy.json").read_bytes())

    def popen(argv, **kwargs):
        argv = [str(a) for a in argv]
        (payloads / (tag + "_argv.json")).write_text(json.dumps(argv))
        template = {"phase": "p%d" % i, "task_root": launch["remote_root"], "bundle_root": launch["payload"]["bundle"]["root"],
                    "marker": policy[ENTRY]["task_marker"], "bundle_files": c.file_shas(launch["payload"]["bundle"]["files"]),
                    "steps": [], "readback_name": "r%d" % i, "readback_command": argv[-1]}
        if i == 1:
            script = (payloads / "LAUNCH_payload.bin").read_bytes()
            template["steps"].append({"name": "launch", "command": (payloads / "LAUNCH_command.txt").read_text(encoding="utf-8"),
                                      "payload_b64": base64.b64encode(script).decode("ascii"),
                                      "payload_sha256": hashlib.sha256(script).hexdigest()})
        (payloads / (tag + "_template.json")).write_text(json.dumps(template), encoding="utf-8")
        return subprocess.Popen([sys.executable, "-I", "-c", STUB, str(payloads / (tag + "_template.json")),
                                 str(payloads / (tag + "_payload.bin")), str(FIXTURE),
                                 str(payloads / (tag + "_reply.json"))], **kwargs)

    def process(argv, capture_output=True, timeout=None, shell=False):
        if str(ex.RUNNER) in [str(a) for a in argv]:
            import a4_action_runner_v24 as runner
            args = [str(a) for a in argv][[str(a) for a in argv].index(str(ex.RUNNER)) + 1:]
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = runner.main(args, popen=popen)
            return subprocess.CompletedProcess(argv, code, out.getvalue().encode(), err.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)

    review = w / "review" / "RESPONSE_TEXT.md"
    code = ex.main("readback%d" % i, str(review), probe_label, vpn_label, clock_label,
                   policy_path=w / "policy.json", process=process, out_root=w / "EXECUTION", bindings=w / "bindings",
                   probe_root=probe_root, vpn_root=ex.VPNS, clock_root=clock_root, monitor_label=monitor_label,
                   monitor_root=monitor_root)
    print("executor exit", code)
    summary(label)


def reply(label, i, server_label):
    w = folder(label)
    fetched = SERVER_TESTS / server_label / "FETCHED"
    name = "r%s" % i
    exit_row = json.loads((fetched / (name + "_exit.json")).read_bytes())
    (w / "payloads" / ("R%s_reply.json" % i)).write_text(json.dumps({
        "stdout_file": str(fetched / (name + "_stdout.bin")), "stderr_file": str(fetched / (name + "_stderr.bin")),
        "exit": exit_row["exit"], "server_test": server_label}), encoding="utf-8")
    print("reply written", exit_row)


def summary(label):
    w = folder(label)
    policy = json.loads((w / "policy.json").read_bytes())
    view = {k: {f: v.get(f) for f in ("status", "remote_occupancy", "completed_action", "readback_result",
                                       "terminal_by_readback", "launch_result")}
            for k, v in policy.items() if k.startswith(ENTRY)}
    print(json.dumps(view, indent=1, ensure_ascii=False)[:6000])


def check(label):
    """After r3: the real classifier and amended_state on the copy, then tamper cases."""
    import a4_detached_accept_v15 as accept
    import a4_action_runner_v24 as runner
    import amended_state_v1 as amended
    import classify_attempt_v1 as classify
    w = folder(label)
    policy_path = w / "policy.json"
    record_root = w / "bindings" / "A4_ACTIONS"
    out = {}
    report = classify.classify(policy_path, ENTRY + "_r3")
    out["classification"] = {k: {"class": v["class"], "reasons": v["reasons"]} for k, v in report["runs"].items()}
    real = classify.classify

    def original_or_real(path, entry):
        if entry == c.ORIGINAL_READBACK:  # TEST: the original batch is not read back yet
            classes = {"lraw1001": "DEFINITE_FAIL", RUN: "一"}
            return {"readback_summary_sha256": "0" * 64,
                    "runs": {r: {"class": classes.get(r, "PASS"), "report_user": []} for r in c.LQ_RUN_IDS}}
        return real(path, entry)
    with patch.object(amended.classify, "classify", original_or_real):
        state = amended.decide(policy_path, record_root)
    out["amended_state"] = {k: state.get(k) for k in ("outcome", "reason", "run_id", "k", "entry", "readback_index")}
    out["amended_qout1003"] = state["runs"].get(RUN)
    policy = json.loads(policy_path.read_bytes())
    target = policy[ENTRY]
    out["target"] = {k: target.get(k) for k in ("remote_occupancy", "launch_result")}
    out["terminal_by_readback"] = {k: (target.get("terminal_by_readback") or {}).get(k)
                                   for k in ("readback_entry", "summary_sha256", "outcome")}
    # tamper 1: an extra local file under RETURNED/ of r3
    rec = record_root / (ENTRY + "_r3") / "ATTEMPT1" / "RETURNED"
    extra = rec / RUN / "gradient_norm_rescaled.jsonl"
    present = extra.exists()
    if not present:
        extra.parent.mkdir(parents=True, exist_ok=True)
        extra.write_bytes(b'{"update": 5}\n')
        try:
            classify.classify(policy_path, ENTRY + "_r3")
            out["tamper_extra_file"] = "ACCEPTED (unexpected)"
        except ValueError as exc:
            out["tamper_extra_file"] = "refused: " + str(exc)[:100]
        finally:
            extra.unlink()
    # tamper 2: the target's terminal registration names another summary
    copy = dict(policy, **{ENTRY: dict(target, terminal_by_readback=dict(target["terminal_by_readback"],
                                                                          summary_sha256="0" * 64))})
    tampered = w / "policy_tampered_terminal.json"
    tampered.write_bytes((json.dumps(copy, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    try:
        classify.classify(tampered, ENTRY + "_r3")
        out["tamper_terminal_registration"] = "ACCEPTED (unexpected)"
    except ValueError as exc:
        out["tamper_terminal_registration"] = "refused: " + str(exc)[:100]
    # tamper 5 (round 2 item 8): a contradictory not-started attestation, made self-consistent, through acceptance
    bad = json.loads((record_root / (ENTRY + "_r3") / "ATTEMPT1" / "stdout.bin").read_bytes())
    bad["terminal"]["task"]["details"]["runs"][RUN]["training_dir_present"] = True
    bad["terminal_sha256"] = digest(canonical(bad["terminal"]))
    bad["state"]["result_sha256"] = bad["terminal_sha256"]
    bad["state_sha256"] = digest(canonical(bad["state"]))
    try:
        runner.validate(canonical(bad), c.load_plan(policy[ENTRY + "_r3"]["plan"]), policy[ENTRY + "_r3"]["plan"]["sha256"],
                        c.load_plan(target["plan"]), target["task_marker"], 0,
                        launch_sha=(target.get("launch_result") or {}).get("launch_sha256"))
        out["tamper_attestation"] = "ACCEPTED (unexpected)"
    except (ValueError, KeyError, TypeError) as exc:
        out["tamper_attestation"] = "refused: " + str(exc)[:100]
    # tamper 3/4: receipt GPU cap and bundle root substituted, receipt SHA recomputed (item 10)
    r3 = c.load_plan(policy[ENTRY + "_r3"]["plan"])
    launch_plan = c.load_plan(target["plan"])
    value = json.loads((record_root / (ENTRY + "_r3") / "ATTEMPT1" / "stdout.bin").read_bytes())
    ident = runner.target_identity(r3, launch_plan, policy[ENTRY + "_r3"]["plan"]["sha256"], target["task_marker"])
    accept.detached_terminal(json.loads(json.dumps(value)), ident, launch_plan)
    out["receipt_valid"] = "accepted"
    for name, field, new in (("gpu_cap", "gpu_memory_cap_mib", value["launch"]["gpu_memory_cap_mib"] + 1),
                             ("bundle_root", "bundle_root", c.WORK + "/a4_diagb_bundle_1109")):
        bad = json.loads(json.dumps(value))
        bad["launch"][field] = new
        bad["launch_sha256"] = digest(canonical(bad["launch"]))
        try:
            accept.detached_terminal(bad, ident, launch_plan)
            out["tamper_receipt_" + name] = "ACCEPTED (unexpected)"
        except ValueError as exc:
            out["tamper_receipt_" + name] = "refused: " + str(exc)[:100]
    write(w / "CHECK.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    mode = sys.argv[1]
    {"prepare": lambda: prepare(sys.argv[2]), "run": lambda: run(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]),
     "reply": lambda: reply(sys.argv[2], sys.argv[3], sys.argv[4]), "check": lambda: check(sys.argv[2]),
     "summary": lambda: summary(sys.argv[2])}[mode]()
