"""Derive a4_detached_accept_v16.py from the reviewed 241 accept v15 (asserted replacements; the run classification
block from complete_run() to selection() is replaced). Design PACKAGE2_DESIGN_ADDENDUM_V2 section 3.2.
usage: python -I -B derive_accept_v16.py <accept_v15.py> <out accept_v16.py>
"""
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
t = src.read_bytes().decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('''  `training_dir_present` and `gpu_checks_dir_present`; the deeper linkage is classify_attempt_v1's (design §4.3).
"""''', '''  `training_dir_present` and `gpu_checks_dir_present`; the deeper linkage is classify_attempt_v1's (design §4.3).

v16 (step-2 profile, package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 section 3.2, design PASS CODEX_REVIEW_ATTEMPT14): chain s2,
common v25, remote v17, supervisor v16. Stage 1 of the two-stage acceptance. Differences from v15:
- the run set is the approved spec's (1 to 23 runs, calibration serial), compared exactly across spec, scheduler
  result, terminal envelope and returned evidence; the terminal envelope carries batch_status (ALL_RUNS_ENDED or
  PAUSED_AFTER_FAILURE) and the pause record; COMPLETE means supervisory completion only, never run success;
- per run only the completion receipt, GPU observations and child logs are returned and must equal the supervisor's
  pins; a COMPLETE run's receipt must be canonical, schema v3, ACCEPTED_BY_PARENT_SUPERVISOR with exit 0, and bind the
  run's attempt id, request SHA, freeze, the observed checkpoint SHA and the pinned provenance SHA;
- run classes are stage v19's (never-started: NOT_STARTED_GPU/DEADLINE/PAUSED with the scheduler's cause, no training
  directory, refusal-only admissions); each run row carries the checkpoint observation, the prefix listing and the
  pins of every product and recorder file (pins only: stage 1 never judges gates or selection; design C7);
- stage1_summary / stage1_completions build the write-once stage-1 entry (step2_entries_v1) that the gate writes
  before advancing the attempt ledger; a terminal outcome without per-run classes gives UNKNOWN rows (no stage 2).
"""''')
swap('''import a4_action_common_v24 as c
import a4_action_remote_v7 as sync_remote
import a4_action_runner_v7 as sync_runner
import a4_detached_process_v3 as proc
import a4_detached_remote_v16 as remote
import a4_detached_supervisor_v15 as sup
from formal_s6_diag_record_v1 import diagnostic_gates
from stabilization_artifacts_v6 import (CURVE, HEADS, LOG, validate_curve, validate_log, validate_prefix_failure,
                                        validate_prefix_success)
from a4_action_wire_v3 import (GPU_OBSERVATION_CAP, GPU_PHASES, canonical, digest, instant, require, timeouts,
                               validate_gpu_observation)''',
     '''import a4_action_common_v25 as c
import a4_action_remote_v7 as sync_remote
import a4_action_runner_v7 as sync_runner
import a4_detached_process_v3 as proc
import a4_detached_remote_v17 as remote
import a4_detached_supervisor_v16 as sup
from a4_action_wire_v3 import (GPU_OBSERVATION_CAP, GPU_PHASES, canonical, digest, instant, require, timeouts,
                               validate_gpu_observation)''')
swap('''SUMMARY_CAP = 32 << 20
RUN_CAPS = {**remote.BATCH_RUN_FILES, remote.PROVENANCE_SUMMARY: SUMMARY_CAP}
require(all(RUN_CAPS["training/diagnostics/" + name] >= c.DIAGNOSTIC_BLOCK["recorder_byte_cap"]
            for name in ("steps.jsonl", "diagnostics.jsonl")), "readback caps must cover the recorder cap")
SHORT = {"training/completion.json": "completion.json", "training/gradient_norm_rescaled.jsonl": LOG,
         "training/prefix/prefix_curve.json": "prefix_curve.json",
         "training/prefix/failure_record.json": "failure_record.json",
         "training/diagnostics/steps.jsonl": "steps.jsonl", "training/diagnostics/diagnostics.jsonl": "diagnostics.jsonl",
         "training/diagnostics/TRUNCATED.json": "TRUNCATED.json", remote.PROVENANCE_SUMMARY: "provenance_summary.json"}''',
     '''RUN_CAPS = dict(remote.BATCH_RUN_FILES)  # v16 stage 1: only the completion receipt
SHORT = {"training/completion.json": "completion.json"}''')
swap('''NOT_STARTED = {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_SPAWN_LATE", "CLOCK_INCONSISTENT_NOT_SPAWNED"}''',
     '''NOT_STARTED = set(sup.NOT_STARTED)  # stage v19 never-started statuses''')
