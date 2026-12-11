"""Codex fix2 review fixes, derived from the fix2 files with asserted replacements.

  stabilization_artifacts_v4 <- v3   one validator for every returned failure-evidence piece (curve,
                                     failure record, rescale log, finished provenance), each checked alone
                                     and against every other; provenance checked as deeply as a success
                                     (Codex B2); the log reference distinguishes fsynced bytes, a partly
                                     written tail and the one unlogged in-progress event (Codex B3);
                                     LOG_SCOPE names training/provenance.json (Codex B1)
  formal_training_run_v13   <- v12   failure record carries complete_bytes and unlogged_event; the log is
                                     read whenever the file exists (a first write may fail part-way)
  boundary v13, calibration v12, stage v14->v15, chain v19 (supervisor v12, remote v13, training_accept v7,
  accept v12, common/gate/runner v19): names, closure SHAs and the single validator call.
Output files are refused if they exist.
"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = {}


def rep(text, old, new, count=1):
    assert text.count(old) == count, ("expected matches", count, old[:100], text.count(old))
    return text.replace(old, new)


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- artifacts v4
a = read("stabilization_artifacts_v3.py")
a = a[:a.index("MEASURED = ")] + read("fix3_artifacts_tail_v1.py.txt")
a = rep(a, '''acceptance failure (run v12) is the parent_acceptance phase.
"""''', '''acceptance failure (run v12) is the parent_acceptance phase.

