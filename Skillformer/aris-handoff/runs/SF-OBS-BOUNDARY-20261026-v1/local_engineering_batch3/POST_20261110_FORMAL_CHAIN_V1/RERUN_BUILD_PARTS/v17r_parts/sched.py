def sample():
    """One paired clock sample, read back to back."""
    return time.monotonic(), datetime.now(timezone.utc)


def evaluate_guard(stamp, d_mono, d_utc, expiry, seconds):
    """All four admission conditions on one sample (design v10.1 §6 steps 2 and 2a). A clock mismatch takes
    precedence over every deadline condition."""
    mono, utc = stamp
    remaining_mono = d_mono - mono
    remaining_utc = (d_utc - utc).total_seconds()
    remaining_auth = (expiry - utc).total_seconds()
    required = seconds + GUARD_MARGIN
    checks = {"clock": abs(remaining_utc - remaining_mono) <= CLOCK_TOLERANCE,
              "supervised_mono": remaining_mono >= required, "supervised_utc": remaining_utc >= required,
              "auth": remaining_auth >= required}
    outcome = "CLOCK_STOP" if not checks["clock"] else ("PASS" if all(checks.values()) else "DEADLINE")
    return {"outcome": outcome, "failed": sorted(k for k, ok in checks.items() if not ok),
            "sampled_monotonic": mono, "sampled_at_utc": utc.isoformat(),
            "supervised_deadline_monotonic": d_mono, "supervised_deadline_utc": d_utc.isoformat(),
            "auth_expires_at": expiry.isoformat(), "remaining_supervised_s": remaining_mono,
            "remaining_supervised_utc_s": remaining_utc, "remaining_auth_s": remaining_auth, "required_s": required}


