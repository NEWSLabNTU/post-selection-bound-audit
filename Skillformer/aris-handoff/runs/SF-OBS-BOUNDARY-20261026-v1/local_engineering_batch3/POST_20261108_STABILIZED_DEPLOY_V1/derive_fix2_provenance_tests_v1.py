"""Add failure-provenance cases to the fix2-derived tests (in place, asserted single matches)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def edit(name, reps):
    path = HERE / name
    text = path.read_text(encoding="utf-8")
    for old, new in reps:
        assert text.count(old) == 1, (name, old[:80], text.count(old))
        text = text.replace(old, new)
    compile(text, name, "exec")
    with open(path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    print(name)


edit("test_remote_failure_evidence_wsl_v3.py", [
    ('''def make_root(folder, *, log=100_000, record=50_000, curve=5_000):
    root = Path(folder) / "a4_test_task"
    (root / "training" / "prefix").mkdir(parents=True)
    for name, size in ((art.LOG_PATH, log), (art.FAILURE_PATH, record), (art.CURVE_PATH, curve)):''',
     '''def make_root(folder, *, log=100_000, record=50_000, curve=5_000, provenance=None):
    root = Path(folder) / "a4_test_task"
    (root / "training" / "prefix").mkdir(parents=True)
    for name, size in ((art.LOG_PATH, log), (art.FAILURE_PATH, record), (art.CURVE_PATH, curve),
                       (art.PROVENANCE_PATH, provenance)):'''),
    ('''    def test_symlinked_curve_not_followed_others_kept(self):''',
     '''    def test_provenance_collected_and_dropped_after_log(self):
        with tempfile.TemporaryDirectory() as folder:
            root = make_root(folder, provenance=80_000)
            _, full, full_size = run(root, 64 << 20)
            self.assertEqual(set(full["evidence"]) - {"stdout.bin"},
                             {art.LOG_PATH, art.CURVE_PATH, art.FAILURE_PATH, art.PROVENANCE_PATH})

            def without(*names):
                value = json.loads(json.dumps(full))
                for name in names:
                    del value["evidence"][name]
                return len(remote.canonical(value))

            _, value, _ = run(root, without(art.LOG_PATH) - 20)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"}, {art.CURVE_PATH, art.FAILURE_PATH})
            _, value, _ = run(root, full_size - 20)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"},
                             {art.CURVE_PATH, art.FAILURE_PATH, art.PROVENANCE_PATH})
            REPORT["provenance_drop_order"] = ["log", "provenance", "failure_record", "curve"]

    def test_symlinked_curve_not_followed_others_kept(self):'''),
])

edit("test_fix2_worker_wsl_v1.py", [
    ('''    def test_receipt_counted_by_worker(self):''',
     '''    def test_failure_provenance_validates(self):
        with tempfile.TemporaryDirectory() as folder:
            output, result, request, scope = self.candidate(folder)
            raw = (output / "provenance.json").read_bytes()
            spec, attempt = request["training"], request["attempt_id"]
            ok = art.validate_failure_provenance(raw, spec, "fixture-prereg", attempt)
            self.assertEqual(ok["actual_updates"], 40)
            value = json.loads(raw)
            refused = []
            for label, edit in (("other_attempt", lambda v: v.__setitem__("attempt_id", "other")),
                                ("other_prereg", lambda v: v["input_control_sha256"].__setitem__("preregistration", "x")),
                                ("losses_truncated", lambda v: v["result"]["losses"].pop()),
                                ("accounting_unfinished", lambda v: v["result"]["accounting"].pop("actual_updates")),
                                ("events_count", lambda v: v["result"].__setitem__("gradient_norm_rescaled_count", 5))):
                changed = copy.deepcopy(value)
                edit(changed)
                with self.assertRaises((ValueError, KeyError, TypeError), msg=label):
                    art.validate_failure_provenance(art.canonical(changed), spec, "fixture-prereg", attempt)
                refused.append(label)
            with self.assertRaises(ValueError):
                art.validate_failure_provenance(raw + b" ", spec, "fixture-prereg", attempt)  # noncanonical
            REPORT["failure_provenance"] = {"accepted": ok, "refused": refused + ["noncanonical"]}

    def test_receipt_counted_by_worker(self):'''),
])

edit("test_stabilized_chain_v3.py", [
    ('''def failed(case, policy, launch_case, *, curve=None, record=None, log=EVENT_BYTES + b'{"partial":'):''',
     '''def failure_provenance(launch_case, *, attempt=None):
    """A finished worker's provenance (complete histories) as returned on a later failure."""
    _, files, _ = completion_fixture(launch_case)
    value = json.loads(files["provenance.json"])
    value["result"]["losses"] = [{"update": step, "loss": 1.0, "learning_rate_used": 3e-4, "beta1_used": 0.9}
                                 for step in range(1, 19201)]
    value["result"]["accounting"] = {"fixed_batch_forward_backward_flops": 1000, "fixed_batch_size": 32,
                                     "total_parameters": 180, "trainable_parameters": 180, "method": "m",
                                     "inference_flops": "n", "actual_updates": 19200,
                                     "training_flops_proxy": 1000 * 19200}
    if attempt:
        value["attempt_id"] = attempt
    return canonical(value)


def failed(case, policy, launch_case, *, curve=None, record=None, log=EVENT_BYTES + b'{"partial":',
           provenance=None):'''),
    ('''    for name, raw in ((art.LOG_PATH, log), (art.CURVE_PATH, curve), (art.FAILURE_PATH, record)):''',
     '''    for name, raw in ((art.LOG_PATH, log), (art.CURVE_PATH, curve), (art.FAILURE_PATH, record),
                      (art.PROVENANCE_PATH, provenance)):'''),
    ('''        results["failure_readback"] = prefix_cases''',
     '''        for label, attempt, status in (("prov_ok", None, "FAILURE_PROVENANCE_EVIDENCE"),
                                       ("prov_bad", "other_attempt", "FAILURE_PROVENANCE_EVIDENCE_INVALID")):
            case = Case(work / label[-2:], raw_task.policy.read_bytes(), raw_readback)
            case.open_local()
            prov = failure_provenance(raw_task, attempt=attempt)
            row, _ = case.exercise(lambda cs, p, g=prov: failed(cs, p, raw_task, log=None, provenance=g))
            result = row["readback_result"]
            assert result["outcome"] == "WATCHDOG_KILLED"
            assert result["prefix_evidence"]["failure_provenance"]["status"] == status, result["prefix_evidence"]
            assert case.action("reconcile") == 0
            prefix_cases[label] = status
        results["failure_readback"] = prefix_cases'''),
])
