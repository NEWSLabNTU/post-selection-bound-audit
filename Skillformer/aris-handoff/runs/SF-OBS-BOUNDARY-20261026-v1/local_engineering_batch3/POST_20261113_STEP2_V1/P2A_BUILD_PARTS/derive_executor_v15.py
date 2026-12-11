"""Derive execute_delegated_action_v15.py from the reviewed 241 executor v14 by exact, asserted replacements
(PACKAGE2_DESIGN_ADDENDUM_V2 sections 3.1, 3.4; design PASS CODEX_REVIEW_ATTEMPT14). Binary I/O, LF kept.
usage: python -I -B derive_executor_v15.py <execute_delegated_action_v14.py> <out v15>
"""
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
t = src.read_bytes().decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('''"""Execute one delegated v23 action (diagnostic batch upload, launch or readback) on the live policy (v13).
''', '''"""Execute one step-2 action (chain s2: upload of the code bundle or the plan folder, batch launch, stage-1
readback, C7 evidence readback) on the live policy (v15).

v15 (step-2 profile, package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 sections 3.1, 3.4, 3.7, design PASS
CODEX_REVIEW_ATTEMPT14; derived from v14 by derive_executor_v15.py, every change listed there). Differences from v14:
- chain s2: gate v25 / runner v25 / common v25 beside this file; actions upload_bundle, upload_plan, launch,
  readback1-3 and evidence1-4 from the batch's own bindings folder (given);
- the approval comes from USER_APPROVAL_<ACTION>.json (skillformer_s2_user_approval_v1: one server action, the request Claude
  sent and the user's reply verbatim, bound to the plan SHA and the per-action review; no batch-call wrapping);
- coexistence per the user's 2026-11-13 relaxation: no window confirmation, no job records, no quiet window; other
  users' processes and unassigned same-account processes are recorded, never blocking; a same-account process that
  could be ours (its command line names our WORK root, or it sits on the GPU while naming it) and is not the
  authorized target's own marker tree stops the action for a human decision; nothing outside our own tree is ever
  signalled;
- the launch needs no free GPU memory at probe time (stage v19 admits run by run on free VRAM);
- no amended_state, manifest or monitor: the launch's ledger admission (attempt ledger) is checked by the gate and
  the runner; a policy copy (walk, tests) passes its own ledger and entries roots to gate and runner.
''')
swap('''import a4_action_common_v24 as c  # noqa: E402  (puts the v23 and deploy folders on the import path)
import amended_state_v1 as amended  # noqa: E402
import coexistence_evidence_v2 as coexist  # noqa: E402''',
     '''import a4_action_common_v25 as c  # noqa: E402  (puts the v23, 241 site and deploy folders on the import path)
import coexistence_evidence_v2 as coexist  # noqa: E402  (attribution for the record only; never blocking)
coexist_evidence = coexist  # parse_probe's parameter `coexist` (a flag) shadows the module name there''')
swap('''HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]''', '''HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
SITE241 = B3 / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"''')
swap('''RERUN_APPROVAL = "RERUN_APPROVAL.json"
WINDOW_FILE = "WINDOW_CONFIRMATION.json"
COEXIST_DIR = B3 / "POST_20261108_CL107_COEXISTENCE"
DECISION_FILE, REPLY_FILE = "OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json", "OTHER_MAINLINE_REPLY_V1.md"
''', '''''')
swap('''GATE = HERE / "a4_action_gate_v24.py"
RUNNER = HERE / "a4_action_runner_v24.py"
CLOCKS = HERE / "CLOCKS241"  # 241 site clock records
ACTIONS = {"upload": ("UPLOAD_FINAL.json", "UPLOAD_REQUEST.md", "PASS"),
           "launch": ("LAUNCH_FINAL.json", "LAUNCH_REQUEST.md", "LAUNCHED"),
           **{"readback%d" % i: ("READBACK_R%d_FINAL.json" % i, "READBACK_R%d_REQUEST.md" % i, "READBACK_PASS")
              for i in (1, 2, 3)}}''',
     '''GATE = HERE / "a4_action_gate_v25.py"
RUNNER = HERE / "a4_action_runner_v25.py"
CLOCKS = SITE241 / "CLOCKS241"  # 241 site clock records
ACTIONS = {"upload_bundle": ("UPLOAD_BUNDLE_FINAL.json", "UPLOAD_BUNDLE_REQUEST.md", "PASS"),
           "upload_plan": ("UPLOAD_PLAN_FINAL.json", "UPLOAD_PLAN_REQUEST.md", "PASS"),
           "launch": ("LAUNCH_FINAL.json", "LAUNCH_REQUEST.md", "LAUNCHED"),
           **{"readback%d" % i: ("READBACK_R%d_FINAL.json" % i, "READBACK_R%d_REQUEST.md" % i, "READBACK_PASS")
              for i in (1, 2, 3)},
           **{"evidence%d" % j: ("EVIDENCE_E%d_FINAL.json" % j, "EVIDENCE_E%d_REQUEST.md" % j, "READBACK_PASS")
              for j in (1, 2, 3, 4)}}
OWN_WORK = c.WORK + "/"  # a same-account command line naming our WORK root could be ours (an indicator)''')
# probe reading: relaxed coexistence (2026-11-13)
swap('''    others = [r for r in rows if r["pid"] not in own and r not in shared]
    unknown = [r for r in others if (r["comm"], r["args"]) not in ALLOWED]
    if unknown:
        raise ValueError("unrecognized same-account process (needs a human decision): %s"
                         % "; ".join("%d %s" % (r["pid"], r["args"][:120]) for r in unknown))
    if len({(r["comm"], r["args"]) for r in others}) != len(others):
        raise ValueError("duplicate same-account process rows")''',
     '''    others = [r for r in rows if r["pid"] not in own and r not in shared]
    # v15 (2026-11-13 relaxation): unassigned same-account processes are recorded, never blocking; only one that could
    # be ours (its command line names our WORK root) outside the authorized target's own tree stops the action
    ours = [r for r in others if OWN_WORK in r["args"]]
    if ours:
        raise ValueError("a same-account process that could be ours is outside the target's own tree (needs a human "
                         "decision): %s" % "; ".join("%d %s" % (r["pid"], r["args"][:120]) for r in ours))''')
