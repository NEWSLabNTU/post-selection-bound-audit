"""a4_detached_supervisor_v18 (chain s2n, E-nf actions only; package 2c, 2026-11-14; PACKAGE2C_ENF_DESIGN_V3.md section 5, design PASS CODEX_REVIEW_ATTEMPT26).
Derived from the frozen a4_detached_supervisor_v17 (9246cd36..., chain s2e, still serving batch E) by P2C_BUILD_PARTS/derive_chain_s2n.py.
Changes: the stage file is a4_remote_stage_v21.py; an E-nf batch (spec purpose enf_readonly_eval) is classified by classify_enf_run (no head, no training artifacts); nothing else.
Predecessor text follows.

a4_detached_supervisor_v17 (chain s2e, batch E; package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20).
Derived from the frozen a4_detached_supervisor_v16 (d67a8ccf..., chain s2, still serving the pre-U calibration batch) by
P2B_BUILD_PARTS/derive_chain_s2e.py. Changes: the stage file is a4_remote_stage_v20.py and its batch result schema is skillformer_stage2_batch_result_v3; nothing else.
Predecessor text follows.

Detached A4 supervisor and independent pidfd watchdog.

v9: stage v12 (raw or output_only); on success the prefix curve is read, checked against the
provenance and final checkpoint, and returned with the products (outside the output byte count).
v10 (deployment review 1): stage v13 and artifacts v2 (curve counters cross-checked).
v11 (deployment re-review): artifacts v3 / stage v14 / chain v18 names only.
v12 (Codex review of fix2): artifacts v4 / stage v15 / chain v19 names only.
v13 (Codex review of fix3): artifacts v5 / stage v16 / chain v20 names only.
v15 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): serves only the stage
`diag_rerun` (stage v17r, one run). Differences from v14:
- the stage runs from this file's own bundle as `a4_remote_stage_v17r.py batch` with both deadlines:
  `--supervised-deadline` = origin + timeouts.inner and `--supervised-deadline-utc` derived from the launch receipt's
  paired sample `launch_clock_pair` (D_utc = pair.utc + (D_mono - pair.monotonic)); the stage derives neither;
- the result body carries `server_started_monotonic` (the receipt pair's monotonic), `child_started_monotonic`,
  `child_finished_monotonic` and `terminal_finished_monotonic` beside the UTC fields (monotonic interval check);
- each run's class also attests `training_dir_present` and, per admission m, `gpu_checks_dir_present[m]` (lstat);
- the not-started classes include NOT_STARTED_SPAWN_LATE and CLOCK_INCONSISTENT_NOT_SPAWNED (no training/);
- raw/output_only stages are refused.
- round 3 (in place; v15 had not been deployed): the watchdog's cancel census is retried every CANCEL_RETRY_SECONDS
  while it shows only uncertainty (no live marker process), instead of one census and then waiting for the term
  deadline; a clear census still ends with NOT_NEEDED and a live marker process still goes to the term phase.
v16 (step-2 profile, package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 sections 2 and 3.2, design PASS CODEX_REVIEW_ATTEMPT14):
serves only the stage `stage2_batch` (stage v19 `batch`, 1 to 23 runs from the approved spec). Differences from v15:
- the stage file is `a4_remote_stage_v19.py`; both supervised deadlines are passed as in v15;
- the scheduler's stdout must be BATCH_SCHEDULER_COMPLETE with a batch_status ALL_RUNS_ENDED or PAUSED_AFTER_FAILURE
  equal to batch_result.json (stage v19 result v2); the detached outcome COMPLETE means only that the supervision
  ended (decision 5, option A), never that a run succeeded;
- a run's head is read from its own request file (pinned in the spec; stage v19 specs carry no run_heads);
- never-started statuses are stage v19's (NOT_STARTED_GPU/DEADLINE/PAUSED, no training directory) with the
  scheduler's not_started_cause reported per run;
- every terminal-classified run carries a checkpoint observation {present, bytes, sha256} of training/checkpoint.pt
  (streamed SHA on the server; never "not looked at") and the training/prefix name listing; never-started runs carry
  null; the rolling recorder snapshot is pinned (size and SHA) but, like checkpoints, never returned;
- COMPLETE runs are checked with stabilization_artifacts_v8 (the step-2 artifacts) instead of v6.
It inherits nothing of the diag_rerun roster (one run), time cap or classification: only the process, watchdog,
sweep, state and result mechanics (V10.1 section 2 sharing boundary).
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
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_detached_process_v3 as proc
import a4_detached_supervisor_scan_v1 as supervisor_scan
import a4_action_remote_v7 as remote
from stabilization_artifacts_v8 import (CURVE, CURVE_CAP, HEADS, LOG, stage_of, validate_curve, validate_log,
                                        validate_prefix_success)
from a4_action_wire_v3 import (
    GPU_OBSERVATION_CAP, GPU_PHASES, GPU_STAGE_STATUS, GPU_STATUS, GPU_SUCCESS_FIELDS, STDERR_CAP,
    canonical, digest, instant, now, read_file, validate_gpu_observation,
)

RUNNING = {"STARTING", "RUNNING"}
BATCH_STAGE = "stage2_batch"
MAX_RUNS = 23  # stage v19 MAX_RUNS; the run set is the approved spec's own
STAGE_FILE = "a4_remote_stage_v21.py"
NOT_STARTED = {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_PAUSED"}  # == stage v19 NEVER_STARTED
BATCH_STATUSES = ("ALL_RUNS_ENDED", "PAUSED_AFTER_FAILURE")
RUN_FILES = ("training/completion.json", "training/provenance.json", "training/checkpoint.pt",
             "training/gradient_norm_rescaled.jsonl", "training/prefix/prefix_curve.json",
             "training/prefix/failure_record.json", "training/diagnostics/steps.jsonl",
             "training/diagnostics/diagnostics.jsonl", "training/diagnostics/TRUNCATED.json",
             "training/diagnostics/snapshot_rolling.pt")
PREFIX_LIST_MAX = 64
ENF_PURPOSE = "enf_readonly_eval"  # v18
ENF_RUN_FILES = ("training/completion.json", "training/nonfinite_v0_report.json", "training/enf_provenance.json",
                 "training/enf_failure.json")
ENF_RECEIPT_SCHEMA = "skillformer_enf_completion_v1"
REQUEST_CAP = 64 << 10
RUN_FILE_CAP = 1 << 31
TERMINAL = {"COMPLETE", "FAILED", "GPU_INSUFFICIENT", "CHILD_HARD_KILLED"}
STATE_SCHEMA = "skillformer_a4_detached_state_v2"
WATCHDOG_SCHEMA = "skillformer_a4_detached_watchdog_v2"
CANCEL_RETRY_SECONDS = 1.0  # round 3: an uncertain cancel census is retried at this interval until term
CANCEL_KEEP = 4  # round 3: cancel censuses kept in the proof (the first and the last three)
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
              "verified_files": launch["verified_files"], "artifacts": {}, "task_stderr": None,
              "server_started_monotonic": launch["launch_clock_pair"]["monotonic"], "child_started_monotonic": None,
              "child_finished_monotonic": None, "terminal_finished_monotonic": None}
    proc.before(limits["inner"])
    child = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             cwd=root, env=remote.child_environment(root), close_fds=True, shell=False)
    result["child_started_monotonic"] = time.monotonic()
    status, overflow, seq = "FAILED", False, 1
    with selectors.DefaultSelector() as ready, (root / "stdout.bin").open("xb") as out, \
            (root / "stderr.bin").open("xb") as err:
        for source, destination, cap in ((child.stdout, out, 1 << 20), (child.stderr, err, STDERR_CAP)):
            ready.register(source, selectors.EVENT_READ, (destination, cap))
        while time.monotonic() < limits["child_hard"]:
            result["child_exit"] = child.poll()
            if result["child_exit"] is not None and result["child_finished_at"] is None:
                result["child_finished_at"] = stamp()
                result["child_finished_monotonic"] = time.monotonic()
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
    if result["child_exit"] is not None and result["child_finished_monotonic"] is None:
        result["child_finished_monotonic"] = time.monotonic()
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
    result["terminal_finished_monotonic"] = time.monotonic()  # finalised just before result.json is written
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


def supervised_deadline_utc(launch, deadline):
    """D_utc from the authenticated receipt's paired sample (design v10.1 §4.0); accept v15 uses the same formula."""
    pair = launch["launch_clock_pair"]
    proc.require(isinstance(pair, dict) and set(pair) == {"utc", "monotonic"}
                 and isinstance(pair["monotonic"], float) and launch["origin"] <= pair["monotonic"] <= deadline,
                 "launch clock pair differs")
    return instant(pair["utc"]) + timedelta(seconds=deadline - pair["monotonic"])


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


