"""Deployment re-review (attempt 2) fixes, derived from the fix1 files with asserted replacements.

  stabilization_artifacts_v3 <- v2   B3: curve/record counter consistency, events before the curve's last
                                     validation must equal its count, counters bounded by progress,
                                     trainer accounting structure and per-phase availability, nonfinite
                                     validation only at the failing update; parent_acceptance phase;
                                     storage scope says only prefix checkpoints are never returned
  formal_prefix_artifacts_v3 <- v2   PrefixWriter.attach() for a parent-side failure record
  formal_training_run_v12   <- v11   B2: completion receipt counted in the worker's output budget (one
                                     receipt function shared with the parent); parent acceptance failures
                                     write a parent_acceptance failure record; recording failures never
                                     mask the original exception (BaseException)
  boundary v12, calibration v11, stage v14, chain v18 (supervisor v11, remote v12, training_accept v6,
  accept v11, common/gate/runner v18): names, closure SHAs and imports only.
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


# ---------------------------------------------------------------- artifacts v3
a = read("stabilization_artifacts_v2.py")
a = a[:a.index("def _record(")] + read("fix2_artifacts_tail_v1.py.txt")
a = rep(a, '''allowance is stated by `storage_scope`, which the launch approval must contain verbatim.
"""''', '''allowance is stated by `storage_scope`, which the launch approval must contain verbatim.

v3 (deployment re-review): the failure record is checked for internal consistency as well as shape:
curve counters may not exceed the record's, the rescale events at or before the curve's last
validation must equal its count, clipping counters are bounded by the updates reached, trainer v5's
accounting must be present with its exact structure once it exists, timing availability follows the
phase, and a nonfinite validation may appear only at the update it evaluated. A parent-side
acceptance failure (run v12) is the parent_acceptance phase.
"""''')
a = rep(a, '''PHASES = ("setup", "flops_measurement", "training", "finalization", "worker_finalization")''',
        '''PHASES = ("setup", "flops_measurement", "training", "finalization", "worker_finalization", "parent_acceptance")''')
a = rep(a, '''    return ("server-only prefix storage under training/prefix up to %d bytes (two best-so-far checkpoints, "
            "the curve and the failure record), never returned" % prefix_storage_bytes(output_bytes))''',
        '''    return ("server prefix storage under training/prefix up to %d bytes (two best-so-far checkpoints, "
            "the curve and the failure record); the prefix checkpoints are never returned, the curve and "
            "failure record only as approved readback evidence" % prefix_storage_bytes(output_bytes))''')
a = rep(a, "formal_prefix_artifacts_v2", "formal_prefix_artifacts_v3", count=2)
OUT["stabilization_artifacts_v3.py"] = a

# ---------------------------------------------------------------- prefix v3
p = read("formal_prefix_artifacts_v2.py")
p = rep(p, '''nonfinite floats as the strings "NaN", "+inf" and "-inf" so that it can always be serialized.
"""''', '''nonfinite floats as the strings "NaN", "+inf" and "-inf" so that it can always be serialized.

