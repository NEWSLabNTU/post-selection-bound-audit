# -*- coding: utf-8 -*-
"""Server CPU tests for trainer v8 (package 1 round 2: Codex P1 round 1 findings 6 and 7; NUMERIC-FIRST, shared
failure kinds). Successor of test_trainer7_v1.py: every v7 case is ported, and the v7 expectation at
test_trainer7_v1.py:418-425 (OTHER/other_exception when classify raises after a NaN loss) is replaced by the
latch-first expectation (NUMERIC from the latch, with classification_error).

Run on server 241 (never locally) through the package-1 round-2 uploader, suites `trainer8` (all), `trainer8b`
(test_trainer8_bitwise_v1) and `trainer8f` (test_trainer8_fail_v1). CPU only: CUDA_VISIBLE_DEVICES is emptied before
torch loads. Every test name is a key under "results" in the printed report.

The synthetic data, the bitwise comparator and the in-memory recorder are the reviewed trainer v6 test helpers.
Trainer v7 is imported only as the bitwise reference and as the control that still shows the masking.
"""
from __future__ import annotations

import os

os.environ["CUDA_VISIBLE_DEVICES"] = ""  # before torch is imported anywhere in this process

import ast  # noqa: E402
import gc  # noqa: E402
import importlib.util  # noqa: E402
import json  # noqa: E402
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
import failure_kind_v1 as fk  # noqa: E402
import formal_native_model_v4 as native4  # noqa: E402
import formal_s6_train_v2 as legacy  # noqa: E402
import formal_s6_train_v6 as trainer6  # noqa: E402
import formal_s6_train_v7 as trainer7  # noqa: E402
import formal_s6_train_v8 as trainer8  # noqa: E402
from formal_data_boundary_v3 import BoundaryError  # noqa: E402

torch.set_num_threads(4)
RESULTS = {}
GRID = [1e-4, 3e-4, 1e-3]
FORMAL = {"attention": "standard", "registered_learning_rates": GRID}
NEW_KEYS = {"failure_class", "failure_kind", "failure_evidence"}
TIMING = ("training_started_at_utc", "training_finished_at_utc")
QUIET = {"diag_every": 1000, "anomaly_norm": 1e30, "anomaly_gap": 10, "snapshot_every": 1000}
BUDGET = "training time budget exceeded"
EXPIRED = "training authorization expired"
BIG = 70  # V0 records for the multi-batch cases: batches start at 0, 32 and 64 (the last one has 6 records)


def HUGE(grad):
    """Every element 1e30: finite in FP32, but the FP32 total norm overflows, so the FP64 fallback runs."""
    return torch.full_like(grad, 1e30)


def formal(updates=20, head="raw_waypoint", **extra):
    return base.data(updates, head, **dict(FORMAL, **extra))


def big(updates=20, head="raw_waypoint", **extra):
    """formal() with a 70-record V0 (three evaluation batches)."""
    args = formal(updates, head, **extra)
    args[4] = base.records(BIG, 12)
    g = torch.Generator().manual_seed(14)
    args[5] = torch.randn(BIG, 30, 2, generator=g) * 10
    return args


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


def eval_predict(before=None, after=None):
    """Patch for SceneModel.predict in eval mode: before(n) runs before the n-th evaluation batch's prediction (it may
    raise); after(n, prediction) may return a replacement. Returns (patch, calls)."""
    original = native4.SceneModel.predict
    calls = {"n": 0}

    def predict(self, packed):
        if self.training:
            return original(self, packed)
        calls["n"] += 1
        if before is not None:
            before(calls["n"])
        prediction, latent = original(self, packed)
        if after is not None:
            prediction = after(calls["n"], prediction)
        return prediction, latent
    return patch.object(native4.SceneModel, "predict", predict), calls


def nan_at(call, row, flags=None):
    """after(): on evaluation call `call`, the prediction of batch-local row `row` gets a NaN coordinate."""
    def after(n, prediction):
        if n == call:
            prediction = prediction.clone()
            prediction[row, 3, 1] = float("nan")
            if flags is not None:
                flags["nan"] = True
        return prediction
    return after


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


def inf_parameter_build(module, at_step):
    """Patch for module.build: after optimizer step `at_step`, the first trainable parameter gets an inf element."""
    real_build = module.build

    def build(*a, **k):
        model, optimizer, scheduler = real_build(*a, **k)
        name, parameter = first_trainable(model)
        count = {"n": 0}

        def post(*_):
            count["n"] += 1
            if count["n"] == at_step:
                with torch.no_grad():
                    parameter.view(-1)[0] = float("inf")
        optimizer.register_step_post_hook(post)
        build.name = name
        return model, optimizer, scheduler
    return build


MEMORY_GUARD_KIB = 12 << 20  # 12 GiB RSS: 241 is shared, has no swap; a test process above this stops itself


def _rss_kib():
    with open("/proc/self/status", "rb") as stream:
        for line in stream:
            if line.startswith(b"VmRSS:"):
                return int(line.split()[1])
    return 0


def _drop_frames(exc):
    """Clear the traceback of a caught exception and of its cause/context chain. The tests keep exception objects
    (raised from shared tuples, reraised by both trainers); their tracebacks held every finished training's frames
    (model, optimizer, autograd graph) alive, and test_other_kinds was killed (SIGKILL) on 241 in t241s2c/t241s2f."""
    seen = set()
    while exc is not None and id(exc) not in seen:
        seen.add(id(exc))
        exc.__traceback__ = None
        exc = exc.__cause__ or exc.__context__


def _memory_guard():
    gc.collect()
    rss = _rss_kib()
    if rss > MEMORY_GUARD_KIB:
        raise AssertionError("test memory guard: RSS %d KiB exceeds %d KiB" % (rss, MEMORY_GUARD_KIB))


def run(module, args, *, expect=None, **kwargs):
    """Run train_s6; returns (exception or None, failure reports, result or None). Frames of a failed training are
    released and the process RSS is checked after every training (memory guard)."""
    reports = []
    try:
        _, result = module.train_s6(*args, on_failure=reports.append, **kwargs)
    except BaseException as exc:  # noqa: BLE001 - the test inspects every failure type
        if expect is not None and not isinstance(exc, expect):
            raise
        _drop_frames(exc)
        _memory_guard()
        return exc, reports, None
    _memory_guard()
    return None, reports, result


