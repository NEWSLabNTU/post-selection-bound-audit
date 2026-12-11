def prepare(ex, ctx, review_path, probe_root, probe_label, vpn_root, vpn_label):
    plan, plan_pin, request_pin, policy_path = ctx["plan"], ctx["plan_pin"], ctx["request_pin"], ctx["policy_path"]
    if ctx["live"] and (probe_root != PROBES.resolve() or probe_label.upper().startswith("TEST")
                        or vpn_root != VPNS.resolve() or vpn_label.upper().startswith("TEST")
                        or ctx["clock_root"] != CLOCKS.resolve() or ctx["clock_label"].upper().startswith("TEST")):
        ex.refuse("inputs", "the live policy accepts only real probes under SERVER_PROBES, real VPN checks under "
                            "VPN_CHECKS and real clock entries under CLOCK_GENERIC_V1")
    bindings = ctx["bindings"]
    approval_path, window_path = (bindings / RERUN_APPROVAL).resolve(), (bindings / WINDOW_FILE).resolve()
    record_raw = guarded(ex, "approval_record", lambda: approval_path.read_bytes())
    window_raw = guarded(ex, "window", lambda: window_path.read_bytes())
    rerun = guarded(ex, "approval_record", lambda: c.check_rerun_approval(json.loads(record_raw), plan, plan_pin["sha256"]))
    window = guarded(ex, "window", lambda: json.loads(window_raw))
    guarded(ex, "review", lambda: c.require(
        Path(review_path).resolve() == Path(rerun["review_response"]["path"]).resolve()
        and c.sha(review_path) == rerun["review_response"]["sha256"], "review differs from the approval's review pin"))
    records = guarded(ex, "coexistence", lambda: coexistence_records(window, bindings))
    manifest_pin = plan["payload"].get("manifest") if plan["action"] == "task-launch" else None
    required = {str(Path(__file__).resolve()): c.sha(__file__), request_pin["path"]: request_pin["sha256"],
                plan_pin["path"]: plan_pin["sha256"], str(window_path): digest(window_raw),
                **{str(path.resolve()): c.sha(path) for path in (GATE, RUNNER)},
                **{item[key]["path"]: item[key]["sha256"] for item in records.values() for key in ("decision", "reply")}}
    if manifest_pin is not None:
        manifest = guarded(ex, "manifest", lambda: c.json_pin(manifest_pin))
        required.update({manifest_pin["path"]: manifest_pin["sha256"],
                         manifest["amended_state"]["path"]: manifest["amended_state"]["sha256"]})
    review = guarded(ex, "review", lambda: check_review(review_path, required, rerun["review_request"]))
    ex.note("review", "OK", review=review, plan=plan_pin, approval_record=pin(approval_path))
    if os.path.lexists(ctx["claim"]):  # checked before any input is claimed; the exclusive create below is the guard
        ex.refuse("init_claim", "init was already claimed for this entry (%s); no second init, ever" % ctx["claim"])
    gpu_needed = 10240 if plan["action"] == "task-launch" else None  # launch only with cap + margin free
    folder = guarded(ex, "probe", lambda: input_dir(probe_root, probe_label, "probe"))
    vfolder = guarded(ex, "vpn", lambda: input_dir(vpn_root, vpn_label, "VPN check"))
    cfolder = guarded(ex, "clock", lambda: input_dir(ctx["clock_root"], ctx["clock_label"], "clock"))
    for path, kind in ((folder, "probe"), (vfolder, "vpn"), (cfolder, "clock")):
        if (path / "USED_BY.json").exists():
            ex.refuse(kind, "%s already used by another action (single use)" % kind)
    own_root = None
    if plan["action"] == "task-readback":  # only the authorized target's own tree, by verified identity (round 2)
        target_plan = c.json_pin(plan["payload"]["target_plan"])
        launch_result = (c.read_policy(policy_path)[0].get(plan["payload"]["target_entry"]) or {}).get("launch_result")
        own_root = {"identity": c.action_kind(plan)[1][0],
                    "spec_sha": target_plan["payload"]["files"]["task_spec.json"]["sha256"],
                    "launch_sha": (launch_result or {}).get("launch_sha256")}
    record, finished, summary, inspection = guarded(ex, "probe", lambda: check_probe(folder, probe_label, gpu_needed,
                                                                                    True, own_root))
    probe_stdout = (folder / "stdout.txt").read_bytes()
    processes = coexist.classify(*coexist.parse_rows(probe_stdout.decode("utf-8", "strict")))  # same as the gate's
    monitor_pin, monitor_not_before = None, None
    if plan["action"] == "task-readback":
        monitor_pin, monitor_not_before = guarded(ex, "monitor", lambda: monitor_evidence(ctx, plan))
    vpn_record, observed, vpn_pin = guarded(ex, "vpn", lambda: check_vpn(vfolder, vpn_label))
    ctx.update(probe_finished=finished, vpn_observed=observed)
    fresh(ex, ctx, "before_init")
    claim = canonical({"entry": plan["entry"], "at_utc": now().isoformat(), "out": str(ex.out)})
    for path, kind in ((folder, "probe_claim"), (vfolder, "vpn_claim"), (cfolder, "clock_claim")):
        guarded(ex, kind, lambda path=path: new_file(path / "USED_BY.json", claim))
    ex.note("inputs", "OK", probe_label=probe_label, probe_summary={k: v for k, v in summary.items() if k != "rows"},
            inspection=inspection, vpn_label=vpn_label, vpn_escalated_call=vpn_record["escalated_call"],
            vpn_evidence=vpn_pin, other_mainline=processes)

    policy, policy_sha = guarded(ex, "policy_precheck", lambda: c.read_policy(policy_path))
    active = {k for k, v in policy.items() if isinstance(v, dict) and v.get("remote_occupancy") in c.ACTIVE}
    allowed = {plan["payload"]["target_entry"]} if plan["action"] == "task-readback" else set()
    if [k for k, v in policy.items() if isinstance(v, dict) and v.get("execution_forbidden") is False] or \
            active != allowed:
        ex.refuse("policy_precheck", "an action is open, or the active occupancies %s are not exactly %s"
                  % (sorted(active), sorted(allowed)))
    if plan["entry"] in policy:
        ex.refuse("policy_precheck", "entry already present in the policy")
    guarded(ex, "policy_precheck", lambda: (c.conflict(policy, plan), c.dependencies(policy, plan)))
    if plan["action"] == "task-launch":  # design §3.1 precondition 2: recompute the next step on the current policy
        state = guarded(ex, "amended_state", lambda: amended.decide(policy_path, ctx["record"].parent.parent))
        guarded(ex, "amended_state", lambda: c.require(
            state["outcome"] == "NEXT_ATTEMPT" and state["run_id"] == manifest["run_id"] and state["k"] == manifest["k"]
            and state["view_sha256"] == manifest["view_sha256"] == c.ledger_view_sha(policy),
            "the next step on the current policy differs from the approved manifest"))
        ex.note("amended_state", "OK", next_step=state["outcome"], run_id=state["run_id"], k=state["k"],
                view_sha256=state["view_sha256"])
    ex.note("policy_precheck", "OK", policy_sha256=policy_sha)
    clock_pin = guarded(ex, "clock", lambda: check_clock(policy, ctx["clock_root"], ctx["clock_label"]))
    clock = guarded(ex, "clock", lambda: c.json_pin(clock_pin, canonical_required=False))
    ex.note("clock", "OK", clock_label=ctx["clock_label"], clock_measurement=clock_pin)
    offset = clock["server_clock_offset_seconds"]
    margin = math.ceil(clock["round_trip_seconds"]) + 330
    required_seconds = c.action_seconds(plan) + margin
    needed = max(60, -(-required_seconds // 60))
    window_left = guarded(ex, "window", lambda: coexist.check_window(window, required_seconds, utcnow()))
    remaining = int(window_left // 60)
    guarded(ex, "coexistence", lambda: coexist.check_coverage(processes, set(window["listed_gpu_jobs"]), True))
    flags = coexist.approval_flags(processes, window["listed_gpu_jobs"])
    ex.note("window", "OK", remaining_minutes=remaining, needed_minutes=needed, flags=flags)
    ctx.update(quiet_end=utc(window["window_start_utc"]) + timedelta(minutes=window["minutes"]), quiet_needed=needed)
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
        "user_approval_verbatim": rerun["user_reply_verbatim"],
        "occupancy_window_id": c.HOLD, "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
        "expires_at": local_expiry.isoformat(), "server_expires_at": server_expiry.isoformat(),
        "vpn_evidence": vpn_pin, "clock_measurement": clock_pin, c.QUIET: remaining,
        c.RUNNING: flags[c.RUNNING], c.GPU_QUIET: flags[c.GPU_QUIET],
        "rerun_approval": pin(approval_path),
        "coexistence": {"listed_gpu_jobs": window["listed_gpu_jobs"], "records": records,
                        "window_confirmation": pin(window_path), "observed": processes,
                        "probe": {"record": pin(folder / "PROBE.json"), "stdout": pin(folder / "stdout.txt"),
                                  "inspection": pin(folder / "INSPECTION.json"), "used_by": pin(folder / "USED_BY.json")}},
        "monitor": monitor_pin, "monitor_not_before": monitor_not_before}
    guarded(ex, "approval", lambda: new_file(ex.out / "APPROVAL_V1.json", canonical(approval)))
    approval_pin = pin(ex.out / "APPROVAL_V1.json")
    cutoff = guarded(ex, "approval_precheck", lambda: c.validate_approval(
        c.json_pin(approval_pin), plan, plan_pin["sha256"], request_pin["sha256"], at_open=True,
        policy=c.read_policy(policy_path)[0], record_root=ctx["record"].parent.parent))
    ex.note("approval_precheck", "OK", approval=approval_pin, server_cutoff=cutoff.isoformat())
    guarded(ex, "approval", lambda: new_file(ex.out / "APPROVAL_BASIS_V1.json", canonical({
        "rerun_approval": pin(approval_path), "probe": pin(folder / "PROBE.json"), "probe_stdout": pin(folder / "stdout.txt"),
        "inspection": inspection, "vpn_method_record": pin(vfolder / "METHOD_RECORD.json"), "vpn_evidence": vpn_pin,
        "clock": clock_pin, "policy_sha256_before": policy_sha, "review": review, "window": pin(window_path)})))
    ctx.update(expected_sha=policy_sha, approval_pin=approval_pin)
    fresh(ex, ctx, "before_init")
    claim_raw = canonical({"entry": plan["entry"], "plan_sha256": plan_pin["sha256"], "run": str(ex.out),
                           "claimed_at_utc": now().isoformat(), "policy_sha256_before": policy_sha})

    def claim():
        ctx["claim"].parent.mkdir(parents=True, exist_ok=True)
        new_file(ctx["claim"], claim_raw)  # exclusive: a concurrent run that passed the prechecks too stops here
    guarded(ex, "init_claim", claim)
    ctx["init_claimed"] = True
    ex.note("init_claim", "OK", claim={"path": str(ctx["claim"]), "sha256": digest(claim_raw)})
    if gate_step(ex, ctx, "init", lambda: ["--request", request_pin["path"],
                                           "--request-sha256", request_pin["sha256"]]) != "OK":
        ex.refuse("init", "gate init failed or did not chain; open not attempted")


def coexistence_records(window, bindings):
    """Job reply records for the GPU jobs the window confirmation lists (design §5.3). CL107 uses decision V3 and
    its sibling reply; any later job uses COEXISTENCE_<job>_DECISION.json and COEXISTENCE_<job>_REPLY.md in the
    action's bindings."""
    records = {}
    for job in window["listed_gpu_jobs"]:
        if job == coexist.CL107_JOB:
            decision, reply = COEXIST_DIR / DECISION_FILE, COEXIST_DIR / REPLY_FILE
        else:
            decision, reply = bindings / ("COEXISTENCE_%s_DECISION.json" % job), bindings / ("COEXISTENCE_%s_REPLY.md" % job)
        coexist.load_record(decision, reply, job)  # the record must authorize exactly this job
        records[job] = {"decision": pin(decision), "reply": pin(reply)}
    return records


def monitor_evidence(ctx, plan):
    """The monitor record timing this readback (design §5.2; round 2 item 6). `_r1` may go without one after the
    launch window has ended (validate_approval's readback_timing decides); otherwise the record must be the exact
    monitor of this task after the policy-pinned predecessor finished, showing its own state."""
    identity, index = c.action_kind(plan)[1]
    if ctx["monitor_label"] is None:
        c.require(index == 1, "_r2 and _r3 need --monitor <label>")
        return None, None
    c.require(c.vpn_label_ok(ctx["monitor_label"]), "monitor label differs")
    policy, _ = c.read_policy(ctx["policy_path"])
    before = identity["entry"] if index == 1 else identity["readbacks"][index - 2]
    summary = c.predecessor_summary(policy, before, ctx["record"].parent.parent)
    not_before = utc(summary["local_finished_at"])
    folder = ctx["monitor_root"] / identity["entry"] / ctx["monitor_label"]
    c.check_monitor(folder, identity, not_before, utcnow(), policy[identity["entry"]]["task_marker"])
    return pin(folder / "MONITOR.json"), not_before.isoformat()
