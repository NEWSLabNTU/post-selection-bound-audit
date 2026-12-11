"""Codex fix3 review fixes, by class, derived from the fix3 files with asserted replacements.

  A atomic publication:   formal_training_run_v14 <- v13   checkpoint.pt and provenance.json are published
                          with prefix v3's _atomic_write (pending file, fsync, os.replace, directory fsync)
  B consistent claims:    stabilization_artifacts_v5 <- v4  claims about pieces that were not returned are
                          compared with the best available event list and with each other; an empty log
                          equals no bytes; provenance pins are complete on their own
  C progress increments:  artifacts v5  counter increments after the curve are bounded by the updates
                          attempted since; a missing last validation only during training at the failing update
  cascade: boundary v14, calibration v13, stage v16, chain v20 (supervisor v13, remote v14, training_accept v8,
  accept v13, common/gate/runner v20): names, closure SHAs; accept docstring corrected.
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


# ---------------------------------------------------------------- artifacts v5
a = read("stabilization_artifacts_v4.py")
a = a[:a.index("def _provenance(")] + read("fix4_joint_v1.py.txt")
a = rep(a, '''LOG_SCOPE names training/provenance.json, which failure readback may return.
"""''', '''LOG_SCOPE names training/provenance.json, which failure readback may return.

v5 (Codex review of fix3): claims that returned pieces make about pieces that were not returned
(the record's and the provenance's descriptions of the log, the curve's count of earlier events) are
compared with the best available event list and with each other; an empty log file equals no bytes;
provenance curve and checkpoint pins are complete on their own; counter increments after the curve's
last validation are bounded by the updates attempted since, and a curve may miss its last validation
only during training, at the failing update. A whole line written but not fsynced is a legitimate tail.
"""''')
a = rep(a, '''    # events; any tail is the in-flight event whose write failed. `unlogged_event` is the one event''',
        '''    # events; any tail is the in-flight event whose write or fsync failed (a part of its line, or the
    # whole line when only the fsync failed). `unlogged_event` is the one event''')
OUT["stabilization_artifacts_v5.py"] = a

# ---------------------------------------------------------------- boundary v14
b = read("formal_training_boundary_v13.py")
b = rep(b, '''v13 (Codex review of fix2): closure names only (run v13).''',
        '''v13 (Codex review of fix2): closure names only (run v13).
v14 (Codex review of fix3): closure names only (run v14).''')
b = rep(b, '"formal_training_boundary_v13.py", "formal_training_run_v13.py",',
        '"formal_training_boundary_v14.py", "formal_training_run_v14.py",')
OUT["formal_training_boundary_v14.py"] = b

# ---------------------------------------------------------------- run v14
r = read("formal_training_run_v13.py")
r = rep(r, '''memory whose log write did not complete (unlogged_event); the file is read whenever it exists.
''', '''memory whose log write did not complete (unlogged_event); the file is read whenever it exists.
v14 (Codex review of fix3): checkpoint.pt and provenance.json are published atomically (prefix v3's
pending-file, fsync, os.replace and directory fsync), so a final name never holds a partial file.
''')
r = rep(r, "from formal_training_boundary_v13 import (", "from formal_training_boundary_v14 import (")
r = rep(r, "    from formal_s6_train_v5 import train_s6\n    from formal_prefix_artifacts_v3 import PrefixWriter, read_prefix\n",
        "    from formal_s6_train_v5 import train_s6\n    from formal_prefix_artifacts_v3 import PrefixWriter, read_prefix\n"
        "    from formal_prefix_artifacts_v3 import _atomic_write as publish  # one atomic-write implementation\n")
r = rep(r, '''        (output / "checkpoint.pt").write_bytes(checkpoint)''', '''        publish(output / "checkpoint.pt", checkpoint)''')
r = rep(r, '''        (output / "provenance.json").write_bytes(encoded)''', '''        publish(output / "provenance.json", encoded)''')
OUT["formal_training_run_v14.py"] = r

# ---------------------------------------------------------------- calibration v13
k = read("formal_calibration_run_v12.py")
k = rep(k, "v12: bound to boundary v13 / run v13 (Codex review of fix2); gate logic unchanged.",
        "v13: bound to boundary v14 / run v14 (Codex review of fix3); gate logic unchanged.")
k = rep(k, "from formal_training_boundary_v13 import", "from formal_training_boundary_v14 import")
k = rep(k, "from formal_training_run_v13 import", "from formal_training_run_v14 import")
k = rep(k, 'CALIBRATION_FILE = "formal_calibration_run_v12.py"', 'CALIBRATION_FILE = "formal_calibration_run_v13.py"')
OUT["formal_calibration_run_v13.py"] = k

# ---------------------------------------------------------------- stage v16
s = read("a4_remote_stage_v15.py")
s = rep(s, '''v15 (Codex review of fix2): closure is boundary v13, run v13, calibration v12 and prefix v3.
''', '''v15 (Codex review of fix2): closure is boundary v13, run v13, calibration v12 and prefix v3.
v16 (Codex review of fix3): closure is boundary v14, run v14, calibration v13 and prefix v3.
''')
s = rep(s, "The training closure is boundary v13, run v13, native model v3, trainer v5 and prefix v3.",
        "The training closure is boundary v14, run v14, native model v3, trainer v5 and prefix v3.")
for old, new in (("formal_calibration_run_v12.py", "formal_calibration_run_v13.py"),
                 ("formal_training_boundary_v13.py", "formal_training_boundary_v14.py"),
                 ("formal_training_run_v13.py", "formal_training_run_v14.py")):
    line_start = s.index('    "%s": "' % old)
    line_end = s.index('"', s.index(': "', line_start) + 3) + 1
    s = s[:line_start] + '    "%s": "%s"' % (new, sha_text(OUT[new])) + s[line_end:]
s = rep(s, "    from formal_training_boundary_v13 import TRAINING_FILES\n",
        "    from formal_training_boundary_v14 import TRAINING_FILES\n")
s = rep(s, '''    from formal_calibration_run_v12 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v13 import check_budget
    from formal_training_run_v13 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''',
        '''    from formal_calibration_run_v13 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v14 import check_budget
    from formal_training_run_v14 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''')
OUT["a4_remote_stage_v16.py"] = s

# ---------------------------------------------------------------- chain v20
RENAMES = (("stabilization_artifacts_v4", "stabilization_artifacts_v5"),
           ("a4_detached_supervisor_v12", "a4_detached_supervisor_v13"),
           ("a4_detached_remote_v13", "a4_detached_remote_v14"),
           ("a4_detached_training_accept_v7", "a4_detached_training_accept_v8"),
           ("a4_detached_accept_v12", "a4_detached_accept_v13"),
           ("a4_action_common_v19", "a4_action_common_v20"),
           ("a4_action_gate_v19", "a4_action_gate_v20"),
           ("a4_action_runner_v19", "a4_action_runner_v20"),
           ("a4_remote_stage_v15", "a4_remote_stage_v16"))


def renamed(name, anchor=None, note=None):
    text = read(name)
    for old, new in RENAMES:
        text = text.replace(old, new)
    if anchor:
        text = rep(text, anchor, anchor + note)
    return text


OUT["a4_detached_supervisor_v13.py"] = renamed(
    "a4_detached_supervisor_v12.py", "v12 (Codex review of fix2): artifacts v4 / stage v15 / chain v19 names only.\n",
    "v13 (Codex review of fix3): artifacts v5 / stage v16 / chain v20 names only.\n")
OUT["a4_detached_remote_v14.py"] = renamed(
    "a4_detached_remote_v13.py", "v13 (Codex review of fix2): artifacts v4; LOG_SCOPE now names training/provenance.json.\n",
    "v14 (Codex review of fix3): artifacts v5 names only.\n")
OUT["a4_detached_training_accept_v8.py"] = renamed(
    "a4_detached_training_accept_v7.py", "v7 (Codex review of fix2): artifacts v4 / chain v19 names only.",
    "\nv8 (Codex review of fix3): artifacts v5 / chain v20 names only.")
ac = renamed("a4_detached_accept_v12.py")
ac = rep(ac, '''v11 (deployment re-review): optional failure provenance (complete histories of a finished worker) is
checked separately and reported under prefix_evidence.failure_provenance.
v12 (Codex review of fix2): one validator call covers curve, failure record, log and provenance
together; provenance is no longer judged apart from the pieces it must agree with.
''', '''v11 (deployment re-review): optional failure provenance (complete histories of a finished worker) was
added; superseded by v12.
v12 (Codex review of fix2): one validator call covers curve, failure record, log and provenance
together, reported under prefix_evidence (provenance under prefix_evidence.provenance).
v13 (Codex review of fix3): artifacts v5 (claims about unreturned pieces, progress increments).
''')
OUT["a4_detached_accept_v13.py"] = ac
cm = renamed("a4_action_common_v19.py",
             "LOG_SCOPE (required verbatim in readback approvals) names training/provenance.json.\n",
             "v20 (Codex review of fix3): closure boundary v14 / run v14 / calibration v13; artifacts v5.\n")
cm = rep(cm, "    from formal_training_boundary_v13 import TRAINING_FILES\n",
         "    from formal_training_boundary_v14 import TRAINING_FILES\n")
cm = rep(cm, '''                 "formal_calibration_run_v12.py": REVIEWED["formal_calibration_run_v12.py"]}''',
         '''                 "formal_calibration_run_v13.py": REVIEWED["formal_calibration_run_v13.py"]}''')
cm = rep(cm, '''            "stage v15 training closure authorization differs")''',
         '''            "stage v16 training closure authorization differs")''')
OUT["a4_action_common_v20.py"] = cm
OUT["a4_action_gate_v20.py"] = renamed("a4_action_gate_v19.py")
OUT["a4_action_runner_v20.py"] = renamed("a4_action_runner_v19.py")

STALE = ("stabilization_artifacts_v4", "supervisor_v12", "remote_v13", "training_accept_v7", "accept_v12",
         "common_v19", "gate_v19", "runner_v19", "stage_v15", "boundary_v13", "training_run_v13",
         "calibration_run_v12")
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
