# -*- coding: utf-8 -*-
"""Server CPU tests for trainer v7 (FORMAL_GRID_CHAIN_DESIGN_V5, C2 and the trainer part of C3; E-det timing).

Run on the laboratory server (never locally) through POST_20261110_FORMAL_CHAIN_V1/run_server_tests_v2.py, suite
`trainer7`. CPU only: CUDA_VISIBLE_DEVICES is emptied before torch loads, so the tests never take GPU memory from the
running diagnostic batch or from other users. Every test name is a key under "results" in the printed report.

The synthetic data, the bitwise comparator and the in-memory recorder are the reviewed trainer v6 test helpers.
"""
from __future__ import annotations

import os

os.environ["CUDA_VISIBLE_DEVICES"] = ""  # before torch is imported anywhere in this process

import json  # noqa: E402
import math  # noqa: E402
import struct  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import unittest  # noqa: E402
from datetime import datetime, timezone  # noqa: E402
from pathlib import Path  # noqa: E402
from unittest.mock import patch  # noqa: E402

HERE = Path(__file__).resolve().parent
V6_TESTS = HERE.parent / "POST_20261108_RAW_STAB_DIAG_V1"
sys.path[:0] = [str(HERE), str(V6_TESTS)]

import torch  # noqa: E402

import test_raw_stab_diag_wsl_v1 as base  # noqa: E402  (helpers only; its TestCases are not collected here)
import formal_native_model_v4 as native4  # noqa: E402
import formal_s6_train_v2 as legacy  # noqa: E402
import formal_s6_train_v6 as trainer6  # noqa: E402
import formal_s6_train_v7 as trainer7  # noqa: E402
from formal_data_boundary_v3 import BoundaryError  # noqa: E402

torch.set_num_threads(4)
RESULTS = {}
GRID = [1e-4, 3e-4, 1e-3]
FORMAL = {"attention": "standard", "registered_learning_rates": GRID}
NEW_KEYS = {"failure_class", "failure_kind", "failure_evidence"}
TIMING = ("training_started_at_utc", "training_finished_at_utc")
QUIET = {"diag_every": 1000, "anomaly_norm": 1e30, "anomaly_gap": 10, "snapshot_every": 1000}


def HUGE(grad):
    """Every element 1e30: finite in FP32, but the FP32 total norm overflows, so the FP64 fallback runs."""
    return torch.full_like(grad, 1e30)


def formal(updates=20, head="raw_waypoint", **extra):
    return base.data(updates, head, **dict(FORMAL, **extra))


def without(result, keys=TIMING):
    out = base.strip(result)
    for key in keys:
        out.pop(key)
    return out


def nth_loss(n, make):
    """Patch for SceneModel.loss: the n-th call (call 1 is the FLOPs measurement) returns make(self, value)."""
    original = native4.SceneModel.loss
    calls = {"n": 0}

    def loss(self, packed, target):
        calls["n"] += 1
        value = original(self, packed, target)
        return make(self, value) if calls["n"] == n else value
    return patch.object(native4.SceneModel, "loss", loss)


def first_trainable(model):
    return next((name, p) for name, p in model.named_parameters() if p.requires_grad)


def grad_hook(scale):
    """make(): on that call, the first trainable parameter's gradient is replaced by `scale(grad)` once."""
    def make(model, value):
        name, parameter = first_trainable(model)
        box = {}

        def hook(grad):
            box["handle"].remove()
            return scale(grad)
        box["handle"] = parameter.register_hook(hook)
        make.name = name
        return value
    return make


def run(module, args, *, expect=None, **kwargs):
    """Run train_s6; returns (exception or None, failure reports, result or None)."""
    reports = []
    try:
        _, result = module.train_s6(*args, on_failure=reports.append, **kwargs)
        return None, reports, result
    except BaseException as exc:  # noqa: BLE001 - the test inspects every failure type
        if expect is not None and not isinstance(exc, expect):
            raise
        return exc, reports, None


