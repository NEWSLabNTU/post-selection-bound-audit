"""Derive execute_delegated_action_v14.py from v13 (design v10.1 §3.1, §5): asserted replacements plus a new prepare()."""
import sys
from pathlib import Path

src, parts, dst = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
t = src.read_text(encoding="utf-8")


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:90])
    t = t.replace(old, new)


swap('''usage: python -I -B execute_delegated_action_v13.py {upload|launch|readback} <review dir>/RESPONSE_TEXT.md''', '''v14 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): chain v24 (gate and
runner v24, common v24). Differences from v13:
- actions: upload, launch, readback1, readback2, readback3, each from the rerun's own bindings folder (given);
- the approval comes from RERUN_APPROVAL.json (the request Claude sent and the user's reply, verbatim, bound to the
  plan SHAs and to the per-action review), never from earlier delegation texts or templates;
- the window confirmation WINDOW_CONFIRMATION.json (v6 wording) replaces QUIET_CONFIRMATION.json;
- coexistence: P1 (unrecognised same-account process) kept from v13; P2 by coexistence_evidence_v2 (waiter
  evidence refuses for every other-mainline process; GPU work needs a listed job reply record); R1 is the user's
  window fact, RUNNING the probe fact;
- the probe, the VPN record and the clock measurement are each single use (USED_BY.json);
- a launch needs 10,240 MiB free at the probe, and its precheck recomputes amended_state_v1 on the current policy:
  same NEXT_ATTEMPT(R, k) and the same ledger view SHA as the approved manifest.
usage: python -I -B execute_delegated_action_v14.py {upload|launch|readback1|readback2|readback3}
       <review dir>/RESPONSE_TEXT.md --bindings <rerun bindings folder>''')
swap('''HERE = Path(__file__).resolve().parent
DEPLOY = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1"''', '''HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
DEPLOY = B3 / "POST_20261108_STABILIZED_DEPLOY_V1"''')
swap('import a4_action_common_v23 as c  # noqa: E402  (puts the deploy folder on the import path)\n',
     'import a4_action_common_v24 as c  # noqa: E402  (puts the v23 and deploy folders on the import path)\n'
     'import amended_state_v1 as amended  # noqa: E402\nimport coexistence_evidence_v2 as coexist  # noqa: E402\n')
swap('''BINDINGS = HERE / "BINDINGS_V1"
QUIET_FILE = "QUIET_CONFIRMATION.json"
QUIET_SCHEMA = "skillformer_a4_other_mainline_quiet_confirmation_v1"
COEXIST_DIR = HERE.parent / "POST_20261108_CL107_COEXISTENCE"''', '''RERUN_APPROVAL = "RERUN_APPROVAL.json"
WINDOW_FILE = "WINDOW_CONFIRMATION.json"
COEXIST_DIR = B3 / "POST_20261108_CL107_COEXISTENCE"''')
swap('''DECISIONS_RECORD = HERE / "USER_DIAG_BATCH_DECISIONS_VERBATIM_V1.md"\n''', '')
swap('''GATE = HERE / "a4_action_gate_v23.py"
RUNNER = HERE / "a4_action_runner_v23.py"
CLOCKS = HERE.parent / "CLOCK_GENERIC_V1"''', '''GATE = HERE / "a4_action_gate_v24.py"
RUNNER = HERE / "a4_action_runner_v24.py"
CLOCKS = B3 / "CLOCK_GENERIC_V1"''')
swap('''ACTIONS = {"upload": ("UPLOAD_FINAL.json", "UPLOAD_REQUEST.md", "PASS"),
           "launch": ("LAUNCH_FINAL.json", "LAUNCH_REQUEST.md", "LAUNCHED"),
           "readback": ("READBACK_FINAL.json", "READBACK_REQUEST.md", "READBACK_PASS")}
TEXTS = "APPROVAL_TEXTS.json"''', '''ACTIONS = {"upload": ("UPLOAD_FINAL.json", "UPLOAD_REQUEST.md", "PASS"),
           "launch": ("LAUNCH_FINAL.json", "LAUNCH_REQUEST.md", "LAUNCHED"),
           **{"readback%d" % i: ("READBACK_R%d_FINAL.json" % i, "READBACK_R%d_REQUEST.md" % i, "READBACK_PASS")
              for i in (1, 2, 3)}}''')
