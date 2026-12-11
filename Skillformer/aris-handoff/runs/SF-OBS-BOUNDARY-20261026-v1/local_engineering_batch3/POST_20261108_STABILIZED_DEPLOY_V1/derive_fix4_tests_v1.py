"""Derive the fix4 tests (run v14, artifacts v5, chain v20) from the fix3 tests with asserted edits."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def derive(src, dst, reps, *, insert_before=None, insert=None):
    text = (HERE / src).read_text(encoding="utf-8")
    for old, new in reps:
        assert text.count(old) == 1, (src, old[:90], text.count(old))
        text = text.replace(old, new)
    if insert_before:
        assert text.count(insert_before) == 1
        text = text.replace(insert_before, insert + insert_before)
    assert not (HERE / dst).exists(), dst
    compile(text, dst, "exec")
    with open(HERE / dst, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    print(dst)


derive("test_fix3_worker_wsl_v1.py", "test_fix4_worker_wsl_v1.py", [
    ('"""(fix3: run v13, artifacts v4; adds Codex fix2 review cases: in-flight rescale event, provenance depth.)',
     '"""(fix4: run v14, artifacts v5; adds Codex fix3 review cases by class: atomic publication, claims about\n'
     'unreturned pieces, progress increments.)\n'
     '(fix3: run v13, artifacts v4; adds Codex fix2 review cases: in-flight rescale event, provenance depth.)'),
    ("python -I -B test_fix3_worker_wsl_v1.py [REPORT.json]", "python -I -B test_fix4_worker_wsl_v1.py [REPORT.json]"),
    ("import formal_training_boundary_v13 as boundary", "import formal_training_boundary_v14 as boundary"),
    ("import formal_training_run_v13 as run", "import formal_training_run_v14 as run"),
    ("import stabilization_artifacts_v4 as art", "import stabilization_artifacts_v5 as art"),
    ('''    def write(self, data):
        self.stream.write(data[:len(data) // 2])
        self.stream.flush()
        raise OSError("synthetic partial log write")''',
     '''    def write(self, data):
        self.stream.write(data[:len(data) // 2])
        self.stream.flush()
        raise OSError("synthetic partial write")


class EmptyWriter(HalfWriter):
    """Fails before writing any byte, after the log file was created."""

    def write(self, data):
        raise OSError("synthetic empty log write")'''),
    ('''               overflow_call=3, deadline_at_log=False, partial_log=False, after_provenance=False):''',
     '''               overflow_call=3, deadline_at_log=False, partial_log=False, after_provenance=False,
               empty_log=False):'''),
    ('''        writing = bool(args) and args[0] in ("xb", "ab")
        return HalfWriter(stream) if partial_log and writing and self.name == "gradient_norm_rescaled.jsonl" else stream''',
     '''        mode = args[0] if args else kwargs.get("mode", "r")
        if self.name == "gradient_norm_rescaled.jsonl" and mode in ("xb", "ab"):
            if partial_log:
                return HalfWriter(stream)
            if empty_log:
                return EmptyWriter(stream)
        if write_fault and self.name == ".provenance.json.pending" and mode == "wb":
            return HalfWriter(stream)  # run v14 publishes atomically: half a pending file, then OSError
        return stream'''),
    ('''            self.assertIn("synthetic partial log write", str(error))''',
     '''            self.assertIn("synthetic partial write", str(error))'''),
    ('''        self.assertIn("formal_training_run_v13.py", boundary.TRAINING_FILES)''',
     '''        self.assertIn("formal_training_run_v14.py", boundary.TRAINING_FILES)'''),
    ('''        REPORT["boundary_v13"] = True''', '''        REPORT["boundary_v14"] = True'''),
    # deterministic receipt-budget test: the earlier two-run version depended on timing-float lengths
    ('''        with tempfile.TemporaryDirectory() as folder:
            output, result, request, scope = self.candidate(folder)
            receipt = run.completion_receipt(scope, result["checkpoint_sha256"], result["provenance_sha256"])
            limit = result["artifact_bytes"] + len(receipt) - 1  # artifacts fit, artifacts + receipt do not
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            error, request = run_worker(output, output_bytes=limit)''',
     '''        limit = 1 << 20  # artifacts (about 11 KB) fit; a receipt of the whole cap cannot also fit
        with tempfile.TemporaryDirectory() as folder, \\
                patch.object(run, "completion_receipt", lambda *unused: b"r" * limit):
            output = Path(folder) / "out"
            error, request = run_worker(output, output_bytes=limit)'''),
], insert_before='if __name__ == "__main__":', insert=(HERE / "fix4_new_tests_v1.py.txt").read_text(encoding="utf-8"))

