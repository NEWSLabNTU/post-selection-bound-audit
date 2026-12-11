"""Detached A4 supervisor and independent pidfd watchdog.

v9: stage v12 (raw or output_only); on success the prefix curve is read, checked against the
provenance and final checkpoint, and returned with the products (outside the output byte count).
v10 (deployment review 1): stage v13 and artifacts v2 (curve counters cross-checked).
v11 (deployment re-review): artifacts v3 / stage v14 / chain v18 names only.
v12 (Codex review of fix2): artifacts v4 / stage v15 / chain v19 names only.
v13 (Codex review of fix3): artifacts v5 / stage v16 / chain v20 names only.
v14 (2026-11-08 diagnostic batch): adds the stage `diag_batch` (stage v17 `batch` mode); raw/output_only unchanged.
- The batch counts as RUNNING once the scheduler's `batch/batch_state.json` exists; the per-run GPU observations
  belong to the runs.
- `finish_batch` replaces `finish_stage` for the batch. The scheduler must exit 0 with an empty stderr and the
  `BATCH_SCHEDULER_COMPLETE` stdout, and its `batch_result.json` must name all 18 runs. Each run is then
  classified from its own files:
  - COMPLETE: a completion receipt whose checkpoint/provenance SHAs match, a curve and log valid for its head;
  - FAILED: a failure record;
  - NOT_STARTED_GPU / NOT_STARTED_DEADLINE: no training directory and the scheduler's matching status;
  - UNKNOWN: anything else.
  The result holds per-run sizes and SHAs only, never file contents; the readback collects the evidence.
"""
from __future__ import annotations

import hashlib
import json
import os
import selectors
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_detached_process_v3 as proc
import a4_detached_supervisor_scan_v1 as supervisor_scan
import a4_action_remote_v7 as remote
from stabilization_artifacts_v6 import (CURVE, CURVE_CAP, HEADS, LOG, validate_curve, validate_log,
                                        validate_prefix_success)
from a4_action_wire_v3 import (
    GPU_OBSERVATION_CAP, GPU_PHASES, GPU_STAGE_STATUS, GPU_STATUS, GPU_SUCCESS_FIELDS, STDERR_CAP,
    canonical, digest, instant, now, read_file, validate_gpu_observation,
)

RUNNING = {"STARTING", "RUNNING"}
BATCH_STAGE = "diag_batch"
BATCH_RUNS = 18
RUN_FILES = ("training/completion.json", "training/provenance.json", "training/checkpoint.pt",
             "training/gradient_norm_rescaled.jsonl", "training/prefix/prefix_curve.json",
             "training/prefix/failure_record.json", "training/diagnostics/steps.jsonl",
             "training/diagnostics/diagnostics.jsonl", "training/diagnostics/TRUNCATED.json")
RUN_FILE_CAP = 1 << 31
TERMINAL = {"COMPLETE", "FAILED", "GPU_INSUFFICIENT", "CHILD_HARD_KILLED"}
STATE_SCHEMA = "skillformer_a4_detached_state_v2"
WATCHDOG_SCHEMA = "skillformer_a4_detached_watchdog_v2"
FAILURE_SCHEMA = "skillformer_a4_failure_evidence_v1"
RESULT_SCHEMA = "skillformer_a4_detached_result_v2"


def stamp():
    return datetime.now(timezone.utc).isoformat()


def local_identity(deadline):
    return proc.proc_stat(Path("/proc") / str(os.getpid()), deadline)


def state(root, launch, status, seq, deadline, **extra):
    value = {"schema": STATE_SCHEMA, "entry": launch["entry"], "plan_sha256": launch["plan_sha256"],
             "marker": launch["marker"], "attempt": 1, "status": status, "seq": seq,
             "written_at_utc": stamp(), **extra}
    proc.atomic_file(root / "state.json", canonical(value), deadline)