def schedule(spec, spec_path, spec_sha, d_mono, d_utc, out):
    """The rerun scheduler. Returns the result dict (also written to batch_result.json)."""
    info = check_batch(spec)  # first: it checks the closure and puts the bundle on sys.path (-I leaves it off)
    from formal_training_run_v15 import GPU_MARGIN_MIB
    cap, seconds, expiry, run_id = info["cap"], info["T"], info["expiry"], info["run_id"]
    out.mkdir(parents=False, exist_ok=False)  # created only after the run passed its gate; never reused
    state = {"schema": STATE_SCHEMA, "started_at_utc": datetime.now(timezone.utc).isoformat(),
             "supervised_deadline_monotonic": d_mono, "supervised_deadline_utc": d_utc.isoformat(),
             "auth_expires_at": expiry.isoformat(), "T": seconds, "stop_sample": None,
             "runs": {run_id: {"status": "PENDING", "admissions": [], "exit_code": None}}, "admission_log": []}
    row = state["runs"][run_id]
    output = Path(spec["runs"][0]["output_dir"])
    pending, child = True, None
    atomic_json(out / STATE, state)

    def stop(status, guard):
        row["status"] = status
        state["stop_sample"] = guard
        atomic_json(out / STATE, state)

    while pending or child is not None:
        if child is not None:
            exited = leader_exited(child["process"])
            if exited or time.monotonic() > child["deadline"]:
                code = end_groups([child["process"]], 0.0 if exited else OVERDUE_GRACE)[0]
                child["logs"].join(LOG_JOIN_SECONDS)
                admission = row["admissions"][-1]
                admission.update(exit_code=code, finished_at_utc=datetime.now(timezone.utc).isoformat(),
                                 finished_monotonic=time.monotonic(), overdue_terminated=not exited)
                row["exit_code"] = code
                child = None
                if code in (3, 5) and not output.exists():
                    if len(row["admissions"]) < spec["max_admissions"]:
                        row["status"], pending = READMIT_STATUS[code], True
                    else:
                        row["status"] = EXHAUSTED_STATUS[code]
                else:
                    row["status"] = "CHILD_EXIT0" if code == 0 else "CHILD_FAILED"
                atomic_json(out / STATE, state)
        if not pending and child is None:
            break
        if pending and child is None:
            guard = evaluate_guard(sample(), d_mono, d_utc, expiry, seconds)
            if guard["outcome"] != "PASS":
                stop("CLOCK_INCONSISTENT_NOT_SPAWNED" if guard["outcome"] == "CLOCK_STOP" else "NOT_STARTED_DEADLINE",
                     guard)
                pending = False
                continue
            check = admission_check(cap, {}, GPU_MARGIN_MIB)
            state["admission_log"].append(dict(check, at_utc=datetime.now(timezone.utc).isoformat()))
            state["admission_log"] = state["admission_log"][-500:]
            if check["decision"] == "ADMIT":
                stamp = sample()  # the admission's own sample: guard, T_cap and the child's lateness all use it
                guard = evaluate_guard(stamp, d_mono, d_utc, expiry, seconds)
                if guard["outcome"] != "PASS":
                    stop("CLOCK_INCONSISTENT_NOT_SPAWNED" if guard["outcome"] == "CLOCK_STOP"
                         else "NOT_STARTED_DEADLINE", guard)
                    pending = False
                    continue
                auth_mono = stamp[0] + (expiry - stamp[1]).total_seconds()
                number = len(row["admissions"]) + 1
                log_dir = output.parent
                log_dir.mkdir(parents=True, exist_ok=True)
                sinks = [open(log_dir / ("child_a%d_%s.bin" % (number, name)), "xb") for name in ("stdout", "stderr")]
                env = dict(os.environ, OMP_NUM_THREADS="4", MKL_NUM_THREADS="4")
                process = subprocess.Popen(
                    [sys.executable, "-I", "-B", str(Path(__file__).resolve()), "run-one", "--spec", str(spec_path),
                     "--spec-sha256", spec_sha, "--index", "0", "--admission", str(number),
                     "--admitted-monotonic", repr(stamp[0]), "--supervised-deadline-monotonic", repr(d_mono),
                     "--auth-deadline-monotonic", repr(auth_mono), "--auth-expires-at", expiry.isoformat()],
                    stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                    preexec_fn=child_setup)
                child = {"process": process, "deadline": stamp[0] + SPAWN_LIMIT + seconds + CHILD_GRACE,
                         "logs": BoundedLogs([(process.stdout, sinks[0]), (process.stderr, sinks[1])])}
                row["status"], pending = "RUNNING", False  # admitted: only an exit 3/5 before training re-queues it
                row["admissions"].append({
                    "admission": number, "pid": process.pid, "started_at_utc": stamp[1].isoformat(),
                    "started_monotonic": stamp[0], "check": check, "overdue_terminated": False,
                    "guard": dict(guard, auth_deadline_monotonic=auth_mono)})
                atomic_json(out / STATE, state)
                continue
        if time.monotonic() >= d_mono:
            break
        time.sleep(min(spec["poll_seconds"] if pending and child is None else 5.0,
                       max(0.0, d_mono - time.monotonic())))
    if child is not None:  # batch deadline: cannot happen under the guard; handled as in v17
        code = end_groups([child["process"]], DEADLINE_GRACE)[0]
        child["logs"].join(LOG_JOIN_SECONDS)
        row.update(status="TERMINATED_AT_BATCH_DEADLINE", exit_code=code)
        row["admissions"][-1].update(exit_code=code, finished_at_utc=datetime.now(timezone.utc).isoformat(),
                                     finished_monotonic=time.monotonic(), overdue_terminated=False)
        atomic_json(out / STATE, state)
    result = dict(state, schema=RESULT_SCHEMA, finished_at_utc=datetime.now(timezone.utc).isoformat(),
                  gpu_memory_cap_mib=cap)
    atomic_json(out / RESULT, result)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("batch", "run-one"))
    parser.add_argument("--spec", required=True)
    parser.add_argument("--spec-sha256", required=True)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--supervised-deadline", type=float)
    parser.add_argument("--supervised-deadline-utc")
    parser.add_argument("--index", type=int)
    parser.add_argument("--admission", type=int)
    parser.add_argument("--admitted-monotonic", type=float)
    parser.add_argument("--supervised-deadline-monotonic", type=float)
    parser.add_argument("--auth-deadline-monotonic", type=float)
    parser.add_argument("--auth-expires-at")
    args = parser.parse_args(argv)
    try:
        spec = json.loads(pin({"path": args.spec, "sha256": args.spec_sha256}))
        if args.mode == "batch":
            if args.preflight_only:
                check_batch(spec)
                result = {"status": "DIAG_RERUN_PREFLIGHT_ONLY_NO_EXECUTION", "arrays_read": False, "gpu_used": False}
            else:
                require(spec["per_task_user_execution_authorized"] is True, "rerun execution not separately approved")
                require(args.supervised_deadline is not None and math.isfinite(args.supervised_deadline)
                        and args.supervised_deadline_utc is not None, "both supervisor deadlines required")
                d_utc = datetime.fromisoformat(args.supervised_deadline_utc)
                require(d_utc.tzinfo is not None, "UTC deadline must carry a timezone")
                out = Path(spec["batch_output_dir"])
                require(out.is_absolute() and out.parent.is_dir() and not out.exists(),
                        "batch output directory differs")
                result = schedule(spec, Path(args.spec), args.spec_sha256, args.supervised_deadline, d_utc, out)
                result = {"status": "BATCH_SCHEDULER_COMPLETE",
                          "runs": {k: v["status"] for k, v in result["runs"].items()}}
        else:
            require(spec["per_task_user_execution_authorized"] is True, "rerun execution not separately approved")
            values = (args.admitted_monotonic, args.supervised_deadline_monotonic, args.auth_deadline_monotonic)
            require(args.index == 0 and type(args.admission) is int and 1 <= args.admission <= MAX_ADMISSIONS
                    and all(v is not None and math.isfinite(v) for v in values) and args.auth_expires_at,
                    "run-one arguments differ")
            result = run_one(spec, args.index, args.admission, *values, args.auth_expires_at)
    except SpawnLate as exc:
        print(json.dumps(exc.record, sort_keys=True))
        return 5
    except GpuRefused as exc:
        observation = exc.observation
        print(json.dumps({"status": GPU_INSUFFICIENT, "phase": observation["phase"],
                          "retry": False, "observation": observation}, sort_keys=True))
        return 3
    except (OSError, ValueError, KeyError, TypeError, ImportError, RuntimeError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