class ResolveV7(unittest.TestCase):
    def test_request_resolution_table(self):
        diag = {"diagnostic_observation": True}
        cases = [
            ("formal_standard", FORMAL, (3e-4, "standard", None)),
            ("formal_qk_rms", dict(FORMAL, attention="qk_rms"), (3e-4, "qk_rms", None)),
            ("formal_L_grid_low_end", {"attention": "standard", "learning_rate": 1e-5,
                                       "registered_learning_rates": [1e-5, 3e-5, 1e-4]}, (1e-5, "standard", None)),
            ("formal_joint_L_branch", {"attention": "standard", "learning_rate": 1e-4, "head": "joint_original",
                                       "registered_learning_rates": [1e-4]}, (1e-4, "standard", None)),
            ("formal_missing_attention", {"registered_learning_rates": GRID}, None),
            ("formal_unknown_attention", dict(FORMAL, attention="flash"), None),
            ("formal_missing_registered", {"attention": "standard"}, None),
            ("formal_empty_registered", dict(FORMAL, registered_learning_rates=[]), None),
            ("formal_registered_outside_universe", dict(FORMAL, registered_learning_rates=[2e-4, 3e-4]), None),
            ("formal_registered_duplicate", dict(FORMAL, registered_learning_rates=[3e-4, 3e-4]), None),
            ("formal_registered_not_a_list", dict(FORMAL, registered_learning_rates=(3e-4,)), None),
            ("formal_registered_int_member", dict(FORMAL, registered_learning_rates=[1, 3e-4]), None),
            ("formal_lr_not_registered", dict(FORMAL, learning_rate=1e-5), None),
            ("formal_lr_string", dict(FORMAL, learning_rate="3e-4"), None),
            ("formal_unknown_head", dict(FORMAL, head="joint"), None),
            ("formal_claims_diagnostic_observation", dict(FORMAL, diagnostic_observation=True), None),
            ("diag_B_as_v6", dict(diag, diagnostic_variant="B"), (3e-4, "standard", "B")),
            ("diag_Q_attention_named", dict(diag, diagnostic_variant="Q", attention="qk_rms"), (3e-4, "qk_rms", "Q")),
            ("diag_Q_attention_conflict", dict(diag, diagnostic_variant="Q", attention="standard"), None),
            ("diag_L_with_registered", dict(diag, diagnostic_variant="L", learning_rate=1e-4,
                                            registered_learning_rates=[1e-4]), None),
            ("diag_without_observation", {"diagnostic_variant": "B"}, None),
            ("diag_lr_mismatch", dict(diag, diagnostic_variant="L"), None),
            ("diag_joint_head", dict(diag, diagnostic_variant="B", head="joint_original"), None),
        ]
        table = {}
        for label, extra, expected in cases:
            spec = {"seed": 1001, "head": "raw_waypoint", "learning_rate": 3e-4, "updates": 20, "q": "full",
                    "shared_resource_timing": False, **extra}
            if expected is None:
                with self.assertRaises(BoundaryError, msg=label):
                    trainer7.resolve_request(spec)
                table[label] = "REFUSED"
            else:
                self.assertEqual(trainer7.resolve_request(spec), expected, label)
                table[label] = list(expected)
        # a refused request ends before any work and before any failure record
        for extra in ({"registered_learning_rates": GRID}, dict(FORMAL, learning_rate=1e-5)):
            reports = []
            with patch.object(trainer7, "build", side_effect=AssertionError("build must not run")):
                with self.assertRaises(BoundaryError):
                    trainer7.train_s6(*base.data(**extra), on_failure=reports.append)
            self.assertEqual(reports, [])
        RESULTS["request_resolution_table"] = table


