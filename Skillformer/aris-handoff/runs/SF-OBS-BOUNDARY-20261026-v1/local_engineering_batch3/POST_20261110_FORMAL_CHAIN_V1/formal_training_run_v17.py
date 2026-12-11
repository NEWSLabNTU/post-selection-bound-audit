"""R06 authenticated codec-1 / formal S6 command entry; no real run authorized.
v17 (2026-11-13, package 1 round 2; Codex P1 round 1 findings 4, 5, 6, 7): trainer v8 and boundary v17 replace
trainer v7 and boundary v16.
- Finding 4: `preload_checks` is the first step of the worker, before the OMP environment, torch, data, codec and any
  GPU call: boundary v17's recorder choke point (the block must equal RECORDER_BLOCK, 320 MiB quota), the shared
  timing flag, the stage's PASS startup GPU observation and the reservation bound. The standalone route without the
  stage's startup evidence therefore fails before any data load.
- Finding 5: `run_written_record` builds one self-sufficient record shape for worker_finalization and
  parent_acceptance (trainer v8 key set + worker_outputs: diagnostic pins, checkpoint and provenance SHAs with their
  publication state, updated step by step). `trained = result` is the first statement after a returned training. A
  recorder close error after a successful training fails the run (recording_errors names it; no candidate). The
  parent writes its record without ever replacing an existing one (own pending file, os.link). `supervise_and_accept`
  runs the bounded child and the acceptance in one try.
- Findings 5/6 (one reserve, ENGINEERING_DECISIONS_V1 decision 2): the worker's budget check fires
  WORKER_RESERVE_SECONDS before the parent's hard deadline and the authorization expiry (`soft_limits`); the post-load
  wait uses the soft deadline; the worker refuses to start inside the reserve. The approved limits are never
  extended. Value 600 s: an engineering allowance, the floor of decision 2 (POST_20261113_STEP2_V1/
  WORKER_RESERVE_DERIVATION_V2.md). The returned 241 Q reruns are consistent with it (their unchecked data load took
  at most 134 s) but do not bound every gap between checks, and a finite reserve cannot guarantee a durable record
  under arbitrary stalls or I/O failures; a record that cannot be written is missing evidence (stop and report).
  test_run17_finalization_v1 shows the mechanism with a shortened reserve on the real worker.
- Finding 7: `other_kind` is removed; run-written failure fields come from failure_kind_v1.classify_exception (one
  producer classification), with raised_by_check taken from a guarded check (worker) or False (parent).
v16 (2026-11-10, step-2 formal chain; FORMAL_GRID_CHAIN_DESIGN_V5 C2 and C3): trainer v7 and boundary v16 replace
trainer v6 and boundary v15. Everything else is v15 revision 2.
- Recorder. A step-2 S6 request must carry a `recorder` block with exactly the keys recorder_byte_cap, diag_every,
  anomaly_norm, anomaly_gap and snapshot_every (decision D5: formal runs and batch E keep the recorder on). It must
  not carry v15's `diagnostic` block, a diagnostic variant or diagnostic observation; those combinations stay with
  the diagnostic entry and run v15. Trainer v7 takes attention and the registered learning rates from the training
  block (`attention`, `registered_learning_rates`) and refuses a request without them.
- Failure records written by this run itself (worker_finalization, parent_acceptance) add trainer v7's three keys:
  `failure_class` OTHER, the `failure_kind` of the exception (`other_kind`), and `failure_evidence` with update,
  phase, check (the exception type) and no tensors. Trainer-written records come from trainer v7 unchanged.
v15 revision 2 (2026-11-09, server sanity round 3 on the shared GPU): the post-load GPU check no longer throws away a
~20-minute data load when other users took memory meanwhile, and two of our runs can no longer pass it against the
same free memory. When the stage passes `gpu_lock_path` (a file in the batch directory), the worker holds an
exclusive lock on it while it (1) waits for capacity, re-checking every POST_LOAD_POLL_SECONDS for at most
POST_LOAD_WAIT_SECONDS (each insufficient observation appended to post_load_waits.jsonl; UNKNOWN still refuses at
once), writes post_load.json once (the passing observation, or the last one before it refuses as before), then
(2) initializes CUDA, applies the cap and reserves GPU_RESERVE_MIB through the caching allocator, so the next run's
check sees that memory as used. The peak-memory counters are reset after the reservation. Without `gpu_lock_path`
(single-run stages) there is no lock; the wait and reservation still apply.
v15 (2026-11-08 stabilization diagnostics): trainer v6 (native v4) replaces trainer v5. When the request carries a
`diagnostic` block, the run creates a DiagnosticRecorder under <output>/diagnostics with the block's byte cap. It
passes the recorder, the cadences, and the training block's `diagnostic_variant` / `diagnostic_observation` to
`train_s6`, closes the recorder on success and on failure, and names the diagnostic files in the provenance.
Without the block the run is v14 with trainer v6 and no recorder (trainer v6 without a recorder is the v5
training definition plus the post-update finiteness check). Prefix, failure record, rescale log, output budget and
acceptance are unchanged.
v10: trainer v5 with mandatory rescale log, per-validation prefix persistence and failure
record (training/prefix/), all inside the task output root; prefix files have their own cap.
v11 (deployment review 1): prefix v2 enforces the storage allowance before every write; the
failure record references the rescale log instead of repeating its events; any failure after
train_s6 returns (log/prefix checks, deadline, input recheck, serialization, output budget,
artifact writes) also writes a worker_finalization failure record with the completed histories.
v12 (deployment re-review): the worker budgets the exact completion receipt (one function shared
with the parent), so the parent cannot reject a candidate the worker accepted on bytes; any parent
acceptance failure writes a parent_acceptance failure record from the worker's provenance; a failure
while recording never masks the original exception.
v13 (Codex review of fix2): the failure record's log reference states the fsynced bytes and count
(complete_bytes, count), the whole file (bytes, sha256) and the one event the trainer recorded in
memory whose log write did not complete (unlogged_event); the file is read whenever it exists.
v14 (Codex review of fix3): checkpoint.pt and provenance.json are published atomically (prefix v3's
pending-file, fsync, os.replace and directory fsync), so a final name never holds a partial file.
v4/v3 (review 062): bound to the v5 data layer; logic unchanged.
v3 (scale-up 2026-10-29): D0/V0 inputs memory-mapped from the v4 store; training unchanged.

All numeric inputs use R03's reviewed loaders. One bounded child covers source
initialization, loading, training and unique output commit. Failures never retry;
the caller must preserve the nonzero exit and request identity in its job log.
"""
import argparse
import contextlib
import io
import re
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from formal_data_boundary_v5 import (BoundaryError, add_control_arguments, argument_entries,
                                     canonical, digest, require)