swap('''    return {"same_account_processes": len(rows), "allowed_others": [r["args"][:80] for r in others],''',
     '''    return {"rows": rows, "same_account_processes": len(rows), "allowed_others": [r["args"][:80] for r in others],''')
swap('''    bindings = Path(bindings or BINDINGS).resolve()''', '''    c.require(bindings is not None, "the rerun's bindings folder is required")
    bindings = Path(bindings).resolve()''')
swap('''    runs = Path(out_root or HERE / "EXECUTION_V13") / plan["entry"]''', '''    runs = Path(out_root or HERE / "EXECUTION_V14") / plan["entry"]''')
swap("""if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))""", """if __name__ == "__main__":
    import argparse
    cli = argparse.ArgumentParser(description="one rerun action through gate and runner v24")
    cli.add_argument("action", choices=sorted(ACTIONS))
    cli.add_argument("review")
    cli.add_argument("--bindings", required=True)
    cli.add_argument("probe")
    cli.add_argument("vpn")
    cli.add_argument("clock")
    a = cli.parse_args()
    raise SystemExit(main(a.action, a.review, a.probe, a.vpn, a.clock, bindings=a.bindings))""")
# code review round 1: one strict review parser (item 1); the exact target's own processes in a readback probe and the
# monitor label (item 5); nonterminal readbacks recorded with occupancy retained (item 5)
swap('''    lines = path.read_bytes().decode("utf-8", "strict").splitlines()
    filled = [line.strip() for line in lines if line.strip()]
    verdicts = [line for line in lines if VERDICT_LINE.match(line)]
    if not filled or filled[0].strip("*").strip() != "VERDICT: PASS" or len(verdicts) != 1:''',
     '''    if not c.review_passes(path.read_bytes()):''')
swap('''def parse_probe(stdout, *, gpu_needed_mib=None, coexist=None):''',
     '''def parse_probe(stdout, *, gpu_needed_mib=None, coexist=None, own_root=None):''')
swap('''    own = {sshd[0]["pid"]} | {r["pid"] for r in rows if r["args"] in PROBE_CHAIN}''',
     '''    own = {sshd[0]["pid"]} | {r["pid"] for r in rows if r["args"] in PROBE_CHAIN}
    if own_root:  # a readback: the authorized target's own tree, by exact command lines and session (round 2 item 4)
        own |= c.target_tree(rows, own_root["identity"], own_root["spec_sha"], own_root["launch_sha"])''')
swap('''        rows.append({"pid": int(parts[0]), "ppid": int(parts[1]), "comm": parts[5], "args": parts[6]})''',
     '''        rows.append({"pid": int(parts[0]), "ppid": int(parts[1]), "sid": int(parts[2]), "comm": parts[5],
                     "args": parts[6]})''')
swap('''def check_review(path, required):
    """The binding review must PASS by its required first line and be the review of these exact files."""''',
     '''def check_review(path, required, request_pin):
    """The binding review must PASS by its required first line and be the review of these exact files, as listed in
    the review request record the user's approval pins (round 2 item 3)."""''')
swap('''    record = json.loads((path.parent / "REQUEST_RECORD.json").read_bytes())''',
     '''    record = json.loads(c.read_pin(request_pin))''')
swap('''    return {"path": str(path), "sha256": c.sha(path), "request_record": pin(path.parent / "REQUEST_RECORD.json")}''',
     '''    return {"path": str(path), "sha256": c.sha(path), "request_record": request_pin}''')
swap('''    same = sorted({p["pid"] for p in apps} & ({r["pid"] for r in rows} - shared_pids))''',
     '''    same = sorted({p["pid"] for p in apps} & ({r["pid"] for r in rows} - shared_pids - own))''')
swap('''def check_probe(folder, label, gpu_needed_mib, coexist=None):''',
     '''def check_probe(folder, label, gpu_needed_mib, coexist=None, own_root=None):''')
swap('''    summary = parse_probe(stdout_raw.decode("utf-8", "strict"), gpu_needed_mib=gpu_needed_mib, coexist=coexist)''',
     '''    summary = parse_probe(stdout_raw.decode("utf-8", "strict"), gpu_needed_mib=gpu_needed_mib, coexist=coexist,
                          own_root=own_root)''')