swap('''    shared_pids = {r["pid"] for r in shared}
    same = sorted({p["pid"] for p in apps} & ({r["pid"] for r in rows} - shared_pids - own))
    if same:
        raise ValueError("same-account process on the GPU: %s" % same)''',
     '''    shared_pids = {r["pid"] for r in shared}
    same = sorted({p["pid"] for p in apps} & {r["pid"] for r in ours})  # empty here: `ours` already refused
    if same:
        raise ValueError("same-account process on the GPU: %s" % same)''')
swap('''    return {"rows": rows, "same_account_processes": len(rows), "allowed_others": [r["args"][:80] for r in others],''',
     '''    return {"rows": rows, "same_account_processes": len(rows), "recorded_others": [r["args"][:80] for r in others],''')
# main(): roots for policy copies
swap('''def main(action, review_path, probe_label, vpn_label, clock_label, *, policy_path=None, process=subprocess.run,
         out_root=None, bindings=None, probe_root=None, vpn_root=None, clock_root=None, monitor_label=None,
         monitor_root=None, calls_root=None):''',
     '''def main(action, review_path, probe_label, vpn_label, clock_label, *, policy_path=None, process=subprocess.run,
         out_root=None, bindings=None, probe_root=None, vpn_root=None, clock_root=None, ledger_root=None,
         entries_root=None):''')
swap('''    c.require(bindings is not None, "the rerun's bindings folder is required")''',
     '''    c.require(bindings is not None, "the batch's bindings folder is required")
    c.require((live and ledger_root is None and entries_root is None)
              or (not live and ledger_root is not None and entries_root is not None),
              "the live policy uses the project ledger; a policy copy needs its own ledger and entries roots")''')
swap('''    runs = Path(out_root or HERE / "EXECUTION_V14") / plan["entry"]''',
     '''    runs = Path(out_root or HERE / "EXECUTION_V15") / plan["entry"]''')
