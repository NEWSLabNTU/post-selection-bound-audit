"""Derive a4_detached_supervisor_v15.py from v14 by exact, asserted replacements (design v10.1 §2.2, §7, §4.0)."""
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
t = src.read_text(encoding="utf-8")


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:90])
    t = t.replace(old, new)


swap('''v14 (2026-11-08 diagnostic batch): adds the stage `diag_batch` (stage v17 `batch` mode); raw/output_only unchanged.''',
     '''v15 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): serves only the stage
`diag_rerun` (stage v17r, one run). Differences from v14:
- the stage runs from this file's own bundle as `a4_remote_stage_v17r.py batch` with both deadlines:
  `--supervised-deadline` = origin + timeouts.inner and `--supervised-deadline-utc` derived from the launch receipt's
  paired sample `launch_clock_pair` (D_utc = pair.utc + (D_mono - pair.monotonic)); the stage derives neither;
- the result body carries `server_started_monotonic` (the receipt pair's monotonic), `child_started_monotonic`,
  `child_finished_monotonic` and `terminal_finished_monotonic` beside the UTC fields (monotonic interval check);
- each run's class also attests `training_dir_present` and, per admission m, `gpu_checks_dir_present[m]` (lstat);
- the not-started classes include NOT_STARTED_SPAWN_LATE and CLOCK_INCONSISTENT_NOT_SPAWNED (no training/);
- raw/output_only stages are refused.
v14 (2026-11-08 diagnostic batch): adds the stage `diag_batch` (stage v17 `batch` mode); raw/output_only unchanged.''')
swap('import time\nfrom datetime import datetime, timezone\n', 'import time\nfrom datetime import datetime, timedelta, timezone\n')
swap('BATCH_STAGE = "diag_batch"\nBATCH_RUNS = 18\n',
     'BATCH_STAGE = "diag_rerun"\nBATCH_RUNS = 1\nSTAGE_FILE = "a4_remote_stage_v17r.py"\n'
     'NOT_STARTED = {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_SPAWN_LATE", "CLOCK_INCONSISTENT_NOT_SPAWNED"}\n')
# monotonic timing in the result body
swap('''              "verified_files": launch["verified_files"], "artifacts": {}, "task_stderr": None}''',
     '''              "verified_files": launch["verified_files"], "artifacts": {}, "task_stderr": None,
              "server_started_monotonic": launch["launch_clock_pair"]["monotonic"], "child_started_monotonic": None,
              "child_finished_monotonic": None, "terminal_finished_monotonic": None}''')
swap('''                             cwd=root, env=remote.child_environment(root), close_fds=True, shell=False)
''', '''                             cwd=root, env=remote.child_environment(root), close_fds=True, shell=False)
    result["child_started_monotonic"] = time.monotonic()
''')
swap('''            if result["child_exit"] is not None and result["child_finished_at"] is None:
                result["child_finished_at"] = stamp()''',
     '''            if result["child_exit"] is not None and result["child_finished_at"] is None:
                result["child_finished_at"] = stamp()
                result["child_finished_monotonic"] = time.monotonic()''')
swap('''    result["child_finished_at"] = result["child_finished_at"] or (
        stamp() if result["child_exit"] is not None else None)''',
     '''    result["child_finished_at"] = result["child_finished_at"] or (
        stamp() if result["child_exit"] is not None else None)
    if result["child_exit"] is not None and result["child_finished_monotonic"] is None:
        result["child_finished_monotonic"] = time.monotonic()''')
swap('''    result["server_finished_at"] = stamp()
    body = {"schema": RESULT_SCHEMA, "task": result, "cleanup": sweeps}''',
     '''    result["server_finished_at"] = stamp()
    result["terminal_finished_monotonic"] = time.monotonic()  # finalised just before result.json is written
    body = {"schema": RESULT_SCHEMA, "task": result, "cleanup": sweeps}''')
# classification
swap('''def classify_run(run_root, scheduler_status, head):''', '''def classify_run(run_root, scheduler_status, head, admissions):''')
swap('''    elif not training.exists() and scheduler_status in {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE"}:''',
     '''    elif not os.path.lexists(training) and scheduler_status in NOT_STARTED:''')
swap('''        proc.require(status in {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE"} and not files,
                     "a run without a directory must be a not-started run")
        return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": {}}''',
     '''        proc.require(status in NOT_STARTED and not files and admissions == 0,
                     "a run without a directory must be a not-started run with no admission")
        return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": {},
                "training_dir_present": False, "gpu_checks_dir_present": {}}''')
swap('''    logs = {p.name: file_pin(p) for p in sorted(run_root.glob("child_a*_std*.bin"))}
    return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": logs}''',
     '''    logs = {p.name: file_pin(p) for p in sorted(run_root.glob("child_a*_std*.bin"))}
    present = {str(m): os.path.lexists(run_root / ("gpu_checks_a%d" % m)) for m in range(1, admissions + 1)}
    return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": logs,
            "training_dir_present": os.path.lexists(training), "gpu_checks_dir_present": present}''')
swap('''        classes[entry["run_id"]] = classify_run(run_root, summary["runs"][entry["run_id"]]["status"],
                                                heads[entry["run_id"]])''',
     '''        classes[entry["run_id"]] = classify_run(run_root, summary["runs"][entry["run_id"]]["status"],
                                                heads[entry["run_id"]],
                                                len(summary["runs"][entry["run_id"]]["admissions"]))''')
