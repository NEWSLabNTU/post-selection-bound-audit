# -*- coding: utf-8 -*-
"""Walk of the real E-nf entry to the SSH boundary (package 2c, PACKAGE2C_ENF_DESIGN_V3.md section 7 test 8; TEST ONLY;
policy COPIES; local). Derived from walk_s2_v2 (chain s2e): same steps and accounting on chain s2n.

Real: executor v17, gate v27 (child processes, the reviewed policy writer), runner v27 (in process, with an injected
SSH Popen), common v27 (task_config re-runs prepare_enf_v1 from the frozen snapshot {targets, lock} and compares bytes;
check_bundle; the no-ledger admission), bindings_s2_v3 and prepare_enf_v1, on an E-nf action over the Q-b path of a
test plan (p2c_fixture_v1.World with the real WORK root and no file written there: the ledger, the entries and the
synthetic E requests live under this walk's folder). Test-only inputs, all labelled TEST and disclosed: the synthetic
U sources and E requests of the fixture, the policy copies, a synthetic review and per-action user approvals
(body-bound tokens), synthetic probes (the bytes of a real 241 probe that shows no process of ours), synthetic VPN and
clock records (no server contact at all). TEST seeds in the copies: the live calibration batch's occupancy marked
RELEASED (copy A), and upload PASS rows for the plan folder and the bundle (copy B).
Steps (each its own executor invocation; the injected SSH call exits 255 with a connect timeout):
  U1 upload_bundle on copy A: every pre-check passes, exactly one SSH call, FAILED_NO_RETRY;
  L1 launch on copy B: one SSH call, LAUNCH_UNKNOWN; the attempt ledger is untouched (E-nf registers nothing);
  R1 readback1 on copy B: one SSH call, READBACK_FAILED with failure phase transport_connect; the ledger stays
     untouched and no ENF_RESULT entry is written.
Accounting per step: injected action SSH calls (must be 1), real probe calls (0: synthetic), real clock calls (0).
usage: python -I -B walk_s2n_v1.py <label>
"""
from __future__ import annotations

import contextlib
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
import execute_delegated_action_v17 as ex  # noqa: E402
import bindings_s2_v3 as bind  # noqa: E402

c = ex.c
sys.path.insert(1, str(c.P2C))
import p2c_fixture_v1 as fx  # noqa: E402
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402

FIX = c.STEP2 / "FIXTURES_P2"
SOURCE_PROBE = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/s241p_p2c2"  # real; no process of ours
CONNECT = b"ssh: connect to host 10.4.42.241 port 22: Connection timed out\r\n"


# ---- walk_s2_v2's helpers (synthetic review, approvals, probe/VPN/clock records, one executor step), runner v27
def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": digest(Path(path).read_bytes())}


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical(value) if not isinstance(value, bytes) else value)
    return pin(path)


