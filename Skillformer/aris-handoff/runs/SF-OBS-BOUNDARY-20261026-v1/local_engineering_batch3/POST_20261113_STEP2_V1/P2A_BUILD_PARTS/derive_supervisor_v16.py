"""Derive a4_detached_supervisor_v16.py from the reviewed 241 supervisor v15 by exact, asserted replacements
(PACKAGE2_DESIGN_ADDENDUM_V2 sections 2, 3.2; design PASS CODEX_REVIEW_ATTEMPT14). Binary I/O, LF kept.
usage: python -I -B derive_supervisor_v16.py <supervisor_v15.py> <out supervisor_v16.py>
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


swap('''v14 (2026-11-08 diagnostic batch): adds the stage''', '''v16 (step-2 profile, package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 sections 2 and 3.2, design PASS CODEX_REVIEW_ATTEMPT14):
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
v14 (2026-11-08 diagnostic batch): adds the stage''')
swap('''from stabilization_artifacts_v6 import (CURVE, CURVE_CAP, HEADS, LOG, validate_curve, validate_log,
                                        validate_prefix_success)''',
     '''from stabilization_artifacts_v8 import (CURVE, CURVE_CAP, HEADS, LOG, stage_of, validate_curve, validate_log,
                                        validate_prefix_success)''')
swap('''BATCH_STAGE = "diag_rerun"
BATCH_RUNS = 1
STAGE_FILE = "a4_remote_stage_v17r.py"
NOT_STARTED = {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_SPAWN_LATE", "CLOCK_INCONSISTENT_NOT_SPAWNED"}
RUN_FILES = ("training/completion.json", "training/provenance.json", "training/checkpoint.pt",
             "training/gradient_norm_rescaled.jsonl", "training/prefix/prefix_curve.json",
             "training/prefix/failure_record.json", "training/diagnostics/steps.jsonl",
             "training/diagnostics/diagnostics.jsonl", "training/diagnostics/TRUNCATED.json")''',
     '''BATCH_STAGE = "stage2_batch"
MAX_RUNS = 23  # stage v19 MAX_RUNS; the run set is the approved spec's own
STAGE_FILE = "a4_remote_stage_v19.py"
NOT_STARTED = {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_PAUSED"}  # == stage v19 NEVER_STARTED
BATCH_STATUSES = ("ALL_RUNS_ENDED", "PAUSED_AFTER_FAILURE")
RUN_FILES = ("training/completion.json", "training/provenance.json", "training/checkpoint.pt",
             "training/gradient_norm_rescaled.jsonl", "training/prefix/prefix_curve.json",
             "training/prefix/failure_record.json", "training/diagnostics/steps.jsonl",
             "training/diagnostics/diagnostics.jsonl", "training/diagnostics/TRUNCATED.json",
             "training/diagnostics/snapshot_rolling.pt")
PREFIX_LIST_MAX = 64
REQUEST_CAP = 64 << 10''')
swap('''def classify_run(run_root, scheduler_status, head, admissions):
    """Terminal class of one run from its own files (never from the exit code alone)."""''',
     '''def checkpoint_observation(files):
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
    """Terminal class of one run from its own files (never from the exit code alone)."""''')
swap('''        validate_curve(provenance["result"], provenance["training_request"],
                       {v: k for k, v in HEADS.items()}[head])''',
     '''        proc.require(provenance["training_request"].get("head") == head, "provenance head differs from the request")
        validate_curve(provenance["result"], provenance["training_request"], stage_of(provenance["training_request"]))''')
swap('''        proc.require(status in NOT_STARTED and not files and admissions == 0,
                     "a run without a directory must be a not-started run with no admission")
        return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": {},
                "training_dir_present": False, "gpu_checks_dir_present": {}}''',
     '''        proc.require(status in NOT_STARTED and not files and admissions == 0,
                     "a run without a directory must be a not-started run with no admission")
        return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": {},
                "training_dir_present": False, "gpu_checks_dir_present": {}, "not_started_cause": cause,
                "checkpoint": None, "prefix_names": None}''')
swap('''    return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": logs,
            "training_dir_present": os.path.lexists(training), "gpu_checks_dir_present": present}''',
     '''    never = status in NOT_STARTED
    proc.require(not never or not os.path.lexists(training), "a never-started run has a training directory")
    return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": logs,
            "training_dir_present": os.path.lexists(training), "gpu_checks_dir_present": present,
            "not_started_cause": cause if never else None,
            "checkpoint": None if never else checkpoint_observation(files),
            "prefix_names": None if never else prefix_listing(training)}''')
swap('''    runs = spec["runs"]
    proc.require(value.get("status") == "BATCH_SCHEDULER_COMPLETE" and len(runs) == BATCH_RUNS
                 and spec["batch_output_dir"] == str(batch_dir)
                 and set(summary["runs"]) == {r["run_id"] for r in runs}
                 and value["runs"] == {k: v["status"] for k, v in summary["runs"].items()},
                 "batch scheduler result differs")
    heads = spec["run_heads"]
    classes = {}''',
     '''    runs = spec["runs"]
    proc.require(value.get("status") == "BATCH_SCHEDULER_COMPLETE" and 1 <= len(runs) <= MAX_RUNS
                 and spec["batch_output_dir"] == str(batch_dir)
                 and summary.get("schema") == "skillformer_stage2_batch_result_v2"
                 and value.get("batch_status") in BATCH_STATUSES and value["batch_status"] == summary["batch_status"]
                 and set(summary["runs"]) == {r["run_id"] for r in runs}
                 and value["runs"] == {k: v["status"] for k, v in summary["runs"].items()},
                 "batch scheduler result differs")
    heads = {}
    for entry in runs:  # v16: the head comes from the run's own pinned request (stage v19 specs have no run_heads)
        raw = read_file(Path(entry["request"]["path"]), REQUEST_CAP)
        proc.require(digest(raw) == entry["request"]["sha256"], "run request differs from its pin")
        heads[entry["run_id"]] = json.loads(raw)["training"]["head"]
    classes = {}''')
swap('''        classes[entry["run_id"]] = classify_run(run_root, summary["runs"][entry["run_id"]]["status"],
                                                heads[entry["run_id"]],
                                                len(summary["runs"][entry["run_id"]]["admissions"]))''',
     '''        row = summary["runs"][entry["run_id"]]
        classes[entry["run_id"]] = classify_run(run_root, row["status"], heads[entry["run_id"]],
                                                len(row["admissions"]), row.get("not_started_cause"))''')
swap('''        "scheduler": value, "batch_result_sha256": file_pin(batch_dir / "batch_result.json")["sha256"],''',
     '''        "scheduler": value, "batch_status": summary["batch_status"], "pause": summary.get("pause"),
        "batch_result_sha256": file_pin(batch_dir / "batch_result.json")["sha256"],''')
swap('''    proc.require(hashlib.sha256(raw).hexdigest() == expected_sha and canonical(launch) == raw''',
     '''    proc.require(hashlib.sha256(raw).hexdigest() == expected_sha and canonical(launch) == raw''')
dst.write_bytes(t.encode("utf-8"))
print("derived", dst)