v3 (deployment re-review): `PrefixWriter.attach` reopens an existing prefix directory so that the
parent can write a failure record (same caps and storage check) when acceptance fails after the
worker finished.
"""''')
p = rep(p, '''    def _usage(self):''', '''    @classmethod
    def attach(cls, root, identity, cap_bytes):
        """Writer for an existing prefix directory; used only for a parent-side failure record."""
        writer = cls.__new__(cls)
        writer.root, writer.identity, writer.cap = Path(root), dict(identity), int(cap_bytes)
        writer.storage_cap = storage_cap(writer.cap)
        writer.checkpoint = None
        require(writer.root.is_dir() and not writer.root.is_symlink(), "prefix directory absent")
        return writer

    def _usage(self):''')
OUT["formal_prefix_artifacts_v3.py"] = p

# ---------------------------------------------------------------- boundary v12
b = read("formal_training_boundary_v11.py")
b = rep(b, '''v11 (deployment review 1): closure names only (run v11, prefix persistence v2).''',
        '''v11 (deployment review 1): closure names only (run v11, prefix persistence v2).
v12 (deployment re-review): closure names only (run v12, prefix persistence v3).''')
b = rep(b, '"formal_training_boundary_v11.py", "formal_training_run_v11.py",',
        '"formal_training_boundary_v12.py", "formal_training_run_v12.py",')
b = rep(b, '"formal_prefix_artifacts_v2.py")', '"formal_prefix_artifacts_v3.py")')
OUT["formal_training_boundary_v12.py"] = b

# ---------------------------------------------------------------- run v12
r = read("formal_training_run_v11.py")
r = rep(r, '''artifact writes) also writes a worker_finalization failure record with the completed histories.
''', '''artifact writes) also writes a worker_finalization failure record with the completed histories.
v12 (deployment re-review): the worker budgets the exact completion receipt (one function shared
with the parent), so the parent cannot reject a candidate the worker accepted on bytes; any parent
acceptance failure writes a parent_acceptance failure record from the worker's provenance; a failure
while recording never masks the original exception.
''')
r = rep(r, "from formal_training_boundary_v11 import (", "from formal_training_boundary_v12 import (")
r = rep(r, "    from formal_prefix_artifacts_v2 import PrefixWriter, read_prefix\n",
        "    from formal_prefix_artifacts_v3 import PrefixWriter, read_prefix\n")
r = rep(r, '''                report["worker_seconds"] = time.monotonic() - started
                writer.record_failure(report)
''', '''                report["worker_seconds"] = time.monotonic() - started
                try:
                    writer.record_failure(report)
                except BaseException as record_error:  # best effort; the caller re-raises the original failure
                    print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)
''')
r = rep(r, '''            except Exception as record_error:  # never mask the original failure''',
        '''            except BaseException as record_error:  # never mask the original failure''')
r = rep(r, '''        encoded = canonical(report)
        artifact_bytes = len(checkpoint) + len(encoded) + log_state["bytes"]
        require(artifact_bytes <= request["limits"]["output_bytes"], "training output budget exceeded")''',
        '''        encoded = canonical(report)
        artifact_bytes = len(checkpoint) + len(encoded) + log_state["bytes"]
        receipt = completion_receipt(scope, digest(checkpoint), digest(encoded))
        require(artifact_bytes + len(receipt) <= request["limits"]["output_bytes"],
                "training output budget exceeded (including the completion receipt)")''')
old_accept = r[r.index("def accept_candidate(scope, candidate, deadline):"):r.index("def run(entries, extra_entries, output):")]
assert old_accept.count('''    receipt = {"schema": "skillformer_training_completion_v3", "status": "ACCEPTED_BY_PARENT_SUPERVISOR",''') == 1
new_accept = '''def completion_receipt(scope, checkpoint_sha256, provenance_sha256):
    """The exact receipt bytes the parent commits; the worker budgets the same bytes."""
    return canonical({"schema": "skillformer_training_completion_v3", "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
                      "parent_supervision": "SUCCESS", "child_exit_code": 0,
                      "attempt_id": scope["request"]["attempt_id"], "request_sha256": scope["hashes"]["request"],
                      "contract_id": scope["request"]["contract_id"], "freeze_sha256": scope["hashes"]["freeze"],
                      "checkpoint_sha256": checkpoint_sha256, "provenance_sha256": provenance_sha256})


def record_parent_failure(scope, candidate, exc):
    """After a written S6 candidate, a parent-side failure keeps the completed progress as a failure
    record in the existing prefix directory (same caps). Best effort; never masks `exc`."""
    try:
        output = Path(scope["output"])
        if (scope["request"]["training"]["kind"] != "s6" or not isinstance(candidate, dict)
                or candidate.get("status") != "CANDIDATE_WRITTEN" or (output / "prefix/failure_record.json").exists()):
            return
        from formal_prefix_artifacts_v3 import PrefixWriter, read_prefix
        provenance = json.loads((output / "provenance.json").read_bytes())
        result = provenance["result"]
        curve, _ = read_prefix(output / "prefix")
        writer = PrefixWriter.attach(output / "prefix", curve["identity"], scope["request"]["limits"]["output_bytes"])
        log = output / "gradient_norm_rescaled.jsonl"
        raw = log.read_bytes() if log.exists() else b""
        events = result["gradient_norm_rescaled_steps"]
        writer.record_failure({
            "error": str(exc)[:2000], "phase": "parent_acceptance", "last_completed_update": result["actual_updates"],
            "scheduler_horizon": result["scheduler_horizon"], "losses": result["losses"],
            "validations": result["validations"], "rescaled_count": result["gradient_norm_rescaled_count"],
            "rescaled_log": {"name": log.name, "count": len(events), "bytes": len(raw),
                             "sha256": digest(raw) if raw else None,
                             "events_match_log": b"".join(canonical(item) for item in events) == raw},
            "ordinary_clip_count": result["ordinary_clip_count"], "accounting": result["accounting"],
            "training_seconds": result["training_seconds"], "job_seconds": None,
            "worker_seconds": provenance["total_worker_seconds"]})
    except BaseException as record_error:
        print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)


def accept_candidate(scope, candidate, deadline):
    """Parent-only final step; any failure after a written S6 candidate leaves a failure record."""
    try:
        return _accept_candidate(scope, candidate, deadline)
    except BaseException as exc:
        record_parent_failure(scope, candidate, exc)
        raise


'''
body = old_accept.replace("def accept_candidate(scope, candidate, deadline):", "def _accept_candidate(scope, candidate, deadline):", 1)
start_receipt = body.index('''    receipt = {"schema": "skillformer_training_completion_v3"''')
end_receipt = body.index("    encoded = canonical(receipt)\n", start_receipt) + len("    encoded = canonical(receipt)\n")
body = body[:start_receipt] + '''    encoded = completion_receipt(scope, candidate["checkpoint_sha256"], candidate["provenance_sha256"])
    receipt = json.loads(encoded)
''' + body[end_receipt:]
r = r.replace(old_accept, new_accept + body)
OUT["formal_training_run_v12.py"] = r

# ---------------------------------------------------------------- calibration v11
k = read("formal_calibration_run_v10.py")
k = rep(k, "v10: bound to boundary v11 / run v11 (deployment review 1 fixes); gate logic unchanged.",
        "v11: bound to boundary v12 / run v12 (deployment re-review fixes); gate logic unchanged.")
k = rep(k, "from formal_training_boundary_v11 import", "from formal_training_boundary_v12 import")
k = rep(k, "from formal_training_run_v11 import", "from formal_training_run_v12 import")
k = rep(k, 'CALIBRATION_FILE = "formal_calibration_run_v10.py"', 'CALIBRATION_FILE = "formal_calibration_run_v11.py"')
OUT["formal_calibration_run_v11.py"] = k

# ---------------------------------------------------------------- stage v14
s = read("a4_remote_stage_v13.py")
s = rep(s, '''v13 (deployment review 1): closure is boundary v11, run v11, calibration v10 and prefix v2.
''', '''v13 (deployment review 1): closure is boundary v11, run v11, calibration v10 and prefix v2.
v14 (deployment re-review): closure is boundary v12, run v12, calibration v11 and prefix v3.
''')
s = rep(s, "The training closure is boundary v11, run v11, native model v3, trainer v5 and prefix v2.",
        "The training closure is boundary v12, run v12, native model v3, trainer v5 and prefix v3.")
for old, new in (("formal_calibration_run_v10.py", "formal_calibration_run_v11.py"),
                 ("formal_training_boundary_v11.py", "formal_training_boundary_v12.py"),
                 ("formal_training_run_v11.py", "formal_training_run_v12.py"),
                 ("formal_prefix_artifacts_v2.py", "formal_prefix_artifacts_v3.py")):
    line_start = s.index('    "%s": "' % old)
    line_end = s.index('"', s.index(': "', line_start) + 3) + 1
    s = s[:line_start] + '    "%s": "%s"' % (new, sha_text(OUT[new])) + s[line_end:]
s = rep(s, "    from formal_training_boundary_v11 import TRAINING_FILES\n",
        "    from formal_training_boundary_v12 import TRAINING_FILES\n")
s = rep(s, '''    from formal_calibration_run_v10 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v11 import check_budget
    from formal_training_run_v11 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''',
        '''    from formal_calibration_run_v11 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v12 import check_budget
    from formal_training_run_v12 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''')
OUT["a4_remote_stage_v14.py"] = s

# ---------------------------------------------------------------- chain v18
RENAMES = (("stabilization_artifacts_v2", "stabilization_artifacts_v3"),
           ("a4_detached_supervisor_v10", "a4_detached_supervisor_v11"),
           ("a4_detached_remote_v11", "a4_detached_remote_v12"),
           ("a4_detached_training_accept_v5", "a4_detached_training_accept_v6"),
           ("a4_detached_accept_v10", "a4_detached_accept_v11"),
           ("a4_action_common_v17", "a4_action_common_v18"),
           ("a4_action_gate_v17", "a4_action_gate_v18"),
           ("a4_action_runner_v17", "a4_action_runner_v18"),
           ("a4_remote_stage_v13", "a4_remote_stage_v14"))


def renamed(name, note_anchor=None, note=None):
    text = read(name)
    for old, new in RENAMES:
        text = text.replace(old, new)
    if note_anchor:
        text = rep(text, note_anchor, note_anchor + note)
    return text


NOTE = "v-next (deployment re-review): artifacts v3 / stage v14 / chain v18 names only.\n"
OUT["a4_detached_supervisor_v11.py"] = renamed(
    "a4_detached_supervisor_v10.py", "v10 (deployment review 1): stage v13 and artifacts v2 (curve counters cross-checked).\n",
    NOTE.replace("v-next", "v11"))
rm = renamed("a4_detached_remote_v11.py", "acceptance fail instead.\n",
             "v12 (deployment re-review): a failed task may also return training/provenance.json (written last by\n"
             "a finished worker), so any failure after the worker keeps the completed histories; dropped after\n"
             "the log, whose events it repeats.\n")
rm = rep(rm, '''from stabilization_artifacts_v3 import (CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH, FAILURE_RECORD_CAP,
                                        HEADS, LOG_PATH, PRODUCTS)''',
         '''from stabilization_artifacts_v3 import (CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH, FAILURE_PROVENANCE_CAP,
                                        FAILURE_RECORD_CAP, HEADS, LOG_PATH, PRODUCTS, PROVENANCE_PATH)''')
rm = rep(rm, '''OPTIONAL_DROP_ORDER = (LOG_PATH, FAILURE_PATH, CURVE_PATH)  # largest and most redundant first''',
         '''OPTIONAL_DROP_ORDER = (LOG_PATH, PROVENANCE_PATH, FAILURE_PATH, CURVE_PATH)  # largest and most redundant first''')
rm = rep(rm, '''            (FAILURE_PATH, FAILURE_RECORD_CAP))''',
         '''            (FAILURE_PATH, FAILURE_RECORD_CAP),
            (PROVENANCE_PATH, min(FAILURE_PROVENANCE_CAP, config["output_bytes"])))''')
OUT["a4_detached_remote_v12.py"] = rm
OUT["a4_detached_training_accept_v6.py"] = renamed(
    "a4_detached_training_accept_v5.py", "v5 (deployment review 1): artifacts v2 (curve counters cross-checked) and common v17.",
    "\n" + NOTE.replace("v-next", "v6").rstrip("\n"))
ac = renamed("a4_detached_accept_v10.py", "failure record's log reference and to the progress actually reached).\n",
             "v11 (deployment re-review): optional failure provenance (complete histories of a finished worker) is\n"
             "checked separately and reported under prefix_evidence.failure_provenance.\n")
ac = rep(ac, '''from stabilization_artifacts_v3 import (CURVE, CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH,
                                        FAILURE_RECORD_CAP, LOG, LOG_PATH, validate_prefix_failure)''',
         '''from stabilization_artifacts_v3 import (CURVE, CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH,
                                        FAILURE_PROVENANCE_CAP, FAILURE_RECORD_CAP, LOG, LOG_PATH, PROVENANCE_PATH,
                                        validate_failure_provenance, validate_prefix_failure)''')
ac = rep(ac, '''                        CURVE_PATH: CURVE_CAP, FAILURE_PATH: FAILURE_RECORD_CAP})''',
         '''                        CURVE_PATH: CURVE_CAP, FAILURE_PATH: FAILURE_RECORD_CAP,
                        PROVENANCE_PATH: min(FAILURE_PROVENANCE_CAP, plan["limits"]["output_bytes"])})''')
ac = rep(ac, '''    elif CURVE_PATH in data or FAILURE_PATH in data or LOG_PATH in data:''',
         '''    elif CURVE_PATH in data or FAILURE_PATH in data or LOG_PATH in data or PROVENANCE_PATH in data:''')
old_prefix = ac[ac.index("def failure_prefix(data, request):"):ac.index("def legacy_failure(")]
ac = ac.replace(old_prefix, '''def failure_prefix(data, request):
    """Summarize optional prefix bytes of a failed task; invalid bytes stay raw and are never usable."""
    try:
        summary = validate_prefix_failure(data.get(CURVE_PATH), data.get(FAILURE_PATH), data.get(LOG_PATH),
                                          request["training"],
                                          request["preregistration_sha256"], request["attempt_id"],
                                          request.get("codec"))
        summary["status"] = "FAILURE_PREFIX_EVIDENCE"
    except (ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        summary = {"status": "FAILURE_PREFIX_EVIDENCE_INVALID", "error": (str(exc) or type(exc).__name__)[:512],
                   "sha256": {name: digest(data[name]) for name in (CURVE_PATH, FAILURE_PATH, LOG_PATH)
                              if name in data}}
    if PROVENANCE_PATH in data:
        try:
            summary["failure_provenance"] = dict(validate_failure_provenance(
                data[PROVENANCE_PATH], request["training"], request["preregistration_sha256"], request["attempt_id"]),
                status="FAILURE_PROVENANCE_EVIDENCE")
        except (ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
            summary["failure_provenance"] = {"status": "FAILURE_PROVENANCE_EVIDENCE_INVALID",
                                             "error": (str(exc) or type(exc).__name__)[:512],
                                             "sha256": digest(data[PROVENANCE_PATH])}
    return summary


''', 1)
OUT["a4_detached_accept_v11.py"] = ac
cm = renamed("a4_action_common_v17.py", "a task launch approval must contain the server-only prefix storage scope verbatim.\n",
             "v18 (deployment re-review): closure boundary v12 / run v12 / calibration v11 / prefix v3; artifacts v3.\n")
cm = rep(cm, "    from formal_training_boundary_v11 import TRAINING_FILES\n",
         "    from formal_training_boundary_v12 import TRAINING_FILES\n")
cm = rep(cm, '''                 "formal_calibration_run_v10.py": REVIEWED["formal_calibration_run_v10.py"]}''',
         '''                 "formal_calibration_run_v11.py": REVIEWED["formal_calibration_run_v11.py"]}''')
cm = rep(cm, '''            "stage v13 training closure authorization differs")''',
         '''            "stage v14 training closure authorization differs")''')
cm = rep(cm, '''                "user did not approve the server-only prefix storage scope")''',
         '''                "user did not approve the server prefix storage scope")''')
OUT["a4_action_common_v18.py"] = cm
OUT["a4_action_gate_v18.py"] = renamed("a4_action_gate_v17.py")
OUT["a4_action_runner_v18.py"] = renamed("a4_action_runner_v17.py")

STALE = ("stabilization_artifacts_v2", "supervisor_v10", "remote_v11", "training_accept_v5", "accept_v10",
         "common_v17", "gate_v17", "runner_v17", "stage_v13", "boundary_v11", "training_run_v11",
         "prefix_artifacts_v2", "calibration_run_v10")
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