def supervise(root, launch, command, notified, *, test_session=None):
    """Run one stage in this session, then prove its descendants are gone."""
    limits = proc.times(launch["origin"], launch["timeouts"])
    scope = proc.selector(launch["marker"])
    supervisor = local_identity(limits["inner"])
    watchdog = proc.proc_stat(Path("/proc") / str(os.getppid()), limits["inner"])
    batch = launch["stage"] == BATCH_STAGE
    proc.require(supervisor["session"] == watchdog["session"] == watchdog["pid"],
                 "stage supervisor must be inside the detached watchdog session")
    proc.require(os.environ.get(proc.MARKER) == launch["marker"], "supervisor marker differs")
    state(root, launch, "STARTING", 1, limits["inner"], supervisor=supervisor, watchdog=watchdog)
    result = {"schema": remote.RESULT_SCHEMA, "entry": launch["entry"], "action": "task",
              "plan_sha256": launch["plan_sha256"], "remote_root": str(root),
              "server_started_at": launch["server_started_at"], "server_finished_at": None,
              "child_started_at": stamp(), "child_finished_at": None, "child_exit": None,
              "status": remote.FAILURE, "error": None, "details": None,
              "verified_files": launch["verified_files"], "artifacts": {}, "task_stderr": None}
    proc.before(limits["inner"])
    child = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             cwd=root, env=remote.child_environment(root), close_fds=True, shell=False)
    status, overflow, seq = "FAILED", False, 1
    with selectors.DefaultSelector() as ready, (root / "stdout.bin").open("xb") as out, \
            (root / "stderr.bin").open("xb") as err:
        for source, destination, cap in ((child.stdout, out, 1 << 20), (child.stderr, err, STDERR_CAP)):
            ready.register(source, selectors.EVENT_READ, (destination, cap))
        while time.monotonic() < limits["child_hard"]:
            result["child_exit"] = child.poll()
            if result["child_exit"] is not None and result["child_finished_at"] is None:
                result["child_finished_at"] = stamp()
            if seq == 1 and result["child_exit"] is None and batch:
                if (root / "batch" / "batch_state.json").is_file():
                    try:
                        stage = proc.proc_stat(Path("/proc") / str(child.pid), limits["child_hard"])
                    except FileNotFoundError:
                        continue
                    seq = 2
                    state(root, launch, "RUNNING", seq, limits["child_hard"],
                          supervisor=supervisor, watchdog=watchdog, stage=stage, startup=None)
            elif seq == 1 and result["child_exit"] is None:
                startup = root / "gpu_checks" / "startup.json"
                if startup.is_file():
                    try:
                        observation = validate_gpu_observation(json.loads(read_file(startup, GPU_OBSERVATION_CAP)),
                                                              "startup", launch["gpu_memory_cap_mib"])
                    except (ValueError, OSError, KeyError):
                        observation = None  # Stage may still be writing its exclusive startup file.
                    if observation and observation["decision"] == "PASS":
                        try:
                            stage = proc.proc_stat(Path("/proc") / str(child.pid), limits["child_hard"])
                        except FileNotFoundError:
                            continue
                        seq = 2
                        state(root, launch, "RUNNING", seq, limits["child_hard"],
                              supervisor=supervisor, watchdog=watchdog, stage=stage, startup=observation)
            if result["child_exit"] is not None or overflow:
                # Drain bytes already available. An inherited pipe cannot
                # indefinitely delay the orphan cleanup.
                timeout = 0
            else:
                timeout = min(0.1, max(0.0, limits["child_hard"] - time.monotonic()))
            events = ready.select(timeout) if ready.get_map() else ()
            for key, _ in events:
                dst, cap = key.data
                remaining = cap - dst.tell()
                data = os.read(key.fd, min(65536, remaining + 1))
                if not data:
                    ready.unregister(key.fileobj)
                else:
                    dst.write(data[:remaining])
                    if len(data) > remaining:
                        overflow = True
            if overflow or (result["child_exit"] is not None and not events):
                break
            if not ready.get_map() and result["child_exit"] is None:
                time.sleep(timeout)
    child.stdout.close()
    child.stderr.close()
    expired = time.monotonic() >= limits["child_hard"]
    if expired:
        status = "CHILD_HARD_KILLED"
    cleanup_deadline = min(limits["term"], time.monotonic() + 3) if expired else limits["child_hard"]
    cleared, sweeps = supervisor_scan.sweep(scope, cleanup_deadline, limits["term"], (supervisor, watchdog),
                                            session=test_session, task_session=watchdog["session"], reap=child.poll)
    result["child_exit"] = child.poll()
    result["child_finished_at"] = result["child_finished_at"] or (
        stamp() if result["child_exit"] is not None else None)
    if not cleared:
        state(root, launch, "CLEANUP_UNVERIFIED", seq + 1, limits["term"],
              supervisor=supervisor, watchdog=watchdog, cleanup=sweeps)
        return
    try:
        proc.require(not overflow and not expired, "child hard deadline or output limit reached")
        status = finish_batch(root, launch, result) if batch else finish_stage(root, launch, result)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        result.update(status=remote.FAILURE, error=str(exc)[:4096] or type(exc).__name__,
                      artifacts={}, details=None, task_stderr=None)
    result["server_finished_at"] = stamp()
    body = {"schema": RESULT_SCHEMA, "task": result, "cleanup": sweeps}
    if status not in {"COMPLETE", "GPU_INSUFFICIENT"}:
        body["failure_schema"] = FAILURE_SCHEMA
    raw = canonical(body)
    proc.require(len(raw) <= launch["limits"]["return_bytes"], "detached terminal result exceeds cap")
    proc.atomic_file(root / "result.json", raw, limits["term"])
    state(root, launch, status, seq + 1, limits["term"], supervisor=supervisor, watchdog=watchdog,
          result_sha256=digest(raw), cleanup=sweeps, child_exit=result["child_exit"])
    os.write(notified, b"1")