def checkpoint_observation(files):
    """{present, bytes, sha256} of training/checkpoint.pt from the run's own file pins (v16)."""
    pin = files.get("training/checkpoint.pt")
    if pin is None:
        return {"present": False, "bytes": None, "sha256": None}
    proc.require(pin["size_bytes"] > 0, "an empty checkpoint file")
    return {"present": True, "bytes": pin["size_bytes"], "sha256": pin["sha256"]}


def prefix_listing(training):
    """Sorted names in training/prefix (lstat only), or None when the directory is absent (v16)."""
    prefix = training / "prefix"
    if not os.path.lexists(prefix):
        return None
    proc.require(prefix.resolve() == prefix and prefix.is_dir(), "prefix directory path differs")
    names = sorted(p.name for p in prefix.iterdir())
    proc.require(len(names) <= PREFIX_LIST_MAX, "prefix directory lists too many entries")
    return names


def classify_run(run_root, scheduler_status, head, admissions, cause=None):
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
        proc.require(provenance["training_request"].get("head") == head, "provenance head differs from the request")
        validate_curve(provenance["result"], provenance["training_request"], stage_of(provenance["training_request"]))
        validate_prefix_success(provenance, read_file(run_root / "training" / CURVE, CURVE_CAP),
                                files["training/checkpoint.pt"]["sha256"],
                                provenance["input_control_sha256"]["preregistration"])
        status = "COMPLETE"
    elif "training/prefix/failure_record.json" in files:
        status = "FAILED"
    elif not os.path.lexists(training) and scheduler_status in NOT_STARTED:
        status = scheduler_status
    else:
        status = "UNKNOWN"
    gpu = {}
    if not run_root.is_dir():  # never admitted: the scheduler creates the run directory only at admission
        proc.require(status in NOT_STARTED and not files and admissions == 0,
                     "a run without a directory must be a not-started run with no admission")
        return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": {},
                "training_dir_present": False, "gpu_checks_dir_present": {}, "not_started_cause": cause,
                "checkpoint": None, "prefix_names": None}
    for directory in sorted(p for p in run_root.iterdir() if p.is_dir() and p.name.startswith("gpu_checks_a")):
        for phase in ("startup", "post_load"):
            path = directory / (phase + ".json")
            if path.is_file():
                gpu[directory.name + "/" + phase + ".json"] = file_pin(path)
    logs = {p.name: file_pin(p) for p in sorted(run_root.glob("child_a*_std*.bin"))}
    present = {str(m): os.path.lexists(run_root / ("gpu_checks_a%d" % m)) for m in range(1, admissions + 1)}
    never = status in NOT_STARTED
    proc.require(not never or not os.path.lexists(training), "a never-started run has a training directory")
    return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": logs,
            "training_dir_present": os.path.lexists(training), "gpu_checks_dir_present": present,
            "not_started_cause": cause if never else None,
            "checkpoint": None if never else checkpoint_observation(files),
            "prefix_names": None if never else prefix_listing(training)}


