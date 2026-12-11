"""Deployment review 1 fixes, derived from the delivered v-files with asserted replacements.

  formal_prefix_artifacts_v2  <- v1   storage allowance checked before every write; nonfinite floats
                                      in a failure record written as tokens
  formal_training_run_v11     <- v10  prefix v2 with the storage allowance; bounded failure record
                                      (log reference instead of repeated events); failure accounting
                                      extended through worker finalization
  formal_training_boundary_v11 <- v10, formal_calibration_run_v10 <- v9, a4_remote_stage_v13 <- v12
                                      (closure names and SHAs only)
  chain v17 <- v16: stabilization_artifacts_v2, supervisor v10, remote v11, training_accept v5,
                    accept v10 (log passed to the failure validator), common/gate/runner v17
                    (launch approval must contain the storage scope text)
Output files are refused if they exist.
"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAB = HERE.parent / "POST_20261107_STABILIZATION_V1"
OUT = {}


def rep(text, old, new, count=1):
    assert text.count(old) == count, ("expected matches", count, old[:100], text.count(old))
    return text.replace(old, new)


def read(path):
    return Path(path).read_text(encoding="utf-8")


def sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- prefix v2
p = read(STAB / "formal_prefix_artifacts_v1.py")
p = rep(p, '''path must preserve the last committed prefix and report the last known update separately.
"""''', '''path must preserve the last committed prefix and report the last known update separately.

v2 (deployment review 1): the whole prefix directory is bounded by `storage_cap(cap_bytes)` =
two checkpoints + CURVE_ALLOWANCE + FAILURE_RECORD_CAP. Every write first checks the directory's
current usage (including any leftover pending file) plus the new bytes, so the peak during a
replacement is bounded, not only the final size. The failure record has its own cap and writes
nonfinite floats as the strings "NaN", "+inf" and "-inf" so that it can always be serialized.
"""''')
p = rep(p, '''CANDIDATE_KS = (4, 8, 12, 16, 20)
''', '''CANDIDATE_KS = (4, 8, 12, 16, 20)
CURVE_ALLOWANCE = 1 << 20
FAILURE_RECORD_CAP = 16 << 20


def storage_cap(cap_bytes):
    """Two checkpoints (committed plus its replacement or an orphan), the curve and the failure record."""
    return 2 * cap_bytes + CURVE_ALLOWANCE + FAILURE_RECORD_CAP


def _finite_json(value):
    if isinstance(value, float) and not math.isfinite(value):
        return "NaN" if math.isnan(value) else ("+inf" if value > 0 else "-inf")
    if isinstance(value, dict):
        return {key: _finite_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_finite_json(item) for item in value]
    return value
''')
p = rep(p, '''        self.cap = int(cap_bytes)
        self.root.mkdir(parents=True, exist_ok=False)''', '''        self.cap = int(cap_bytes)
        self.storage_cap = storage_cap(self.cap)
        self.root.mkdir(parents=True, exist_ok=False)''')
p = rep(p, '''    def record(self, summary, state):''', '''    def _usage(self):
        return sum(path.stat().st_size for path in self.root.iterdir() if path.is_file())

    def _write(self, name, raw, limit, label):
        require(len(raw) <= limit, label + " exceeds its cap")
        require(self._usage() + len(raw) <= self.storage_cap, "prefix storage budget exceeded")
        _atomic_write(self.root / name, raw)

    def record(self, summary, state):''')
p = rep(p, '''            require(len(raw) <= self.cap, "prefix checkpoint exceeds the output cap")
            name = checkpoint_name(summary["best_update"])
            _atomic_write(self.root / name, raw)''', '''            name = checkpoint_name(summary["best_update"])
            self._write(name, raw, self.cap, "prefix checkpoint")''')
p = rep(p, '''        _atomic_write(self.root / CURVE, canonical(curve))''',
        '''        self._write(CURVE, canonical(curve), CURVE_ALLOWANCE, "prefix curve")''')
p = rep(p, '''        _atomic_write(self.root / FAILURE, canonical(dict(progress, identity=self.identity,
                                                         status="FAILED_RUN_PROGRESS")))''',
        '''        raw = canonical(_finite_json(dict(progress, identity=self.identity, status="FAILED_RUN_PROGRESS")))
        self._write(FAILURE, raw, FAILURE_RECORD_CAP, "failure record")''')
OUT["formal_prefix_artifacts_v2.py"] = p

# ---------------------------------------------------------------- boundary v11
b = read(HERE / "formal_training_boundary_v10.py")
b = rep(b, '"""R06 standard-library gate for the registered stabilization amendment (v10).',
        '"""R06 standard-library gate for the registered stabilization amendment (v11).\n\n'
        'v11 (deployment review 1): closure names only (run v11, prefix persistence v2).')