from formal_data_supervisor_v3 import bounded_call
import failure_kind_v1 as fk
from formal_training_boundary_v17 import (RECORDER_BLOCK, check_budget, check_recorder_block, formal_gate,
                                          load_codec_checkpoint, read_training_controls,
                                          require_stabilization_rules)


GPU_MARGIN_MIB = 2048
POST_LOAD_POLL_SECONDS, POST_LOAD_WAIT_SECONDS, LOCK_POLL_SECONDS = 60, 1800, 5
GPU_RESERVE_MIB = 6144  # below the 8,192 MiB cap: room for the allocator's own segments within the cap
WORKER_RESERVE_SECONDS = 600  # decision 2: one reserve for findings 5 and 6 (engineering allowance; module docstring)


def soft_limits(deadline, expires_at):
    """(soft monotonic deadline, soft expiry ISO string): the worker's own budget check fires WORKER_RESERVE_SECONDS
    before the parent's hard termination and before the authorization expiry. This gives the worker an opportunity
    to finish writing a failure record or a latched numerical observation before any kill; it is not a guarantee
    under arbitrary stalls or I/O failures (WORKER_RESERVE_DERIVATION_V2). The approved limits are never extended."""
    soft_expiry = datetime.fromisoformat(expires_at) - timedelta(seconds=WORKER_RESERVE_SECONDS)
    return deadline - WORKER_RESERVE_SECONDS, soft_expiry.isoformat()


def reserve_ok(deadline, expires_at):
    soft_deadline, soft_expiry = soft_limits(deadline, expires_at)
    require(time.monotonic() < soft_deadline and datetime.now(timezone.utc) < datetime.fromisoformat(soft_expiry),
            "less than the worker reserve remains before the run's limits; the worker does not start")