def finish_stage(root, launch, result):
    """Preserve the original E2/GPU/artifact checks and success envelope."""
    checks, gpu_files = remote.gpu_artifacts(root, result, launch["gpu_memory_cap_mib"])
    stderr = remote.check_task_child(root, result["child_exit"], [])
    value = json.loads(read_file(root / "stdout.bin", 1 << 20))
    if result["child_exit"] == 3:
        phase = list(checks)[-1] if checks else None
        proc.require(phase is not None and checks[phase]["decision"] in {"INSUFFICIENT", "UNKNOWN"}
                     and value == {"status": GPU_STAGE_STATUS, "phase": phase, "retry": False,
                                   "observation": checks[phase]}
                     and not (root / "training").exists(), "GPU refusal evidence differs")
        result.update(status=GPU_STATUS, details=value, artifacts=gpu_files)
        return "GPU_INSUFFICIENT"
    hashes = {phase: digest(canonical(obs)) for phase, obs in checks.items()}
    proc.require(result["child_exit"] == 0 and set(value) == GPU_SUCCESS_FIELDS
                 and value["status"] == "COMPLETE" and list(checks) == list(GPU_PHASES)
                 and all(obs["decision"] == "PASS" for obs in checks.values())
                 and value["gpu_checks_sha256"] == hashes, "A4 task completion differs")
    artifacts, remaining = {}, launch["limits"]["output_bytes"]
    fields = {"checkpoint.pt": "checkpoint_sha256", "provenance.json": "provenance_sha256",
              "completion.json": "completion_sha256"}
    for name, field in fields.items():
        item = remote.artifact(root / "training" / name, remaining)
        proc.require(item["sha256"] == value[field], "training artifact SHA differs: " + name)
        remaining -= item["size_bytes"]
        artifacts[name] = item
    provenance = json.loads(read_file(root / "training/provenance.json", launch["limits"]["output_bytes"]))
    log_path = root / "training" / LOG
    log = None
    if os.path.lexists(log_path):
        proc.require(log_path.resolve() == log_path and log_path.is_file(), "rescale log path differs")
        log = read_file(log_path, remaining)
        artifacts[LOG] = remote.encode_artifact(log)
    validate_log(provenance, log)
    validate_curve(provenance["result"], provenance["training_request"], launch["stage"])
    proc.require(value["artifact_bytes"] == sum(artifacts[name]["size_bytes"]
                                                for name in artifacts if name != "completion.json"),
                 "training artifact byte accounting differs")
    curve_path = root / "training" / CURVE
    proc.require(os.path.lexists(curve_path) and curve_path.resolve() == curve_path and curve_path.is_file(),
                 "prefix curve path differs")
    curve = read_file(curve_path, CURVE_CAP)
    validate_prefix_success(provenance, curve, artifacts["checkpoint.pt"]["sha256"],
                            provenance["input_control_sha256"]["preregistration"])
    artifacts[CURVE] = remote.encode_artifact(curve)
    proc.require(provenance["gpu_checks"] == checks
                 and provenance["gpu_memory_cap_mib"] == launch["gpu_memory_cap_mib"], "GPU evidence differs")
    result.update(status="TASK_COMPLETE", details=value, artifacts=artifacts,
                  task_stderr=remote.encode_artifact(stderr) if stderr else None)
    return "COMPLETE"