def classify_enf_run(run_root, scheduler_status, admissions, cause=None):
    """v18: terminal class of the E-nf run from its own files: COMPLETE needs the E-nf receipt bound to the pinned
    report and provenance (and no failure record); FAILED an E-nf failure record; never-started as classify_run;
    UNKNOWN otherwise. No checkpoint, prefix, curve or training artifact applies (the checkpoints are only read)."""
    training = run_root / "training"
    files = {name: file_pin(run_root / name) for name in ENF_RUN_FILES if (run_root / name).is_file()}
    if "training/completion.json" in files:
        completion = json.loads(read_file(run_root / "training/completion.json", 1 << 20))
        proc.require(completion.get("schema") == ENF_RECEIPT_SCHEMA
                     and completion.get("status") == "ACCEPTED_BY_PARENT_SUPERVISOR"
                     and completion.get("report_sha256") == files.get("training/nonfinite_v0_report.json", {}).get("sha256")
                     and completion.get("provenance_sha256") == files.get("training/enf_provenance.json", {}).get("sha256")
                     and "training/enf_failure.json" not in files,
                     "the E-nf receipt does not bind the run's report and provenance")
        status = "COMPLETE"
    elif "training/enf_failure.json" in files:
        status = "FAILED"
    elif not os.path.lexists(training) and scheduler_status in NOT_STARTED:
        status = scheduler_status
    else:
        status = "UNKNOWN"
    gpu = {}
    if not run_root.is_dir():
        proc.require(status in NOT_STARTED and not files and admissions == 0,
                     "a run without a directory must be a not-started run with no admission")
        return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": {},
                "training_dir_present": False, "gpu_checks_dir_present": {}, "not_started_cause": cause,
                "checkpoint": None, "prefix_names": None}
    for directory in sorted(p for p in run_root.iterdir() if p.is_dir() and p.name.startswith("gpu_checks_a")):
        for phase in ("startup", "post_load"):
            path = directory / (phase + ".json")
            if path.is_file():
                gpu[directory.name + "/" + phase + ".json"] = file_pin(path)
    logs = {p.name: file_pin(p) for p in sorted(run_root.glob("child_a*_std*.bin"))}
    present = {str(m): os.path.lexists(run_root / ("gpu_checks_a%d" % m)) for m in range(1, admissions + 1)}
    never = status in NOT_STARTED
    proc.require(not never or not os.path.lexists(training), "a never-started run has a training directory")
    return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": logs,
            "training_dir_present": os.path.lexists(training), "gpu_checks_dir_present": present,
            "not_started_cause": cause if never else None,
            "checkpoint": None if never else checkpoint_observation(files), "prefix_names": None}