b = rep(b, '''TRAINING_FILES = ("formal_training_boundary_v10.py", "formal_training_run_v10.py",''',
        '''TRAINING_FILES = ("formal_training_boundary_v11.py", "formal_training_run_v11.py",''')
b = rep(b, '''"formal_s6_train_v2.py", "formal_s6_train_v5.py", "formal_prefix_artifacts_v1.py")''',
        '''"formal_s6_train_v2.py", "formal_s6_train_v5.py", "formal_prefix_artifacts_v2.py")''')
OUT["formal_training_boundary_v11.py"] = b

# ---------------------------------------------------------------- run v11
r = read(HERE / "formal_training_run_v10.py")
r = rep(r, '''record (training/prefix/), all inside the task output root; prefix files have their own cap.
''', '''record (training/prefix/), all inside the task output root; prefix files have their own cap.
v11 (deployment review 1): prefix v2 enforces the storage allowance before every write; the
failure record references the rescale log instead of repeating its events; any failure after
train_s6 returns (log/prefix checks, deadline, input recheck, serialization, output budget,
artifact writes) also writes a worker_finalization failure record with the completed histories.
''')
r = rep(r, '''from formal_training_boundary_v10 import (''', '''from formal_training_boundary_v11 import (''')
r = rep(r, '''    from formal_prefix_artifacts_v1 import PrefixWriter, read_prefix\n''',
        '''    from formal_prefix_artifacts_v2 import PrefixWriter, read_prefix\n''')
r = rep(r, '''        prefix_root = output / "prefix"
        # Server-side only, never returned: two checkpoints during a replacement plus curve and record.
        prefix_cap = 2 * request["limits"]["output_bytes"] + (1 << 20)
        writer = PrefixWriter(prefix_root, identity, request["limits"]["output_bytes"])

        def on_validation(summary, best_state):
            check()
            writer.record(summary, best_state)
            used = sum(path.stat().st_size for path in prefix_root.iterdir())
            require(used <= prefix_cap, "prefix storage budget exceeded")
''', '''        prefix_root = output / "prefix"
        # Server-side only, never returned; prefix v2 bounds the directory before every write.
        writer = PrefixWriter(prefix_root, identity, request["limits"]["output_bytes"])

        def on_validation(summary, best_state):
            check()
            writer.record(summary, best_state)

        def bounded_failure(report):
            """Failure record without repeating the rescale events, which the fsynced log holds."""
            report = dict(report)
            events = report.pop("rescaled_steps")
            raw = log_path.read_bytes() if log_state["count"] else b""
            report["rescaled_log"] = {"name": log_path.name, "count": log_state["count"], "bytes": len(raw),
                                      "sha256": digest(raw) if raw else None,
                                      "events_match_log": b"".join(canonical(item) for item in events) == raw}
            report["worker_seconds"] = time.monotonic() - started
            writer.record_failure(report)
''')
r = rep(r, '''                                     on_failure=writer.record_failure)''',
        '''                                     on_failure=bounded_failure)''')
r = rep(r, '''            raise BoundaryError(f"{exc} (gradient_norm_rescaled_count={log_state['count']})") from exc
''', '''            raise BoundaryError(f"{exc} (gradient_norm_rescaled_count={log_state['count']})") from exc
        trained = result
''')
start = r.index("    prefix_pin = None\n")
end = r.index('            "kind": spec["kind"]}\n', start) + len('            "kind": spec["kind"]}\n')
block = r[start:end]
indented = "".join(("    " + line) if line.strip() else line for line in block.splitlines(keepends=True))
handler = '''    except BaseException as exc:
        if trained is not None:  # S6 training returned; a later step failed
            try:
                bounded_failure({
                    "error": str(exc)[:2000], "phase": "worker_finalization",
                    "last_completed_update": trained["actual_updates"],
                    "scheduler_horizon": trained["scheduler_horizon"], "losses": trained["losses"],
                    "validations": trained["validations"], "rescaled_steps": trained["gradient_norm_rescaled_steps"],
                    "rescaled_count": trained["gradient_norm_rescaled_count"],
                    "ordinary_clip_count": trained["ordinary_clip_count"], "accounting": trained["accounting"],
                    "training_seconds": trained["training_seconds"], "job_seconds": None})
            except Exception as record_error:  # never mask the original failure
                print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)
        raise
'''
r = r[:start] + "    trained = bounded_failure = None\n    try:\n" + indented + handler + r[end:]
assert "prefix_cap" not in r and "writer.record_failure)" not in r
OUT["formal_training_run_v11.py"] = r