class BitwiseV7(unittest.TestCase):
    def test_formal_standard_equals_v6_without_variant(self):
        started = time.monotonic()
        state6, result6 = trainer6.train_s6(*base.data())
        state7, result7 = trainer7.train_s6(*formal())
        base.bits(self, state6, state7)
        base.bits(self, base.strip(result6), without(result7))
        m6, m7 = base.MemoryRecorder(), base.MemoryRecorder()
        kw = {"diag_every": 3, "anomaly_norm": 0.0, "anomaly_gap": 2, "snapshot_every": 10}
        state6r, result6r = trainer6.train_s6(*base.data(), recorder=m6, **kw)
        state7r, result7r = trainer7.train_s6(*formal(), recorder=m7, **kw)
        base.bits(self, state6r, state7r)
        base.bits(self, base.strip(result6r), without(result7r))
        self.assertEqual((m6.steps, m6.diagnostics), (m7.steps, m7.diagnostics))
        self.assertEqual(sorted(m6.snapshots), sorted(m7.snapshots))
        for kind in m6.snapshots:
            self.assertEqual(len(m6.snapshots[kind]), len(m7.snapshots[kind]))
            for a, b in zip(m6.snapshots[kind], m7.snapshots[kind]):
                for key in ("model", "optimizer", "sampler", "completed_updates", "variant", "kind", "state_position"):
                    base.bits(self, a[key], b[key], kind + "." + key)
                base.bits(self, a["rng"]["cpu"], b["rng"]["cpu"], kind + ".rng.cpu")
        RESULTS["formal_standard_bitwise_equals_v6_no_variant"] = {
            "updates": 20, "diagnostic_rows": len(m7.diagnostics), "rolling_snapshots": len(m7.snapshots["rolling"]),
            "seconds": round(time.monotonic() - started, 1)}

    def test_formal_qk_rms_equals_v6_diagnostic_Q(self):
        """Explicit attention takes effect: a formal qk_rms request trains exactly like v6's Q variant."""
        m6, m7 = base.MemoryRecorder(), base.MemoryRecorder()
        state6, result6 = trainer6.train_s6(*base.data(diagnostic_variant="Q", diagnostic_observation=True),
                                            recorder=m6, **QUIET)
        state7, result7 = trainer7.train_s6(*formal(attention="qk_rms"), recorder=m7, **QUIET)
        base.bits(self, state6, state7)
        a, b = base.strip(result6), without(result7)
        self.assertEqual((a.pop("diagnostic_variant"), b.pop("diagnostic_variant")), ("Q", None))
        self.assertEqual((a.pop("diagnostic_observation"), b.pop("diagnostic_observation")), (True, False))
        base.bits(self, a, b)
        self.assertEqual(m6.steps, m7.steps)
        self.assertEqual([dict(r, variant=None) if "variant" in r else r for r in m6.diagnostics], m7.diagnostics)
        state_std, _ = trainer7.train_s6(*formal())
        differs = any(not torch.equal(state7[k], state_std[k]) for k in state7)
        self.assertTrue(differs)
        RESULTS["formal_qk_rms_equals_v6_Q_and_differs_from_standard"] = {
            "attention": result7["attention"], "differs_from_standard": differs}

    def test_diagnostic_variant_L_equals_v6(self):
        spec = {"diagnostic_variant": "L", "diagnostic_observation": True, "learning_rate": 1e-4}
        m6, m7 = base.MemoryRecorder(), base.MemoryRecorder()
        state6, result6 = trainer6.train_s6(*base.data(**spec), recorder=m6, **QUIET)
        state7, result7 = trainer7.train_s6(*base.data(**spec), recorder=m7, **QUIET)
        base.bits(self, state6, state7)
        base.bits(self, base.strip(result6), without(result7))
        self.assertEqual((m6.steps, m6.diagnostics), (m7.steps, m7.diagnostics))
        RESULTS["diagnostic_variant_L_bitwise_equals_v6"] = True

    def test_rescale_path_equals_v6(self):
        """A finite gradient so large that the FP32 total norm overflows takes v6's FP64 fallback, unchanged."""
        logs = {}
        for name, module, args in (("v6", trainer6, base.data()), ("v7", trainer7, formal())):
            events = []
            with nth_loss(3, grad_hook(HUGE)):
                _, result = module.train_s6(*args, record_rescaled=events.append)
            logs[name] = (events, result)
        base.bits(self, logs["v6"][0], logs["v7"][0])
        base.bits(self, base.strip(logs["v6"][1]), without(logs["v7"][1]))
        self.assertEqual([e["update"] for e in logs["v7"][0]], [2])
        RESULTS["fp64_rescale_path_bitwise_equals_v6"] = logs["v7"][0][0]["total_gradient_norm_fp64"]