swap('''           "clock_root": clock_root, "clock_label": clock_label, "monitor_label": monitor_label,
           "calls_root": Path(calls_root or HERE / "BATCH_CALLS").resolve(),
           "monitor_root": Path(monitor_root) if monitor_root else HERE / "MONITORS",''',
     '''           "clock_root": clock_root, "clock_label": clock_label,''')
swap('''           "common": ["--policy", str(policy_path), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]]}''',
     '''           "common": ["--policy", str(policy_path), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"],
                      *([] if live else ["--ledger-root", str(Path(ledger_root).resolve()),
                                         "--entries-root", str(Path(entries_root).resolve())])]}''')
# prepare(): approval, review, inputs
swap('''                        or ctx["clock_root"] != CLOCKS.resolve() or ctx["clock_label"].upper().startswith("TEST")
                        or ctx["calls_root"] != (HERE / "BATCH_CALLS").resolve()):''',
     '''                        or ctx["clock_root"] != CLOCKS.resolve() or ctx["clock_label"].upper().startswith("TEST")):''')
start = t.index('''    bindings = ctx["bindings"]
    approval_path, window_path = (bindings / RERUN_APPROVAL).resolve(), (bindings / WINDOW_FILE).resolve()''')
end = t.index('''    review = guarded(ex, "review", lambda: check_review(review_path, required, rerun["review_request"]))''')
t = t[:start] + '''    bindings = ctx["bindings"]
    approval_path = (bindings / ("USER_APPROVAL_%s.json" % ctx["action"].upper())).resolve()  # one per action
    record_raw = guarded(ex, "approval_record", lambda: approval_path.read_bytes())
    rerun = guarded(ex, "approval_record", lambda: c.check_user_approval(json.loads(record_raw), plan, plan_pin["sha256"]))
    guarded(ex, "review", lambda: c.require(
        Path(review_path).resolve() == Path(rerun["review_response"]["path"]).resolve()
        and c.sha(review_path) == rerun["review_response"]["sha256"], "review differs from the approval's review pin"))
    required = {str(Path(__file__).resolve()): c.sha(__file__), request_pin["path"]: request_pin["sha256"],
                plan_pin["path"]: plan_pin["sha256"],
                **{str(path.resolve()): c.sha(path) for path in (GATE, RUNNER)}}
    if plan["action"] == "task-launch":  # the generator config the plan pins is part of the reviewed set
        config_pin = plan["payload"]["prepare"]["config"]
        required[config_pin["path"]] = config_pin["sha256"]
''' + t[end:]
swap('''    gpu_needed = 10240 if plan["action"] == "task-launch" else None  # launch only with cap + margin free''',
     '''    gpu_needed = None  # v15: stage v19 admits run by run on free VRAM; the launch itself starts no training''')
