# -*- coding: utf-8 -*-
"""walk_s2ec_v1 (package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 4 tests 5 and 6; derived from
walk_s2_v2 by P2E_BUILD_PARTS/derive_walk_s2ec_v1.py). Changes: chain s2ec (executor v16c, gate/runner v26c,
bindings_s2_v2c, prepare_step2_v2c); TEST U sources with U = 38,400; the Q1 batch at exactly 36,000 s with the confirmed
v6.3 text pinned and a run authorization expiry covering the 36,000 s window; new section W5 (approval windows): Q2b
launch plans of 21 rows, 16 rows and the split halves 10 + 11 (TEST Q-b lock, Q1c and E-det settled in a TEST
ledger; DECLARED PATCH: prepare's E-det report) checked by the REAL common v26c validate_approval with an approval
assembled as executor v16c does (TEST probe, VPN and clock records), immediately and with the user's reply two days old.

Predecessor text follows.

Walk of the real batch-E entry to the SSH boundary (package 2b, design V3 section 9 test 9; TEST ONLY; policy
COPIES; local). Derived from walk_s2_v1 (chain s2): same steps and accounting on chain s2e. Extra TEST seed: in the
policy copy the live calibration batch's active occupancy is marked RELEASED (an action refuses while another
occupancy is active; walk w1 showed that refusal).

Real: executor v16, gate v26 (child processes, the reviewed policy writer), runner v26 (in process, with an injected
SSH Popen), common v26 (task_config re-runs prepare_step2_v2 from the frozen snapshot and compares bytes; check_bundle;
ledger admission), attempt_ledger_v2, make_e_plan_v1, bindings_s2_v2 and prepare_step2_v2, on a Q1 batch (six runs,
max_parallel 1). Extra test-only input (labelled, disclosed): a synthetic compute_u_v4-shaped U output and user
confirmation, consistent with amendment v6.1 item 5 and naming the frozen compute_u_v4 SHA (as test_p2b_prepare_v1). Test-only inputs, all labelled TEST and disclosed: the policy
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
usage: python -I -B walk_s2_v2.py <label>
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
import execute_delegated_action_v16c as ex  # noqa: E402
import bindings_s2_v2c as bind  # noqa: E402

c = ex.c
import prepare_step2_v2c as prep  # noqa: E402
import math  # noqa: E402
import make_e_plan_v1 as mk  # noqa: E402
import u_approval_check_v2 as uac  # noqa: E402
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


def make_plan(w, work_root):
    """TEST synthetic U sources (U = 19,200) -> make_e_plan_v1 -> the v3 plan; returns (plan folder, local U pins)."""
    per_seed = {h: {s: {"m_H": 2.0, "m_2H": 1.9, "g": (2.0 - 1.9) / 2.0} for s in uac.SEEDS} for h in uac.HEADS}
    _, G, status, U = uac.recompute(per_seed)
    excerpt_raw = EXCERPT.read_bytes()
    u_raw = canonical({"schema": uac.SCHEMA_V4, "status": status, "selected_candidate": "Q", "U": U,
                       "U_max": uac.U_MAX, "rule": uac.RULE, "per_seed": per_seed, "per_head_G": G,
                       "h_arm": {"h%d" % i: {"test": True} for i in range(6)},
                       "calibration_arm": {"c%d" % i: {"test": True} for i in range(6)},
                       "amendment_excerpt": {"path": "/test/excerpt", "sha256": digest(excerpt_raw)},
                       "tool": {"compute_u_v4_sha256": uac.COMPUTE_U_V4_SHA256}})
    conf_raw = canonical({"user_words_verbatim": "TEST WALK ONLY", "confirmed_at_utc": "2026-11-15T00:00:00Z",
                          "compute_u_sha256": digest(u_raw), "selected_candidate": "Q", "U": U})
    sources = {}
    for name, fname, raw in (("compute_u", "u_output.json", u_raw), ("confirmation", "u_confirmation.json", conf_raw),
                             ("amendment_excerpt", EXCERPT.name, excerpt_raw)):
        local = write(w / "u_local" / fname, raw)
        sources[name] = {"server_path": work_root + "/" + prep.PLAN_DIR + "/" + fname, "sha256": local["sha256"],
                         "local_path": local["path"]}
    cfg = write(w / "mk_config.json", {"schema": mk.CONFIG_SCHEMA, "branch": "Q", "u_sources": sources})
    mk.write(Path(cfg["path"]).read_bytes(), w / "plan_out")
    return w / "plan_out", {k: {"path": v["local_path"], "sha256": v["sha256"]} for k, v in sources.items()}


def make_config(w, work_root, plan_out, u_local):
    expiry = (now() + timedelta(hours=100)).replace(microsecond=0)  # covers the 6 x 36,000 s window
    plan_pin = pin(plan_out / "e_plan.json")
    plan = json.loads((plan_out / "e_plan.json").read_bytes())
    rows = sorted(plan["segments"]["Q1"]["rows"], key=lambda r: (r["seed"], r["head"]))
    config = {"schema": prep.CONFIG_SCHEMA,
              "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                           "task": pin(FIX / "task_spec.json")},
              "work_root": work_root, "entry": "a4_s2e_%s_b1" % plan_pin["sha256"][:8],
              "limits": {"seconds": 36000, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
              "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5, "max_parallel": 1,
              "plan": plan_pin, "u_local": u_local, "segment": "Q1", "rows": [r["run_id"] for r in rows],
              "ledger_root": str(w / "ledger"), "rulings": None, "joint_decision": None, "edet_inputs": None,
              "q1c_proceed": [], "v63": pin(c.STEP2 / "FIXTURES_P2E" / "AMENDMENT_V63_E_RUNCAP_DRAFT_V2.md")}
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
            import a4_action_runner_v26c as runner
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = runner.main(args[args.index(str(ex.RUNNER)) + 1:], popen=popen)
            return subprocess.CompletedProcess(argv, code, out.getvalue().encode(), err.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)

    code = ex.main(action, str(review["path"]), label, label, label, policy_path=policy, process=process,
                   out_root=w / "EXECUTION", bindings=b, probe_root=w / "probes", vpn_root=w / "vpn",
                   clock_root=w / "clocks", ledger_root=w / "ledger", entries_root=w / "entries")
    entry = json.loads(Path(b / ex.ACTIONS[action][0]).read_bytes())["entry"]
    row = c.read_policy(policy)[0].get(entry, {})
    return {"executor_exit": code, "injected_ssh_calls": len(calls), "real_probe_calls": 0, "real_clock_calls": 0,
            "status": row.get("status"), "occupancy": row.get("remote_occupancy")}


def ledger_view(w, b):
    launch = json.loads((b / "LAUNCH_FINAL.json").read_bytes())
    spec, requests, _ = c.task_config(launch)
    led = c.ledger_for(spec, requests, w / "ledger")
    out = {}
    for run in spec["runs"]:
        history, pending, n = led.state(c.batch_row(run["run_id"], requests))
        last = history["attempts"][-1] if history["attempts"] else None
        out[run["run_id"]] = {"pending": None if pending is None else pending["attempt_id"], "versions": n + 1,
                              "attempts": len(history["attempts"]),
                              "last": None if last is None else {"transport_failed": last["transport_failed"],
                                                                 "stage1": last["stage1"]}}
    return out


def approval_check(w, b, config_pin, replied_days_ago=0):
    """The REAL common v26c validate_approval on the launch plan in `b`, with an approval assembled as executor v16c
    assembles it (server expiry = run authorization expiry + margin; local = server - offset)."""
    review = review_and_approvals(w, b, ["launch"], config_pin)
    rec_path = b / "USER_APPROVAL_LAUNCH.json"
    if replied_days_ago:
        record = json.loads(rec_path.read_bytes())
        asked = now() - timedelta(days=replied_days_ago, minutes=5)
        record.update(requested_at_utc=asked.isoformat(), replied_at_utc=(asked + timedelta(minutes=1)).isoformat())
        write(rec_path, record)
    label = synthetic_inputs(w, "W5")
    plan_pin, request_pin = pin(b / "LAUNCH_FINAL.json"), pin(b / "LAUNCH_REQUEST.md")
    plan = json.loads((b / "LAUNCH_FINAL.json").read_bytes())
    folder = w / "probes" / label
    write(folder / "USED_BY.json", {"entry": plan["entry"], "note": "TEST WALK W5"})
    clock_pin = pin(w / "clocks" / label / "clock_measurement.json")
    clock = json.loads(Path(clock_pin["path"]).read_bytes())
    margin = math.ceil(clock["round_trip_seconds"]) + 330
    expiries = {auth["expires_at"] for auth in c.task_config(plan)[2].values()}
    server_expiry = c.instant(expiries.pop()) + timedelta(seconds=margin)
    local_expiry = server_expiry - timedelta(seconds=clock["server_clock_offset_seconds"])
    record = json.loads(rec_path.read_bytes())
    approval = {"schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "entry": plan["entry"], "action": plan["action"],
                "attempt_number": 1, "plan_sha256": plan_pin["sha256"], "request_document_sha256": request_pin["sha256"],
                "review_status": "PASS", "review_response": review, "user_approval_verbatim": record["user_reply_verbatim"],
                "vpn_connected_user_confirmed": True, "local_awake_user_confirmed": True,
                "expires_at": local_expiry.isoformat(), "server_expires_at": server_expiry.isoformat(),
                "vpn_evidence": pin(w / "vpn" / label / "VPN_EVIDENCE_V1.json"), "clock_measurement": clock_pin,
                "user_approval": pin(rec_path),
                "probe": {"record": pin(folder / "PROBE.json"), "stdout": pin(folder / "stdout.txt"),
                          "inspection": pin(folder / "INSPECTION.json"), "used_by": pin(folder / "USED_BY.json")}}
    out = {"rows": len(c.task_config(plan)[0]["runs"]), "action_seconds_limit": plan["limits"]["action_seconds"],
           "local_hard": c.action_seconds(plan), "replied_days_ago": replied_days_ago}
    try:
        c.validate_approval(approval, plan, plan_pin["sha256"], request_pin["sha256"], at_open=True)
        out["validate_approval"] = "ADMITTED"
    except ValueError as exc:
        out["validate_approval"] = "REFUSED: " + str(exc)[:110]
    return out


def approval_windows(w):
    """W5 (design V2 test 5): Q2b batches against the 7-day approval bound, with the real validate_approval."""
    sys.path.insert(1, str(c.STEP2 / "P2E"))
    import p2e_fixture_v1 as fx
    w.mkdir(parents=True)
    restore = fx.edet_patch(prep)
    try:
        (w / "world").mkdir()
        world = fx.World(w / "world", c.WORK)
        world.open_q2b()
        order = world.ids("Q2b")
        rows = {r["run_id"]: r for r in world.plan["segments"]["Q2b"]["rows"]}
        main = [rid for rid in order if rows[rid]["role"] != "joint"]
        joint = [rid for rid in order if rows[rid]["role"] == "joint"]
        fx.split_check(world.plan, "Q2b", [main[:10], main[10:] + joint])
        week = 7 * 24 - 1  # the latest run authorization expiry a fresh approval can cover (hours from now)
        cases = {"all_21_rows": (order, fx.pin(fx.JOINT_FILE)), "first_16_rows": (main[:16], None),
                 "half_A_10_rows": (main[:10], None), "half_B_11_rows": (main[10:] + joint, fx.pin(fx.JOINT_FILE))}
        out = {}
        for n, (name, (batch_rows, joint_pin)) in enumerate(cases.items(), 1):
            sub = w / ("x%d" % n)  # short folder names: Windows path limit
            config = world.config(200 + n, "Q2b", batch_rows, edet_inputs=fx.EDET_INPUTS, joint=joint_pin,
                                  expires_hours=week)
            config_pin = write(sub / "config.json", config)
            bind.batch(config_pin["path"], 14400, sub / "b")
            out[name] = approval_check(sub, sub / "b", config_pin)
            if name == "first_16_rows":
                out[name + "_reply_2_days_old"] = approval_check(sub, sub / "b", config_pin, replied_days_ago=2)
        return out
    finally:
        restore()


def main(label):
    w = HERE / "test-evidence" / ("ws2ec_" + label)
    w.mkdir(parents=True)
    plan_out, u_local = make_plan(w, c.WORK)
    mk.register(plan_out, w / "ledger")
    config_pin = make_config(w, c.WORK, plan_out, u_local)
    b = w / "bindings"
    bind.batch(config_pin["path"], 3600, b)
    actions = ["upload_plan", "upload_bundle", "launch", "readback1"]
    review = review_and_approvals(w, b, actions, config_pin)
    (w / "entries").mkdir()
    policy_a = w / "policy_a.json"
    shutil.copyfile(c.LIVE_POLICY, policy_a)
    # TEST seed (disclosed): in the COPY only, the live calibration batch's active occupancy is marked RELEASED, because
    # every action refuses while another occupancy is active (E really starts only after the calibration batch ends)
    seeded = json.loads(policy_a.read_bytes())
    for name, row in seeded.items():
        if isinstance(row, dict) and name.startswith("a4_s2u_") and row.get("remote_occupancy") in c.ACTIVE:
            seeded[name] = dict(row, remote_occupancy="RELEASED",
                                test_note="TEST WALK seed: occupancy released in this copy only")
    policy_a.write_bytes((json.dumps(seeded, indent=2, ensure_ascii=False) + chr(10)).encode("utf-8"))
    result = {}
    result["U1_upload_plan"] = step(w, b, policy_a, "upload_plan", "U1", review)
    result["U2_upload_bundle"] = step(w, b, policy_a, "upload_bundle", "U2", review)
    launch = json.loads((b / "LAUNCH_FINAL.json").read_bytes())
    policy = json.loads(policy_a.read_bytes())
    for link in (launch["payload"]["plan_folder"], launch["payload"]["bundle"]):  # TEST rows, disclosed
        policy[link["entry"]] = {"status": "PASS", "completed_action": "upload", "remote_root": link["root"],
                                 "file_sha256": c.file_shas(link["files"]), "execution_forbidden": True,
                                 "note": "TEST WALK seeded upload PASS (the real uploads come first)"}
    policy_b = w / "policy_b.json"
    policy_b.write_bytes((json.dumps(policy, indent=2, ensure_ascii=False) + chr(10)).encode("utf-8"))  # as walk241
    result["L1_launch"] = step(w, b, policy_b, "launch", "L1", review)
    result["ledger_after_launch"] = ledger_view(w, b)
    result["R1_readback1"] = step(w, b, policy_b, "readback1", "R1", review)
    result["ledger_after_readback"] = ledger_view(w, b)
    result["W5_approval_windows"] = approval_windows(w / "5")  # short: Windows path limit
    write(w / "WALK_RESULT.json", result)
    print(json.dumps(result, indent=1, ensure_ascii=False)[:6000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