v4 (Codex review of fix2): one validator covers every returned piece of failure evidence: the
committed curve, the failure record, the rescale log and a finished worker's provenance. Each is
checked alone and against every other returned piece. Provenance is checked as deeply as a success
(curve and earliest minimum, losses, events against its log pin, counters, accounting, prefix pin).
The failure record's log reference separates fsynced bytes, a partly written tail and the one
unlogged in-progress event, so those legitimate states no longer invalidate a committed curve.
LOG_SCOPE names training/provenance.json, which failure readback may return.
"""''')
a = rep(a, '''               "training_seconds", "job_seconds", "worker_seconds"}''',
        '''               "training_seconds", "job_seconds", "worker_seconds", "unlogged_event"}''')
a = rep(a, '''LOG_SCOPE = ("read training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json and "
             "training/prefix/failure_record.json as optional raw evidence within the approved caps")''',
        '''LOG_SCOPE = ("read training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, "
             "training/prefix/failure_record.json and training/provenance.json as optional raw evidence "
             "within the approved caps")
PROVENANCE_PATH = "training/provenance.json"
FAILURE_PROVENANCE_CAP = 44 << 20''')
assert "def validate_failure_provenance" not in a
OUT["stabilization_artifacts_v4.py"] = a

# ---------------------------------------------------------------- boundary v13
b = read("formal_training_boundary_v12.py")
b = rep(b, '''v12 (deployment re-review): closure names only (run v12, prefix persistence v3).''',
        '''v12 (deployment re-review): closure names only (run v12, prefix persistence v3).
v13 (Codex review of fix2): closure names only (run v13).''')
b = rep(b, '"formal_training_boundary_v12.py", "formal_training_run_v12.py",',
        '"formal_training_boundary_v13.py", "formal_training_run_v13.py",')
OUT["formal_training_boundary_v13.py"] = b

# ---------------------------------------------------------------- run v13
r = read("formal_training_run_v12.py")
r = rep(r, '''while recording never masks the original exception.
''', '''while recording never masks the original exception.
v13 (Codex review of fix2): the failure record's log reference states the fsynced bytes and count
(complete_bytes, count), the whole file (bytes, sha256) and the one event the trainer recorded in
memory whose log write did not complete (unlogged_event); the file is read whenever it exists.
''')
r = rep(r, "from formal_training_boundary_v12 import (", "from formal_training_boundary_v13 import (")
r = rep(r, '''                report = dict(report)
                events = report.pop("rescaled_steps")
                raw = log_path.read_bytes() if log_state["count"] else b""
                report["rescaled_log"] = {"name": log_path.name, "count": log_state["count"], "bytes": len(raw),
                                          "sha256": digest(raw) if raw else None,
                                          "events_match_log": b"".join(canonical(item) for item in events) == raw}
                report["worker_seconds"] = time.monotonic() - started
                try:
                    writer.record_failure(report)''', '''                try:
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
                    writer.record_failure(report)''')
r = rep(r, '''            "rescaled_log": {"name": log.name, "count": len(events), "bytes": len(raw),
                             "sha256": digest(raw) if raw else None,
                             "events_match_log": b"".join(canonical(item) for item in events) == raw},''',
        '''            "rescaled_log": {"name": log.name, "count": len(events), "complete_bytes": len(raw), "bytes": len(raw),
                             "sha256": digest(raw) if raw else None,
                             "events_match_log": b"".join(canonical(item) for item in events) == raw},
            "unlogged_event": None,''')
OUT["formal_training_run_v13.py"] = r

# ---------------------------------------------------------------- calibration v12
k = read("formal_calibration_run_v11.py")
k = rep(k, "v11: bound to boundary v12 / run v12 (deployment re-review fixes); gate logic unchanged.",
        "v12: bound to boundary v13 / run v13 (Codex review of fix2); gate logic unchanged.")
k = rep(k, "from formal_training_boundary_v12 import", "from formal_training_boundary_v13 import")
k = rep(k, "from formal_training_run_v12 import", "from formal_training_run_v13 import")
k = rep(k, 'CALIBRATION_FILE = "formal_calibration_run_v11.py"', 'CALIBRATION_FILE = "formal_calibration_run_v12.py"')
OUT["formal_calibration_run_v12.py"] = k

# ---------------------------------------------------------------- stage v15
s = read("a4_remote_stage_v14.py")
s = rep(s, '''v14 (deployment re-review): closure is boundary v12, run v12, calibration v11 and prefix v3.
''', '''v14 (deployment re-review): closure is boundary v12, run v12, calibration v11 and prefix v3.
v15 (Codex review of fix2): closure is boundary v13, run v13, calibration v12 and prefix v3.
''')
s = rep(s, "The training closure is boundary v12, run v12, native model v3, trainer v5 and prefix v3.",
        "The training closure is boundary v13, run v13, native model v3, trainer v5 and prefix v3.")
for old, new in (("formal_calibration_run_v11.py", "formal_calibration_run_v12.py"),
                 ("formal_training_boundary_v12.py", "formal_training_boundary_v13.py"),
                 ("formal_training_run_v12.py", "formal_training_run_v13.py")):
    line_start = s.index('    "%s": "' % old)
    line_end = s.index('"', s.index(': "', line_start) + 3) + 1
    s = s[:line_start] + '    "%s": "%s"' % (new, sha_text(OUT[new])) + s[line_end:]
s = rep(s, "    from formal_training_boundary_v12 import TRAINING_FILES\n",
        "    from formal_training_boundary_v13 import TRAINING_FILES\n")
s = rep(s, '''    from formal_calibration_run_v11 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v12 import check_budget
    from formal_training_run_v12 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''',
        '''    from formal_calibration_run_v12 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v13 import check_budget
    from formal_training_run_v13 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''')
OUT["a4_remote_stage_v15.py"] = s

# ---------------------------------------------------------------- chain v19
RENAMES = (("stabilization_artifacts_v3", "stabilization_artifacts_v4"),
           ("a4_detached_supervisor_v11", "a4_detached_supervisor_v12"),
           ("a4_detached_remote_v12", "a4_detached_remote_v13"),
           ("a4_detached_training_accept_v6", "a4_detached_training_accept_v7"),
           ("a4_detached_accept_v11", "a4_detached_accept_v12"),
           ("a4_action_common_v18", "a4_action_common_v19"),
           ("a4_action_gate_v18", "a4_action_gate_v19"),
           ("a4_action_runner_v18", "a4_action_runner_v19"),
           ("a4_remote_stage_v14", "a4_remote_stage_v15"))


def renamed(name, anchor=None, note=None):
    text = read(name)
    for old, new in RENAMES:
        text = text.replace(old, new)
    if anchor:
        text = rep(text, anchor, anchor + note)
    return text


OUT["a4_detached_supervisor_v12.py"] = renamed(
    "a4_detached_supervisor_v11.py", "v11 (deployment re-review): artifacts v3 / stage v14 / chain v18 names only.\n",
    "v12 (Codex review of fix2): artifacts v4 / stage v15 / chain v19 names only.\n")
OUT["a4_detached_remote_v13.py"] = renamed(
    "a4_detached_remote_v12.py", "the log, whose events it repeats.\n",
    "v13 (Codex review of fix2): artifacts v4; LOG_SCOPE now names training/provenance.json.\n")
OUT["a4_detached_training_accept_v7.py"] = renamed(
    "a4_detached_training_accept_v6.py", "v6 (deployment re-review): artifacts v3 / stage v14 / chain v18 names only.",
    "\nv7 (Codex review of fix2): artifacts v4 / chain v19 names only.")
ac = renamed("a4_detached_accept_v11.py", "checked separately and reported under prefix_evidence.failure_provenance.\n",
             "v12 (Codex review of fix2): one validator call covers curve, failure record, log and provenance\n"
             "together; provenance is no longer judged apart from the pieces it must agree with.\n")
ac = rep(ac, '''                                        FAILURE_PROVENANCE_CAP, FAILURE_RECORD_CAP, LOG, LOG_PATH, PROVENANCE_PATH,
                                        validate_failure_provenance, validate_prefix_failure)''',
         '''                                        FAILURE_PROVENANCE_CAP, FAILURE_RECORD_CAP, LOG, LOG_PATH, PROVENANCE_PATH,
                                        validate_prefix_failure)''')
old_prefix = ac[ac.index("def failure_prefix(data, request):"):ac.index("def legacy_failure(")]
ac = ac.replace(old_prefix, '''def failure_prefix(data, request):
    """Summarize optional failure evidence; invalid bytes stay raw and are never usable."""
    names = (CURVE_PATH, FAILURE_PATH, LOG_PATH, PROVENANCE_PATH)
    try:
        summary = validate_prefix_failure(data.get(CURVE_PATH), data.get(FAILURE_PATH), data.get(LOG_PATH),
                                          request["training"], request["preregistration_sha256"],
                                          request["attempt_id"], request.get("codec"),
                                          provenance_raw=data.get(PROVENANCE_PATH))
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, StopIteration) as exc:
        return {"status": "FAILURE_PREFIX_EVIDENCE_INVALID", "error": (str(exc) or type(exc).__name__)[:512],
                "sha256": {name: digest(data[name]) for name in names if name in data}}
    return dict(summary, status="FAILURE_PREFIX_EVIDENCE")


''', 1)
OUT["a4_detached_accept_v12.py"] = ac
cm = renamed("a4_action_common_v18.py",
             "v18 (deployment re-review): closure boundary v12 / run v12 / calibration v11 / prefix v3; artifacts v3.\n",
             "v19 (Codex review of fix2): closure boundary v13 / run v13 / calibration v12; artifacts v4, whose\n"
             "LOG_SCOPE (required verbatim in readback approvals) names training/provenance.json.\n")
cm = rep(cm, "    from formal_training_boundary_v12 import TRAINING_FILES\n",
         "    from formal_training_boundary_v13 import TRAINING_FILES\n")
cm = rep(cm, '''                 "formal_calibration_run_v11.py": REVIEWED["formal_calibration_run_v11.py"]}''',
         '''                 "formal_calibration_run_v12.py": REVIEWED["formal_calibration_run_v12.py"]}''')
cm = rep(cm, '''            "stage v14 training closure authorization differs")''',
         '''            "stage v15 training closure authorization differs")''')
cm = rep(cm, '''                "user did not approve the rescale log and prefix evidence scope")''',
         '''                "user did not approve the failure-evidence readback scope (log, curve, record, provenance)")''')
OUT["a4_action_common_v19.py"] = cm
OUT["a4_action_gate_v19.py"] = renamed("a4_action_gate_v18.py")
OUT["a4_action_runner_v19.py"] = renamed("a4_action_runner_v18.py")

STALE = ("stabilization_artifacts_v3", "supervisor_v11", "remote_v12", "training_accept_v6", "accept_v11",
         "common_v18", "gate_v18", "runner_v18", "stage_v14", "boundary_v12", "training_run_v12",
         "calibration_run_v11", "validate_failure_provenance")
for name, text in OUT.items():
    for stale in STALE:
        assert stale not in text, (name, stale)
    compile(text, name, "exec")
    assert not (HERE / name).exists(), name + " exists"
for name, text in OUT.items():
    with open(HERE / name, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == sha_text(text)
    print(name, sha_text(text))