class FailureClassesV7(unittest.TestCase):
    def check_report(self, report, cls, kind, phase):
        self.assertEqual((report["failure_class"], report["failure_kind"], report["phase"]), (cls, kind, phase))
        self.assertLessEqual({"update", "phase", "check", "tensors"}, set(report["failure_evidence"]))
        json.dumps(report["failure_evidence"], allow_nan=False)
        self.assertFalse(set(TIMING) & set(report))

    def test_key_set_is_v6_plus_three_and_messages_kept(self):
        def nan_loss(model, value):
            return value * float("nan")
        out = {}
        for name, module, args in (("v6", trainer6, base.data()), ("v7", trainer7, formal())):
            with nth_loss(4, nan_loss):
                out[name] = run(module, args)
        (e6, r6, _), (e7, r7, _) = out["v6"], out["v7"]
        self.assertEqual(set(r7[0]), set(r6[0]) | NEW_KEYS)
        self.assertEqual(str(e6), str(e7))
        self.assertIsInstance(e7, trainer7.NumericFailure)
        self.assertIsInstance(e7, BoundaryError)
        for key in set(r6[0]) - {"job_seconds", "training_seconds"}:
            self.assertEqual(r6[0][key], r7[0][key], key)
        self.check_report(r7[0], "NUMERIC", "nonfinite_loss", "training")
        self.assertEqual(r7[0]["failure_evidence"]["update"], 3)
        RESULTS["failure_key_set_v6_plus_three_and_same_values"] = sorted(NEW_KEYS)

    def test_numeric_kinds(self):
        table = {}
        # 1. loss
        with nth_loss(4, lambda m, v: v * float("nan")):
            exc, reports, _ = run(trainer7, formal())
        self.check_report(reports[0], "NUMERIC", "nonfinite_loss", "training")
        self.assertEqual(reports[0]["failure_evidence"]["phase"], "forward")
        table["nonfinite_loss"] = reports[0]["failure_evidence"]
        # 2. gradient element, by parameter name and count (message as in v6)
        make = grad_hook(lambda g: torch.full_like(g, float("nan")))
        with nth_loss(5, make):
            exc, reports, _ = run(trainer7, formal())
        evidence = reports[0]["failure_evidence"]
        self.check_report(reports[0], "NUMERIC", "nonfinite_gradient_element", "training")
        self.assertEqual(str(exc), "nonfinite S6 gradient element at update 4")
        self.assertEqual([row["name"] for row in evidence["tensors"]], [make.name])
        self.assertEqual(evidence["tensors"][0]["nan"], evidence["tensors"][0]["numel"])
        table["nonfinite_gradient_element"] = {"update": evidence["update"], "tensor": make.name}
        # 3. FP64 total norm (finite elements cannot produce it, so the FP64 norm list is injected)
        real = trainer7.fp64_norms

        def inf_norms(grads):
            norms = real(grads)
            norms[1] = torch.tensor(float("inf"), dtype=torch.float64)
            return norms
        with nth_loss(3, grad_hook(HUGE)), patch.object(trainer7, "fp64_norms", inf_norms):
            exc, reports, _ = run(trainer7, formal())
        evidence = reports[0]["failure_evidence"]
        self.check_report(reports[0], "NUMERIC", "nonfinite_total_norm_fp64", "training")
        self.assertEqual((evidence["update"], evidence["total_norm_fp64"], len(evidence["tensors"])), (2, "inf", 1))
        table["nonfinite_total_norm_fp64"] = evidence
        # 4. parameter after the optimizer step, by name
        real_build = trainer7.build

        def build(*a, **k):
            model, optimizer, scheduler = real_build(*a, **k)
            name, parameter = first_trainable(model)
            count = {"n": 0}

            def post(*_):
                count["n"] += 1
                if count["n"] == 6:
                    with torch.no_grad():
                        parameter.view(-1)[0] = float("inf")
            optimizer.register_step_post_hook(post)
            build.name = name
            return model, optimizer, scheduler
        with patch.object(trainer7, "build", build):
            exc, reports, _ = run(trainer7, formal())
        evidence = reports[0]["failure_evidence"]
        self.check_report(reports[0], "NUMERIC", "nonfinite_parameter_or_optimizer_state", "training")
        self.assertEqual((evidence["update"], evidence["phase"], evidence["tensors"][0]["name"]),
                         (6, "after_update", build.name))
        self.assertTrue(str(exc).startswith("nonfinite parameter or AdamW state after update 6"))
        table["nonfinite_parameter_or_optimizer_state"] = {"update": 6, "tensor": build.name}
        RESULTS["numeric_kinds_loss_gradient_fp64_parameter"] = table

    def test_v0_prediction_kind_at_validation_and_step0(self):
        original = native4.SceneModel.predict

        def nan_eval(times):
            calls = {"n": 0}

            def predict(self, packed):
                prediction, latent = original(self, packed)
                if not self.training:
                    calls["n"] += 1
                    if calls["n"] == times:
                        prediction = prediction.clone()
                        prediction[0, 3, 1] = float("nan")
                return prediction, latent
            return patch.object(native4.SceneModel, "predict", predict)
        # scheduled validation at update 1 (U/20 = 1), no recorder: one of six records non-finite
        with nan_eval(1):
            exc, reports, _ = run(trainer7, formal())
        evidence = reports[0]["failure_evidence"]
        self.check_report(reports[0], "NUMERIC", "nonfinite_v0_prediction", "training")
        self.assertEqual({k: evidence[k] for k in ("update", "phase", "nonfinite_records", "records", "ade_finite")},
                         {"update": 1, "phase": "validation", "nonfinite_records": 1, "records": 6,
                          "ade_finite": False})
        self.assertEqual(reports[0]["last_completed_update"], 1)
        # step-0 evaluation with a recorder: no step-0 row, update 0, nothing trained
        memory = base.MemoryRecorder()
        with nan_eval(1):
            exc, reports, _ = run(trainer7, formal(), recorder=memory, **QUIET)
        self.check_report(reports[0], "NUMERIC", "nonfinite_v0_prediction", "step0_evaluation")
        self.assertEqual((reports[0]["failure_evidence"]["update"], reports[0]["last_completed_update"],
                          reports[0]["step0_V0_ADE"]), (0, 0, None))
        self.assertEqual([row["kind"] for row in memory.diagnostics], ["failure"])
        self.assertEqual(memory.steps, [])
        self.assertEqual(memory.diagnostics[0]["failure_kind"], "nonfinite_v0_prediction")
        RESULTS["v0_prediction_kind_validation_and_step0"] = evidence

    def test_other_kinds(self):
        table = {}

        def checked(kind, phase, exc, reports, original=None):
            self.check_report(reports[0], "OTHER", kind, phase)
            if original is not None:
                self.assertIs(exc, original)
            table[kind] = reports[0]["failure_evidence"]

        # time or authorization limit: whatever the caller's check raises, and the budget messages from callbacks
        args = formal()
        calls = {"n": 0}
        limit = RuntimeError("deadline")

        def check():
            calls["n"] += 1
            if calls["n"] == 12:
                raise limit
        args[9] = check
        exc, reports, _ = run(trainer7, args)
        checked("time_or_authorization_limit", "training", exc, reports, limit)

        def late_validation(summary, state):
            if summary["validations"][-1]["update"] == 3:
                raise BoundaryError("training authorization expired")
        exc, reports, _ = run(trainer7, formal(), on_validation=late_validation)
        checked("time_or_authorization_limit", "training", exc, reports)
        self.assertEqual(reports[0]["failure_evidence"]["phase"], "validation")
        # interrupted, out of memory (GPU and host), I/O
        for kind, error in (("interrupted", KeyboardInterrupt()),
                            ("gpu_out_of_memory", torch.cuda.OutOfMemoryError("CUDA out of memory. Tried 2 GiB")),
                            ("host_out_of_memory", MemoryError())):
            def make(model, value, error=error):
                raise error
            with nth_loss(3, make):
                exc, reports, _ = run(trainer7, formal())
            checked(kind, "training", exc, reports, error)

        class BrokenDisk(base.MemoryRecorder):
            def step(self, row):
                if row["update"] == 2:
                    raise OSError(28, "No space left on device")
                super().step(row)
        exc, reports, _ = run(trainer7, formal(), recorder=BrokenDisk(), **QUIET)
        checked("io_error", "training", exc, reports)
        # invalid FP32 total norm with finite elements
        real_norm = torch.nn.utils.get_total_norm
        norms = {"n": 0}

        def nan_norm(grads, *a, **k):
            norms["n"] += 1
            value = real_norm(grads, *a, **k)
            return torch.full_like(value, float("nan")) if norms["n"] == 3 else value
        with patch.object(torch.nn.utils, "get_total_norm", nan_norm):
            exc, reports, _ = run(trainer7, formal())
        checked("invalid_total_norm", "training", exc, reports)
        self.assertEqual(str(exc), "invalid S6 total gradient norm at update 3")
        # other BoundaryError (e.g. the prefix allowance), and any other exception
        def full_prefix(summary, state):
            raise BoundaryError("prefix storage allowance exceeded")
        exc, reports, _ = run(trainer7, formal(), on_validation=full_prefix)
        checked("configuration_or_contract", "training", exc, reports)
        boom = ValueError("synthetic")

        def raise_boom(model, value):
            raise boom
        with nth_loss(1, raise_boom):  # call 1 is the FLOPs measurement
            exc, reports, _ = run(trainer7, formal())
        checked("other_exception", "flops_measurement", exc, reports, boom)
        self.assertIsNone(reports[0]["failure_evidence"]["update"])
        RESULTS["other_kinds"] = {kind: {"update": ev["update"], "phase": ev["phase"], "check": ev["check"]}
                                  for kind, ev in table.items()}

    def test_classification_failure_never_masks(self):
        with nth_loss(3, lambda m, v: v * float("nan")), \
                patch.object(trainer7, "classify", side_effect=RuntimeError("classifier bug")):
            exc, reports, _ = run(trainer7, formal())
        self.assertEqual(str(exc), "nonfinite S6 loss")
        self.assertEqual((reports[0]["failure_class"], reports[0]["failure_kind"]), ("OTHER", "other_exception"))
        self.assertTrue(reports[0]["failure_evidence"]["check"].startswith("classification_failed"))
        RESULTS["classification_failure_reported_as_other_and_original_raised"] = True