def preload_checks(scope):
    """Finding 4: every admission condition the authenticated controls alone decide, before any data load, codec
    load, nvidia-smi query, CUDA initialization or output directory. Returns {recorder, startup, cap}."""
    request = scope["request"]
    spec = request["training"]
    recorder = check_recorder_block(request)  # boundary v17 choke point, re-run in the worker
    if spec["kind"] == "s6":
        require(recorder == RECORDER_BLOCK, "the S6 recorder block differs from the registered block")
    startup = cap = None
    if spec["device"] == "cuda:0":
        cap = request["limits"]["gpu_memory_cap_mib"]
        startup = scope.get("gpu_startup_observation")
        require(spec["shared_resource_timing"] is True, "laboratory GPU timing must disclose shared use")
        require(isinstance(startup, dict) and startup.get("decision") == "PASS" and startup.get("phase") == "startup"
                and startup.get("cap_mib") == cap,
                "the worker needs the stage's PASS startup GPU observation (the only supported route is stage run-one)")
        require(isinstance(scope.get("gpu_evidence_dir"), str) and scope["gpu_evidence_dir"],
                "GPU evidence directory missing")
        require(0 < GPU_RESERVE_MIB < cap, "GPU reservation must stay below the cap")
    return {"recorder": recorder, "startup": startup, "cap": cap}


def run_failure_fields(exc, phase, update, raised_by_check):
    """failure_class / failure_kind / failure_evidence of a run-written failure (finding 7: the shared producer
    classification of failure_kind_v1). A run-written record is OTHER; anything else uses the fallback form."""
    try:
        failure_class, kind, core, _ = fk.classify_exception(exc, raised_by_check=raised_by_check)
        if failure_class != "OTHER":
            raise BoundaryError("a run-written failure must be OTHER, got %s" % failure_class)
        evidence = dict(core, update=update, phase=phase)
    except Exception as classify_error:  # never mask the original failure
        failure_class, kind = "OTHER", "other_exception"
        evidence = fk.fallback_evidence(update, phase, classify_error)
    return {"failure_class": failure_class, "failure_kind": kind, "failure_evidence": evidence}


def run_written_record(source, exc, phase, outputs, recording_errors, *, raised_by_check):
    """Finding 5: the self-sufficient run-written failure record (worker_finalization or parent_acceptance), with the
    trainer v8 record key set plus worker_outputs. `source` is the trainer's returned result (worker) or the
    provenance result (parent). bounded_failure / the parent writer add rescaled_log, unlogged_event and
    worker_seconds; PrefixWriter adds identity and status."""
    return {"error": str(exc)[:fk.MESSAGE_LIMIT], "phase": phase,
            "last_completed_update": source["actual_updates"], "scheduler_horizon": source["scheduler_horizon"],
            "losses": source["losses"], "validations": source["validations"],
            "rescaled_steps": source["gradient_norm_rescaled_steps"],
            "rescaled_count": source["gradient_norm_rescaled_count"],
            "ordinary_clip_count": source["ordinary_clip_count"], "accounting": source["accounting"],
            "training_seconds": source["training_seconds"], "job_seconds": None,
            "step0_V0_ADE": source["step0_V0_ADE"], "diagnostic_variant": source["diagnostic_variant"],
            "attention": source["attention"], "failure_detail": {},
            "recording_errors": [dict(item) for item in recording_errors],
            "worker_outputs": {key: (None if value is None else dict(value)) for key, value in outputs.items()},
            **run_failure_fields(exc, phase, source["actual_updates"], raised_by_check)}


GPU_OBSERVATION_SCHEMA = "skillformer_gpu_capacity_observation_v1"


class GpuCapacityError(ValueError):
    def __init__(self, observation):
        super().__init__("shared GPU capacity check rejected " + observation["phase"])
        self.observation = observation


def _gpu_query(field, option):
    try:
        result = subprocess.run(
            ["nvidia-smi", option, "--format=csv,noheader,nounits"],
            check=True, capture_output=True, text=True, timeout=10)
    except subprocess.TimeoutExpired:
        return None, field + "_query_timeout"
    except (OSError, subprocess.SubprocessError, UnicodeError):
        return None, field + "_query_failed"
    return result.stdout.strip().splitlines(), None


def _reported_int(text, minimum, maximum):
    token = text.strip()
    if re.fullmatch(r"[0-9]{1,9}", token):
        number = int(token)
        if minimum <= number <= maximum:
            return number
    return None