swap('''def check_returned(run_id, files, pins):
    """The returned files equal the supervisor's existing records (checkpoint and full provenance stay on the server;
    the provenance summary is bound to the pinned provenance by complete_run)."""
    expected = {**pins["files"], **pins["gpu_evidence"], **pins["child_logs"]}
    expected.pop("training/checkpoint.pt", None)
    provenance = expected.pop("training/provenance.json", None)
    returned = {name: {"size_bytes": len(raw), "sha256": digest(raw)} for name, raw in files.items()
                if name != remote.PROVENANCE_SUMMARY}
    require(returned == expected, "returned evidence differs from the supervisor's records: " + run_id)
    require((provenance is None) == (remote.PROVENANCE_SUMMARY not in files),
            "provenance summary present without a pinned provenance, or missing: " + run_id)''',
     '''def check_returned(run_id, files, pins):
    """The returned files equal the supervisor's records for exactly the stage-1 set (v16: the completion receipt, GPU
    observations and child logs); every other product and recorder file stays on the server as its pin."""
    expected = {**{k: v for k, v in pins["files"].items() if k in RUN_CAPS}, **pins["gpu_evidence"],
                **pins["child_logs"]}
    returned = {name: {"size_bytes": len(raw), "sha256": digest(raw)} for name, raw in files.items()}
    require(returned == expected, "returned evidence differs from the supervisor's records: " + run_id)''')
