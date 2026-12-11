from pathlib import Path
src = Path("CHAIN_S2/walk_s2_v1.py").read_bytes().decode("utf-8")
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old, src.count(old))
    src = src.replace(old, new)
rep('''"""Walk of the real step-2 entry to the SSH boundary (design V2 section 3.6, test 7; TEST ONLY; policy COPIES; local).
''', '''"""Walk of the amendment v6.2 calibration continuation b2 to the SSH boundary (package 2d, PACKAGE2D_TIMELIMIT_DESIGN_V2.md
section 5 item 8; TEST ONLY; policy COPIES; local). Derived from walk_s2_v1 (chain s2): same steps and accounting on
chain s2t, on byte copies of the REAL calibration ledger ce286e9e and the real r1/e1 entries (FIXTURES_P2D restored
into this walk's folder; the authoritative ledger and entries are never touched). The b2 config lists ucal_out_1001
(with the time-limit extension record), ucal_out_1002 and ucal_out_1003 at 36,000 s with the v6.2 pin and entries_root;
W = 14,400 s gives the 124,380 s action window. The plan folder is already uploaded (the live policy's a4_s2u_plan row,
present in the copies); only the bundle upload, the launch and readback 1 are walked.

Predecessor text (walk_s2_v1):
''')
rep("import execute_delegated_action_v15 as ex", "import execute_delegated_action_v15t as ex")
rep("import bindings_s2_v1 as bind", "import bindings_s2_v1t as bind")
rep("import prepare_step2_v1 as prep", "import prepare_step2_v1t as prep")
rep("import attempt_ledger_v1 as L", "import attempt_ledger_v1t as L")
rep("import a4_action_runner_v25 as runner", "import a4_action_runner_v25t as runner")
rep('''def make_config(w, work_root):
    expiry = (now() + timedelta(hours=40)).replace(microsecond=0)''', '''def make_config(w, work_root, fxp):
    import p2d_fixture_v1 as fx
    expiry = (now() + timedelta(hours=48)).replace(microsecond=0)''')
rep('''              "work_root": work_root, "entry": "a4_s2u_00000000_b1",
              "limits": {"seconds": 16200, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},''',
    '''              "work_root": work_root, "entry": "a4_s2u_ce286e9e_b2",
              "limits": {"seconds": 36000, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},''')
rep('''"max_parallel": 1, "continuation": None, "excerpt": pin(EXCERPT)}
    try:
        prep.build(config)
    except prep.PrepareError as exc:
        plan8 = str(exc).rsplit(": ", 1)[1]
    config["entry"] = "a4_s2u_%s_b1" % plan8
    return write(w / "config.json", config)''',
    '''"max_parallel": 1,
              "continuation": {"ledger_root": str(fxp["ledger"]),
                               "rows": ["ucal_out_1001", "ucal_out_1002", "ucal_out_1003"],
                               "rulings": {"ucal_out_1001": {"s2_k1_ucal_out_1001": fx.extension()}}},
              "excerpt": pin(EXCERPT), "v62": pin(fxp["v62"]), "entries_root": str(fxp["entries"])}
    return write(w / "config.json", config)''')
rep('''                   clock_root=w / "clocks", ledger_root=w / "ledger", entries_root=w / "entries")''',
    '''                   clock_root=w / "clocks", ledger_root=w / "fx" / "ledger", entries_root=w / "fx" / "entries")''')
rep('''    led = c.ledger_for(spec, requests, w / "ledger")
    out = {}
    for run in spec["runs"]:
        history, pending, n = led.state(c.calibration_row(run["run_id"]))''',
    '''    led = c.ledger_for(spec, requests, w / "fx" / "ledger")
    rulings = c.plan_rulings(launch)
    out = {}
    for run in spec["runs"]:
        history, pending, n = led.state(c.calibration_row(run["run_id"]), rulings.get(run["run_id"]))''')
rep('''    w = HERE / "test-evidence" / ("ws2_" + label)
    w.mkdir(parents=True)
    config_pin = make_config(w, c.WORK)
    b = w / "bindings"
    bind.batch(config_pin["path"], 3600, b)
    actions = ["upload_plan", "upload_bundle", "launch", "readback1"]
    review = review_and_approvals(w, b, actions, config_pin)
    prep.register(b / "PREP", w / "ledger")
    (w / "entries").mkdir()
    policy_a = w / "policy_a.json"
    shutil.copyfile(c.LIVE_POLICY, policy_a)
    result = {}
    result["U1_upload_plan"] = step(w, b, policy_a, "upload_plan", "U1", review)
    result["U2_upload_bundle"] = step(w, b, policy_a, "upload_bundle", "U2", review)
    launch = json.loads((b / "LAUNCH_FINAL.json").read_bytes())
    policy = json.loads(policy_a.read_bytes())
    for link in (launch["payload"]["plan_folder"], launch["payload"]["bundle"]):  # TEST rows, disclosed''',
    '''    import p2d_fixture_v1 as fx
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
    for link in (launch["payload"]["bundle"],):  # TEST row, disclosed (the plan folder row is the live one)''')
rep('''"note": "TEST WALK seeded upload PASS (the real uploads come first)"}''',
    '''"note": "TEST WALK seeded upload PASS (the real upload comes first)"}''')
rep("usage: python -I -B walk_s2_v1.py <label>", "usage: python -I -B walk_s2t_v1.py <label>")
out = Path("CHAIN_S2T/walk_s2t_v1.py")
assert not out.exists()
out.write_bytes(src.encode("utf-8"))
print("ok")