swap('''    if rerun.get("batch_spec") is not None:  # amendment v5.2 [R3-1]: the member's fixed call slots
        import batch_call_v1 as batch_call
        guarded(ex, "batch_calls", lambda: (
            batch_call.check_evidence(bindings, plan_pin, "probe", probe_label, folder / "PROBE.json", ctx["calls_root"]),
            batch_call.check_evidence(bindings, plan_pin, "clock", ctx["clock_label"], cfolder / "CLOCK_RECORD.json",
                                      ctx["calls_root"])))
''', '')
swap('''    processes = coexist.classify(*coexist.parse_rows(probe_stdout.decode("utf-8", "strict")))  # same as the gate's
    monitor_pin, monitor_not_before = None, None
    if plan["action"] == "task-readback":
        monitor_pin, monitor_not_before = guarded(ex, "monitor", lambda: monitor_evidence(ctx, plan))
''', '''    processes = coexist.classify(*coexist.parse_rows(probe_stdout.decode("utf-8", "strict")))  # recorded only
''')
start = t.index('''    if plan["action"] == "task-launch":  # design §3.1 precondition 2: recompute the next step on the current policy''')
end = t.index('''    ex.note("policy_precheck", "OK", policy_sha256=policy_sha)''')
t = t[:start] + '''    if plan["action"] == "task-launch":  # design 3.1 / 3.7: every run launchable now (the gate and runner repeat it)
        guarded(ex, "ledger_admission", lambda: c.check_ledger_admission(
            plan, ledger_root=None if ctx["live"] else Path(ctx["common"][ctx["common"].index("--ledger-root") + 1])))
        ex.note("ledger_admission", "OK")
''' + t[end:]
start = t.index('''    offset = clock["server_clock_offset_seconds"]''')
end = t.index('''    guarded(ex, "approval", lambda: new_file(ex.out / "APPROVAL_V1.json", canonical(approval)))''')
t = t[:start] + '''    offset = clock["server_clock_offset_seconds"]
    margin = math.ceil(clock["round_trip_seconds"]) + 330
    required_seconds = c.action_seconds(plan) + margin
    if plan["action"] == "task-launch":
        expiries = {auth["expires_at"] for auth in c.task_config(plan)[2].values()}
        server_expiry = utc(expiries.pop()) + timedelta(seconds=margin)
    else:
        server_expiry = (now() + timedelta(seconds=offset + required_seconds + UPLOAD_SLACK)).replace(microsecond=0)
    local_expiry = server_expiry - timedelta(seconds=offset)
    approval = {
        "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "entry": plan["entry"], "action": plan["action"],
        "attempt_number": 1, "plan_sha256": plan_pin["sha256"], "request_document_sha256": request_pin["sha256"],
        "review_status": "PASS", "review_response": rerun["review_response"],
        "user_approval_verbatim": rerun["user_reply_verbatim"], "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True, "expires_at": local_expiry.isoformat(),
        "server_expires_at": server_expiry.isoformat(), "vpn_evidence": vpn_pin, "clock_measurement": clock_pin,
        "user_approval": pin(approval_path),
        "probe": {"record": pin(folder / "PROBE.json"), "stdout": pin(folder / "stdout.txt"),
                  "inspection": pin(folder / "INSPECTION.json"), "used_by": pin(folder / "USED_BY.json")}}
''' + t[end:]
swap('''        "rerun_approval": pin(approval_path), "probe": pin(folder / "PROBE.json"), "probe_stdout": pin(folder / "stdout.txt"),
        "inspection": inspection, "vpn_method_record": pin(vfolder / "METHOD_RECORD.json"), "vpn_evidence": vpn_pin,
        "clock": clock_pin, "policy_sha256_before": policy_sha, "review": review, "window": pin(window_path)})))''',
     '''        "user_approval": pin(approval_path), "probe": pin(folder / "PROBE.json"), "probe_stdout": pin(folder / "stdout.txt"),
        "inspection": inspection, "vpn_method_record": pin(vfolder / "METHOD_RECORD.json"), "vpn_evidence": vpn_pin,
        "clock": clock_pin, "policy_sha256_before": policy_sha, "review": review})))''')
start = t.index("def coexistence_records(window, bindings):")
end = t.index("def open_and_run(ex, ctx):")
t = t[:start] + t[end:]
swap('''    cli = argparse.ArgumentParser(description="one rerun action through gate and runner v24")''',
     '''    cli = argparse.ArgumentParser(description="one step-2 action through gate and runner v25")''')
swap('''    cli.add_argument("--monitor", help="monitor record label (required for readbacks)")
    a = cli.parse_args()
    raise SystemExit(main(a.action, a.review, a.probe, a.vpn, a.clock, bindings=a.bindings, monitor_label=a.monitor))''',
     '''    a = cli.parse_args()
    raise SystemExit(main(a.action, a.review, a.probe, a.vpn, a.clock, bindings=a.bindings))''')
swap('''        if c.coexist.OTHER_ROOT != OTHER_MAINLINE_ROOT:''', '''        if coexist_evidence.OTHER_ROOT != OTHER_MAINLINE_ROOT:''')
swap('''        attributed = c.coexist.attribute(''', '''        attributed = coexist_evidence.attribute(''')
dst.write_bytes(t.encode("utf-8"))
print("derived", dst)
