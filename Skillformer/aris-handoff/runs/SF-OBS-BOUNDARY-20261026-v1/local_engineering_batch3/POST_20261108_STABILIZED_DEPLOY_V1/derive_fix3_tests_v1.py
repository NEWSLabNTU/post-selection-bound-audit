"""Derive the fix3 tests (run v13, artifacts v4, chain v19) from the fix2 tests with asserted edits."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def derive(src, dst, reps, *, cut=None, insert_before=None, insert=None):
    text = (HERE / src).read_text(encoding="utf-8")
    for old, new in reps:
        assert text.count(old) == 1, (src, old[:90], text.count(old))
        text = text.replace(old, new)
    if cut:
        start, end = text.index(cut[0]), text.index(cut[1])
        text = text[:start] + text[end:]
    if insert_before:
        assert text.count(insert_before) == 1
        text = text.replace(insert_before, insert + insert_before)
    assert not (HERE / dst).exists(), dst
    compile(text, dst, "exec")
    with open(HERE / dst, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    print(dst)


derive("test_fix2_worker_wsl_v1.py", "test_fix3_worker_wsl_v1.py", [
    ('"""(fix2: run v12, prefix v3, artifacts v3; adds re-review B3 consistency and parent-acceptance cases.)',
     '"""(fix3: run v13, artifacts v4; adds Codex fix2 review cases: in-flight rescale event, provenance depth.)\n'
     '(fix2: run v12, prefix v3, artifacts v3; adds re-review B3 consistency and parent-acceptance cases.)'),
    ("python -I -B test_fix2_worker_wsl_v1.py [REPORT.json]", "python -I -B test_fix3_worker_wsl_v1.py [REPORT.json]"),
    ("import formal_training_boundary_v12 as boundary", "import formal_training_boundary_v13 as boundary"),
    ("import formal_training_run_v12 as run", "import formal_training_run_v13 as run"),
    ("import stabilization_artifacts_v3 as art", "import stabilization_artifacts_v4 as art"),
    ('''        if self.calls == 3:  # call 1 is the FLOPs probe; overflow the FP32 total norm at update 2
            return torch.full_like(grad, 1e20)''',
     '''        if self.calls == OVERFLOW["call"]:  # call 1 is the FLOPs probe; call 3 is update 2
            ARM["log"] = OVERFLOW["arm_log"]
            return torch.full_like(grad, 1e20)'''),
    ('''def run_worker(output, *, head="raw_waypoint", output_bytes=1 << 20, fail_call=None, budget=None, write_fault=False):
    scope, data = scope_for(output, head, output_bytes)''',
     '''OVERFLOW = {"call": 3, "arm_log": False}
ARM = {"log": False}


class HalfWriter:
    """Writes half of a log line, then fails (a failed write after the file was created)."""

    def __init__(self, stream):
        self.stream = stream

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.stream.close()
        return False

    def write(self, data):
        self.stream.write(data[:len(data) // 2])
        self.stream.flush()
        raise OSError("synthetic partial log write")


def run_worker(output, *, head="raw_waypoint", output_bytes=1 << 20, fail_call=None, budget=None, write_fault=False,
               overflow_call=3, deadline_at_log=False, partial_log=False, after_provenance=False):
    OVERFLOW.update(call=overflow_call, arm_log=deadline_at_log)
    ARM["log"] = False
    scope, data = scope_for(output, head, output_bytes)'''),
    ('''    def check_budget(*unused):
        if budget == "after_training" and state["trained"]:
            raise ValueError("synthetic deadline after training")''',
     '''    def check_budget(*unused):
        if ARM["log"]:  # the first check after the armed overflow is the one inside record_rescaled
            ARM["log"] = False
            raise ValueError("synthetic deadline before the log write")
        if budget == "after_training" and state["trained"]:
            raise ValueError("synthetic deadline after training")
        if after_provenance and (output / "provenance.json").exists():
            raise ValueError("synthetic deadline after provenance")

    real_open = pathlib.Path.open

    def opener(self, *args, **kwargs):
        stream = real_open(self, *args, **kwargs)
        writing = bool(args) and args[0] in ("xb", "ab")
        return HalfWriter(stream) if partial_log and writing and self.name == "gradient_norm_rescaled.jsonl" else stream'''),
    ('''            patch.object(legacy, "pack_inputs", pack), patch.object(pathlib.Path, "write_bytes", write_bytes):''',
     '''            patch.object(legacy, "pack_inputs", pack), patch.object(pathlib.Path, "write_bytes", write_bytes), \\
            patch.object(pathlib.Path, "open", opener):'''),
    ('''    return art.validate_prefix_failure(read(art.CURVE), read(art.FAILURE), read(art.LOG), request["training"],
                                       "fixture-prereg", request["attempt_id"], request["codec"])''',
     '''    return art.validate_prefix_failure(read(art.CURVE), read(art.FAILURE), read(art.LOG), request["training"],
                                       "fixture-prereg", request["attempt_id"], request["codec"],
                                       provenance_raw=read("provenance.json"))'''),
    ('''                moved["rescaled_log"].update(bytes=len(future_log), sha256=hashlib.sha256(future_log).hexdigest())''',
     '''                moved["rescaled_log"].update(bytes=len(future_log), complete_bytes=len(future_log),
                                             sha256=hashlib.sha256(future_log).hexdigest())'''),
    ('''                changed["rescaled_log"].update(count=len(events), bytes=len(raw),
                                               sha256=hashlib.sha256(raw).hexdigest() if raw else None)''',
     '''                changed["rescaled_log"].update(count=len(events), bytes=len(raw), complete_bytes=len(raw),
                                               sha256=hashlib.sha256(raw).hexdigest() if raw else None)'''),
    ('''        self.assertIn("formal_training_run_v12.py", boundary.TRAINING_FILES)''',
     '''        self.assertIn("formal_training_run_v13.py", boundary.TRAINING_FILES)'''),
    ('''        REPORT["boundary_v12"] = True''', '''        REPORT["boundary_v13"] = True'''),
], cut=("    def test_failure_provenance_validates(self):", "    def test_receipt_counted_by_worker(self):"),
   insert_before='if __name__ == "__main__":', insert=(HERE / "fix3_new_tests_v1.py.txt").read_text(encoding="utf-8"))