swap('''         out_root=None, bindings=None, probe_root=None, vpn_root=None, clock_root=None):''',
     '''         out_root=None, bindings=None, probe_root=None, vpn_root=None, clock_root=None, monitor_label=None,
         monitor_root=None):''')
swap('''           "clock_root": clock_root, "clock_label": clock_label,''',
     '''           "clock_root": clock_root, "clock_label": clock_label, "monitor_label": monitor_label,
           "monitor_root": Path(monitor_root) if monitor_root else HERE / "MONITORS",''')
swap('''    if plan["action"] == "task-readback" and entry.get("status") == "READBACK_PASS":
        result = gate_step(ex, ctx, "reconcile", lambda: [])''',
     '''    outcome = (entry.get("readback_result") or {}).get("outcome")
    nonterminal = {"RUNNING_BY_READBACK", "UNRESOLVED"}
    if plan["action"] == "task-readback" and entry.get("status") == "READBACK_PASS" and outcome != "UNRESOLVED":
        result = gate_step(ex, ctx, "reconcile", lambda: [])''')
swap('''        "target_released": plan["action"] != "task-readback" or (
            target_row.get("remote_occupancy") == "RELEASED"''',
     '''        "target_retained_if_nonterminal": plan["action"] != "task-readback" or outcome not in nonterminal or (
            target_row.get("remote_occupancy") in c.ACTIVE),
        "target_released": plan["action"] != "task-readback" or outcome in nonterminal or (
            target_row.get("remote_occupancy") == "RELEASED"''')
swap('''    cli.add_argument("clock")
    a = cli.parse_args()
    raise SystemExit(main(a.action, a.review, a.probe, a.vpn, a.clock, bindings=a.bindings))''',
     '''    cli.add_argument("clock")
    cli.add_argument("--monitor", help="monitor record label (required for readbacks)")
    a = cli.parse_args()
    raise SystemExit(main(a.action, a.review, a.probe, a.vpn, a.clock, bindings=a.bindings, monitor_label=a.monitor))''')
a, b = t.index("def prepare("), t.index("def open_and_run(")
t = t[:a] + (parts / "executor_v14_prepare.py").read_text(encoding="utf-8") + t[b:]
# ---- round 3 (2026-11-10, found by the 241 integrated walk): descendants of other-mainline processes.
# The probe classed a same-account process as the other mainline's only when its command line names the other
# mainline's root; a short-lived child of its job process (its periodic `nvidia-smi` query) was "unrecognized" and
# stopped the action. A descendant (by ppid, transitively) of an other-mainline process now belongs to the same job
# tree, but only while it holds no GPU memory; a descendant on the GPU stays unrecognized (human decision).
swap("""    shared = [r for r in rows if r["pid"] not in own and coexist and OTHER_MAINLINE_ROOT in r["args"]]
""", """    shared = [r for r in rows if r["pid"] not in own and coexist and OTHER_MAINLINE_ROOT in r["args"]]
    # round 3 review item 2: one shared attribution. The other mainline's processes are exactly the rows that
    # coexistence_evidence_v2.attribute assigns (own command line under its root, or a parent chain reaching such a
    # row); the coverage checks (waiter refusal, then GPU work needs a listed job) apply to the same rows
    if coexist:
        if c.coexist.OTHER_ROOT != OTHER_MAINLINE_ROOT:
            raise ValueError("coexistence root differs from the executor's other-mainline root")
        attributed = c.coexist.attribute([r for r in rows if r["pid"] not in own])
        shared = [r for r in rows if r["pid"] in attributed]
""")
swap("""v14 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): chain v24 (gate and""",
     """v14 round 3 (2026-11-10): the probe's other-mainline rows are exactly coexistence_evidence_v2.attribute's rows (own
command line under its root, or a parent chain reaching such a row), the same attribution the coverage checks use.
v14 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): chain v24 (gate and""")
# ---- round 3 review item 3: the review response must name the exact request record it reviewed
swap("""    if not c.review_passes(path.read_bytes()):
        raise ValueError("the first non-empty line must be VERDICT: PASS and no other verdict line may appear")
    record = json.loads(c.read_pin(request_pin))""", """    if not c.review_passes(path.read_bytes()):
        raise ValueError("the first non-empty line must be VERDICT: PASS and no other verdict line may appear")
    if c.reviewed_request(path.read_bytes()) != request_pin["sha256"]:  # round 3 item 3: reviewer-originated binding
        raise ValueError("the review response names another request record than the one the approval pins")
    record = json.loads(c.read_pin(request_pin))""")