start = t.index("def complete_run(")
end = t.index("def detached_terminal(")
t = t[:start] + '''def check_observation(run_id, pins, klass):
    """v16: the checkpoint observation equals the run's own checkpoint pin (or its absence); never-started -> None."""
    ckpt, prefix = pins.get("checkpoint"), pins.get("prefix_names")
    if klass in NOT_STARTED:
        require(ckpt is None and prefix is None, "a never-started run carries an observation: " + run_id)
        return
    pin = pins["files"].get("training/checkpoint.pt")
    expected = ({"present": False, "bytes": None, "sha256": None} if pin is None
                else {"present": True, "bytes": pin["size_bytes"], "sha256": pin["sha256"]})
    require(ckpt == expected, "checkpoint observation differs from the run's own pin: " + run_id)
    require(prefix is None or (isinstance(prefix, list) and all(isinstance(n, str) for n in prefix)),
            "prefix listing malformed: " + run_id)


def complete_receipt(run_id, files, pins, request, spec, run_row):
    """A COMPLETE run's receipt binds the attempt, request, freeze, observed checkpoint and pinned provenance."""
    raw = files.get("training/completion.json")
    require(raw is not None, "a COMPLETE run returned no completion receipt: " + run_id)
    completion = json.loads(raw)
    require(raw == canonical(completion)
            and completion["schema"] == "skillformer_training_completion_v3" and completion["contract_id"] == c.CONTRACT
            and completion["status"] == "ACCEPTED_BY_PARENT_SUPERVISOR" and completion["parent_supervision"] == "SUCCESS"
            and type(completion["child_exit_code"]) is int and completion["child_exit_code"] == 0
            and completion["attempt_id"] == request["attempt_id"]
            and completion["request_sha256"] == run_row["request"]["sha256"]
            and completion["freeze_sha256"] == spec["shared"]["freeze"]["sha256"]
            and completion["checkpoint_sha256"] == pins["files"]["training/checkpoint.pt"]["sha256"]
            == pins["checkpoint"]["sha256"]
            and completion["provenance_sha256"] == pins["files"]["training/provenance.json"]["sha256"],
            "completion does not bind the run's attempt, request, checkpoint and provenance: " + run_id)
    return digest(raw)


def accept_runs(value, plan, terminal):
    """Per-run stage-1 classes and pins (no gates, no selection; design C7)."""
    spec, requests, _ = c.task_config(plan)
    pinned = terminal["task"]["details"]["runs"] if terminal is not None else None
    run_ids = {row["run_id"] for row in spec["runs"]}
    require(1 <= len(run_ids) <= sup.MAX_RUNS and isinstance(value.get("run_evidence"), dict)
            and set(value["run_evidence"]) == run_ids, "batch run evidence differs")
    rows, saved = {}, {}
    for run_row in spec["runs"]:
        run_id = run_row["run_id"]
        request = requests[run_id]
        files = decode_gz(value["run_evidence"][run_id])
        for name, raw in files.items():
            saved[run_id + "/" + SHORT.get(name, name.replace("/", "_"))] = raw
        klass = pinned[run_id]["status"] if pinned is not None else None
        require(klass is None or klass in RUN_CLASSES, "run class differs")
        row = {"class": klass, "evidence_sha256": {name: digest(raw) for name, raw in files.items()}}
        if pinned is not None:
            pins = pinned[run_id]
            check_returned(run_id, files, pins)
            present = pins.get("gpu_checks_dir_present")
            require(type(pins.get("training_dir_present")) is bool and isinstance(present, dict)
                    and all(type(v) is bool and k.isdigit() for k, v in present.items()),
                    "run directory attestations differ: " + run_id)
            check_observation(run_id, pins, klass)
            require((pins.get("not_started_cause") is not None) == (klass in NOT_STARTED),
                    "not_started_cause only for never-started runs: " + run_id)
            row.update(checkpoint=pins["checkpoint"], prefix_names=pins["prefix_names"],
                       not_started_cause=pins["not_started_cause"],
                       pins={name: {"bytes": p["size_bytes"], "sha256": p["sha256"], "truncated": False}
                             for name, p in pins["files"].items()},
                       completion_sha256=None)
        cap = request["limits"]["gpu_memory_cap_mib"]
        if klass == "COMPLETE":
            row["completion_sha256"] = complete_receipt(run_id, files, pinned[run_id], request, spec, run_row)
        elif klass in NOT_STARTED:
            require(pinned[run_id]["training_dir_present"] is False,
                    "not-started run without the training/ absence attestation: " + run_id)
            admissions, _ = last_admission_gpu(files, cap)
            require(not any(name.startswith("training/") for name in files)
                    and all(admission_decision(obs) in {"INSUFFICIENT", "UNKNOWN"} for obs in admissions.values())
                    and (klass != "NOT_STARTED_GPU" or admissions), "not-started run evidence differs: " + run_id)
        rows[run_id] = row
    return rows, saved, None


def stage1_summary(verified, target_plan, entry):
    """The write-once stage-1 summary (step2_entries_v1.SCHEMA_STAGE1) of a reconciled terminal readback."""
    import step2_entries_v1 as E
    spec, requests, _ = c.task_config(target_plan)
    files = target_plan["payload"]["files"]
    plan_sha = next(iter(requests.values()))["e_plan"]["sha256"]
    complete = verified["outcome"] == "COMPLETE"
    runs = {}
    for run_row in spec["runs"]:
        rid = run_row["run_id"]
        base = {"attempt_id": requests[rid]["attempt_id"], "request_sha256": files["request_%s.json" % rid]["sha256"]}
        if complete:
            row = verified["runs"][rid]
            runs[rid] = dict(base, status=row["class"], not_started_cause=row["not_started_cause"],
                             checkpoint=row["checkpoint"], prefix_names=row["prefix_names"],
                             completion_sha256=row["completion_sha256"], pins=row["pins"])
        else:  # a terminal batch without per-run classes: every run UNKNOWN (OPEN, blocks; reported)
            runs[rid] = dict(base, status="UNKNOWN", not_started_cause=None, checkpoint=None, prefix_names=None,
                             completion_sha256=None, pins={})
    summary = {"schema": E.SCHEMA_STAGE1, "entry": entry, "batch_entry": target_plan["entry"], "plan_sha256": plan_sha,
               "batch_status": verified.get("batch_status") or "ALL_RUNS_ENDED", "runs": runs}
    return E.check_stage1(summary)


def stage1_completions(record, verified):
    """{run_id: completion bytes} saved by the runner for COMPLETE runs (equal to the recorded SHA)."""
    out = {}
    if verified["outcome"] != "COMPLETE":
        return out
    for rid, row in verified["runs"].items():
        if row.get("completion_sha256") is not None:
            raw = (Path(record) / "RETURNED" / rid / "completion.json").read_bytes()
            require(digest(raw) == row["completion_sha256"], "saved completion receipt differs: " + rid)
            out[rid] = raw
    return out


''' + t[end:]
swap('''                and set(details) == {"scheduler", "batch_result_sha256", "batch_state_sha256", "runs"}
                and details["scheduler"]["status"] == "BATCH_SCHEDULER_COMPLETE"''',
     '''                and set(details) == {"scheduler", "batch_status", "pause", "batch_result_sha256", "batch_state_sha256",
                                     "runs"}
                and details["scheduler"]["status"] == "BATCH_SCHEDULER_COMPLETE"
                and details["batch_status"] in sup.BATCH_STATUSES
                and details["scheduler"]["batch_status"] == details["batch_status"]''')
swap('''    result = {"outcome": outcome, "diagnostic_observation": True, "eligible_for_u": False,
              "runs": rows, "selection": None, "launch_sha256": value.get("launch_sha256")}''',
     '''    result = {"outcome": outcome, "runs": rows, "launch_sha256": value.get("launch_sha256"),
              "terminal_sha256": value.get("terminal_sha256"),
              "batch_status": None if terminal is None else terminal["task"]["details"]["batch_status"]}''')
dst.write_bytes(t.encode("utf-8"))
print("derived", dst)