derive("test_worker_to_acceptance_wsl_v3.py", "test_worker_to_acceptance_wsl_v4.py", [
    ('"""(v3: run v12 worker, stabilization_artifacts_v3.)', '"""(v4: run v13 worker, stabilization_artifacts_v4.)'),
    ("import test_fix2_worker_wsl_v1 as worker  # noqa: E402  (run v12 harness, CPU threads)\n"
     "import stabilization_artifacts_v3 as art  # noqa: E402\n",
     "import test_fix3_worker_wsl_v1 as worker  # noqa: E402  (run v13 harness, CPU threads)\n"
     "import stabilization_artifacts_v4 as art  # noqa: E402\n"),
])
derive("test_remote_failure_evidence_wsl_v3.py", "test_remote_failure_evidence_wsl_v4.py", [
    ('"""(v3: remote v12, artifacts v3.) Linux test of remote v12', '"""(v4: remote v13, artifacts v4.) Linux test of remote v13'),
    ("import a4_detached_remote_v12 as remote", "import a4_detached_remote_v13 as remote"),
    ("import stabilization_artifacts_v3 as art", "import stabilization_artifacts_v4 as art"),
])
derive("test_stabilized_chain_v3.py", "test_stabilized_chain_v4.py", [
    ('"""(v3: chain v18, artifacts v3, drafts V3, re-review failure consistency.)',
     '"""(v4: chain v19, artifacts v4, drafts V4, Codex fix2 review: joint evidence, provenance scope.)'),
    ("import a4_action_common_v18 as c", "import a4_action_common_v19 as c"),
    ("import a4_action_gate_v18 as gate", "import a4_action_gate_v19 as gate"),
    ("import a4_action_runner_v18 as runner", "import a4_action_runner_v19 as runner"),
    ("import a4_detached_remote_v12 as remote", "import a4_detached_remote_v13 as remote"),
    ("import a4_detached_supervisor_v11 as sup", "import a4_detached_supervisor_v12 as sup"),
    ("import stabilization_artifacts_v3 as art", "import stabilization_artifacts_v4 as art"),
    ("from prepare_stabilized_deploy_v3 import OUT, pin, save", "from prepare_stabilized_deploy_v4 import OUT, pin, save"),
    ('for name in (b"a4_detached_supervisor_v11.py", b"a4_detached_supervisor_scan_v1.py",\n'
     '                                 b"stabilization_artifacts_v3.py", b"a4_detached_remote_v12.py"):',
     'for name in (b"a4_detached_supervisor_v12.py", b"a4_detached_supervisor_scan_v1.py",\n'
     '                                 b"stabilization_artifacts_v4.py", b"a4_detached_remote_v13.py"):'),
    ('str(OUT / "bundle/a4_remote_stage_v14.py")', 'str(OUT / "bundle/a4_remote_stage_v15.py")'),
    ('''    def open_local(self, *, include_unknown=True, include_log=True, include_storage=True, expected=0):''',
     '''    def open_local(self, *, include_unknown=True, include_log=True, include_storage=True, extra=(), expected=0):'''),
    ('''        if include_storage and self.plan["action"] == "task-launch":''',
     '''        scopes.extend(extra)
        if include_storage and self.plan["action"] == "task-launch":'''),
    ('''              "rescaled_log": {"name": art.LOG, "count": 1, "bytes": len(log), "sha256": digest(log),
                               "events_match_log": True},''',
     '''              "rescaled_log": {"name": art.LOG, "count": 1, "complete_bytes": len(log), "bytes": len(log),
                               "sha256": digest(log), "events_match_log": True}, "unlogged_event": None,'''),
    ('''                                     "training_flops_proxy": 1000 * 19200}
    if attempt:''', '''                                     "training_flops_proxy": 1000 * 19200}
    value["result"]["training_seconds"] = 1.0
    if attempt:'''),
    ('''            assert result["prefix_evidence"]["failure_provenance"]["status"] == status, result["prefix_evidence"]''',
     '''            evidence = result["prefix_evidence"]
            assert evidence["status"] == {"FAILURE_PROVENANCE_EVIDENCE": "FAILURE_PREFIX_EVIDENCE",
                                          "FAILURE_PROVENANCE_EVIDENCE_INVALID": "FAILURE_PREFIX_EVIDENCE_INVALID"}[
                                              status], evidence
            assert status.endswith("INVALID") or evidence["provenance"]["actual_updates"] == 19200, evidence'''),
    ('''        scope = Case(work / "rs", raw_task.policy.read_bytes(), raw_readback)
        scope.open_local(include_log=False, expected=2)''',
     '''        scope = Case(work / "rs", raw_task.policy.read_bytes(), raw_readback)
        scope.open_local(include_log=False, expected=2)
        old_scope = Case(work / "os", raw_task.policy.read_bytes(), raw_readback)  # v3 text lacks provenance
        old_scope.open_local(include_log=False, expected=2, extra=(
            "read training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json and "
            "training/prefix/failure_record.json as optional raw evidence within the approved caps",))
        results["readback_old_scope_without_provenance_refused"] = True'''),
])