def finish_batch(root, launch, result):
    """Scheduler success envelope plus one certified class per run; contents stay on the server."""
    stderr = remote.check_task_child(root, result["child_exit"], [])
    proc.require(stderr == b"", "batch scheduler stderr must be empty")
    value = json.loads(read_file(root / "stdout.bin", 1 << 20))
    spec = json.loads(read_file(root / "task_spec.json", 64 << 10))
    batch_dir = root / "batch"
    summary = json.loads(read_file(batch_dir / "batch_result.json", 8 << 20))
    runs = spec["runs"]
    proc.require(value.get("status") == "BATCH_SCHEDULER_COMPLETE" and 1 <= len(runs) <= MAX_RUNS
                 and spec["batch_output_dir"] == str(batch_dir)
                 and summary.get("schema") == "skillformer_stage2_batch_result_v3"
                 and value.get("batch_status") in BATCH_STATUSES and value["batch_status"] == summary["batch_status"]
                 and set(summary["runs"]) == {r["run_id"] for r in runs}
                 and value["runs"] == {k: v["status"] for k, v in summary["runs"].items()},
                 "batch scheduler result differs")
    enf_batch = spec.get("purpose") == ENF_PURPOSE  # v18: the E-nf request has no training block
    heads = {}
    for entry in runs:  # v16: the head comes from the run's own pinned request (stage v19 specs have no run_heads)
        raw = read_file(Path(entry["request"]["path"]), REQUEST_CAP)
        proc.require(digest(raw) == entry["request"]["sha256"], "run request differs from its pin")
        heads[entry["run_id"]] = None if enf_batch else json.loads(raw)["training"]["head"]
    classes = {}
    for entry in runs:
        run_root = Path(entry["output_dir"]).parent
        proc.require(run_root.parent == root / "runs" and run_root.name == entry["run_id"]
                     and entry["output_dir"] == str(run_root / "training"), "run directory layout differs")
        row = summary["runs"][entry["run_id"]]
        if enf_batch:
            classes[entry["run_id"]] = classify_enf_run(run_root, row["status"], len(row["admissions"]),
                                                        row.get("not_started_cause"))
            continue
        classes[entry["run_id"]] = classify_run(run_root, row["status"], heads[entry["run_id"]],
                                                len(row["admissions"]), row.get("not_started_cause"))
    result.update(status="BATCH_TERMINAL", details={
        "scheduler": value, "batch_status": summary["batch_status"], "pause": summary.get("pause"),
        "batch_result_sha256": file_pin(batch_dir / "batch_result.json")["sha256"],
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
            cancel_after = 0.0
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
                 and launch["remote_root"] == str(root) and launch["stage"] == BATCH_STAGE
                 and os.environ.get(proc.MARKER) == launch["marker"], "launch config bytes or identity differ")
    deadline = proc.times(launch["origin"], launch["timeouts"])["inner"]
    proc.before(deadline)
    if mode == "watchdog":
        proc.require(not extra, "unexpected watchdog arguments")
        args = [sys.executable, "-I", "-B", str(Path(__file__).resolve()), "supervise", root_name, expected_sha]
        return 0 if watchdog(root, launch, args) else 2
    proc.require(mode == "supervise" and len(extra) == 1, "supervisor arguments differ")
    bundle = remote.own_root(launch["bundle_root"])
    command = [sys.executable, "-I", "-B", str(bundle / STAGE_FILE), "batch",
               "--spec", str(root / "task_spec.json"), "--spec-sha256", launch["files"]["task_spec.json"],
               "--supervised-deadline", repr(deadline),
               "--supervised-deadline-utc", supervised_deadline_utc(launch, deadline).isoformat()]
    with os.fdopen(int(extra[0]), "wb", closefd=True):
        supervise(root, launch, command, int(extra[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