def gpu_capacity_check(cap_mib, phase):
    require(type(cap_mib) is int and 256 <= cap_mib <= 32768
            and phase in {"startup", "post_load"}, "invalid shared GPU check controls")
    gpu_rows, gpu_error = _gpu_query("gpu", "--query-gpu=memory.used,memory.total,utilization.gpu")
    proc_rows, proc_error = _gpu_query("compute", "--query-compute-apps=pid")
    gpu_count = len(gpu_rows) if gpu_rows is not None else None
    used = total = utilization = processes = free = None
    reasons = []
    if gpu_error:
        reasons.append(gpu_error)
    elif gpu_count != 1:
        reasons.append("gpu_count_not_one")
    else:
        fields = gpu_rows[0].split(",")
        if len(fields) == 3:
            used = _reported_int(fields[0], 0, 999999999)
            total = _reported_int(fields[1], 1, 999999999)
            utilization = _reported_int(fields[2], 0, 100)
        if None in (used, total, utilization):
            reasons.append("gpu_output_format")
        if used is not None and total is not None:
            if used <= total:
                free = total - used
            else:
                reasons.append("gpu_used_exceeds_total")
    if proc_error:
        reasons.append(proc_error)
    elif all(_reported_int(row, 1, 999999999) is not None for row in proc_rows):
        processes = len(proc_rows)
    else:
        reasons.append("compute_output_format")
    required = cap_mib + GPU_MARGIN_MIB
    values = {"gpu_count": gpu_count, "memory_used_mib": used, "memory_total_mib": total,
              "utilization_gpu_pct": utilization, "compute_process_count": processes, "free_mib": free}
    decision = "UNKNOWN" if reasons else ("PASS" if free >= required else "INSUFFICIENT")
    observation = {"schema": GPU_OBSERVATION_SCHEMA, "phase": phase,
                   "checked_at_utc": datetime.now(timezone.utc).isoformat(), **values,
                   "cap_mib": cap_mib, "required_free_mib": required, "decision": decision,
                   "reason": "+".join(reasons) if reasons else (
                       "capacity_sufficient" if decision == "PASS" else "insufficient_free_memory"),
                   "unknown_fields": sorted(key for key, value in values.items() if value is None)}
    if decision != "PASS":
        raise GpuCapacityError(observation)
    return observation


def observe_gpu(cap_mib, phase, evidence_dir):
    path = Path(evidence_dir) / (phase + ".json")
    try:
        observation = gpu_capacity_check(cap_mib, phase)
    except GpuCapacityError as exc:
        with path.open("xb") as stream:
            stream.write(canonical(exc.observation))
        raise
    with path.open("xb") as stream:
        stream.write(canonical(observation))
    return observation


@contextlib.contextmanager
def gpu_check_lock(path, check):
    """Exclusive lock shared by our runs' post-load checks (None: no lock). Waiting respects the run deadline."""
    if path is None:
        yield
        return
    import fcntl
    descriptor = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        while True:
            try:
                fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                check()
                time.sleep(LOCK_POLL_SECONDS)
        yield
    finally:
        os.close(descriptor)  # closing the descriptor releases the lock


def wait_for_post_load(cap_mib, evidence_dir, deadline, check):
    """Post-load capacity check that waits for memory instead of discarding the loaded data."""
    waits = Path(evidence_dir) / "post_load_waits.jsonl"
    limit = min(deadline, time.monotonic() + POST_LOAD_WAIT_SECONDS)
    while True:
        check()
        try:
            observation = gpu_capacity_check(cap_mib, "post_load")
        except GpuCapacityError as exc:
            if exc.observation.get("decision") == "INSUFFICIENT" and time.monotonic() + POST_LOAD_POLL_SECONDS < limit:
                with waits.open("ab") as stream:
                    stream.write(canonical(exc.observation))
                time.sleep(POST_LOAD_POLL_SECONDS)
                continue
            with (Path(evidence_dir) / "post_load.json").open("xb") as stream:
                stream.write(canonical(exc.observation))
            raise
        with (Path(evidence_dir) / "post_load.json").open("xb") as stream:
            stream.write(canonical(observation))
        return observation


def load_d0_v0(scope):
    import torch
    from formal_data_load_v5 import InputSequence, load_targets
    datasets = {}
    for role in ("D0", "V0"):
        kwargs = dict(role=role, authorization_key=scope["authorization_key"])
        rows = InputSequence(scope["data"], scope["hashes"], **kwargs)  # Memory-mapped, v3 record order.
        require(len(rows) > 0, role + " has no records")
        values = load_targets(scope["data"], scope["hashes"], inputs=rows, **kwargs)
        datasets[role] = (rows, torch.as_tensor(values, dtype=torch.float32, device="cpu"))
    return datasets