# main: stage and command
swap('''and (launch["stage"] in HEADS or launch["stage"] == BATCH_STAGE)''', '''and launch["stage"] == BATCH_STAGE''')
swap('''    if launch["stage"] == BATCH_STAGE:
        command = [sys.executable, "-I", "-B", str(bundle / "a4_remote_stage_v17.py"), "batch",
                   "--spec", str(root / "task_spec.json"), "--spec-sha256", launch["files"]["task_spec.json"],
                   "--supervised-deadline", str(deadline)]
    else:
        command = [sys.executable, "-I", "-B", str(bundle / "a4_remote_stage_v16.py"), launch["stage"],
                   "--spec", str(root / "task_spec.json"), "--spec-sha256", launch["files"]["task_spec.json"],
                   "--supervised-deadline", str(deadline)]''',
     '''    command = [sys.executable, "-I", "-B", str(bundle / STAGE_FILE), "batch",
               "--spec", str(root / "task_spec.json"), "--spec-sha256", launch["files"]["task_spec.json"],
               "--supervised-deadline", repr(deadline),
               "--supervised-deadline-utc", supervised_deadline_utc(launch, deadline).isoformat()]''')
swap('''def file_pin(path):''', '''def supervised_deadline_utc(launch, deadline):
    """D_utc from the authenticated receipt's paired sample (design v10.1 §4.0); accept v15 uses the same formula."""
    pair = launch["launch_clock_pair"]
    proc.require(isinstance(pair, dict) and set(pair) == {"utc", "monotonic"}
                 and isinstance(pair["monotonic"], float) and launch["origin"] <= pair["monotonic"] <= deadline,
                 "launch clock pair differs")
    return instant(pair["utc"]) + timedelta(seconds=deadline - pair["monotonic"])


def file_pin(path):''')
# ---- round 3 (2026-11-10, found by the 241 integrated walk): the watchdog's cancel check retries on uncertainty.
# v14/v15 took ONE cancel census right after the supervisor exited; any uncertainty (for example a just-exited
# descendant still a zombie, which the scan counts as unknown) made it give up and sleep until the term deadline, so
# the clearance proof (watchdog.json) came only ~action_seconds after launch even for a run that ended in hours.
# Now: a clear census ends with NOT_NEEDED as before; a census with a live marker-carrying process (other than the
# watchdog) goes to the term phase as before; a census with only uncertainty (unknown/unreadable, no active process)
# is retried every CANCEL_RETRY_SECONDS until the term deadline, after which the unchanged term phase runs. Only the
# first and the last CANCEL_KEEP - 1 cancel censuses are kept (the proof uses the last one).
swap('''WATCHDOG_SCHEMA = "skillformer_a4_detached_watchdog_v2"''',
     '''WATCHDOG_SCHEMA = "skillformer_a4_detached_watchdog_v2"
CANCEL_RETRY_SECONDS = 1.0  # round 3: an uncertain cancel census is retried at this interval until term
CANCEL_KEEP = 4  # round 3: cancel censuses kept in the proof (the first and the last three)''')
swap('''            while time.monotonic() < limits["term"]:
                reap()
                if note == b"1" and child.poll() is not None:
                    reap()
                    scan_end = min(limits["term"], time.monotonic() + proc.SWEEP_SECONDS)
                    census = proc.scan(scope, scan_end, session=test_session, task_session=myself["session"])
                    scans.append({"phase": "cancel", "census": census})
                    if proc.clear(census, (myself,)):
                        return write_watchdog(root, launch, myself, "NOT_NEEDED", scans, signals, limits["hard"])
                    break
''', '''            cancel_after = 0.0
            while time.monotonic() < limits["term"]:
                reap()
                if note == b"1" and child.poll() is not None and time.monotonic() >= cancel_after:
                    reap()
                    scan_end = min(limits["term"], time.monotonic() + proc.SWEEP_SECONDS)
                    census = proc.scan(scope, scan_end, session=test_session, task_session=myself["session"])
                    scans.append({"phase": "cancel", "census": census})
                    if len(scans) > CANCEL_KEEP:
                        del scans[1:len(scans) - CANCEL_KEEP + 1]
                    if proc.clear(census, (myself,)):
                        return write_watchdog(root, launch, myself, "NOT_NEEDED", scans, signals, limits["hard"])
                    if proc.active(census, (myself,)):
                        break  # a live process carries the marker: the term phase handles it, as before
                    cancel_after = time.monotonic() + CANCEL_RETRY_SECONDS  # uncertainty only: scan again
''')
swap('''- raw/output_only stages are refused.
v14 (2026-11-08''', '''- raw/output_only stages are refused.
- round 3 (in place; v15 had not been deployed): the watchdog's cancel census is retried every CANCEL_RETRY_SECONDS
  while it shows only uncertainty (no live marker process), instead of one census and then waiting for the term
  deadline; a clear census still ends with NOT_NEEDED and a live marker process still goes to the term phase.
v14 (2026-11-08''')
dst.write_text(t, encoding="utf-8", newline="\n") if sys.version_info >= (3, 10) else dst.write_bytes(t.encode("utf-8"))
print("ok", len(t))
