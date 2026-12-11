"""Derive the re-review (fix2) tests from the fix1 tests with asserted replacements."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def derive(src, dst, reps, insert_before=None, insert=None):
    text = (HERE / src).read_text(encoding="utf-8")
    for old, new in reps:
        assert text.count(old) == 1, (src, old[:80], text.count(old))
        text = text.replace(old, new)
    if insert_before:
        assert text.count(insert_before) == 1
        text = text.replace(insert_before, insert + insert_before)
    assert not (HERE / dst).exists(), dst
    compile(text, dst, "exec")
    with open(HERE / dst, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    print(dst)


derive("test_fix1_worker_wsl_v1.py", "test_fix2_worker_wsl_v1.py", [
    ('"""CPU tests for the deployment-review-1 fixes on the real run v11 worker and prefix v2 (synthetic data).',
     '"""(fix2: run v12, prefix v3, artifacts v3; adds re-review B3 consistency and parent-acceptance cases.)\n'
     'CPU tests for the deployment fixes on the real run v12 worker and prefix v3 (synthetic data).'),
    ("/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_fix1_worker_wsl_v1.py [REPORT.json]",
     "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_fix2_worker_wsl_v1.py [REPORT.json]"),
    ("import formal_prefix_artifacts_v2 as prefix", "import formal_prefix_artifacts_v3 as prefix"),
    ("import formal_training_boundary_v11 as boundary", "import formal_training_boundary_v12 as boundary"),
    ("import formal_training_run_v11 as run", "import formal_training_run_v12 as run"),
    ("import stabilization_artifacts_v2 as art", "import stabilization_artifacts_v3 as art"),
    ("        self.assertEqual(prefix.storage_cap(46137344), art.prefix_storage_bytes(46137344), 110100480)\n",
     "        self.assertEqual(prefix.storage_cap(46137344), art.prefix_storage_bytes(46137344))\n"
     "        self.assertEqual(prefix.storage_cap(46137344), 110100480)\n"),
    ('''    scope, data = scope_for(output, head, output_bytes)
    FAIL_AT["call"] = fail_call''', '''    scope, data = scope_for(output, head, output_bytes)
    LAST["scope"] = scope
    FAIL_AT["call"] = fail_call'''),
    ('        self.assertIn("formal_training_run_v11.py", boundary.TRAINING_FILES)\n'
     '        self.assertIn("formal_prefix_artifacts_v2.py", boundary.TRAINING_FILES)\n'
     '        REPORT["boundary_v11"] = True',
     '        self.assertIn("formal_training_run_v12.py", boundary.TRAINING_FILES)\n'
     '        self.assertIn("formal_prefix_artifacts_v3.py", boundary.TRAINING_FILES)\n'
     '        REPORT["boundary_v12"] = True'),
], insert_before='if __name__ == "__main__":', insert=(HERE / "fix2_new_tests_v1.py.txt").read_text(encoding="utf-8"))

derive("test_worker_to_acceptance_wsl_v2.py", "test_worker_to_acceptance_wsl_v3.py", [
    ('"""(v2: run v11 worker, stabilization_artifacts_v2.)', '"""(v3: run v12 worker, stabilization_artifacts_v3.)'),
    ("import test_fix1_worker_wsl_v1 as worker  # noqa: E402  (run v11 harness, CPU threads)\n"
     "import stabilization_artifacts_v2 as art  # noqa: E402\n",
     "import test_fix2_worker_wsl_v1 as worker  # noqa: E402  (run v12 harness, CPU threads)\n"
     "import stabilization_artifacts_v3 as art  # noqa: E402\n"),
])
derive("test_remote_failure_evidence_wsl_v2.py", "test_remote_failure_evidence_wsl_v3.py", [
    ('"""(v2: remote v11, artifacts v2.) Linux test of remote v11', '"""(v3: remote v12, artifacts v3.) Linux test of remote v12'),
    ("import a4_detached_remote_v11 as remote", "import a4_detached_remote_v12 as remote"),
    ("import stabilization_artifacts_v2 as art", "import stabilization_artifacts_v3 as art"),
])
derive("test_stabilized_chain_v2.py", "test_stabilized_chain_v3.py", [
    ('"""(v2: chain v17, artifacts v2, drafts V2, review-1 failure schema.)',
     '"""(v3: chain v18, artifacts v3, drafts V3, re-review failure consistency.)'),
    ("import a4_action_common_v17 as c", "import a4_action_common_v18 as c"),
    ("import a4_action_gate_v17 as gate", "import a4_action_gate_v18 as gate"),
    ("import a4_action_runner_v17 as runner", "import a4_action_runner_v18 as runner"),
    ("import a4_detached_remote_v11 as remote", "import a4_detached_remote_v12 as remote"),
    ("import a4_detached_supervisor_v10 as sup", "import a4_detached_supervisor_v11 as sup"),
    ("import stabilization_artifacts_v2 as art", "import stabilization_artifacts_v3 as art"),
    ("from prepare_stabilized_deploy_v2 import OUT, pin, save", "from prepare_stabilized_deploy_v3 import OUT, pin, save"),
    ('for name in (b"a4_detached_supervisor_v10.py", b"a4_detached_supervisor_scan_v1.py",\n'
     '                                 b"stabilization_artifacts_v2.py", b"a4_detached_remote_v11.py"):',
     'for name in (b"a4_detached_supervisor_v11.py", b"a4_detached_supervisor_scan_v1.py",\n'
     '                                 b"stabilization_artifacts_v3.py", b"a4_detached_remote_v12.py"):'),
    ('str(OUT / "bundle/a4_remote_stage_v13.py")', 'str(OUT / "bundle/a4_remote_stage_v14.py")'),
    ('''              "ordinary_clip_count": 3, "accounting": {}, "training_seconds": 1.0, "job_seconds": 2.0,''',
     '''              "ordinary_clip_count": 3, "training_seconds": 1.0, "job_seconds": 2.0,
              "accounting": {"fixed_batch_forward_backward_flops": 1000, "fixed_batch_size": 32,
                             "total_parameters": 180, "trainable_parameters": 180, "method": "m",
                             "inference_flops": "n"},'''),
])
