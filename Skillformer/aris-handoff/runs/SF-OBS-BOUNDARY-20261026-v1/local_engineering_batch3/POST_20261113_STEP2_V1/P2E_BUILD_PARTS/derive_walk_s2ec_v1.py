# -*- coding: utf-8 -*-
"""Derive CHAIN_S2EC/walk_s2ec_v1.py from the frozen CHAIN_S2E/walk_s2_v2.py (test only; package 2e, design V2 section 4
tests 5 and 6). Changes: chain s2ec names; U = 38,400 TEST sources; the Q1 config at 36,000 s with the v63 pin and a
run authorization expiry that covers the 36,000 s window; and a new section W5 (approval windows): Q2b launch plans of
21 rows (one batch), 16 rows and the two split halves (10 + 11), each checked by the REAL common v26c
validate_approval with a synthetic approval assembled as executor v16c assembles it (TEST probe, VPN and clock
records). DECLARED PATCH in W5: prepare's E-det report (as test_p2b_prepare_v1 test_6).
usage: python -I -B derive_walk_s2ec_v1.py <CHAIN_S2E folder> <CHAIN_S2EC folder>
"""
import hashlib
import sys
from pathlib import Path

SRC_DIR, OUT_DIR = Path(sys.argv[1]), Path(sys.argv[2])
raw = (SRC_DIR / "walk_s2_v2.py").read_bytes()
assert hashlib.sha256(raw).hexdigest() == "2e168a11ca871d66f30cc732eb7a5221f14bec469e5921ccde9623ce80cb8b63"
src = raw.decode("utf-8")


def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:70], src.count(old))
    src = src.replace(old, new)


rep('''"""Walk of the real batch-E entry to the SSH boundary (package 2b, design V3 section 9 test 9; TEST ONLY; policy''',
    '''"""walk_s2ec_v1 (package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 4 tests 5 and 6; derived from
walk_s2_v2 by P2E_BUILD_PARTS/derive_walk_s2ec_v1.py). Changes: chain s2ec (executor v16c, gate/runner v26c,
bindings_s2_v2c, prepare_step2_v2c); TEST U sources with U = 38,400; the Q1 batch at exactly 36,000 s with the confirmed
v6.3 text pinned and a run authorization expiry covering the 36,000 s window; new section W5 (approval windows): Q2b
launch plans of 21 rows, 16 rows and the split halves 10 + 11 (TEST Q-b lock, Q1c and E-det settled in a TEST
ledger; DECLARED PATCH: prepare's E-det report) checked by the REAL common v26c validate_approval with an approval
assembled as executor v16c does (TEST probe, VPN and clock records), immediately and with the user's reply two days old.

Predecessor text follows.

Walk of the real batch-E entry to the SSH boundary (package 2b, design V3 section 9 test 9; TEST ONLY; policy''')
rep("import execute_delegated_action_v16 as ex", "import execute_delegated_action_v16c as ex")
rep("import bindings_s2_v2 as bind", "import bindings_s2_v2c as bind")
rep("import prepare_step2_v2 as prep  # noqa: E402", "import prepare_step2_v2c as prep  # noqa: E402\nimport math  # noqa: E402")
rep("import a4_action_runner_v26 as runner", "import a4_action_runner_v26c as runner")
rep('''    per_seed = {h: {s: {"m_H": 2.0, "m_2H": 1.99, "g": (2.0 - 1.99) / 2.0} for s in uac.SEEDS} for h in uac.HEADS}''',
    '''    per_seed = {h: {s: {"m_H": 2.0, "m_2H": 1.9, "g": (2.0 - 1.9) / 2.0} for s in uac.SEEDS} for h in uac.HEADS}''')
rep('''    expiry = (now() + timedelta(hours=40)).replace(microsecond=0)
    plan_pin = pin(plan_out / "e_plan.json")''', '''    expiry = (now() + timedelta(hours=100)).replace(microsecond=0)  # covers the 6 x 36,000 s window
    plan_pin = pin(plan_out / "e_plan.json")''')
rep('''              "limits": {"seconds": 16200, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},''',
    '''              "limits": {"seconds": 36000, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},''')
rep('''              "ledger_root": str(w / "ledger"), "rulings": None, "joint_decision": None, "edet_inputs": None,
              "q1c_proceed": []}''', '''              "ledger_root": str(w / "ledger"), "rulings": None, "joint_decision": None, "edet_inputs": None,
              "q1c_proceed": [], "v63": pin(c.STEP2 / "FIXTURES_P2E" / "AMENDMENT_V63_E_RUNCAP_DRAFT_V2.md")}''')
rep('''    w = HERE / "test-evidence" / ("ws2e_" + label)''', '''    w = HERE / "test-evidence" / ("ws2ec_" + label)''')
rep('''    result["ledger_after_readback"] = ledger_view(w, b)
    write(w / "WALK_RESULT.json", result)''', '''    result["ledger_after_readback"] = ledger_view(w, b)
    result["W5_approval_windows"] = approval_windows(w / "5")  # short: Windows path limit
    write(w / "WALK_RESULT.json", result)''')
rep('''def main(label):''', '''def approval_check(w, b, config_pin, replied_days_ago=0):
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


def main(label):''')
out = OUT_DIR / "walk_s2ec_v1.py"
assert not out.exists()
out.write_bytes(src.encode("utf-8"))
print(out, hashlib.sha256(out.read_bytes()).hexdigest())