def make_plan(w, work_root):
    """TEST synthetic U sources (U = 19,200) -> make_e_plan_v1 -> the v3 plan; returns (plan folder, local U pins)."""
    per_seed = {h: {s: {"m_H": 2.0, "m_2H": 1.99, "g": (2.0 - 1.99) / 2.0} for s in uac.SEEDS} for h in uac.HEADS}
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
    expiry = (now() + timedelta(hours=40)).replace(microsecond=0)
    plan_pin = pin(plan_out / "e_plan.json")
    plan = json.loads((plan_out / "e_plan.json").read_bytes())
    rows = sorted(plan["segments"]["Q1"]["rows"], key=lambda r: (r["seed"], r["head"]))
    config = {"schema": prep.CONFIG_SCHEMA,
              "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                           "task": pin(FIX / "task_spec.json")},
              "work_root": work_root, "entry": "a4_s2e_%s_b1" % plan_pin["sha256"][:8],
              "limits": {"seconds": 16200, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
              "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5, "max_parallel": 1,
              "plan": plan_pin, "u_local": u_local, "segment": "Q1", "rows": [r["run_id"] for r in rows],
              "ledger_root": str(w / "ledger"), "rulings": None, "joint_decision": None, "edet_inputs": None,
              "q1c_proceed": []}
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


def step(w, b, policy, action, tag, review, ledger_root, entries_root):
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
            import a4_action_runner_v27 as runner
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = runner.main(args[args.index(str(ex.RUNNER)) + 1:], popen=popen)
            return subprocess.CompletedProcess(argv, code, out.getvalue().encode(), err.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)

    code = ex.main(action, str(review["path"]), label, label, label, policy_path=policy, process=process,
                   out_root=w / "EXECUTION", bindings=b, probe_root=w / "probes", vpn_root=w / "vpn",
                   clock_root=w / "clocks", ledger_root=ledger_root, entries_root=entries_root)
    entry = json.loads(Path(b / ex.ACTIONS[action][0]).read_bytes())["entry"]
    row = c.read_policy(policy)[0].get(entry, {})
    return {"executor_exit": code, "injected_ssh_calls": len(calls), "real_probe_calls": 0, "real_clock_calls": 0,
            "status": row.get("status"), "occupancy": row.get("remote_occupancy")}




def main(label):
    w = HERE / "test-evidence" / ("ws2n_" + label)
    w.mkdir(parents=True)
    (w / "world").mkdir()
    world = fx.World(w / "world", work=c.WORK, write_files=False)
    world.register_qb()
    q2b = sorted(world.rows("Q2b"))
    flat = {x for p in fx.er.low_end_pairs(world.index, "Q2b").items() for x in p}
    oom = next(r for r in q2b if r not in flat)
    world.settle_default(("Q1c", "Q2b", "Edet_Qb"), {oom: "oom"})
    records = world.records()
    plan_dir = w / "plan_folder"
    plan_dir.mkdir()
    (plan_dir / "e_plan.json").write_bytes(world.plan_raw)
    for item in world.sources.values():
        shutil.copyfile(item["local_path"], plan_dir / Path(item["server_path"]).name)
    config_pin = write(w / "config.json", world.config(decisions=records))
    b = w / "bindings"
    bind.batch(config_pin["path"], 14400, str(plan_dir), b)  # W >= W_MIN for one run
    actions = ["upload_bundle", "launch", "readback1"]
    review = review_and_approvals(w, b, actions, config_pin)
    before = {rid: canonical(h) for rid, (_, h, _) in world.classes().items()}
    entries = w / "entries"
    entries.mkdir()
    policy_a = w / "policy_a.json"
    shutil.copyfile(c.LIVE_POLICY, policy_a)
    seeded = json.loads(policy_a.read_bytes())
    for name, row in seeded.items():  # TEST seed (disclosed), copy only
        if isinstance(row, dict) and name.startswith("a4_s2u_") and row.get("remote_occupancy") in c.ACTIVE:
            seeded[name] = dict(row, remote_occupancy="RELEASED",
                                test_note="TEST WALK seed: occupancy released in this copy only")
    policy_a.write_bytes((json.dumps(seeded, indent=2, ensure_ascii=False) + chr(10)).encode("utf-8"))
    result = {}
    result["U1_upload_bundle"] = step(w, b, policy_a, "upload_bundle", "U1", review, world.ledger, entries)
    launch = json.loads((b / "LAUNCH_FINAL.json").read_bytes())
    policy = json.loads(policy_a.read_bytes())
    for link in (launch["payload"]["plan_folder"], launch["payload"]["bundle"]):  # TEST rows, disclosed
        policy[link["entry"]] = {"status": "PASS", "completed_action": "upload", "remote_root": link["root"],
                                 "file_sha256": c.file_shas(link["files"]), "execution_forbidden": True,
                                 "note": "TEST WALK seeded upload PASS (the real uploads come first)"}
    policy_b = w / "policy_b.json"
    policy_b.write_bytes((json.dumps(policy, indent=2, ensure_ascii=False) + chr(10)).encode("utf-8"))
    result["L1_launch"] = step(w, b, policy_b, "launch", "L1", review, world.ledger, entries)
    after_launch = {rid: canonical(h) for rid, (_, h, _) in world.classes().items()}
    result["ledger_unchanged_after_launch"] = after_launch == before
    result["R1_readback1"] = step(w, b, policy_b, "readback1", "R1", review, world.ledger, entries)
    after_readback = {rid: canonical(h) for rid, (_, h, _) in world.classes().items()}
    result["ledger_unchanged_after_readback"] = after_readback == before
    result["entries_written"] = sorted(str(p.relative_to(entries)) for p in entries.rglob("*"))
    write(w / "WALK_RESULT.json", result)
    print(json.dumps(result, indent=1, ensure_ascii=False)[:6000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
