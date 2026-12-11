# -*- coding: utf-8 -*-
"""Authenticated entry for step-2 batches (stage v18, stage name `stage2_batch`); derived from stage v17.

v18 (2026-11-10; FORMAL_GRID_CHAIN_DESIGN_V5 C4, and section 2 for batch E):
- Batches. Purpose `engineering_coverage_E` (batch E and E-det; the formal purpose waits for boundary v17). Every
  run is gated by the batch-E entry (formal_eng_coverage_run_v1, boundary v16, run v16, trainer v7). A batch holds
  1 to 23 runs, distinct rows of one approved E plan (E-det's single run and its pair are separate batches), with one
  GPU cap; `max_parallel` is 1 or 2 (D6).
- Pause after a verified failure (C4). Stage v17 treated every non-zero exit as a training failure, although the
  child also exits 2 for configuration and I/O errors. When a child ends with any exit other than 0 or a pre-training
  GPU refusal, v18 validates its failure evidence on the server with artifacts v7 (curve, failure record, rescale
  log), against the identity gated before the batch started:
  - a valid record with failure_class NUMERIC is NUMERIC_FAILURE;
  - anything else (OTHER class, no record, invalid evidence, an overdue child) is OTHER_FAILURE.
  Either one pauses the batch: no further admission; queued runs, and a run refused by the GPU check afterwards,
  become NOT_STARTED_PAUSED; running children finish normally. The result then has batch_status
  PAUSED_AFTER_FAILURE with the triggering run, its class and the evidence summary; otherwise ALL_RUNS_ENDED.
  Exit 3 without a training directory is still a GPU refusal before training and is readmitted as before.
- The child status names CHILD_EXIT0, NOT_STARTED_GPU, NOT_STARTED_DEADLINE and TERMINATED_AT_BATCH_DEADLINE are
  unchanged; CHILD_FAILED is replaced by NUMERIC_FAILURE / OTHER_FAILURE.
Everything else (admission control, process groups, overdue handling, bounded logs, deadlines, state files) is v17.

Stage v17 text follows.

Two modes:
- `batch`: the scheduler the detached supervisor starts.
  - Checks the whole batch spec first and starts nothing if any run fails its gate. The checks are: the closure
    pins, every run's controls and its diagnostic gate, and the codec-1 reference for output-only runs.
  - Then runs the runs in spec order, at most `max_parallel` at a time. Each run is a `run-one` child in its own
    process group. Its training happens in the child's bounded worker (the reviewed single-run path).
  - Admission control: a run is admitted only when the GPU's free memory, minus the part of the caps that our
    running runs have not yet allocated, covers its cap plus the margin (`admission_check`). Otherwise the
    scheduler waits `poll_seconds` and checks again. Waiting is not a retry.
  - A run whose child is refused by its own startup or post-load GPU check (exit 3) started no training. It may
    be admitted again later, each time with a fresh evidence directory `gpu_checks_a<k>`, at most
    `max_admissions` times. A run that started training is never run again; its outcome is recorded as it is.
  - Children run in their own process groups inside the watchdog's session, so the supervisor's marker census
    still sees them.
  - The scheduler stops admitting when the batch deadline leaves less than one run's limit. Any child still
    running at the deadline is ended through its own process group, and only ours. Nothing else is signalled.
  - The scheduler creates the batch directory itself, only after the whole spec passed its gate; an existing
    directory is refused, so a batch never reuses earlier state.
  - Progress goes atomically to `batch_state.json`; the end state goes to `batch_result.json`. The state keeps the
    last 500 admission observations (each run's own admissions keep theirs in full).
  - A child whose leader exits is handled like an overdue one: its whole process group is ended (any surviving
    worker included) before its slot is released; the leader is observed without being reaped until then. All
    children found finished or overdue in one pass share one grace.
  - Each child's stdout and stderr are copied through a bounded writer (at most 1 MiB per stream and admission).
  - Threads: the scheduler passes OMP/MKL 4 to its children; the training worker itself sets 1 thread.
- `run-one`: one run, exactly the reviewed single-run path of stage v16, with the diagnostic gate. The path is:
  controls → gate → codec check (output-only) → startup GPU observation → bounded training worker →
  parent acceptance. Bound to boundary v15, run v15, native v4, trainer v6 and recorder v1.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REVIEWED = {
    "formal_a4_calibration_plan_gate_v1.py": "63432646652b1a460b9ef1d4550145ee849b9a168234396ce318262283ea4692",
    "formal_a4_calibration_plan_gate_v4.py": "4c17ff220d956d92cb0b9d223c892db2f1a4da0ca278c0152b4427c86322dfd1",
    "formal_a4_calibration_plan_gate_v6.py": "cf8a143c002eb2a04f35f28355261721d32319379b1c014d78cdbcfc0f5ae7df",
    "formal_codec_train_v2.py": "469821f8962b35593c2ad22964c90c12eec63401ba9720611b6ae42c2b202a26",
    "formal_data_boundary_v3.py": "4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b",
    "formal_data_boundary_v5.py": "89d25b391c4e0634b760de7082310be54e1d925c0d7d3ef09ac297bc594641e0",
    "formal_data_extract_v3.py": "7a41a1c446f818127c7c20b9a6fe83c6f4900c75348259ea2f826ca55dee9161",
    "formal_data_extract_v5.py": "32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44",
    "formal_data_load_v3.py": "a6707e4d0f6523b18b621093c84cbd8827152521907a03fab778585108d7c9b6",
    "formal_data_load_v5.py": "877b4c522a8be2d63debd372679d9335908b46189fcb71d5e268fe988d4f18ac",
    "formal_data_store_v5.py": "d5849640460a53869247fc2ed77a653be243f38dad3f798deffc0b41fa1a888b",
    "formal_data_supervisor_v3.py": "f972d69b473c691cf9e07fce0d0333e3d37518e8ae646a4d1ea3388e76caef02",
    "formal_native_model_v2.py": "ae541f24b68ecb8f57725f0ef4675cc506f43963666daa3ba3a02e824ef63aa6",
    "formal_nuplan_processor_v3.py": "45e1313b633de98ec03dd15c717a72dd25092aa5ade3e395e6d15fd3ece7ae7c",
    "formal_nuplan_source_v3.py": "8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c",
    "formal_nuplan_sql_v3.py": "bb13778aaa9db8cdfbe106e7bbcb7b65023fa5537895656c7abb084a745a4d03",
    "formal_s6_train_v2.py": "3304eaa9a2bc288d0ab59007eddde99a5071ea81ab1854b98483f5842bd767b4",
    "formal_time_grid_v3.py": "78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538",
    "formal_native_model_v3.py": "d4a9a698b47579351f9ebff35047c9403ff5e6cbaa4a05a8e1b020d6a0a60cff",
    "formal_prefix_artifacts_v3.py": "0f2e40051f71eae2c5ed37d51bc8ecc466777627db054076910f6697f0e0eadb",
    # frozen by freeze_stage17_closure_v1.py from the current files (FREEZE_RECORDS/)
    "formal_native_model_v4.py": "e8b1650681a159e7e76404d704808ab67d386b4a9af0273980a30c871b49a9f5",
    "formal_s6_train_v6.py": "ad201622a9b3ddc80cde93352b66191831f4dd92865e4f26995eb4ceddf0d922",
    "formal_s6_diag_record_v1.py": "b95c1e3e701544c5392f65098b31f90a68f9dd1e83974afcf3196256f283f457",
    "a4_action_wire_v3.py": "c793d9f3510b8a5be22316320cdc62bf318aedfa430c4a3385e55ec3aa9df164",
    # step-2 closure, frozen from the current files at packaging
    "formal_s6_train_v7.py": "2709a294b249c58a5cbb21eed3a6cc3a790a59dc4b15a22b64e3f72a0af0a950",
    "formal_training_boundary_v16.py": "c6a497521fb00c6674ac3d46dcf3101e2bdd214fb08447b6a51420c3bc36ad3e",
    "formal_training_run_v16.py": "36ed91f35d2aad5b08e5045cc62a9550c8cb12519c6d9878f4dad89da27d30d7",
    "formal_eng_coverage_run_v1.py": "156c93814379ba43bda180c5d0cf088da3539dae291f1127474d82fec4049696",
    "u_approval_check_v1.py": "68730e6e0e7d7f4fe295edb6c72ddf0cac88aed5db9b21c662cdb5d91428d3dd",
    "stabilization_artifacts_v7.py": "6d063e3f859b160eb846878ce65525261ca002e8e3f710f4822c93f5f876d0d0",
}
CODEC_TRAINING = {
    "formal_training_boundary_v5.py": "56ebbcddb353c56832e9e4b1899fc2e42305b8062a50facb43a31bd1fa160028",
    "formal_training_run_v5.py": "196c816659020e2448f5a576e0d38e0c4a393c7ee8949f746dbb6953c2cde270",
    "formal_native_model_v2.py": "ae541f24b68ecb8f57725f0ef4675cc506f43963666daa3ba3a02e824ef63aa6",
    "formal_codec_train_v2.py": "469821f8962b35593c2ad22964c90c12eec63401ba9720611b6ae42c2b202a26",
    "formal_s6_train_v2.py": "3304eaa9a2bc288d0ab59007eddde99a5071ea81ab1854b98483f5842bd767b4"
}
SPEC_SCHEMA = "skillformer_stage2_batch_v1"
STAGE = "stage2_batch"
PURPOSES = ("engineering_coverage_E",)
MAX_RUNS = 23
FAILURE_STATUSES = ("NUMERIC_FAILURE", "OTHER_FAILURE")
SHARED_KEYS = {"freeze", "parents", "contract", "preregistration", "old_assets"}
RUN_KEYS = {"run_id", "policy", "request", "output_dir"}
PREDECESSOR_KEYS = {"codec_plan", "codec_completion", "codec_producer_request"}
GPU_INSUFFICIENT = "INSUFFICIENT_GPU_MEMORY_DO_NOT_START"
STATE, RESULT = "batch_state.json", "batch_result.json"
CHILD_GRACE = 120.0
OVERDUE_GRACE, DEADLINE_GRACE = 10.0, 5.0  # the supervisor allows the scheduler 20 s past its deadline
CHILD_LOG_CAP = (1 << 20) - 256  # per stream and admission, written at most; leaves room for the truncation note
LOG_JOIN_SECONDS = 2.0


class GpuRefused(ValueError):
    def __init__(self, observation):
        super().__init__(GPU_INSUFFICIENT)
        self.observation = observation


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pin(item, cap=8 << 20):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"}, "A4 pin fields differ")
    path = Path(item["path"])
    require(path.is_absolute() and path.resolve() == path and path.is_file(), "A4 pin path differs")
    require(0 < path.stat().st_size <= cap, "A4 pin size differs: " + path.name)
    with path.open("rb") as stream:
        raw = stream.read(cap + 1)
    require(0 < len(raw) <= cap and hashlib.sha256(raw).hexdigest() == item["sha256"],
            "A4 pin SHA/size differs: " + path.name)
    return raw


def atomic_json(path, value):
    raw = (json.dumps(value, sort_keys=True, indent=1) + "\n").encode("utf-8")
    pending = path.with_name(path.name + ".pending")
    with pending.open("wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(pending, path)


def load_closure(spec):
    require(spec.get("status") == "READY_FOR_SEPARATE_USER_APPROVAL" and spec.get("schema") == SPEC_SCHEMA
            and spec.get("stage") == STAGE and spec.get("not_confirmatory") is True
            and spec.get("purpose") in PURPOSES, "step-2 batch identity differs")
    require(spec["module_sha256"] == REVIEWED and all(len(v) == 64 for v in REVIEWED.values()),
            "reviewed step-2 closure differs")
    root = Path(spec["module_root"])
    require(root.is_absolute() and root.resolve() == root, "module root differs")
    for name, expected in REVIEWED.items():
        pin({"path": str(root / name), "sha256": expected})
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))


def codec_training_compatible(provenance_codes, producer, consumer):
    from formal_training_boundary_v16 import TRAINING_FILES
    return (provenance_codes == producer["training_code_sha256"] == CODEC_TRAINING
            and consumer["training_code_sha256"] == {name: REVIEWED[name] for name in TRAINING_FILES})


def check_codec(scope, plan, inputs, validated):
    """The v16 codec-1 reference check (metadata and bytes, no deserialization), bound to boundary v16."""
    from formal_a4_calibration_plan_gate_v6 import OLD_PREREG_SHA, PREREG_SHA
    completion, producer = validated["predecessor"]
    request, hashes = scope["request"], scope["hashes"]
    entry = request["codec"]
    require(inputs["codec_completion"] == {"path": entry["completion_path"], "sha256": entry["completion_sha256"]}
            and Path(entry["completion_path"]).name == "completion.json"
            and completion["attempt_id"] == entry["producer_attempt_id"]
            and completion["request_sha256"] == entry["producer_request_sha256"]
            and completion["freeze_sha256"] == hashes["freeze"]
            and completion["provenance_sha256"] == entry["provenance_sha256"]
            and completion["checkpoint_sha256"] == entry["sha256"] == plan["predecessor"]["codec_checkpoint_sha256"],
            "same completed codec-1 reference required")
    require(entry["sha256"] not in scope["old_sha256"], "historical codec is forbidden")
    remaining = min(producer["limits"]["output_bytes"], 32 << 20) - len(pin(inputs["codec_completion"]))
    provenance_raw = pin({"path": entry["provenance_path"], "sha256": entry["provenance_sha256"]}, remaining)
    provenance = json.loads(provenance_raw)
    require(provenance.get("schema") == "skillformer_training_provenance_v3"
            and provenance.get("status") == "PENDING_PARENT_ACCEPTANCE"
            and provenance.get("authorization_key") == "calibration_pilot"
            and all(provenance.get(key) == completion[key] for key in
                    ("attempt_id", "request_sha256", "contract_id", "freeze_sha256", "checkpoint_sha256"))
            and provenance["input_control_sha256"]["preregistration"] == OLD_PREREG_SHA
            and producer["preregistration_sha256"] == OLD_PREREG_SHA
            and hashes["preregistration"] == PREREG_SHA, "codec-1 provenance/controls differ")
    expected_data = {role: {kind: item["sha256"] for kind, item in parts.items()}
                     for role, parts in request["data_artifacts"].items()}
    result = provenance["result"]
    require(provenance["data_sha256"] == expected_data
            and codec_training_compatible(provenance["code_sha256"], producer, request)
            and provenance["R03_code_sha256"] == producer["code_sha256"] == request["code_sha256"]
            and provenance["model_sources"] == producer["model_sources"]
            and {k: v["sha256"] for k, v in producer["model_sources"].items()}
            == {k: v["sha256"] for k, v in request["model_sources"].items()}
            and provenance["training_request"] == producer["training"]
            and result["codec_id"] == "codec-1" and result["seed"] == 1 and result["epochs"] == 400
            and result["training_role"] == result["normalization_role"] == "D0"
            and result["selection_role"] == "V0", "codec-1 data/code/training provenance differs")
    pin({"path": entry["path"], "sha256": entry["sha256"]}, remaining - len(provenance_raw))


def run_scope(spec, index):
    """Gate one run of the batch; returns (scope, run entry). Never reads arrays or uses the GPU."""
    from formal_a4_calibration_plan_gate_v6 import PREREG_SHA, validate_plan
    from formal_eng_coverage_run_v1 import eng_gate
    from formal_training_boundary_v16 import read_training_controls
    runs = spec["runs"]
    require(type(index) is int and 0 <= index < len(runs), "run index differs")
    entry = runs[index]
    require(isinstance(entry, dict) and set(entry) == RUN_KEYS, "run entry fields differ")
    plan = json.loads(pin(spec["plan"]))
    inputs = spec["predecessor"]
    require(isinstance(inputs, dict) and set(inputs) == PREDECESSOR_KEYS and plan.get("phase") == "native",
            "native phase/predecessor differs")
    validated = validate_plan(plan, {name: pin(item) for name, item in inputs.items()})
    require(set(spec["shared"]) == SHARED_KEYS, "shared control fields differ")
    controls = dict(spec["shared"], policy=entry["policy"], request=entry["request"])
    entries = {name: (Path(item["path"]), item["sha256"]) for name, item in controls.items()}
    extra = {name: entries.pop(name) for name in ("preregistration", "old_assets")}
    data, hashes = read_training_controls(entries, extra)
    require(hashes["preregistration"] == plan["preregistration_sha256"] == PREREG_SHA, "preregistration differs")
    scope = eng_gate(data, hashes, Path(entry["output_dir"]))
    request = scope["request"]
    require(request["attempt_id"].endswith(entry["run_id"]) and request["training"]["device"] == "cuda:0",
            "run identity or device differs")
    if request["training"]["head"] != "raw_waypoint":  # output_only and joint load codec-1
        check_codec(scope, plan, inputs, validated)
    return scope, entry


def check_batch(spec):
    """Every run gated before anything starts. The runs are distinct rows of one approved E plan, with one GPU cap.
    Returns (cap, identities): per run, what its failure evidence is later validated against (the output directory
    exists only after admission, so the gate cannot run again then)."""
    load_closure(spec)
    from formal_training_boundary_v16 import check_budget  # noqa: F401  (closure import check)
    runs = spec["runs"]
    require(isinstance(runs, list) and 1 <= len(runs) <= MAX_RUNS and len({r["run_id"] for r in runs}) == len(runs),
            "the batch must hold 1 to 23 distinct runs")
    require(spec.get("max_parallel") in (1, 2) and type(spec.get("poll_seconds")) is int
            and 30 <= spec["poll_seconds"] <= 600
            and type(spec.get("max_admissions")) is int and 1 <= spec["max_admissions"] <= 5,
            "scheduler controls differ")
    caps, plans, rows, identities = set(), set(), set(), {}
    for index in range(len(runs)):
        scope, entry = run_scope(spec, index)
        request = scope["request"]
        caps.add(request["limits"]["gpu_memory_cap_mib"])
        plans.add(request["e_plan"]["sha256"])
        rows.add(request["e_run_id"])
        identities[entry["run_id"]] = {"attempt_id": request["attempt_id"], "training": request["training"],
                                       "preregistration_sha256": scope["hashes"]["preregistration"],
                                       "codec": request.get("codec")}
    require(len(caps) == 1 and len(plans) == 1 and len(rows) == len(runs), "runs differ in GPU cap or E plan, "
            "or two runs name one plan row")
    return caps.pop(), identities


def run_one(spec, index, admission, supervised_deadline):
    """The reviewed single-run path with the batch-E gate (v16 `run`, minus the plan's single-run checks)."""
    load_closure(spec)
    started = time.monotonic()
    from formal_data_supervisor_v3 import bounded_call
    from formal_training_boundary_v16 import check_budget
    from formal_training_run_v16 import GpuCapacityError, accept_candidate, observe_gpu, training_worker
    scope, entry = run_scope(spec, index)
    request = scope["request"]
    expiry = scope["auth"]["expires_at"]
    seconds_left = (datetime.fromisoformat(expiry) - datetime.now(timezone.utc)).total_seconds()
    require(type(supervised_deadline) in (int, float) and math.isfinite(supervised_deadline), "deadline required")
    deadline = min(started + request["limits"]["seconds"], time.monotonic() + seconds_left, supervised_deadline)
    check_budget(deadline, expiry)
    cap = request["limits"]["gpu_memory_cap_mib"]
    evidence_dir = Path(entry["output_dir"]).parent / ("gpu_checks_a%d" % admission)
    evidence_dir.mkdir(parents=False, exist_ok=False)
    try:
        startup = observe_gpu(cap, "startup", evidence_dir)
    except GpuCapacityError as exc:
        raise GpuRefused(exc.observation) from exc
    scope.update(gpu_startup_observation=startup, gpu_evidence_dir=str(evidence_dir),
                 gpu_lock_path=str(Path(spec["batch_output_dir"]) / "gpu_check.lock"))
    check_budget(deadline, expiry)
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


def descendants(root_pid):
    """PIDs of root_pid and all its descendants, from /proc (read-only)."""
    children = {}
    for name in os.listdir("/proc"):
        if not name.isdigit():
            continue
        try:
            with open("/proc/%s/stat" % name, "rb") as stream:
                fields = stream.read().rsplit(b")", 1)[1].split()
            children.setdefault(int(fields[1]), []).append(int(name))
        except (OSError, IndexError, ValueError):
            continue
    found, stack = set(), [root_pid]
    while stack:
        pid = stack.pop()
        if pid not in found:
            found.add(pid)
            stack.extend(children.get(pid, []))
    return found


def admission_check(cap, running, margin):
    """Free memory minus the not-yet-allocated part of our running runs' caps must cover cap + margin."""
    from formal_training_run_v16 import _gpu_query, _reported_int
    rows, error = _gpu_query("gpu", "--query-gpu=memory.used,memory.total")
    apps, app_error = _gpu_query("compute", "--query-compute-apps=pid,used_memory")
    if error or app_error or rows is None or len(rows) != 1:
        return {"decision": "UNKNOWN", "reason": error or app_error or "gpu_count_not_one"}
    fields = rows[0].split(",")
    used, total = (_reported_int(x, 0, 999999999) for x in fields) if len(fields) == 2 else (None, None)
    if used is None or total is None or used > total:
        return {"decision": "UNKNOWN", "reason": "gpu_output_format"}
    by_pid = {}
    for row in apps or []:
        parts = row.split(",")
        if len(parts) != 2:
            return {"decision": "UNKNOWN", "reason": "compute_output_format"}
        pid, mib = _reported_int(parts[0], 1, 999999999), _reported_int(parts[1], 0, 999999999)
        if pid is None or mib is None:
            return {"decision": "UNKNOWN", "reason": "compute_output_format"}
        by_pid[pid] = by_pid.get(pid, 0) + mib
    reserve = 0
    for child in running.values():
        ours = sum(by_pid.get(pid, 0) for pid in descendants(child["process"].pid))
        reserve += max(0, cap - ours)
    free = total - used
    available = free - reserve
    decision = "ADMIT" if available >= cap + margin else "WAIT"
    return {"decision": decision, "free_mib": free, "reserved_for_running_mib": reserve,
            "required_mib": cap + margin, "running": len(running)}


def child_setup():
    """Own process group inside the watchdog's session (the supervisor's marker census stays valid), lower priority."""
    os.setpgid(0, 0)
    os.nice(10)


def leader_exited(process):
    """True once the child leader has exited; it is observed, not reaped, so its group id stays ours until reaped."""
    return os.waitid(os.P_PID, process.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT) is not None


class BoundedLogs:
    """Copies a child's stdout and stderr to their files, keeping at most CHILD_LOG_CAP bytes each.

    The rest is read and dropped (so the child never blocks on a full pipe), and a one-line note with the dropped
    count closes a truncated file. Each file therefore stays within the 1 MiB readback cap.
    """

    def __init__(self, pairs):
        import threading
        self.threads = [threading.Thread(target=self.copy, args=pair, daemon=True) for pair in pairs]
        for thread in self.threads:
            thread.start()

    @staticmethod
    def copy(source, sink):
        kept = dropped = 0
        try:
            descriptor = source.fileno()
            while True:
                chunk = os.read(descriptor, 1 << 16)
                if not chunk:
                    break
                room = max(0, CHILD_LOG_CAP - kept)
                if room:
                    sink.write(chunk[:room])
                    sink.flush()
                    kept += min(room, len(chunk))
                dropped += max(0, len(chunk) - room)
            if dropped:
                sink.write(("\n[log truncated: %d bytes dropped]\n" % dropped).encode("ascii"))
        finally:
            sink.close()
            source.close()

    def join(self, seconds):
        for thread in self.threads:
            thread.join(seconds)


def end_groups(processes, grace):
    """End our own children together with everything in their process groups (their bounded workers included).

    SIGTERM goes to every group first. The leaders are then only observed, not reaped (`WNOWAIT`), until all have
    exited or the shared grace runs out. SIGKILL then goes to every group, so members that ignored SIGTERM end too.
    The leaders are reaped last. Until then each leader holds its group id, so no id can have passed to an unrelated
    process when it is signalled. Returns the leaders' exit codes in order.
    """
    for process in processes:
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    limit = time.monotonic() + grace
    waiting = list(processes)
    while waiting and time.monotonic() < limit:
        waiting = [p for p in waiting if os.waitid(os.P_PID, p.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT) is None]
        if waiting:
            time.sleep(0.2)
    for process in processes:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    return [process.wait() for process in processes]


def _bounded_read(path, cap):
    """The file's bytes if it exists and holds at most `cap` bytes; None if it does not exist."""
    if not path.is_file():
        return None
    with path.open("rb") as stream:
        raw = stream.read(cap + 1)
    require(len(raw) <= cap, "failure evidence exceeds its cap: " + path.name)
    return raw


def classify_failure(output_dir, identity):
    """NUMERIC_FAILURE only for a failure record that artifacts v7 validates, together with the curve and rescale log
    when they exist, and whose class is NUMERIC; OTHER_FAILURE otherwise. Never raises: an unreadable or invalid record
    is OTHER_FAILURE with the reason."""
    try:
        from stabilization_artifacts_v7 import (CURVE, CURVE_CAP, FAILURE, FAILURE_LOG_CAP, FAILURE_RECORD_CAP, LOG,
                                                validate_prefix_failure)
        out = Path(output_dir)
        record_raw = _bounded_read(out / FAILURE, FAILURE_RECORD_CAP)
        if record_raw is None:
            return "OTHER_FAILURE", {"record": "MISSING"}
        summary = validate_prefix_failure(_bounded_read(out / CURVE, CURVE_CAP), record_raw,
                                          _bounded_read(out / LOG, FAILURE_LOG_CAP), identity["training"],
                                          identity["preregistration_sha256"], identity["attempt_id"], identity["codec"])
    except Exception as exc:  # noqa: BLE001 - any doubt about the evidence makes the failure OTHER
        return "OTHER_FAILURE", {"record": "INVALID", "error": (str(exc) or type(exc).__name__)[:300]}
    record = summary["failure_record"]
    status = "NUMERIC_FAILURE" if record["failure_class"] == "NUMERIC" else "OTHER_FAILURE"
    return status, {"record": "VALID", "failure_class": record["failure_class"],
                    "failure_kind": record["failure_kind"], "phase": record["phase"],
                    "last_completed_update": record["last_completed_update"], "record_sha256": record["sha256"]}


def schedule(spec, spec_path, spec_sha, supervised_deadline, out):
    """The batch scheduler. Returns the batch result dict (also written to batch_result.json)."""
    cap, identities = check_batch(spec)  # first: it checks the closure and puts the bundle on sys.path (-I leaves it off)
    from formal_training_run_v16 import GPU_MARGIN_MIB
    runs = spec["runs"]
    per_run = max(json.loads(pin(r["request"]))["limits"]["seconds"] for r in runs)
    out.mkdir(parents=False, exist_ok=False)  # created only after every run passed its gate; never reused
    state = {"schema": "skillformer_a4_diag_batch_state_v1", "started_at_utc": datetime.now(timezone.utc).isoformat(),
             "runs": {r["run_id"]: {"status": "PENDING", "admissions": [], "exit_code": None} for r in runs},
             "admission_log": [], "batch_status": "RUNNING", "pause": None}
    pending = list(range(len(runs)))
    running = {}
    atomic_json(out / STATE, state)
    while pending or running:
        now = time.monotonic()
        done = [(index, child, leader_exited(child["process"])) for index, child in sorted(running.items())]
        done = [(index, child, exited) for index, child, exited in done if exited or now > child["deadline"]]
        codes = []
        if done:  # finished or overdue: end each one's whole group (ours only), one shared grace, then reap
            overdue = any(not exited for _, _, exited in done)
            codes = end_groups([child["process"] for _, child, _ in done], OVERDUE_GRACE if overdue else 0.0)
            for _, child, _ in done:
                child["logs"].join(LOG_JOIN_SECONDS)
        for (index, child, exited), code in zip(done, codes):
            run_id = runs[index]["run_id"]
            if not exited:
                state["runs"][run_id]["overdue_terminated"] = True
            row = state["runs"][run_id]
            row["exit_code"] = code
            row["admissions"][-1].update(exit_code=code, finished_at_utc=datetime.now(timezone.utc).isoformat())
            del running[index]
            output = Path(runs[index]["output_dir"])
            paused = state["pause"] is not None
            if code == 3 and not output.exists() and paused:
                row["status"] = "NOT_STARTED_PAUSED"
            elif code == 3 and not output.exists() and len(row["admissions"]) < spec["max_admissions"]:
                row["status"] = "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING"
                pending.insert(0, index)
            elif code == 3 and not output.exists():
                row["status"] = "NOT_STARTED_GPU"
            elif code == 0:
                row["status"] = "CHILD_EXIT0"
            else:  # a verified failure class; the first one pauses the batch
                row["status"], row["failure_evidence"] = classify_failure(output, identities[run_id])
                if not paused:
                    state["pause"] = {"run_id": run_id, "status": row["status"],
                                      "at_utc": datetime.now(timezone.utc).isoformat()}
                    for queued in pending:
                        state["runs"][runs[queued]["run_id"]]["status"] = "NOT_STARTED_PAUSED"
                    pending = []
            atomic_json(out / STATE, state)
        if not pending and not running:
            break
        if pending and len(running) < spec["max_parallel"]:
            if supervised_deadline - time.monotonic() < per_run + CHILD_GRACE:
                for index in pending:
                    state["runs"][runs[index]["run_id"]]["status"] = "NOT_STARTED_DEADLINE"
                pending = []
                atomic_json(out / STATE, state)
                continue
            check = admission_check(cap, running, GPU_MARGIN_MIB)
            state["admission_log"].append(dict(check, at_utc=datetime.now(timezone.utc).isoformat()))
            state["admission_log"] = state["admission_log"][-500:]
            if check["decision"] == "ADMIT":
                index = pending.pop(0)
                run_id = runs[index]["run_id"]
                admission = len(state["runs"][run_id]["admissions"]) + 1
                log_dir = Path(runs[index]["output_dir"]).parent
                log_dir.mkdir(parents=True, exist_ok=True)
                sinks = [open(log_dir / ("child_a%d_%s.bin" % (admission, name)), "xb") for name in ("stdout", "stderr")]
                env = dict(os.environ, OMP_NUM_THREADS="4", MKL_NUM_THREADS="4")
                process = subprocess.Popen(
                    [sys.executable, "-I", "-B", str(Path(__file__).resolve()), "run-one", "--spec", str(spec_path),
                     "--spec-sha256", spec_sha, "--index", str(index), "--admission", str(admission),
                     "--supervised-deadline-unix", str(time.time() + (supervised_deadline - time.monotonic()))],
                    stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                    preexec_fn=child_setup)
                running[index] = {"process": process, "deadline": time.monotonic() + per_run + CHILD_GRACE,
                                  "logs": BoundedLogs([(process.stdout, sinks[0]), (process.stderr, sinks[1])])}
                state["runs"][run_id]["status"] = "RUNNING"
                state["runs"][run_id]["admissions"].append({"admission": admission, "pid": process.pid,
                                                            "started_at_utc": datetime.now(timezone.utc).isoformat(),
                                                            "check": check})
                atomic_json(out / STATE, state)
                continue
        if time.monotonic() >= supervised_deadline:
            break
        time.sleep(min(spec["poll_seconds"] if pending and len(running) < spec["max_parallel"] else 5.0,
                       max(0.0, supervised_deadline - time.monotonic())))
    remaining = list(running.items())  # batch deadline: end our own remaining children, all at once
    codes = end_groups([child["process"] for _, child in remaining], DEADLINE_GRACE)
    for _, child in remaining:
        child["logs"].join(LOG_JOIN_SECONDS)
    for (index, _), code in zip(remaining, codes):
        row = state["runs"][runs[index]["run_id"]]
        row.update(status="TERMINATED_AT_BATCH_DEADLINE", exit_code=code)
        row["admissions"][-1].update(exit_code=code, finished_at_utc=datetime.now(timezone.utc).isoformat())
    if remaining:
        atomic_json(out / STATE, state)
    state["batch_status"] = "PAUSED_AFTER_FAILURE" if state["pause"] is not None else "ALL_RUNS_ENDED"
    state["not_started"] = sorted(run_id for run_id, row in state["runs"].items()
                                  if row["status"].startswith("NOT_STARTED"))
    atomic_json(out / STATE, state)
    result = dict(state, schema="skillformer_stage2_batch_result_v1",
                  finished_at_utc=datetime.now(timezone.utc).isoformat(), gpu_memory_cap_mib=cap)
    atomic_json(out / RESULT, result)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("batch", "run-one"))
    parser.add_argument("--spec", required=True)
    parser.add_argument("--spec-sha256", required=True)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--supervised-deadline", type=float)
    parser.add_argument("--supervised-deadline-unix", type=float)
    parser.add_argument("--index", type=int)
    parser.add_argument("--admission", type=int)
    args = parser.parse_args(argv)
    try:
        spec = json.loads(pin({"path": args.spec, "sha256": args.spec_sha256}))
        if args.mode == "batch":
            if args.preflight_only:
                check_batch(spec)
                result = {"status": "DIAG_BATCH_PREFLIGHT_ONLY_NO_EXECUTION", "arrays_read": False, "gpu_used": False}
            else:
                require(spec["per_task_user_execution_authorized"] is True, "batch execution not separately approved")
                require(args.supervised_deadline is not None, "remote supervisor deadline required")
                out = Path(spec["batch_output_dir"])
                require(out.is_absolute() and out.parent.is_dir() and not out.exists(),
                        "batch output directory differs")
                result = schedule(spec, Path(args.spec), args.spec_sha256, args.supervised_deadline, out)
                result = {"status": "BATCH_SCHEDULER_COMPLETE", "batch_status": result["batch_status"],
                          "runs": {k: v["status"] for k, v in result["runs"].items()}}
        else:
            require(spec["per_task_user_execution_authorized"] is True, "batch execution not separately approved")
            require(type(args.index) is int and type(args.admission) is int and args.admission >= 1
                    and args.supervised_deadline_unix is not None, "run-one arguments differ")
            deadline = time.monotonic() + (args.supervised_deadline_unix - time.time())
            result = run_one(spec, args.index, args.admission, deadline)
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