derive("test_worker_to_acceptance_wsl_v4.py", "test_worker_to_acceptance_wsl_v5.py", [
    ('"""(v4: run v13 worker, stabilization_artifacts_v4.)', '"""(v5: run v14 worker, stabilization_artifacts_v5.)'),
    ("import test_fix3_worker_wsl_v1 as worker  # noqa: E402  (run v13 harness, CPU threads)\n"
     "import stabilization_artifacts_v4 as art  # noqa: E402\n",
     "import test_fix4_worker_wsl_v1 as worker  # noqa: E402  (run v14 harness, CPU threads)\n"
     "import stabilization_artifacts_v5 as art  # noqa: E402\n"),
])
derive("test_remote_failure_evidence_wsl_v4.py", "test_remote_failure_evidence_wsl_v5.py", [
    ('"""(v4: remote v13, artifacts v4.) Linux test of remote v13', '"""(v5: remote v14, artifacts v5.) Linux test of remote v14'),
    ("import a4_detached_remote_v13 as remote", "import a4_detached_remote_v14 as remote"),
    ("import stabilization_artifacts_v4 as art", "import stabilization_artifacts_v5 as art"),
])
derive("test_stabilized_chain_v4.py", "test_stabilized_chain_v5.py", [
    ('"""(v4: chain v19, artifacts v4, drafts V4, Codex fix2 review: joint evidence, provenance scope.)',
     '"""(v5: chain v20, artifacts v5, drafts V5, Codex fix3 review fixes.)'),
    ("import a4_action_common_v19 as c", "import a4_action_common_v20 as c"),
    ("import a4_action_gate_v19 as gate", "import a4_action_gate_v20 as gate"),
    ("import a4_action_runner_v19 as runner", "import a4_action_runner_v20 as runner"),
    ("import a4_detached_remote_v13 as remote", "import a4_detached_remote_v14 as remote"),
    ("import a4_detached_supervisor_v12 as sup", "import a4_detached_supervisor_v13 as sup"),
    ("import stabilization_artifacts_v4 as art", "import stabilization_artifacts_v5 as art"),
    ("from prepare_stabilized_deploy_v4 import OUT, pin, save", "from prepare_stabilized_deploy_v5 import OUT, pin, save"),
    ('for name in (b"a4_detached_supervisor_v12.py", b"a4_detached_supervisor_scan_v1.py",\n'
     '                                 b"stabilization_artifacts_v4.py", b"a4_detached_remote_v13.py"):',
     'for name in (b"a4_detached_supervisor_v13.py", b"a4_detached_supervisor_scan_v1.py",\n'
     '                                 b"stabilization_artifacts_v5.py", b"a4_detached_remote_v14.py"):'),
    ('str(OUT / "bundle/a4_remote_stage_v15.py")', 'str(OUT / "bundle/a4_remote_stage_v16.py")'),
    # a curve can lag by one only when the failing update is that validation's own update (artifacts v5)
    ('''def failure_files(launch_case, *, attempt=None, lag=0, future=False):''',
     '''def failure_files(launch_case, *, attempt=None, lag=0, future=False):
    last = 4800 if lag else 4801  # lag: the commit of validation 4800 failed, so update 4800 is the last'''),
    ('''              "error": "nonfinite S6 gradient element", "phase": "training", "last_completed_update": 4801,''',
     '''              "error": "nonfinite S6 gradient element", "phase": "training", "last_completed_update": last,'''),
    ('''                                                      "beta1_used": 0.9} for step in range(1, 4802)],''',
     '''                                                      "beta1_used": 0.9} for step in range(1, last + 1)],'''),
])