def file_pin(path):
    """Size and SHA of a plain file without loading it whole (checkpoints and logs can be large)."""
    proc.require(path.resolve() == path and path.is_file(), "run file path differs: " + str(path))
    digest_ = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            size += len(block)
            proc.require(size <= RUN_FILE_CAP, "run file exceeds cap: " + path.name)
            digest_.update(block)
    return {"size_bytes": size, "sha256": digest_.hexdigest()}


def classify_run(run_root, scheduler_status, head):
    """Terminal class of one run from its own files (never from the exit code alone)."""
    training = run_root / "training"
    files = {name: file_pin(run_root / name) for name in RUN_FILES if (run_root / name).is_file()}
    if "training/completion.json" in files:
        completion = json.loads(read_file(run_root / "training/completion.json", 1 << 20))
        proc.require(completion.get("status") == "ACCEPTED_BY_PARENT_SUPERVISOR"
                     and completion.get("checkpoint_sha256") == files.get("training/checkpoint.pt", {}).get("sha256")
                     and completion.get("provenance_sha256") == files.get("training/provenance.json", {}).get("sha256"),
                     "completion receipt does not bind the run's checkpoint and provenance")
        provenance = json.loads(read_file(run_root / "training/provenance.json", 64 << 20))
        log_path = run_root / "training" / LOG
        validate_log(provenance, read_file(log_path, 64 << 20) if log_path.is_file() else None)
        validate_curve(provenance["result"], provenance["training_request"],
                       {v: k for k, v in HEADS.items()}[head])
        validate_prefix_success(provenance, read_file(run_root / "training" / CURVE, CURVE_CAP),
                                files["training/checkpoint.pt"]["sha256"],
                                provenance["input_control_sha256"]["preregistration"])
        status = "COMPLETE"
    elif "training/prefix/failure_record.json" in files:
        status = "FAILED"
    elif not training.exists() and scheduler_status in {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE"}:
        status = scheduler_status
    else:
        status = "UNKNOWN"
    gpu = {}
    if not run_root.is_dir():  # never admitted: the scheduler creates the run directory only at admission
        proc.require(status in {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE"} and not files,
                     "a run without a directory must be a not-started run")
        return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": {}}
    for directory in sorted(p for p in run_root.iterdir() if p.is_dir() and p.name.startswith("gpu_checks_a")):
        for phase in ("startup", "post_load"):
            path = directory / (phase + ".json")
            if path.is_file():
                gpu[directory.name + "/" + phase + ".json"] = file_pin(path)
    logs = {p.name: file_pin(p) for p in sorted(run_root.glob("child_a*_std*.bin"))}
    return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": logs}


def finish_batch(root, launch, result):
    """Scheduler success envelope plus one certified class per run; contents stay on the server."""
    stderr = remote.check_task_child(root, result["child_exit"], [])
    proc.require(stderr == b"", "batch scheduler stderr must be empty")
    value = json.loads(read_file(root / "stdout.bin", 1 << 20))
    spec = json.loads(read_file(root / "task_spec.json", 64 << 10))
    batch_dir = root / "batch"
    summary = json.loads(read_file(batch_dir / "batch_result.json", 8 << 20))
    runs = spec["runs"]
    proc.require(value.get("status") == "BATCH_SCHEDULER_COMPLETE" and len(runs) == BATCH_RUNS
                 and spec["batch_output_dir"] == str(batch_dir)
                 and set(summary["runs"]) == {r["run_id"] for r in runs}
                 and value["runs"] == {k: v["status"] for k, v in summary["runs"].items()},
                 "batch scheduler result differs")
    heads = spec["run_heads"]
    classes = {}
    for entry in runs:
        run_root = Path(entry["output_dir"]).parent
        proc.require(run_root.parent == root / "runs" and run_root.name == entry["run_id"]
                     and entry["output_dir"] == str(run_root / "training"), "run directory layout differs")
        classes[entry["run_id"]] = classify_run(run_root, summary["runs"][entry["run_id"]]["status"],
                                                heads[entry["run_id"]])
    result.update(status="BATCH_TERMINAL", details={
        "scheduler": value, "batch_result_sha256": file_pin(batch_dir / "batch_result.json")["sha256"],
        "batch_state_sha256": file_pin(batch_dir / "batch_state.json")["sha256"], "runs": classes},
        artifacts={}, task_stderr=None)
    return "COMPLETE"


def watchdog(root, launch, supervisor_argv, *, test_session=None):
    """Bound the whole marker-owned tree independently of the SSH connection."""
    proc.supported()
    limits = proc.times(launch["origin"], launch["timeouts"])
    scope = proc.selector(launch["marker"])
    myself = local_identity(limits["inner"])
    proc.require(myself["pid"] == myself["session"] == os.getpgrp()
                 and os.environ.get(proc.MARKER) == launch["marker"], "watchdog session or marker differs")
    test_session = myself["session"] if test_session == "isolated" else test_session
    proc.subreaper()
    # A caught handler resets on exec. SIG_IGN would make stage inherit
    # ignored TERM and unintentionally skip the graceful phase.
    signal.signal(signal.SIGTERM, lambda *_: None)
    read_end, write_end = os.pipe()
    os.set_blocking(read_end, False)
    proc.before(limits["inner"])
    child = subprocess.Popen([*supervisor_argv, str(write_end)], stdin=subprocess.DEVNULL,
                             pass_fds=(write_end,), close_fds=True, shell=False)
    os.close(write_end)
    note = b""
    scans, signals = [], []

    def reap():
        child.poll()
        try:
            proc.reap_adopted(child.pid, min(limits["hard"], time.monotonic() + 0.1))
        except (OSError, ValueError):
            pass  # The subsequent scan, not this best-effort reap, proves absence.

    try:
        with selectors.DefaultSelector() as waiting:
            waiting.register(read_end, selectors.EVENT_READ)
            while time.monotonic() < limits["term"]:
                reap()
                if note == b"1" and child.poll() is not None:
                    reap()
                    scan_end = min(limits["term"], time.monotonic() + proc.SWEEP_SECONDS)
                    census = proc.scan(scope, scan_end, session=test_session, task_session=myself["session"])
                    scans.append({"phase": "cancel", "census": census})
                    if proc.clear(census, (myself,)):
                        return write_watchdog(root, launch, myself, "NOT_NEEDED", scans, signals, limits["hard"])
                    break
                remaining = min(0.1, max(0.0, limits["term"] - time.monotonic()))
                if waiting.get_map():
                    if waiting.select(remaining):
                        new = os.read(read_end, 2)
                        if not new:
                            waiting.unregister(read_end)
                        else:
                            note = (note + new)[:2]
                else:
                    time.sleep(remaining)
    finally:
        os.close(read_end)
    time.sleep(max(0.0, limits["term"] - time.monotonic()))
    reap()
    census = proc.scan(scope, limits["kill"], session=test_session, task_session=myself["session"])
    scans.append({"phase": "term", "census": census, "at_monotonic": time.monotonic()})
    for row in proc.active(census, (myself,)):
        status = proc.send(row, scope, signal.SIGTERM, limits["kill"])
        signals.append({"signal": "TERM", "pid": row["pid"], "starttime": row["starttime"], "status": status})
    time.sleep(max(0.0, limits["kill"] - time.monotonic()))
    cleared, sweeps = proc.sweep(scope, min(limits["kill"] + 3, limits["hard"] - 1.5),
                                (myself,), session=test_session, task_session=myself["session"], reap=reap)
    scans.extend(sweeps)
    return write_watchdog(root, launch, myself, "CLEARED" if cleared else "UNVERIFIED", scans, signals, limits["hard"])


def write_watchdog(root, launch, identity, status, scans, signals, hard):
    proof = {"schema": WATCHDOG_SCHEMA, "entry": launch["entry"], "plan_sha256": launch["plan_sha256"],
             "marker": launch["marker"], "attempt": 1, "status": status, "scans": scans,
             "signals": signals, "watchdog": identity, "written_at_utc": stamp(), "written_monotonic": time.monotonic()}
    return proc.bounded_receipt(root / "watchdog.json", proof, min(time.monotonic() + 1, hard - 0.5),
                                proc.selector(launch["marker"]))


def main(argv):
    mode, root_name, expected_sha, *extra = argv
    root = remote.own_root(root_name)
    raw = read_file(root / "launch.json", 64 << 10)
    launch = json.loads(raw)
    proc.require(hashlib.sha256(raw).hexdigest() == expected_sha and canonical(launch) == raw
                 and launch["remote_root"] == str(root) and (launch["stage"] in HEADS or launch["stage"] == BATCH_STAGE)
                 and os.environ.get(proc.MARKER) == launch["marker"], "launch config bytes or identity differ")
    deadline = proc.times(launch["origin"], launch["timeouts"])["inner"]
    proc.before(deadline)
    if mode == "watchdog":
        proc.require(not extra, "unexpected watchdog arguments")
        args = [sys.executable, "-I", "-B", str(Path(__file__).resolve()), "supervise", root_name, expected_sha]
        return 0 if watchdog(root, launch, args) else 2
    proc.require(mode == "supervise" and len(extra) == 1, "supervisor arguments differ")
    bundle = remote.own_root(launch["bundle_root"])
    if launch["stage"] == BATCH_STAGE:
        command = [sys.executable, "-I", "-B", str(bundle / "a4_remote_stage_v17.py"), "batch",
                   "--spec", str(root / "task_spec.json"), "--spec-sha256", launch["files"]["task_spec.json"],
                   "--supervised-deadline", str(deadline)]
    else:
        command = [sys.executable, "-I", "-B", str(bundle / "a4_remote_stage_v16.py"), launch["stage"],
                   "--spec", str(root / "task_spec.json"), "--spec-sha256", launch["files"]["task_spec.json"],
                   "--supervised-deadline", str(deadline)]
    with os.fdopen(int(extra[0]), "wb", closefd=True):
        supervise(root, launch, command, int(extra[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
