def check_batch(spec):
    """The one run gated before anything starts: one of the 12 L/Q runs, cap exactly 57,600 s, identity and paths
    from rerun_identity. Returns the facts the scheduler needs."""
    load_closure(spec)
    from formal_training_boundary_v15 import check_budget  # noqa: F401  (closure import check)
    runs = spec["runs"]
    require(isinstance(runs, list) and len(runs) == 1, "a rerun spec holds exactly one run")
    require(spec.get("max_parallel") == MAX_PARALLEL and spec.get("poll_seconds") == POLL_SECONDS
            and spec.get("max_admissions") == MAX_ADMISSIONS, "scheduler controls differ")
    run_id = runs[0].get("run_id")
    require(run_id in LQ_RUN_IDS, "rerun limited to the 12 L/Q runs")
    out = Path(spec["batch_output_dir"])
    require(out.is_absolute() and out.name == "batch", "batch output directory differs")
    scope, entry = run_scope(spec, 0)
    request = scope["request"]
    match = re.fullmatch(r"a4_dr_k([123])_" + re.escape(run_id), request["attempt_id"])
    require(match is not None, "rerun attempt identity differs")
    identity = rerun_identity(run_id, int(match.group(1)), out.parent.parent)
    require(identity["task_root"] == str(out.parent) and entry["output_dir"] == identity["output_dir"]
            and entry["request"]["path"] == identity["request"] and entry["policy"]["path"] == identity["policy"]
            and request["output_dir"] == identity["output_dir"], "rerun paths differ from rerun_identity")
    training = request["training"]
    require((training["diagnostic_variant"], training["head"], training["seed"]) == LQ_GRID[run_id],
            "rerun training identity differs from the run ID")
    require(request["limits"]["seconds"] == RERUN_SECONDS and scope["auth"]["limits"] == request["limits"],
            "rerun cap must be exactly 57,600 s in request and authorization")
    expiry = datetime.fromisoformat(scope["auth"]["expires_at"])
    require(expiry.tzinfo is not None, "authorization expiry must carry a timezone")
    return {"cap": request["limits"]["gpu_memory_cap_mib"], "T": RERUN_SECONDS, "expiry": expiry,
            "run_id": run_id, "k": identity["k"]}


def run_one(spec, index, admission, admitted, supervised_deadline, auth_deadline, expires_at):
    """The reviewed single-run path, preceded by the entry check of design v10.1 §6 step 5."""
    load_closure(spec)
    now_mono = time.monotonic()
    now_utc = datetime.now(timezone.utc)
    expiry = datetime.fromisoformat(expires_at)
    values = {"elapsed_s": now_mono - admitted, "remaining_supervised_s": supervised_deadline - now_mono,
              "remaining_auth_monotonic_s": auth_deadline - now_mono,
              "remaining_auth_wall_s": (expiry - now_utc).total_seconds()}
    failed = [name for name, ok in (
        ("elapsed", 0 <= values["elapsed_s"] <= SPAWN_LIMIT),
        ("supervised", values["remaining_supervised_s"] >= RERUN_SECONDS + ENTRY_MARGIN),
        ("auth_monotonic", values["remaining_auth_monotonic_s"] >= RERUN_SECONDS + ENTRY_MARGIN),
        ("auth_wall", values["remaining_auth_wall_s"] >= RERUN_SECONDS + ENTRY_MARGIN)) if not ok]
    if failed:
        raise SpawnLate(dict(values, status=SPAWN_LATE, failed_checks=failed, admitted_monotonic=admitted,
                             now_monotonic=now_mono, supervised_deadline_monotonic=supervised_deadline,
                             auth_deadline_monotonic=auth_deadline, auth_expires_at=expires_at,
                             now_utc=now_utc.isoformat(), admission=admission))
    started = now_mono
    from formal_data_supervisor_v3 import bounded_call
    from formal_training_boundary_v15 import check_budget
    from formal_training_run_v15 import GpuCapacityError, accept_candidate, observe_gpu, training_worker
    scope, entry = run_scope(spec, index)
    request = scope["request"]
    require(datetime.fromisoformat(scope["auth"]["expires_at"]) == expiry
            and request["limits"]["seconds"] == RERUN_SECONDS, "run-one expiry or cap differs from the scheduler's")
    deadline = min(started + RERUN_SECONDS, auth_deadline, supervised_deadline)
    check_budget(deadline, scope["auth"]["expires_at"])
    cap = request["limits"]["gpu_memory_cap_mib"]
    evidence_dir = Path(entry["output_dir"]).parent / ("gpu_checks_a%d" % admission)
    evidence_dir.mkdir(parents=False, exist_ok=False)
    try:
        startup = observe_gpu(cap, "startup", evidence_dir)
    except GpuCapacityError as exc:
        raise GpuRefused(exc.observation) from exc
    scope.update(gpu_startup_observation=startup, gpu_evidence_dir=str(evidence_dir),
                 gpu_lock_path=str(Path(spec["batch_output_dir"]) / "gpu_check.lock"))
    check_budget(deadline, scope["auth"]["expires_at"])
    try:
        candidate = bounded_call(training_worker, (scope, deadline), deadline)
    except (ValueError, RuntimeError) as exc:
        post = evidence_dir / "post_load.json"
        if post.is_file() and not Path(entry["output_dir"]).exists():
            observation = json.loads(post.read_bytes())
            if observation.get("decision") in {"INSUFFICIENT", "UNKNOWN"}:
                raise GpuRefused(observation) from exc
        raise
    checks = {phase: hashlib.sha256((evidence_dir / (phase + ".json")).read_bytes()).hexdigest()
              for phase in ("startup", "post_load")}
    return dict(accept_candidate(scope, candidate, deadline), gpu_checks_sha256=checks,
                run_id=entry["run_id"], admission=admission)