def training_worker(scope, deadline):
    require_stabilization_rules(scope["prereg"])
    admitted = preload_checks(scope)  # finding 4: before the OMP env, torch, data, codec and any GPU call
    reserve_ok(deadline, scope["auth"]["expires_at"])
    # Threads are bounded in the child before importing numerical dependencies.
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    import torch
    from formal_native_model_v2 import native_types
    from formal_codec_train_v2 import train_codec
    from formal_s6_train_v8 import train_s6
    from formal_s6_diag_record_v1 import DiagnosticRecorder
    from formal_prefix_artifacts_v3 import PrefixWriter, read_prefix
    from formal_prefix_artifacts_v3 import _atomic_write as publish  # one atomic-write implementation
    torch.set_num_threads(1)
    torch.set_float32_matmul_precision("highest")
    torch.backends.cuda.matmul.allow_tf32 = False
    soft_deadline, soft_expiry = soft_limits(deadline, scope["auth"]["expires_at"])
    check = fk.guard_check(lambda: check_budget(soft_deadline, soft_expiry))  # F5/F6 reserve; F7 origin flag
    started = time.monotonic()
    check()
    spec = scope["request"]["training"]
    ns, config = native_types(scope["request"]["model_sources"], codec_only=spec["kind"] == "codec-1")
    datasets = load_d0_v0(scope)
    check()
    codec = None
    if spec["kind"] == "s6" and spec["head"] != "raw_waypoint":
        codec = load_codec_checkpoint(scope, ns["TrajectoryVAE"](), scope["request"]["codec"])
    check()
    gpu = startup = cap = None
    if spec["device"] == "cuda:0":
        startup, cap = admitted["startup"], admitted["cap"]
        with gpu_check_lock(scope.get("gpu_lock_path"), check):
            gpu = wait_for_post_load(cap, scope["gpu_evidence_dir"], soft_deadline, check)
            check()
            torch.cuda.init()
            torch.cuda.set_per_process_memory_fraction(cap / gpu["memory_total_mib"], 0)
            hold = torch.empty(GPU_RESERVE_MIB << 20, dtype=torch.uint8, device="cuda:0")
            del hold  # kept by the caching allocator, so the next run's check sees it as used
            torch.cuda.reset_peak_memory_stats(0)
    device = torch.device(spec["device"])
    d0, d0_targets = datasets["D0"]
    v0, v0_targets = datasets["V0"]
    request = scope["request"]
    output = Path(scope["output"])
    log_path = output / "gradient_norm_rescaled.jsonl"
    log_state = {"bytes": 0, "count": 0}
    outputs = {"diagnostic_files": None, "checkpoint": None, "provenance": None}  # F5: updated step by step
    recording_errors = []

    def record_rescaled(event):
        raw = canonical(event)
        check()
        require(log_state["bytes"] + len(raw) <= request["limits"]["output_bytes"],
                "training output budget exceeded")
        with log_path.open("xb" if log_state["count"] == 0 else "ab") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        log_state["bytes"] += len(raw)
        log_state["count"] += 1

    trained = bounded_failure = None
    try:
        prefix_pin = None
        if spec["kind"] == "codec-1":
            state, result = train_codec(ns, d0_targets, v0_targets, spec["epochs"], device, check)
        else:
            output.mkdir(parents=True, exist_ok=False)
            identity = {"attempt_id": request["attempt_id"], "head": spec["head"], "q": spec["q"],
                        "seed": spec["seed"], "learning_rate": spec["learning_rate"], "updates": spec["updates"],
                        "interval": spec["updates"] // 20, "preregistration_sha256": scope["hashes"]["preregistration"],
                        "codec_sha256": None if codec is None else request["codec"]["sha256"]}
            prefix_root = output / "prefix"
            # Server-side only, never returned; prefix v2 bounds the directory before every write.
            writer = PrefixWriter(prefix_root, identity, request["limits"]["output_bytes"])
            block = admitted["recorder"]
            require(block == RECORDER_BLOCK, "the admitted recorder block differs from the registered block")
            recorder = DiagnosticRecorder(output / "diagnostics", block["recorder_byte_cap"])
            diag_kwargs = {key: block[key] for key in ("diag_every", "anomaly_norm", "anomaly_gap", "snapshot_every")}

            def on_validation(summary, best_state):
                check()
                writer.record(summary, best_state)

            def bounded_failure(report):
                """Failure record without repeating the rescale events, which the fsynced log holds."""
                try:
                    report = dict(report)
                    events = report.pop("rescaled_steps")
                    raw = log_path.read_bytes() if log_path.exists() else b""
                    logged, complete = log_state["count"], log_state["bytes"]
                    # the trainer appends an event before record_rescaled writes it; if that write did not
                    # complete, the in-memory list holds exactly one more event than the fsynced log
                    unlogged = events[logged] if len(events) == logged + 1 else None
                    tail = raw[complete:]
                    match = (len(events) in (logged, logged + 1)
                             and raw[:complete] == b"".join(canonical(item) for item in events[:logged])
                             and (not tail or (unlogged is not None and canonical(unlogged).startswith(tail))))
                    report["rescaled_log"] = {"name": log_path.name, "count": logged, "complete_bytes": complete,
                                              "bytes": len(raw), "sha256": digest(raw) if raw else None,
                                              "events_match_log": match}
                    report["unlogged_event"] = unlogged
                    report["worker_seconds"] = time.monotonic() - started
                    writer.record_failure(report)
                except BaseException as record_error:  # best effort; the caller re-raises the original failure
                    print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)

            close_error = None
            try:
                state, result = train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check,
                                         record_rescaled=record_rescaled, on_validation=on_validation,
                                         on_failure=bounded_failure, recorder=recorder, **diag_kwargs)
                trained = result  # F5: first statement after a returned training, before any later step
            except BoundaryError as exc:
                raise BoundaryError("%s (gradient_norm_rescaled_count=%d)" % (exc, log_state["count"])) from exc
            finally:
                try:
                    recorder.close()
                except BaseException as error:  # never mask a training failure; after success it fails the run
                    close_error = error
                    print("diagnostic recorder close failed: %s" % str(error)[:500], file=sys.stderr)
            if close_error is not None:  # F5: a recorder that did not close cleanly never yields a candidate
                recording_errors.append({"step": "close", "error": str(close_error)[:fk.MESSAGE_LIMIT]})
                raise BoundaryError("diagnostic recorder close failed: %s" % str(close_error)[:500])
            diag_files = {}
            for name in sorted(p.name for p in (output / "diagnostics").iterdir()):
                require(not name.endswith(".pending"), "diagnostic pending file left behind")
                raw = (output / "diagnostics" / name).read_bytes()
                diag_files[name] = {"bytes": len(raw), "sha256": digest(raw)}
            result["diagnostic_files"] = diag_files
            outputs["diagnostic_files"] = dict(diag_files)
            logged = b"".join(canonical(event) for event in result["gradient_norm_rescaled_steps"])
            require(result["gradient_norm_rescaled_count"] == log_state["count"]
                    and len(logged) == log_state["bytes"] and (not logged or log_path.read_bytes() == logged),
                    "gradient rescale log differs")
            result["gradient_norm_rescaled_log"] = {"name": log_path.name, "bytes": log_state["bytes"],
                                                     "sha256": digest(logged)} if logged else None
            curve, prefix_checkpoint = read_prefix(prefix_root, identity)
            require(curve["validations"] == result["validations"] and curve["best_update"] == result["best_update"]
                    and curve["best_V0_ADE"] == result["best_V0_ADE"], "prefix curve differs from the training result")
            curve_raw = (prefix_root / "prefix_curve.json").read_bytes()
            prefix_pin = {"curve": {"name": "prefix/prefix_curve.json", "bytes": len(curve_raw),
                                    "sha256": digest(curve_raw)},
                          "checkpoint": dict(curve["checkpoint"], name="prefix/" + curve["checkpoint"]["name"])}
        check()
        for rows, _ in datasets.values():
            rows.recheck()  # Memory-mapped inputs must be the files verified at load time.
        buffer = io.BytesIO()
        torch.save(state, buffer)
        checkpoint = buffer.getvalue()
        outputs["checkpoint"] = {"sha256": digest(checkpoint), "published": False}
        if prefix_pin is not None:
            require(prefix_pin["checkpoint"]["sha256"] == digest(checkpoint),
                    "final checkpoint differs from the persisted best prefix checkpoint")
        report = {"schema": "skillformer_training_provenance_v3", "status": "PENDING_PARENT_ACCEPTANCE",
                  "attempt_id": request["attempt_id"],
                  "contract_id": request["contract_id"], "freeze_sha256": scope["hashes"]["freeze"],
                  "input_control_sha256": scope["hashes"], "request_sha256": scope["hashes"]["request"],
                  "code_sha256": request["training_code_sha256"], "R03_code_sha256": request["code_sha256"],
                  "model_sources": request["model_sources"], "authorization_key": scope["authorization_key"],
                  "training_request": spec, "codec_asset": request.get("codec"),
                  "data_sha256": {role: {kind: entry["sha256"] for kind, entry in parts.items()}
                                 for role, parts in request["data_artifacts"].items()},
                  "record_ids": {role: list(item[0].record_ids) for role, item in datasets.items()},
                  "checkpoint_sha256": digest(checkpoint), "result": result,
                  "shared_resource_timing": spec["shared_resource_timing"],
                  "total_worker_seconds": time.monotonic() - started,
                  "prefix": prefix_pin,
                  "completion_condition": "parent success and child exit0; provenance is written last"}
        if gpu is not None:
            report.update(gpu_checks={"startup": startup, "post_load": gpu}, gpu_memory_cap_mib=cap,
                          peak_allocated_bytes=torch.cuda.max_memory_allocated(0),
                          peak_reserved_bytes=torch.cuda.max_memory_reserved(0))
        encoded = canonical(report)
        outputs["provenance"] = {"sha256": digest(encoded), "published": False}
        artifact_bytes = len(checkpoint) + len(encoded) + log_state["bytes"]
        receipt = completion_receipt(scope, digest(checkpoint), digest(encoded))
        require(artifact_bytes + len(receipt) <= request["limits"]["output_bytes"],
                "training output budget exceeded (including the completion receipt)")
        check()
        if spec["kind"] == "codec-1":
            output.mkdir(parents=True, exist_ok=False)
        publish(output / "checkpoint.pt", checkpoint)
        outputs["checkpoint"]["published"] = True
        check()
        publish(output / "provenance.json", encoded)
        outputs["provenance"]["published"] = True
        check()
        return {"status": "CANDIDATE_WRITTEN", "checkpoint_sha256": digest(checkpoint),
                "provenance_sha256": digest(encoded), "artifact_bytes": artifact_bytes,
                "kind": spec["kind"]}
    except BaseException as exc:
        if trained is not None and bounded_failure is not None:  # S6 training returned; a later step failed
            try:
                bounded_failure(run_written_record(trained, exc, "worker_finalization", outputs, recording_errors,
                                                   raised_by_check=exc is check.raised))
            except BaseException as record_error:  # never mask the original failure
                print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)
        raise