# ---------------------------------------------------------------- calibration v10
k = read(HERE / "formal_calibration_run_v9.py")
k = rep(k, "v9: bound to boundary v10 / run v10 (registered stabilization amendment); gate logic unchanged.",
        "v10: bound to boundary v11 / run v11 (deployment review 1 fixes); gate logic unchanged.")
k = rep(k, "from formal_training_boundary_v10 import", "from formal_training_boundary_v11 import")
k = rep(k, "from formal_training_run_v10 import", "from formal_training_run_v11 import")
k = rep(k, 'CALIBRATION_FILE = "formal_calibration_run_v9.py"', 'CALIBRATION_FILE = "formal_calibration_run_v10.py"')
OUT["formal_calibration_run_v10.py"] = k

# ---------------------------------------------------------------- stage v13
s = read(HERE / "a4_remote_stage_v12.py")
s = rep(s, '''Merges stage v10 (raw) and v11 (output_only); the stage argument selects the head check.
''', '''Merges stage v10 (raw) and v11 (output_only); the stage argument selects the head check.
v13 (deployment review 1): closure is boundary v11, run v11, calibration v10 and prefix v2.
''')
s = rep(s, "The training closure is boundary v10, run v10, native model v3, trainer v5 and prefix v1.",
        "The training closure is boundary v11, run v11, native model v3, trainer v5 and prefix v2.")
for old, new in (("formal_calibration_run_v9.py", "formal_calibration_run_v10.py"),
                 ("formal_training_boundary_v10.py", "formal_training_boundary_v11.py"),
                 ("formal_training_run_v10.py", "formal_training_run_v11.py"),
                 ("formal_prefix_artifacts_v1.py", "formal_prefix_artifacts_v2.py")):
    line_start = s.index('    "%s": "' % old)
    line_end = s.index('"', s.index(': "', line_start) + 3) + 1
    s = s[:line_start] + '    "%s": "%s"' % (new, sha_text(OUT[new])) + s[line_end:]
s = rep(s, "    from formal_training_boundary_v10 import TRAINING_FILES\n",
        "    from formal_training_boundary_v11 import TRAINING_FILES\n")
s = rep(s, '''    from formal_calibration_run_v9 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v10 import check_budget
    from formal_training_run_v10 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''',
        '''    from formal_calibration_run_v10 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v11 import check_budget
    from formal_training_run_v11 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''')
OUT["a4_remote_stage_v13.py"] = s

# ---------------------------------------------------------------- chain v17
RENAMES = (("stabilization_artifacts_v1", "stabilization_artifacts_v2"),
           ("a4_detached_supervisor_v9", "a4_detached_supervisor_v10"),
           ("a4_detached_remote_v10", "a4_detached_remote_v11"),
           ("a4_detached_training_accept_v4", "a4_detached_training_accept_v5"),
           ("a4_detached_accept_v9", "a4_detached_accept_v10"),
           ("a4_action_common_v16", "a4_action_common_v17"),
           ("a4_action_gate_v16", "a4_action_gate_v17"),
           ("a4_action_runner_v16", "a4_action_runner_v17"),
           ("a4_remote_stage_v12", "a4_remote_stage_v13"))


def renamed(name):
    text = read(HERE / name)
    for old, new in RENAMES:
        text = text.replace(old, new)
    return text


sv = renamed("a4_detached_supervisor_v9.py")
sv = rep(sv, '''provenance and final checkpoint, and returned with the products (outside the output byte count).
"""''', '''provenance and final checkpoint, and returned with the products (outside the output byte count).
v10 (deployment review 1): stage v13 and artifacts v2 (curve counters cross-checked).
"""''')
OUT["a4_detached_supervisor_v10.py"] = sv