class EvaluateAndTimingV7(unittest.TestCase):
    def test_evaluate_equals_v2_and_counts_nonfinite(self):
        args = formal()
        ns, config, d0, d0_t, v0, v0_t, spec, codec, device, check = args
        model, _, _ = trainer7.build(ns, config, spec, codec, device)
        a = legacy.evaluate(model, v0, v0_t, device, check)
        b = trainer7.evaluate(model, v0, v0_t, device, check, 0, "step0_evaluation")
        self.assertEqual(struct.pack("!d", a), struct.pack("!d", b))
        huge = v0_t.clone()
        huge[2] = 3e38  # finite truth, finite prediction, the ADE sum overflows
        with self.assertRaises(trainer7.NumericFailure) as caught:
            trainer7.evaluate(model, v0, huge, device, check, 7, "validation")
        self.assertEqual({k: caught.exception.evidence[k] for k in ("update", "nonfinite_records", "ade_finite")},
                         {"update": 7, "nonfinite_records": 0, "ade_finite": False})
        self.assertEqual(caught.exception.kind, "nonfinite_v0_prediction")
        RESULTS["evaluate_bitwise_v2_and_ade_overflow_kind"] = a

    def test_training_timestamps(self):
        stamps, durations = {}, {}
        real = trainer7.evaluate

        def spy(*a, **k):
            value = real(*a, **k)
            if a[6] == "step0_evaluation":
                stamps["step0_done"] = datetime.now(timezone.utc)
            return value
        for label, kwargs in (("recorder", dict(QUIET, recorder=base.MemoryRecorder())), ("plain", {})):
            stamps.clear()
            before = datetime.now(timezone.utc)
            with patch.object(trainer7, "evaluate", spy):
                _, result = trainer7.train_s6(*formal(), **kwargs)
            after = datetime.now(timezone.utc)
            started = datetime.fromisoformat(result["training_started_at_utc"])
            finished = datetime.fromisoformat(result["training_finished_at_utc"])
            self.assertEqual((started.utcoffset().total_seconds(), finished.utcoffset().total_seconds()), (0, 0))
            self.assertTrue(before <= started <= finished <= after)
            self.assertLessEqual((finished - started).total_seconds(), result["training_seconds"] + 0.5)
            self.assertEqual("step0_done" in stamps, label == "recorder")
            if "step0_done" in stamps:
                self.assertLessEqual(stamps["step0_done"], started)
            durations[label] = (finished - started).total_seconds()
        RESULTS["training_timestamps_bracket_the_loop"] = durations


def main():
    """Shared by this file and the split suites (test_trainer7_bitwise_v1 / test_trainer7_fail_v1), which import the
    test classes they run into their own `__main__`."""
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL",
              "tests_run": program.result.testsRun, "failures": len(program.result.failures),
              "errors": len(program.result.errors), "skipped": [str(t) for t, _ in program.result.skipped],
              "cuda_visible": torch.cuda.is_available(), "python": sys.version.split()[0], "torch": torch.__version__,
              "results": RESULTS}
    text = json.dumps(report, indent=1, sort_keys=True, default=str)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()