def completion_receipt(scope, checkpoint_sha256, provenance_sha256):
    """The exact receipt bytes the parent commits; the worker budgets the same bytes."""
    return canonical({"schema": "skillformer_training_completion_v3", "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
                      "parent_supervision": "SUCCESS", "child_exit_code": 0,
                      "attempt_id": scope["request"]["attempt_id"], "request_sha256": scope["hashes"]["request"],
                      "contract_id": scope["request"]["contract_id"], "freeze_sha256": scope["hashes"]["freeze"],
                      "checkpoint_sha256": checkpoint_sha256, "provenance_sha256": provenance_sha256})


def record_parent_failure(scope, candidate, exc):
    """After a written S6 candidate, a parent-side failure keeps the completed progress as a run-written failure
    record (finding 5: same record shape as worker_finalization, worker_outputs bound to the published products).
    It never overwrites a record: it writes its own pending file and links it to the final name; if a record already
    exists, that record is kept. Same caps and storage check as PrefixWriter. Best effort; never masks `exc`."""
    try:
        output = Path(scope["output"])
        if scope["request"]["training"]["kind"] != "s6" or not (output / "provenance.json").exists():
            return
        from formal_prefix_artifacts_v3 import (FAILURE, FAILURE_RECORD_CAP, PrefixWriter, _durable_dir,
                                                _finite_json, read_prefix)
        from formal_prefix_artifacts_v3 import canonical as prefix_canonical
        provenance_raw = (output / "provenance.json").read_bytes()
        provenance = json.loads(provenance_raw)
        result = provenance["result"]
        provenance_sha = (candidate["provenance_sha256"] if isinstance(candidate, dict)
                          and candidate.get("status") == "CANDIDATE_WRITTEN" else digest(provenance_raw))
        outputs = {"diagnostic_files": result.get("diagnostic_files"),
                   "checkpoint": {"sha256": provenance["checkpoint_sha256"], "published": True},
                   "provenance": {"sha256": provenance_sha, "published": True}}
        record = run_written_record(result, exc, "parent_acceptance", outputs, [], raised_by_check=False)
        events = record.pop("rescaled_steps")
        log = output / "gradient_norm_rescaled.jsonl"
        raw_log = log.read_bytes() if log.exists() else b""
        record["rescaled_log"] = {"name": log.name, "count": len(events), "complete_bytes": len(raw_log),
                                  "bytes": len(raw_log), "sha256": digest(raw_log) if raw_log else None,
                                  "events_match_log": b"".join(canonical(item) for item in events) == raw_log}
        record["unlogged_event"] = None
        record["worker_seconds"] = provenance["total_worker_seconds"]
        curve, _ = read_prefix(output / "prefix")
        writer = PrefixWriter.attach(output / "prefix", curve["identity"], scope["request"]["limits"]["output_bytes"])
        raw = prefix_canonical(_finite_json(dict(record, identity=writer.identity, status="FAILED_RUN_PROGRESS")))
        require(len(raw) <= FAILURE_RECORD_CAP, "failure record exceeds its cap")
        require(writer._usage() + len(raw) <= writer.storage_cap, "prefix storage budget exceeded")
        final = writer.root / FAILURE
        pending = writer.root / (".parent_" + FAILURE + ".pending")
        with pending.open("xb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(pending, final)  # never replaces an existing record (FileExistsError: another record won)
        except FileExistsError:
            print("a failure record already exists; the parent record is not written", file=sys.stderr)
        finally:
            pending.unlink()
            _durable_dir(writer.root)
    except BaseException as record_error:
        print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)