rm = renamed("a4_detached_remote_v10.py")
rm = rep(rm, '''evidence, each read independently under its own cap and dropped (log first) to fit the return cap.
"""''', '''evidence, each read independently under its own cap and dropped (log first) to fit the return cap.
v11 (deployment review 1): supervisor v10 and artifacts v2 only. An oversized optional file on the
server is skipped here (snapshot refuses it); an oversized artifact in a returned wire makes local
acceptance fail instead.
"""''')
OUT["a4_detached_remote_v11.py"] = rm

ta = renamed("a4_detached_training_accept_v4.py")
ta = rep(ta, '''rescale log, and the prefix curve that must match the provenance and the final checkpoint."""''',
         '''rescale log, and the prefix curve that must match the provenance and the final checkpoint.
v5 (deployment review 1): artifacts v2 (curve counters cross-checked) and common v17."""''')
OUT["a4_detached_training_accept_v5.py"] = ta

ac = renamed("a4_detached_accept_v9.py")
ac = rep(ac, '''changes the certified terminal outcome.
"""''', '''changes the certified terminal outcome.
v10 (deployment review 1): the returned rescale log joins the failure-evidence check (bound to the
failure record's log reference and to the progress actually reached).
"""''')
ac = rep(ac, '''    elif CURVE_PATH in data or FAILURE_PATH in data:''',
         '''    elif CURVE_PATH in data or FAILURE_PATH in data or LOG_PATH in data:''')
ac = rep(ac, '''        summary = validate_prefix_failure(data.get(CURVE_PATH), data.get(FAILURE_PATH), request["training"],''',
         '''        summary = validate_prefix_failure(data.get(CURVE_PATH), data.get(FAILURE_PATH), data.get(LOG_PATH),
                                          request["training"],''')
ac = rep(ac, '''                "sha256": {name: digest(data[name]) for name in (CURVE_PATH, FAILURE_PATH) if name in data}}''',
         '''                "sha256": {name: digest(data[name]) for name in (CURVE_PATH, FAILURE_PATH, LOG_PATH)
                           if name in data}}''')
OUT["a4_detached_accept_v10.py"] = ac

cm = renamed("a4_action_common_v16.py")
cm = rep(cm, '''registered terminal readback of this chain's raw task with ordinary COMPLETE on the same plan.
"""''', '''registered terminal readback of this chain's raw task with ordinary COMPLETE on the same plan.
v17 (deployment review 1): training closure boundary v11 / run v11 / calibration v10 / prefix v2;
a task launch approval must contain the server-only prefix storage scope verbatim.
"""''')
cm = rep(cm, "from stabilization_artifacts_v2 import HEADS, LOG_SCOPE\n",
         "from stabilization_artifacts_v2 import HEADS, LOG_SCOPE, storage_scope\n")
cm = rep(cm, "    from formal_training_boundary_v10 import TRAINING_FILES\n",
         "    from formal_training_boundary_v11 import TRAINING_FILES\n")
cm = rep(cm, '''                 "formal_calibration_run_v9.py": REVIEWED["formal_calibration_run_v9.py"]}''',
         '''                 "formal_calibration_run_v10.py": REVIEWED["formal_calibration_run_v10.py"]}''')
cm = rep(cm, '''            "stage v12 training closure authorization differs")''',
         '''            "stage v13 training closure authorization differs")''')
cm = rep(cm, '''                "user did not approve the signal and unknown-process evidence scope")
''', '''                "user did not approve the signal and unknown-process evidence scope")
        require(storage_scope(plan["limits"]["output_bytes"]) in approval["user_approval_verbatim"],
                "user did not approve the server-only prefix storage scope")
''')
OUT["a4_action_common_v17.py"] = cm

OUT["a4_action_gate_v17.py"] = renamed("a4_action_gate_v16.py")
OUT["a4_action_runner_v17.py"] = renamed("a4_action_runner_v16.py")

STALE = ("stabilization_artifacts_v1", "supervisor_v9", "remote_v10", "training_accept_v4", "accept_v9",
         "common_v16", "gate_v16", "runner_v16", "stage_v12", "boundary_v10", "training_run_v10", "prefix_artifacts_v1",
         "calibration_run_v9")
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
