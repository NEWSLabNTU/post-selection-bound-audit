# -*- coding: utf-8 -*-
"""Authenticated entry for the diagnostic reruns (stage v17r, stage name `diag_rerun`).

Design: RERUN_CHAIN_DESIGN_V10_1.md (Codex design review round 10 PASS), §2, §6 and addendum v5.1 item 3 of the
time-limit amendment. v17r differs from stage v17 only in the following:
- exactly one run per spec, one of the 12 L/Q runs, `max_parallel` 1, cap exactly 57,600 s, and the attempt
  identity `a4_dr_k<k>_<run_id>` with paths derived by `rerun_identity`;
- both deadlines come from arguments (the supervisor derives them from the authenticated launch receipt); v17r
  derives neither;
- stamp-then-spawn: at each admission one paired sample (monotonic, UTC) is taken; the clock-consistency check
  and the three deadline checks are evaluated on it; a clock mismatch takes precedence (clock-evidence stop,
  `CLOCK_INCONSISTENT_NOT_SPAWNED`); otherwise a failing deadline check gives `NOT_STARTED_DEADLINE`;
- run-one refuses before any data, GPU or `training/` access if it starts more than 60 s after the stamp or a
  deadline leaves less than T + 600 s (exit 5, `SPAWN_LATE_REFUSED_BEFORE_TRAINING`); exit 5 is readmitted like
  exit 3 and counts toward `max_admissions`; a last-admission exit 5 gives `NOT_STARTED_SPAWN_LATE`;
- `batch_state.json` records both deadlines, the expiry, each admission's guard sample, its monotonic start and
  end, and its own `overdue_terminated` flag.
Admission rule (cap + 2,048 MiB), process groups, overdue handling, bounded logs and the single-run training path
are those of v17, unchanged.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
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
    "formal_training_boundary_v15.py": "68c9f21ebfafd3575ad2701ec9953f82dffea68e1633324565cf929e896347cc",
    "formal_training_run_v15.py": "bba548c026bd8a74401af35ae735234fc6db927a62e6cd15ca63fc38d342d6a0",
    "formal_diag_calibration_run_v1.py": "69aa6b98c2c4747052db9e0154ce0eb5f5ff3b0c8163be2bf230eba1a4db95f1",
}
CODEC_TRAINING = {
    "formal_training_boundary_v5.py": "56ebbcddb353c56832e9e4b1899fc2e42305b8062a50facb43a31bd1fa160028",
    "formal_training_run_v5.py": "196c816659020e2448f5a576e0d38e0c4a393c7ee8949f746dbb6953c2cde270",
    "formal_native_model_v2.py": "ae541f24b68ecb8f57725f0ef4675cc506f43963666daa3ba3a02e824ef63aa6",
    "formal_codec_train_v2.py": "469821f8962b35593c2ad22964c90c12eec63401ba9720611b6ae42c2b202a26",
    "formal_s6_train_v2.py": "3304eaa9a2bc288d0ab59007eddde99a5071ea81ab1854b98483f5842bd767b4"
}
SPEC_SCHEMA = "skillformer_a4_diag_rerun_v1"
STATE_SCHEMA = "skillformer_a4_diag_rerun_state_v1"
RESULT_SCHEMA = "skillformer_a4_diag_rerun_result_v1"
STAGE = "diag_rerun"
SHARED_KEYS = {"freeze", "parents", "contract", "preregistration", "old_assets"}
RUN_KEYS = {"run_id", "policy", "request", "output_dir"}
PREDECESSOR_KEYS = {"codec_plan", "codec_completion", "codec_producer_request"}
GPU_INSUFFICIENT = "INSUFFICIENT_GPU_MEMORY_DO_NOT_START"
SPAWN_LATE = "SPAWN_LATE_REFUSED_BEFORE_TRAINING"
STATE, RESULT = "batch_state.json", "batch_result.json"
CHILD_GRACE = 120.0
OVERDUE_GRACE, DEADLINE_GRACE = 10.0, 5.0  # the supervisor allows the scheduler 20 s past its deadline
CHILD_LOG_CAP = (1 << 20) - 256  # per stream and admission, written at most; leaves room for the truncation note
LOG_JOIN_SECONDS = 2.0
RERUN_SECONDS = 57600  # amendment §3.2: exactly 16 h for every extra attempt
GUARD_MARGIN = 660  # scheduler threshold: the 600 s of amendment §2.C plus 60 s for the clock domains
ENTRY_MARGIN = 600  # run-one entry check: amendment §2.C's 600 s
SPAWN_LIMIT = 60  # run-one must start within 60 s (monotonic) of the admission stamp
CLOCK_TOLERANCE = 1.0  # UTC and monotonic remainders to the supervised deadline must agree within 1 s
MAX_PARALLEL, POLL_SECONDS, MAX_ADMISSIONS = 1, 60, 5
LQ_RUN_IDS = tuple("%s%s%d" % (v, h, s) for v in ("l", "q") for h in ("raw", "out") for s in (1001, 1002, 1003))
LQ_GRID = {r: ({"l": "L", "q": "Q"}[r[0]], "raw_waypoint" if r[1:4] == "raw" else "output_only_frozen_D", int(r[4:]))
           for r in LQ_RUN_IDS}
READMIT_STATUS = {3: "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING", 5: "PENDING_READMISSION_SPAWN_LATE"}
EXHAUSTED_STATUS = {3: "NOT_STARTED_GPU", 5: "NOT_STARTED_SPAWN_LATE"}


class GpuRefused(ValueError):
    def __init__(self, observation):
        super().__init__(GPU_INSUFFICIENT)
        self.observation = observation


class SpawnLate(ValueError):
    def __init__(self, record):
        super().__init__(SPAWN_LATE)
        self.record = record


def rerun_identity(run_id, k, work_root):
    """The one derivation of a rerun's names and paths (design v10.1 §2.1). Byte-identical copy in
    a4_action_common_v24.py; a test asserts both give the same results."""
    if run_id not in LQ_RUN_IDS or k not in (1, 2, 3):
        raise ValueError("rerun identity outside the 12 L/Q runs or reservations 1-3")
    entry = "a4_dr_%s" % run_id if k == 1 else "a4_dr_%s_k%d" % (run_id, k)
    root = "%s/%s" % (str(work_root).rstrip("/"), entry)
    return {"run_id": run_id, "k": k, "entry": entry, "attempt_id": "a4_dr_k%d_%s" % (k, run_id),
            "task_root": root, "request": root + "/request_%s.json" % run_id,
            "policy": root + "/policy_%s.json" % run_id, "output_dir": root + "/runs/%s/training" % run_id,
            "readbacks": [entry + "_r%d" % i for i in (1, 2, 3)]}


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
            and spec.get("stage") == STAGE and spec.get("not_confirmatory") is True, "diagnostic batch identity differs")
    require(spec["module_sha256"] == REVIEWED and all(len(v) == 64 for v in REVIEWED.values()),
            "reviewed diagnostic closure differs")
    root = Path(spec["module_root"])
    require(root.is_absolute() and root.resolve() == root, "module root differs")
    for name, expected in REVIEWED.items():
        pin({"path": str(root / name), "sha256": expected})
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))


def codec_training_compatible(provenance_codes, producer, consumer):
    from formal_training_boundary_v15 import TRAINING_FILES
    return (provenance_codes == producer["training_code_sha256"] == CODEC_TRAINING
            and consumer["training_code_sha256"] == {name: REVIEWED[name] for name in TRAINING_FILES})


def check_codec(scope, plan, inputs, validated):
    """The v16 codec-1 reference check (metadata and bytes, no deserialization), bound to boundary v15."""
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
    from formal_diag_calibration_run_v1 import diagnostic_gate, read_training_controls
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
    scope = diagnostic_gate(data, hashes, Path(entry["output_dir"]))
    request = scope["request"]
    require(request["attempt_id"].endswith(entry["run_id"]) and request["training"]["device"] == "cuda:0",
            "run identity or device differs")
    if request["training"]["head"] == "output_only_frozen_D":
        check_codec(scope, plan, inputs, validated)
    return scope, entry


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
    from formal_training_run_v15 import _gpu_query, _reported_int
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