def verified(test, report):
    """The shared function reproduces the recorded class and kind from the record's own evidence."""
    test.assertEqual(fk.verify_kind(report["failure_class"], report["failure_kind"], report["error"],
                                    report["failure_evidence"]), report["failure_class"])


def numeric_keys(kind, extra=()):
    return set(fk.NUMERIC_BASE_KEYS | fk.NUMERIC_KIND_KEYS[kind]) | set(extra)


class ResolveV8(unittest.TestCase):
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
                    trainer8.resolve_request(spec)
                table[label] = "REFUSED"
            else:
                self.assertEqual(trainer8.resolve_request(spec), expected, label)
                self.assertEqual(trainer8.resolve_request(spec), trainer7.resolve_request(spec), label)
                table[label] = list(expected)
        # a refused request ends before any work and before any failure record
        for extra in ({"registered_learning_rates": GRID}, dict(FORMAL, learning_rate=1e-5)):
            reports = []
            with patch.object(trainer8, "build", side_effect=AssertionError("build must not run")):
                with self.assertRaises(BoundaryError):
                    trainer8.train_s6(*base.data(**extra), on_failure=reports.append)
            self.assertEqual(reports, [])
        RESULTS["request_resolution_table"] = table


class ImportGuardV8(unittest.TestCase):
    def test_oom_type_guard_and_single_source(self):
        real = torch.cuda.OutOfMemoryError
        self.assertEqual(fk.qualified(real), fk.GPU_OOM_TYPE)
        self.assertIn("builtins.RuntimeError", fk.exception_types(real("CUDA out of memory. Tried 2 GiB")))
        self.assertTrue(trainer8.check_oom_type(real))

        class OutOfMemoryError(RuntimeError):  # right name, wrong module
            pass

        class NotRuntime(Exception):  # right qualified name, wrong base
            pass
        NotRuntime.__module__, NotRuntime.__qualname__ = "torch", "OutOfMemoryError"
        refused = {}
        for label, candidate in (("foreign_module", OutOfMemoryError), ("not_runtime_error", NotRuntime),
                                 ("missing", None), ("not_a_class", "torch.OutOfMemoryError")):
            with self.assertRaises(BoundaryError, msg=label):
                trainer8.check_oom_type(candidate)
            refused[label] = "REFUSED"
        # the module itself refuses to import under a torch whose OOM class differs (before any data load)
        spec = importlib.util.spec_from_file_location("trainer8_guard_probe", str(HERE / "formal_s6_train_v8.py"))
        probe = importlib.util.module_from_spec(spec)
        with patch.object(torch.cuda, "OutOfMemoryError", OutOfMemoryError):
            with self.assertRaises(BoundaryError):
                spec.loader.exec_module(probe)
        self.assertNotIn("trainer8_guard_probe", sys.modules)
        # single source: the trainer uses the shared objects, not copies
        for name in ("NumericFailure", "InvalidNorm", "NUMERIC_KINDS", "OTHER_KINDS", "BUDGET_MESSAGES",
                     "GPU_OOM_TYPE"):
            self.assertIs(getattr(trainer8, name), getattr(fk, name), name)
        self.assertIs(trainer8.failure_kind, fk)
        self.assertEqual(trainer8.NUMERIC_KINDS, trainer7.NUMERIC_KINDS)
        self.assertEqual(trainer8.OTHER_KINDS, trainer7.OTHER_KINDS)
        self.assertEqual(trainer8.FAILURE_KEYS_V8, trainer7.FAILURE_KEYS_V7)
        # the module's real import statements (syntax tree, not text: the docstring says "does not import v7")
        tree = ast.parse((HERE / "formal_s6_train_v8.py").read_text(encoding="utf-8"))
        imported = {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
        imported |= {alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
        self.assertNotIn("formal_s6_train_v7", imported)
        self.assertTrue({"failure_kind_v1", "formal_s6_train_v6"} <= imported)
        seen = []
        shared = fk.classify_exception

        def spy(exc, *, raised_by_check):
            seen.append((type(exc).__name__, raised_by_check))
            return shared(exc, raised_by_check=raised_by_check)
        boom = ValueError("synthetic")

        def raise_boom(model, value):
            raise boom
        with patch.object(fk, "classify_exception", spy), nth_loss(3, raise_boom):
            exc, reports, _ = run(trainer8, formal())
        self.assertIs(exc, boom)
        self.assertEqual(seen, [("ValueError", False)])
        verified(self, reports[0])
        RESULTS["oom_type_guard_and_single_source"] = {"gpu_oom_type": fk.qualified(real), "refused": refused,
                                                       "import_refused_under_mismatch": True}


class BitwiseV8(unittest.TestCase):
    def test_formal_standard_equals_v7_and_v6(self):
        started = time.monotonic()
        state6, result6 = trainer6.train_s6(*base.data())
        state7, result7 = trainer7.train_s6(*formal())
        state8, result8 = trainer8.train_s6(*formal())
        base.bits(self, state7, state8)
        base.bits(self, state6, state8)
        base.bits(self, without(result7), without(result8))
        base.bits(self, base.strip(result6), without(result8))
        m7, m8 = base.MemoryRecorder(), base.MemoryRecorder()
        kw = {"diag_every": 3, "anomaly_norm": 0.0, "anomaly_gap": 2, "snapshot_every": 10}
        state7r, result7r = trainer7.train_s6(*formal(), recorder=m7, **kw)
        state8r, result8r = trainer8.train_s6(*formal(), recorder=m8, **kw)
        base.bits(self, state7r, state8r)
        base.bits(self, without(result7r), without(result8r))
        self.assertEqual((m7.steps, m7.diagnostics), (m8.steps, m8.diagnostics))
        self.assertEqual(sorted(m7.snapshots), sorted(m8.snapshots))
        for kind in m7.snapshots:
            self.assertEqual(len(m7.snapshots[kind]), len(m8.snapshots[kind]))
            for a, b in zip(m7.snapshots[kind], m8.snapshots[kind]):
                for key in ("model", "optimizer", "sampler", "completed_updates", "variant", "kind", "state_position"):
                    base.bits(self, a[key], b[key], kind + "." + key)
                base.bits(self, a["rng"]["cpu"], b["rng"]["cpu"], kind + ".rng.cpu")
        RESULTS["formal_standard_bitwise_equals_v7_and_v6"] = {
            "updates": 20, "diagnostic_rows": len(m8.diagnostics), "rolling_snapshots": len(m8.snapshots["rolling"]),
            "seconds": round(time.monotonic() - started, 1)}

    def test_formal_qk_rms_equals_v7(self):
        m7, m8 = base.MemoryRecorder(), base.MemoryRecorder()
        state7, result7 = trainer7.train_s6(*formal(attention="qk_rms"), recorder=m7, **QUIET)
        state8, result8 = trainer8.train_s6(*formal(attention="qk_rms"), recorder=m8, **QUIET)
        base.bits(self, state7, state8)
        base.bits(self, without(result7), without(result8))
        self.assertEqual((m7.steps, m7.diagnostics), (m8.steps, m8.diagnostics))
        RESULTS["formal_qk_rms_bitwise_equals_v7"] = result8["attention"]

    def test_diagnostic_variant_L_equals_v7_and_v6(self):
        spec = {"diagnostic_variant": "L", "diagnostic_observation": True, "learning_rate": 1e-4}
        m6, m8 = base.MemoryRecorder(), base.MemoryRecorder()
        state6, result6 = trainer6.train_s6(*base.data(**spec), recorder=m6, **QUIET)
        state8, result8 = trainer8.train_s6(*base.data(**spec), recorder=m8, **QUIET)
        base.bits(self, state6, state8)
        base.bits(self, base.strip(result6), without(result8))
        self.assertEqual((m6.steps, m6.diagnostics), (m8.steps, m8.diagnostics))
        RESULTS["diagnostic_variant_L_bitwise_equals_v6"] = True

    def test_rescale_path_equals_v7(self):
        """A finite gradient so large that the FP32 total norm overflows takes the FP64 fallback, unchanged."""
        logs = {}
        for name, module in (("v7", trainer7), ("v8", trainer8)):
            events = []
            with nth_loss(3, grad_hook(HUGE)):
                _, result = module.train_s6(*formal(), record_rescaled=events.append)
            logs[name] = (events, result)
        base.bits(self, logs["v7"][0], logs["v8"][0])
        base.bits(self, without(logs["v7"][1]), without(logs["v8"][1]))
        self.assertEqual([e["update"] for e in logs["v8"][0]], [2])
        RESULTS["fp64_rescale_path_bitwise_equals_v7"] = logs["v8"][0][0]["total_gradient_norm_fp64"]

    def test_multibatch_v0_training_equals_v7(self):
        """Three evaluation batches per validation (70 records): the per-batch fail-stop changes no value."""
        m7, m8 = base.MemoryRecorder(), base.MemoryRecorder()
        state7, result7 = trainer7.train_s6(*big(), recorder=m7, **QUIET)
        state8, result8 = trainer8.train_s6(*big(), recorder=m8, **QUIET)
        base.bits(self, state7, state8)
        base.bits(self, without(result7), without(result8))
        self.assertEqual((m7.steps, m7.diagnostics), (m8.steps, m8.diagnostics))
        RESULTS["multibatch_v0_training_bitwise_equals_v7"] = {"records": BIG, "step0_V0_ADE": result8["step0_V0_ADE"],
                                                              "validations": len(result8["validations"])}


class FailureClassesV8(unittest.TestCase):
    def check_report(self, report, cls, kind, phase):
        self.assertEqual((report["failure_class"], report["failure_kind"], report["phase"]), (cls, kind, phase))
        self.assertLessEqual({"update", "phase", "check", "tensors"}, set(report["failure_evidence"]))
        json.dumps(report["failure_evidence"], allow_nan=False)
        self.assertFalse(set(TIMING) & set(report))
        verified(self, report)

    def test_key_set_equals_v7_and_messages_kept(self):
        out = {}
        for name, module, args in (("v6", trainer6, base.data()), ("v7", trainer7, formal()),
                                   ("v8", trainer8, formal())):
            with nth_loss(4, lambda m, v: v * float("nan")):
                out[name] = run(module, args)
        (e6, r6, _), (e7, r7, _), (e8, r8, _) = out["v6"], out["v7"], out["v8"]
        self.assertEqual(set(r8[0]), set(r7[0]))
        self.assertEqual(set(r8[0]), set(r6[0]) | NEW_KEYS)
        self.assertEqual((str(e6), str(e7)), (str(e8), str(e8)))
        self.assertIsInstance(e8, fk.NumericFailure)
        self.assertIsInstance(e8, BoundaryError)
        for key in set(r7[0]) - {"job_seconds", "training_seconds", "failure_evidence"}:
            self.assertEqual(r7[0][key], r8[0][key], key)
        self.assertEqual(r8[0]["failure_evidence"], dict(r7[0]["failure_evidence"], ended_by="NumericFailure"))
        self.check_report(r8[0], "NUMERIC", "nonfinite_loss", "training")
        self.assertEqual(r8[0]["failure_evidence"]["update"], 3)
        RESULTS["failure_key_set_equals_v7_and_same_values"] = sorted(NEW_KEYS)

    def test_numeric_kinds(self):
        table = {}

        def numeric(report, kind):
            self.check_report(report, "NUMERIC", kind, "training")
            evidence = report["failure_evidence"]
            self.assertEqual(set(evidence), numeric_keys(kind))
            self.assertEqual((evidence["check"], evidence["ended_by"]), (fk.EVIDENCE_CHECKS[kind], "NumericFailure"))
            return evidence
        # 1. loss
        with nth_loss(4, lambda m, v: v * float("nan")):
            exc, reports, _ = run(trainer8, formal())
        evidence = numeric(reports[0], "nonfinite_loss")
        self.assertEqual((evidence["phase"], evidence["loss"]), ("forward", "nan"))
        table["nonfinite_loss"] = evidence
        # 2. gradient element, by parameter name and count (message as in v6/v7)
        make = grad_hook(lambda g: torch.full_like(g, float("nan")))
        with nth_loss(5, make):
            exc, reports, _ = run(trainer8, formal())
        evidence = numeric(reports[0], "nonfinite_gradient_element")
        self.assertEqual(str(exc), "nonfinite S6 gradient element at update 4")
        self.assertEqual([row["name"] for row in evidence["tensors"]], [make.name])
        self.assertEqual(evidence["tensors"][0]["nan"], evidence["tensors"][0]["numel"])
        self.assertEqual(reports[0]["failure_detail"]["nonfinite_gradient_parameters"], evidence["tensors"])
        table["nonfinite_gradient_element"] = {"update": evidence["update"], "tensor": make.name}
        # 3. FP64 total norm (finite elements cannot produce it, so the FP64 norm list is injected)
        real = trainer8.fp64_norms

        def inf_norms(grads):
            norms = real(grads)
            norms[1] = torch.tensor(float("inf"), dtype=torch.float64)
            return norms
        with nth_loss(3, grad_hook(HUGE)), patch.object(trainer8, "fp64_norms", inf_norms):
            exc, reports, _ = run(trainer8, formal())
        evidence = numeric(reports[0], "nonfinite_total_norm_fp64")
        self.assertEqual((evidence["update"], evidence["total_norm_fp64"], len(evidence["tensors"])), (2, "inf", 1))
        table["nonfinite_total_norm_fp64"] = evidence
        # 4. parameter after the optimizer step, by name
        build = inf_parameter_build(trainer8, 6)
        with patch.object(trainer8, "build", build):
            exc, reports, _ = run(trainer8, formal())
        evidence = numeric(reports[0], "nonfinite_parameter_or_optimizer_state")
        self.assertEqual((evidence["update"], evidence["phase"], evidence["tensors"][0]["name"]),
                         (6, "after_update", build.name))
        self.assertTrue(str(exc).startswith("nonfinite parameter or AdamW state after update 6"))
        table["nonfinite_parameter_or_optimizer_state"] = {"update": 6, "tensor": build.name}
        RESULTS["numeric_kinds_loss_gradient_fp64_parameter"] = table

    def test_v0_prediction_kind_at_validation_and_step0(self):
        # scheduled validation at update 1 (U/20 = 1), no recorder: one of six records non-finite
        patcher, calls = eval_predict(after=nan_at(1, 0))
        with patcher:
            exc, reports, _ = run(trainer8, formal())
        evidence = reports[0]["failure_evidence"]
        self.check_report(reports[0], "NUMERIC", "nonfinite_v0_prediction", "training")
        self.assertEqual(set(evidence), numeric_keys("nonfinite_v0_prediction"))
        self.assertEqual({k: evidence[k] for k in ("update", "phase", "nonfinite_records", "records",
                                                   "records_examined", "failing_batch_start", "ade_finite",
                                                   "ended_by")},
                         {"update": 1, "phase": "validation", "nonfinite_records": 1, "records": 6,
                          "records_examined": 6, "failing_batch_start": 0, "ade_finite": False,
                          "ended_by": "NumericFailure"})
        self.assertEqual((reports[0]["last_completed_update"], calls["n"]), (1, 1))
        # step-0 evaluation with a recorder: no step-0 row, update 0, nothing trained
        memory = base.MemoryRecorder()
        patcher, calls = eval_predict(after=nan_at(1, 0))
        with patcher:
            exc, reports, _ = run(trainer8, formal(), recorder=memory, **QUIET)
        self.check_report(reports[0], "NUMERIC", "nonfinite_v0_prediction", "step0_evaluation")
        self.assertEqual((reports[0]["failure_evidence"]["update"], reports[0]["last_completed_update"],
                          reports[0]["step0_V0_ADE"]), (0, 0, None))
        self.assertEqual([row["kind"] for row in memory.diagnostics], ["failure"])
        self.assertEqual(memory.steps, [])
        self.assertEqual(memory.diagnostics[0]["failure_kind"], "nonfinite_v0_prediction")
        RESULTS["v0_prediction_kind_validation_and_step0"] = evidence

    def test_other_kinds(self):
        table = {}

        def checked(label, kind, phase, exc, reports, original=None):
            self.check_report(reports[0], "OTHER", kind, phase)
            evidence = reports[0]["failure_evidence"]
            self.assertTrue(fk.OTHER_KEYS <= set(evidence) <= fk.OTHER_KEYS | fk.OPTIONAL_OTHER, label)
            self.assertEqual(evidence["exception_types"], fk.exception_types(exc), label)
            self.assertEqual(evidence["check"], type(exc).__name__, label)
            if original is not None:
                self.assertIs(exc, original)
            table[label] = {"kind": kind, "update": evidence["update"], "phase": evidence["phase"],
                            "check": evidence["check"], "raised_by_check": evidence["raised_by_check"],
                            "v0_scan": evidence.get("v0_scan"),
                            "memory_like": fk.memory_like(evidence["exception_types"], reports[0]["error"])}
            return evidence

        # time or authorization limit: whatever the caller's check raises, and the budget messages from callbacks
        args = formal()
        calls = {"n": 0}
        limit = RuntimeError("deadline")

        def check():
            calls["n"] += 1
            if calls["n"] == 12:
                raise limit
        args[9] = check
        exc, reports, _ = run(trainer8, args)
        evidence = checked("check_raised", "time_or_authorization_limit", "training", exc, reports, limit)
        self.assertTrue(evidence["raised_by_check"])
        self.assertEqual("v0_scan" in evidence, evidence["phase"] == "validation")

        def late_validation(summary, state):
            if summary["validations"][-1]["update"] == 3:
                raise BoundaryError(EXPIRED)
        exc, reports, _ = run(trainer8, formal(), on_validation=late_validation)
        evidence = checked("callback_budget_message", "time_or_authorization_limit", "training", exc, reports)
        self.assertEqual((evidence["phase"], evidence["raised_by_check"]), ("validation", False))
        self.assertNotIn("v0_scan", evidence)
        # a torch OOM raised by the caller's check is the limit (v7's identity-first rule; conservative)
        args = formal()
        oom_in_check = torch.cuda.OutOfMemoryError("CUDA out of memory. Tried 2 GiB")
        calls["n"] = 0

        def check_oom():
            calls["n"] += 1
            if calls["n"] == 12:  # the same call as check_raised above, which v7's test shows is in training
                raise oom_in_check
        args[9] = check_oom
        exc, reports, _ = run(trainer8, args)
        checked("oom_raised_by_check", "time_or_authorization_limit", "training", exc, reports, oom_in_check)

        # exceptions raised inside training (loss call 3 = update 2)
        class OutOfMemoryError(Exception):  # a foreign class with torch's name
            pass
        rows = (("interrupted", "interrupted", KeyboardInterrupt()),
                ("gpu_oom", "gpu_out_of_memory", torch.cuda.OutOfMemoryError("CUDA out of memory. Tried 2 GiB")),
                ("host_oom", "host_out_of_memory", MemoryError()),
                ("torch_oom_unanchored", "other_exception", torch.cuda.OutOfMemoryError("allocator failed")),
                ("runtime_error_oom_phrase", "other_exception", RuntimeError("CUDA out of memory. Tried 2 GiB")),
                ("cuda_error_out_of_memory", "other_exception", RuntimeError("CUDA error: out of memory")),
                ("not_implemented_oom_phrase", "other_exception", NotImplementedError("CUDA out of memory")),
                ("cpu_allocator_runtime_error", "other_exception",
                 RuntimeError("[enforce fail at alloc_cpu.cpp:117] . DefaultCPUAllocator: can't allocate memory")),
                ("foreign_oom_class", "other_exception", OutOfMemoryError("CUDA out of memory. Tried 2 GiB")),
                ("oserror_oom_phrase", "io_error", OSError(5, "write failed after CUDA out of memory")))
        v7_kinds = {}
        for label, kind, error in rows:
            def make(model, value, error=error):
                raise error
            with nth_loss(3, make):
                exc, reports, _ = run(trainer8, formal())
            evidence = checked(label, kind, "training", exc, reports, error)
            self.assertEqual((evidence["update"], evidence["raised_by_check"]), (2, False))
            self.assertNotIn("v0_scan", evidence)
            with nth_loss(3, make):
                _, reports7, _ = run(trainer7, formal())
            v7_kinds[label] = reports7[0]["failure_kind"]
        self.assertEqual(table["cuda_error_out_of_memory"]["memory_like"], "cuda_error_out_of_memory")
        self.assertEqual(table["torch_oom_unanchored"]["memory_like"], "torch_oom_unanchored_message")
        self.assertIsNone(table["gpu_oom"]["memory_like"])
        # v7 read these as OOM evidence; v8 does not (finding 7 narrowing)
        self.assertEqual({k: v7_kinds[k] for k in ("runtime_error_oom_phrase", "not_implemented_oom_phrase",
                                                    "cpu_allocator_runtime_error")},
                         {"runtime_error_oom_phrase": "gpu_out_of_memory",
                          "not_implemented_oom_phrase": "gpu_out_of_memory",
                          "cpu_allocator_runtime_error": "host_out_of_memory"})

        class BrokenDisk(base.MemoryRecorder):
            def step(self, row):
                if row["update"] == 2:
                    raise OSError(28, "No space left on device")
                super().step(row)
        exc, reports, _ = run(trainer8, formal(), recorder=BrokenDisk(), **QUIET)
        self.assertNotIn("v0_scan", checked("io_error", "io_error", "training", exc, reports))
        # invalid FP32 total norm with finite elements
        real_norm = torch.nn.utils.get_total_norm
        norms = {"n": 0}

        def nan_norm(grads, *a, **k):
            norms["n"] += 1
            value = real_norm(grads, *a, **k)
            return torch.full_like(value, float("nan")) if norms["n"] == 3 else value
        with patch.object(torch.nn.utils, "get_total_norm", nan_norm):
            exc, reports, _ = run(trainer8, formal())
        checked("invalid_total_norm", "invalid_total_norm", "training", exc, reports)
        self.assertEqual(str(exc), "invalid S6 total gradient norm at update 3")
        self.assertEqual(reports[0]["failure_evidence"]["exception_types"][0], fk.INVALID_NORM)

        # other BoundaryErrors (e.g. the prefix allowance, or one quoting an OOM phrase), and any other exception
        for label, message in (("configuration_or_contract", "prefix storage allowance exceeded"),
                               ("boundary_oom_phrase", "prefix storage budget exceeded; last error: CUDA out of memory")):
            def full_prefix(summary, state, message=message):
                raise BoundaryError(message)
            exc, reports, _ = run(trainer8, formal(), on_validation=full_prefix)
            checked(label, "configuration_or_contract", "training", exc, reports)
        boom = ValueError("synthetic")

        def raise_boom(model, value):
            raise boom
        with nth_loss(1, raise_boom):  # call 1 is the FLOPs measurement
            exc, reports, _ = run(trainer8, formal())
        checked("other_exception", "other_exception", "flops_measurement", exc, reports, boom)
        self.assertIsNone(reports[0]["failure_evidence"]["update"])
        RESULTS["other_kinds"] = table
        RESULTS["other_kinds_v7_control"] = v7_kinds

    def test_classification_failure_reads_latch(self):
        """Replaces test_trainer7_v1.py:418-425: with a latch set, a failing classify still records NUMERIC."""
        with nth_loss(3, lambda m, v: v * float("nan")), \
                patch.object(trainer8, "classify", side_effect=RuntimeError("classifier bug")):
            exc, reports, _ = run(trainer8, formal())
        self.assertEqual(str(exc), "nonfinite S6 loss")
        self.assertIsInstance(exc, fk.NumericFailure)
        evidence = reports[0]["failure_evidence"]
        self.assertEqual((reports[0]["failure_class"], reports[0]["failure_kind"]), ("NUMERIC", "nonfinite_loss"))
        self.assertEqual(set(evidence), numeric_keys("nonfinite_loss", ("classification_error",)))
        self.assertEqual((evidence["classification_error"], evidence["ended_by"], evidence["update"]),
                         ("classifier bug", "NumericFailure", 2))
        verified(self, reports[0])
        # no latch: the shared fallback form, kind other_exception
        boom = ValueError("synthetic")

        def raise_boom(model, value):
            raise boom
        with nth_loss(1, raise_boom), patch.object(trainer8, "classify", side_effect=RuntimeError("classifier bug")):
            exc, reports, _ = run(trainer8, formal())
        self.assertIs(exc, boom)
        fallback = reports[0]["failure_evidence"]
        self.assertEqual((reports[0]["failure_class"], reports[0]["failure_kind"]), ("OTHER", "other_exception"))
        self.assertEqual(fallback, {"update": None, "phase": "flops_measurement", "check": fk.FALLBACK_CHECK,
                                    "tensors": [], "classification_error": "classifier bug"})
        verified(self, reports[0])
        # an empty classifier message still gives a non-empty classification_error
        with nth_loss(3, lambda m, v: v * float("nan")), \
                patch.object(trainer8, "classify", side_effect=RuntimeError()):
            exc, reports, _ = run(trainer8, formal())
        self.assertEqual(reports[0]["failure_evidence"]["classification_error"], "RuntimeError")
        verified(self, reports[0])
        # the fallback itself fails: last-resort fallback form, still verifiable
        with nth_loss(1, raise_boom), patch.object(trainer8, "classify", side_effect=RuntimeError("classifier bug")), \
                patch.object(trainer8, "_where", side_effect=RuntimeError("where bug")):
            exc, reports, _ = run(trainer8, formal())
        self.assertIs(exc, boom)
        self.assertEqual(reports[0]["failure_evidence"],
                         {"update": None, "phase": "flops_measurement", "check": fk.FALLBACK_CHECK, "tensors": [],
                          "classification_error": "where bug"})
        verified(self, reports[0])
        RESULTS["classification_failure_reads_latch_and_original_raised"] = {"numeric": evidence,
                                                                             "no_latch": fallback}


class MaskingV8(unittest.TestCase):
    """Finding 6: a V0 numerical observation is never masked by a later exception (NUMERIC-FIRST)."""

    def masked(self, module, ending, *, recorder=None):
        """NaN in record 1 of evaluation batch 0 of the first evaluation, then `ending` ends the run at batch 1."""
        flags = {"nan": False, "checks_after_nan": 0}
        args = big()
        before = None
        if ending in ("budget", "authorization", "clock_passed"):
            message = EXPIRED if ending == "authorization" else BUDGET

            def check():
                if flags["nan"]:
                    flags["checks_after_nan"] += 1
                    raise BoundaryError(message)
            args[9] = check
        else:
            error = {"gpu_oom": torch.cuda.OutOfMemoryError("CUDA out of memory. Tried 2 GiB"),
                     "interrupt": KeyboardInterrupt(), "oserror": OSError(5, "Input/output error")}[ending]

            def before(n, error=error):
                if n == 2:
                    raise error
        patcher, calls = eval_predict(before=before, after=nan_at(1, 1, flags))
        kwargs = {} if recorder is None else dict(QUIET, recorder=recorder)
        with patcher:
            exc, reports, _ = run(module, args, **kwargs)
        return exc, reports, calls["n"], flags["checks_after_nan"]

    def test_masking_table_validation(self):
        table = {}
        for ending in ("budget", "authorization", "clock_passed", "gpu_oom", "interrupt", "oserror"):
            exc, reports, predicts, checks_after = self.masked(trainer8, ending)
            report = reports[0]
            evidence = report["failure_evidence"]
            self.assertIsInstance(exc, fk.NumericFailure, ending)
            self.assertEqual((report["failure_class"], report["failure_kind"]), ("NUMERIC", "nonfinite_v0_prediction"))
            self.assertEqual(set(evidence), numeric_keys("nonfinite_v0_prediction"), ending)
            self.assertEqual({k: evidence[k] for k in ("update", "phase", "records", "records_examined",
                                                       "failing_batch_start", "nonfinite_records", "ade_finite",
                                                       "ended_by")},
                             {"update": 1, "phase": "validation", "records": BIG, "records_examined": 32,
                              "failing_batch_start": 0, "nonfinite_records": 1, "ade_finite": False,
                              "ended_by": "NumericFailure"}, ending)
            self.assertEqual((predicts, checks_after, report["last_completed_update"]), (1, 0, 1), ending)
            verified(self, report)
            _, reports7, predicts7, _ = self.masked(trainer7, ending)
            self.assertEqual(reports7[0]["failure_class"], "OTHER", ending)  # the reviewed v7 behaviour (masked)
            # v7 runs batch 1: its check raises before predict, or its predict (call 2) raises
            self.assertEqual(predicts7, 1 if ending in ("budget", "authorization", "clock_passed") else 2, ending)
            table[ending] = {"v8": [report["failure_class"], report["failure_kind"]],
                             "v7_control": [reports7[0]["failure_class"], reports7[0]["failure_kind"]]}
        RESULTS["v0_masking_table_validation"] = table

    def test_masking_step0(self):
        memory = base.MemoryRecorder()
        exc, reports, predicts, checks_after = self.masked(trainer8, "budget", recorder=memory)
        report = reports[0]
        evidence = report["failure_evidence"]
        self.assertIsInstance(exc, fk.NumericFailure)
        self.assertEqual((report["failure_class"], report["failure_kind"], report["phase"]),
                         ("NUMERIC", "nonfinite_v0_prediction", "step0_evaluation"))
        self.assertEqual((evidence["update"], evidence["phase"], evidence["records_examined"],
                          evidence["failing_batch_start"], report["step0_V0_ADE"], report["last_completed_update"]),
                         (0, "step0_evaluation", 32, 0, None, 0))
        self.assertEqual((predicts, checks_after), (1, 0))
        self.assertEqual([row["kind"] for row in memory.diagnostics], ["failure"])
        self.assertEqual(memory.steps, [])
        self.assertEqual(memory.diagnostics[0]["failure_evidence"]["ended_by"], "NumericFailure")
        verified(self, report)
        RESULTS["v0_masking_step0"] = evidence

    def test_partial_last_batch(self):
        patcher, calls = eval_predict(after=nan_at(3, 1))  # record 65, in the batch at 64 (6 records)
        with patcher:
            exc, reports, _ = run(trainer8, big())
        evidence = reports[0]["failure_evidence"]
        self.assertEqual({k: evidence[k] for k in ("records", "records_examined", "failing_batch_start",
                                                   "nonfinite_records", "ade_finite")},
                         {"records": BIG, "records_examined": BIG, "failing_batch_start": 64,
                          "nonfinite_records": 1, "ade_finite": False})
        self.assertEqual(calls["n"], 3)
        verified(self, reports[0])
        RESULTS["v0_partial_last_batch"] = evidence

    def test_ade_overflow_stops_at_that_batch(self):
        args = big()
        ns, config, d0, d0_t, v0, v0_t, spec, codec, device, _ = args
        model, _, _ = trainer8.build(ns, config, spec, codec, device)
        huge = v0_t.clone()
        huge[2] = 3e38  # finite truth, finite prediction, the ADE sum overflows in batch 0
        checks = {"n": 0}

        def check():
            checks["n"] += 1
        latch, scan = trainer8.NumericLatch(), {"records_examined": 0}
        with self.assertRaises(fk.NumericFailure) as caught:
            trainer8.evaluate(model, v0, huge, device, check, 7, "validation", scan=scan, latch=latch)
        evidence = caught.exception.evidence
        self.assertEqual({k: evidence[k] for k in ("update", "records_examined", "failing_batch_start",
                                                   "nonfinite_records", "ade_finite")},
                         {"update": 7, "records_examined": 32, "failing_batch_start": 0, "nonfinite_records": 0,
                          "ade_finite": False})
        self.assertEqual((checks["n"], scan["records_examined"]), (1, 0))
        self.assertIs(latch.value[1], evidence)
        RESULTS["v0_ade_overflow_stops_at_batch"] = evidence


class OtherScanV8(unittest.TestCase):
    """P2/P3: an exception before any observation is OTHER and states how far the V0 scan got."""

    def scan_limit(self, k, *, recorder=None):
        """The caller's check raises a budget message at batch k of the first evaluation (all batches finite)."""
        flags = {"in_scan": False, "calls": 0, "scans": 0}
        real = trainer8.evaluate

        def spy(*a, **kw):
            flags["scans"] += 1
            flags["in_scan"], flags["calls"] = flags["scans"] == 1, 0
            try:
                return real(*a, **kw)
            finally:
                flags["in_scan"] = False

        def check():
            if flags["in_scan"]:
                flags["calls"] += 1
                if flags["calls"] == k + 1:
                    raise BoundaryError(BUDGET)
        args = big()
        args[9] = check
        kwargs = {} if recorder is None else dict(QUIET, recorder=recorder)
        with patch.object(trainer8, "evaluate", spy):
            exc, reports, _ = run(trainer8, args, **kwargs)
        return exc, reports[0]

    def test_limit_mid_scan_validation_and_step0(self):
        table = {}
        for label, recorder, update, phase in (("validation", None, 1, "validation"),
                                               ("step0", "memory", 0, "step0_evaluation")):
            for k in (0, 1, 2):
                exc, report = self.scan_limit(k, recorder=None if recorder is None else base.MemoryRecorder())
                evidence = report["failure_evidence"]
                self.assertEqual((report["failure_class"], report["failure_kind"]),
                                 ("OTHER", "time_or_authorization_limit"))
                self.assertEqual(set(evidence), fk.OTHER_KEYS | {"v0_scan"})
                self.assertEqual((evidence["update"], evidence["phase"], evidence["raised_by_check"],
                                  evidence["exception_types"][0]), (update, phase, True, fk.BOUNDARY))
                self.assertEqual(evidence["v0_scan"], {"update": update, "phase": phase, "records": BIG,
                                                       "records_examined": 32 * k})
                self.assertEqual(report["validations"], [])
                if label == "step0":
                    self.assertEqual((report["phase"], report["step0_V0_ADE"]), ("step0_evaluation", None))
                verified(self, report)
                table["%s_batch%d" % (label, k)] = evidence["v0_scan"]
        RESULTS["other_limit_mid_scan_with_v0_scan"] = table

    def test_oom_mid_scan_without_observation_is_other(self):
        error = torch.cuda.OutOfMemoryError("CUDA out of memory. Tried 2 GiB")

        def before(n):
            if n == 2:
                raise error
        patcher, calls = eval_predict(before=before)
        with patcher:
            exc, reports, _ = run(trainer8, big())
        evidence = reports[0]["failure_evidence"]
        self.assertIs(exc, error)
        self.assertEqual((reports[0]["failure_class"], reports[0]["failure_kind"]), ("OTHER", "gpu_out_of_memory"))
        self.assertEqual(evidence["v0_scan"], {"update": 1, "phase": "validation", "records": BIG,
                                               "records_examined": 32})
        self.assertFalse(evidence["raised_by_check"])
        verified(self, reports[0])
        RESULTS["other_oom_mid_scan_unobserved"] = evidence["v0_scan"]

    def test_fallback_inside_scan_keeps_v0_scan(self):
        with patch.object(trainer8, "classify", side_effect=RuntimeError("classifier bug")):
            exc, report = self.scan_limit(1)
        evidence = report["failure_evidence"]
        self.assertEqual((report["failure_class"], report["failure_kind"]), ("OTHER", "other_exception"))
        self.assertEqual(set(evidence), fk.FALLBACK_KEYS | {"v0_scan"})
        self.assertEqual(evidence["v0_scan"]["records_examined"], 32)
        verified(self, report)
        RESULTS["fallback_inside_scan_keeps_v0_scan"] = evidence

    def test_callbacks_after_finite_validation(self):
        def late(summary, state):
            if summary["validations"][-1]["update"] == 3:
                raise BoundaryError(EXPIRED)
        exc, reports, _ = run(trainer8, big(), on_validation=late)
        evidence = reports[0]["failure_evidence"]
        self.assertEqual((reports[0]["failure_kind"], evidence["phase"], evidence["update"]),
                         ("time_or_authorization_limit", "validation", 3))
        self.assertNotIn("v0_scan", evidence)
        self.assertEqual(reports[0]["validations"][-1]["update"], 3)
        verified(self, reports[0])

        class BrokenDiagnostic(base.MemoryRecorder):
            def diagnostic(self, row):
                if row["kind"] == "validation" and row["update"] == 2:
                    raise OSError(28, "No space left on device")
                super().diagnostic(row)
        exc, reports, _ = run(trainer8, big(), recorder=BrokenDiagnostic(), **QUIET)
        evidence = reports[0]["failure_evidence"]
        self.assertEqual((reports[0]["failure_kind"], evidence["phase"], evidence["update"]),
                         ("io_error", "validation", 2))
        self.assertNotIn("v0_scan", evidence)
        self.assertEqual(reports[0]["validations"][-1]["update"], 2)
        verified(self, reports[0])
        RESULTS["callbacks_after_finite_validation_no_v0_scan"] = True


class LatchWindowsV8(unittest.TestCase):
    """P1: the observation is latched before its evidence is built; a later failure cannot relabel it."""

    def test_latch_first_wins(self):
        latch = trainer8.NumericLatch()
        first = {"update": 1, "phase": "forward", "check": "loss_finite", "tensors": [], "loss": "nan"}
        self.assertIs(latch.observe("nonfinite_loss", first), first)
        second = {"update": 1, "phase": "clipping", "check": "gradient_elements_finite", "tensors": []}
        self.assertIs(latch.observe("nonfinite_gradient_element", second), second)
        self.assertEqual(latch.value, ("nonfinite_loss", first))
        failure = latch.fail("nonfinite S6 loss")
        self.assertIsInstance(failure, fk.NumericFailure)
        self.assertEqual((failure.kind, failure.evidence), ("nonfinite_loss", first))
        RESULTS["latch_first_observation_wins"] = True

    def test_evidence_building_failures(self):
        table = {}
        oom = torch.cuda.OutOfMemoryError("CUDA out of memory. Tried 2 GiB")
        # gradient element detected, then the per-tensor report raises a GPU OOM
        with nth_loss(5, grad_hook(lambda g: torch.full_like(g, float("nan")))), \
                patch.object(trainer8, "nonfinite_report", side_effect=oom):
            exc, reports, _ = run(trainer8, formal())
        table["gradient"] = self.incomplete(exc, oom, reports[0], "nonfinite_gradient_element", 4, "OutOfMemoryError")
        # parameter or AdamW state detected, then the report raises
        with patch.object(trainer8, "build", inf_parameter_build(trainer8, 6)), \
                patch.object(trainer8, "nonfinite_report", side_effect=oom):
            exc, reports, _ = run(trainer8, formal())
        table["post_update"] = self.incomplete(exc, oom, reports[0], "nonfinite_parameter_or_optimizer_state", 6,
                                               "OutOfMemoryError")
        # FP64 total norm detected, then building the per-tensor rows raises
        real = trainer8.fp64_norms

        def inf_norms(grads):
            norms = real(grads)
            norms[1] = torch.tensor(float("inf"), dtype=torch.float64)
            return norms
        rows_error = RuntimeError("row failure")
        with nth_loss(3, grad_hook(HUGE)), patch.object(trainer8, "fp64_norms", inf_norms), \
                patch.object(trainer8, "fp64_rows", side_effect=rows_error):
            exc, reports, _ = run(trainer8, formal())
        table["fp64_rows"] = self.incomplete(exc, rows_error, reports[0], "nonfinite_total_norm_fp64", 2,
                                             "RuntimeError")
        self.assertEqual(reports[0]["failure_evidence"]["total_norm_fp64"], "inf")
        RESULTS["latch_windows_numeric_with_empty_tensors"] = table

    def incomplete(self, exc, original, report, kind, update, ended_by):
        evidence = report["failure_evidence"]
        self.assertIs(exc, original)
        self.assertEqual((report["failure_class"], report["failure_kind"]), ("NUMERIC", kind))
        self.assertEqual(set(evidence), numeric_keys(kind))
        self.assertEqual((evidence["tensors"], evidence["ended_by"], evidence["update"]), ([], ended_by, update))
        verified(self, report)  # kind verification passes; artifacts v8 refuses the incomplete tensor evidence
        return {"kind": kind, "ended_by": ended_by, "update": update}

    def test_malformed_numeric_evidence_stays_numeric(self):
        class Broken(fk.NumericFailure):
            def __init__(self, message, kind, evidence):
                raise BoundaryError("malformed numeric failure: " + str(kind))
        with nth_loss(3, lambda m, v: v * float("nan")), patch.object(trainer8, "NumericFailure", Broken):
            exc, reports, _ = run(trainer8, formal())
        self.assertIs(type(exc), BoundaryError)
        evidence = reports[0]["failure_evidence"]
        self.assertEqual((reports[0]["failure_class"], reports[0]["failure_kind"], evidence["ended_by"]),
                         ("NUMERIC", "nonfinite_loss", "BoundaryError"))
        verified(self, reports[0])
        RESULTS["malformed_numeric_evidence_stays_numeric"] = evidence


class EvaluateAndTimingV8(unittest.TestCase):
    def test_evaluate_equals_v2_and_v7_and_counts_scan(self):
        values = {}
        for label, args in (("six_records", formal()), ("seventy_records", big())):
            ns, config, d0, d0_t, v0, v0_t, spec, codec, device, check = args
            model, _, _ = trainer8.build(ns, config, spec, codec, device)
            a = legacy.evaluate(model, v0, v0_t, device, check)
            b = trainer7.evaluate(model, v0, v0_t, device, check, 0, "step0_evaluation")
            latch, scan = trainer8.NumericLatch(), {"records_examined": 0}
            c = trainer8.evaluate(model, v0, v0_t, device, check, 0, "step0_evaluation", scan=scan, latch=latch)
            d = trainer8.evaluate(model, v0, v0_t, device, check, 0, "step0_evaluation")
            self.assertEqual({struct.pack("!d", x) for x in (a, b, c, d)}, {struct.pack("!d", a)}, label)
            self.assertEqual((scan["records_examined"], latch.value), (len(v0), None), label)
            values[label] = a
        with self.assertRaises(BoundaryError):
            trainer8.evaluate(model, [], v0_t[:0], device, check, 0, "validation")
        RESULTS["evaluate_bitwise_v2_v7_and_scan_count"] = values

    def test_training_timestamps(self):
        stamps, durations = {}, {}
        real = trainer8.evaluate

        def spy(*a, **k):
            value = real(*a, **k)
            if a[6] == "step0_evaluation":
                stamps["step0_done"] = datetime.now(timezone.utc)
            return value
        for label, kwargs in (("recorder", dict(QUIET, recorder=base.MemoryRecorder())), ("plain", {})):
            stamps.clear()
            before = datetime.now(timezone.utc)
            with patch.object(trainer8, "evaluate", spy):
                _, result = trainer8.train_s6(*formal(), **kwargs)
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
    """Shared by this file and the split suites (test_trainer8_bitwise_v1 / test_trainer8_fail_v1), which import the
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
