"""Derive the v2 copies of three tests for the deployment-review-1 modules (asserted replacements)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def derive(src, dst, reps):
    text = (HERE / src).read_text(encoding="utf-8")
    for old, new in reps:
        assert text.count(old) == 1, (src, old[:80], text.count(old))
        text = text.replace(old, new)
    assert not (HERE / dst).exists(), dst
    with open(HERE / dst, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    compile(text, dst, "exec")
    print(dst)


start = (HERE / "test_worker_to_acceptance_wsl_v1.py").read_text(encoding="utf-8")
old_run = start[start.index("def run(output, head, fail_at=None):"):start.index("class WorkerToAcceptance")]
derive("test_worker_to_acceptance_wsl_v1.py", "test_worker_to_acceptance_wsl_v2.py", [
    ('"""Real run v10 worker outputs checked by',
     '"""(v2: run v11 worker, stabilization_artifacts_v2.) Real run worker outputs checked by'),
    ("import test_worker_layer_wsl_v1 as worker  # noqa: E402  (sets the training paths, CPU threads)\n"
     "import stabilization_artifacts_v1 as art  # noqa: E402\n",
     "import test_fix1_worker_wsl_v1 as worker  # noqa: E402  (run v11 harness, CPU threads)\n"
     "import stabilization_artifacts_v2 as art  # noqa: E402\n"),
    (old_run, '''def run(output, head, fail_at=None):
    result, request = worker.run_worker(output, head=head, fail_call=fail_at)
    assert request["codec"] == CODEC
    return result, len(worker.CODEC_LOADS), request


'''),
    ("""                summary = art.validate_prefix_failure(curve_raw, failure_raw, request["training"], PREREG,
                                                      request["attempt_id"], request["codec"])""",
     """                summary = art.validate_prefix_failure(curve_raw, failure_raw, (output / art.LOG).read_bytes(),
                                                      request["training"], PREREG, request["attempt_id"],
                                                      request["codec"])"""),
    ("""                        art.validate_prefix_failure(*pair, request["training"], PREREG, request["attempt_id"],
                                                    request["codec"])""",
     """                        art.validate_prefix_failure(*pair, None, request["training"], PREREG,
                                                    request["attempt_id"], request["codec"])"""),
    ("""                    art.validate_prefix_failure(curve_raw, None, request["training"], PREREG, "other",
                                                request["codec"])""",
     """                    art.validate_prefix_failure(curve_raw, None, None, request["training"], PREREG, "other",
                                                request["codec"])"""),
])
derive("test_remote_failure_evidence_wsl_v1.py", "test_remote_failure_evidence_wsl_v2.py", [
    ('"""Linux test of remote v10', '"""(v2: remote v11, artifacts v2.) Linux test of remote v11'),
    ("import a4_detached_remote_v10 as remote", "import a4_detached_remote_v11 as remote"),
    ("import stabilization_artifacts_v1 as art", "import stabilization_artifacts_v2 as art"),
])