# ---- amendment v5.2 (batch approval, RERUN_BATCH_APPROVAL_DESIGN_V4 §3.4, §3.6; first written for V2): for a member record the batch
# review covered the spec, which pins the code closure, limits, window and job records, and item 1's plans; this
# item's own plan, request, manifest and amended_state copy are derived artifacts, admitted by check_rerun_approval's
# rebuild-and-compare. The item's window and job-record files must be the spec's bytes.
swap("""    review = guarded(ex, "review", lambda: check_review(review_path, required, rerun["review_request"]))""",
     """    if rerun.get("batch_spec") is not None:  # amendment v5.2: a batch member
        guarded(ex, "window", lambda: c.check_batch_window(rerun["batch_spec"], digest(window_raw), records))
        required = {rerun["spec"]["path"]: rerun["spec"]["sha256"]}
    review = guarded(ex, "review", lambda: check_review(review_path, required, rerun["review_request"]))""")
# ---- amendment v5.2, RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7 [R3-1]: a member's probe and clock are the first calls of
# its fixed slots (entry, attempt 1, probe|clock) in the batch-call ledger (batch_call_v1, 241 site profile); the
# live policy accepts only the fixed ledger
swap("""         out_root=None, bindings=None, probe_root=None, vpn_root=None, clock_root=None, monitor_label=None,
         monitor_root=None):""", """         out_root=None, bindings=None, probe_root=None, vpn_root=None, clock_root=None, monitor_label=None,
         monitor_root=None, calls_root=None):""")
swap("""           "clock_root": clock_root, "clock_label": clock_label, "monitor_label": monitor_label,""",
     """           "clock_root": clock_root, "clock_label": clock_label, "monitor_label": monitor_label,
           "calls_root": Path(calls_root or HERE / "BATCH_CALLS").resolve(),""")
swap("""                        or ctx["clock_root"] != CLOCKS.resolve() or ctx["clock_label"].upper().startswith("TEST")):""",
     """                        or ctx["clock_root"] != CLOCKS.resolve() or ctx["clock_label"].upper().startswith("TEST")
                        or ctx["calls_root"] != (HERE / "BATCH_CALLS").resolve()):""")
swap("""    for path, kind in ((folder, "probe"), (vfolder, "vpn"), (cfolder, "clock")):
        if (path / "USED_BY.json").exists():""", """    if rerun.get("batch_spec") is not None:  # amendment v5.2 [R3-1]: the member's fixed call slots
        import batch_call_v1 as batch_call
        guarded(ex, "batch_calls", lambda: (
            batch_call.check_evidence(bindings, plan_pin, "probe", probe_label, folder / "PROBE.json", ctx["calls_root"]),
            batch_call.check_evidence(bindings, plan_pin, "clock", ctx["clock_label"], cfolder / "CLOCK_RECORD.json",
                                      ctx["calls_root"])))
    for path, kind in ((folder, "probe"), (vfolder, "vpn"), (cfolder, "clock")):
        if (path / "USED_BY.json").exists():""")
# ---- design v4 §3.6, code review round 1 item 1: a member's action expiry lies inside the batch validity, else
# the executor refuses before any gate step (the action limits and the run projection are unchanged)
swap("""    local_expiry = server_expiry - timedelta(seconds=offset)
""", """    local_expiry = server_expiry - timedelta(seconds=offset)
    if rerun.get("batch_spec") is not None:
        guarded(ex, "batch_validity", lambda: c.require(
            local_expiry <= c.instant(rerun["batch_valid_until_utc"]),
            "the action's expiry %s does not fit inside the batch validity %s"
            % (local_expiry.isoformat(), rerun["batch_valid_until_utc"])))
""")
# ---- amendment v5.4 (2026-11-12): the active-occupancy precheck uses common v24's certified view (the original task
# counts as released once its readback has a certified completion); the policy itself is unchanged
swap("""    active = {k for k, v in policy.items() if isinstance(v, dict) and v.get("remote_occupancy") in c.ACTIVE}""",
     """    active = {k for k, v in c.certified_view(policy).items()
              if isinstance(v, dict) and v.get("remote_occupancy") in c.ACTIVE}""")
dst.write_bytes(t.encode("utf-8"))
print("ok", len(t))