def supervise_and_accept(scope, deadline):
    """Finding 5: the bounded child and the parent's acceptance in one try; any parent-side failure after a written
    candidate leaves a run-written record. The only supported route into training_worker for step 2 (called from
    `run`, behind the closed formal gate, and from stage v19 run-one)."""
    candidate = None
    try:
        candidate = bounded_call(training_worker, (scope, deadline), deadline)
        return _accept_candidate(scope, candidate, deadline)
    except BaseException as exc:
        record_parent_failure(scope, candidate, exc)
        raise


def accept_candidate(scope, candidate, deadline):
    """Kept for callers that already hold a candidate: any failure after a written S6 candidate leaves a record."""
    try:
        return _accept_candidate(scope, candidate, deadline)
    except BaseException as exc:
        record_parent_failure(scope, candidate, exc)
        raise


def _accept_candidate(scope, candidate, deadline):
    """Parent-only final step after bounded_call observed child exit0 and success.

    A failed/expired candidate remains unconsumable. A pending receipt filename
    is rejected by the loader. The rename is the final commit operation.
    """
    require(candidate.get("status") == "CANDIDATE_WRITTEN", "child did not produce a pending candidate")
    encoded = completion_receipt(scope, candidate["checkpoint_sha256"], candidate["provenance_sha256"])
    receipt = json.loads(encoded)
    require(candidate["artifact_bytes"] + len(encoded) <= scope["request"]["limits"]["output_bytes"],
            "completion receipt exceeds training output budget")
    output = Path(scope["output"])
    pending, final = output / ".completion.pending", output / "completion.json"
    require(not pending.exists() and not final.exists(), "completion receipt already exists")
    result = dict(candidate, status="COMPLETE", completion_sha256=digest(encoded),
                  producer_attempt_id=receipt["attempt_id"], producer_request_sha256=receipt["request_sha256"])
    check_budget(deadline, scope["auth"]["expires_at"])
    with pending.open("xb") as stream:
        stream.write(encoded)
    check_budget(deadline, scope["auth"]["expires_at"])
    pending.rename(final)
    return result


def run(entries, extra_entries, output):
    started = time.monotonic()
    data, hashes = read_training_controls(entries, extra_entries)
    scope = formal_gate(data, hashes, output)
    expiry = datetime.fromisoformat(scope["auth"]["expires_at"])
    seconds_left = (expiry - datetime.now(timezone.utc)).total_seconds()
    deadline = min(started + scope["request"]["limits"]["seconds"], time.monotonic() + seconds_left)
    return supervise_and_accept(scope, deadline)


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    add_control_arguments(result)
    for name in ("preregistration", "old_assets"):
        result.add_argument("--" + name.replace("_", "-"), required=True, type=Path)
        result.add_argument("--" + name.replace("_", "-") + "-sha256", required=True)
    result.add_argument("--output", required=True, type=Path)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    extras = {name: (getattr(args, name), getattr(args, name + "_sha256"))
              for name in ("preregistration", "old_assets")}
    try:
        report = run(argument_entries(args), extras, args.output)
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
