"""CPU tests for native v3 initialization, trainer v5 stable clipping and Option A prefixes.

Run in WSL with the server-equivalent interpreter:
  /home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_stabilization_wsl_v1.py REPORT.json
"""
from __future__ import annotations

import ast
import hashlib
import io
import json
import math
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
DIAG = HERE.parent / "POST_20261107_RAW_REPLAY_DIAG_V1"
BUNDLE = DIAG / "RAW_RERUN_V1/bundle"
sys.path[:0] = [str(HERE), str(DIAG), str(ROOT / "aris-handoff/tools")]

import numpy as np
import torch
from torch import nn

import formal_native_model_v2 as native2
import formal_native_model_v3 as native3
import formal_prefix_artifacts_v1 as prefix
import formal_s6_train_v2 as legacy
import formal_s6_train_v4 as trainer4
import formal_s6_train_v5 as trainer5

torch.set_num_threads(1)
CPU = torch.device("cpu")
ORIGINAL = ROOT / native3.ORIGINAL_INIT_SOURCE
SOURCES = {"utils": ("model_utils.py", "5a45d9f0b448256bf83c01076eed3c5a8f0f36533fc7b1b6a6225309340484b0"),
           "fourier": ("model_fourier.py", "328ddb03166d5dcee2b36c32c679fc4488945e5adfa81c67eec18558ebfc1ad8"),
           "state": ("model_state.py", "b95184caea6467cfb5d18e140b999ec559d32aae8d9243ad7737b9f350bc383f"),
           "codec": ("model_codec.py", "d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f")}
REPORT = {}


def native_namespace():
    entries = {key: {"path": str(BUNDLE / name), "sha256": sha} for key, (name, sha) in SOURCES.items()}
    return native2.native_types(entries, codec_only=False)


def original_init_function():
    raw = ORIGINAL.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == native3.ORIGINAL_INIT_SOURCE_SHA256
    tree = ast.parse(raw.decode("utf-8"))
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "WayformerPL")
    init = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "__init__")
    return next(n for n in init.body if isinstance(n, ast.FunctionDef) and n.name == "init_weights")


def codec_instance(ns, seed=7):
    torch.manual_seed(seed)
    return ns["TrajectoryVAE"](latent_dim=8, traj_len=30, feature_dim=2, hidden_dim=128)


def bits(test, a, b):
    test.assertIs(type(a), type(b))
    if isinstance(a, torch.Tensor):
        test.assertEqual((a.dtype, tuple(a.shape)), (b.dtype, tuple(b.shape)))
        test.assertEqual(a.detach().numpy().tobytes(), b.detach().numpy().tobytes())
    elif isinstance(a, dict):
        test.assertEqual(set(a), set(b))
        for key in a:
            bits(test, a[key], b[key])
    elif isinstance(a, (list, tuple)):
        test.assertEqual(len(a), len(b))
        for x, y in zip(a, b):
            bits(test, x, y)
    elif isinstance(a, float):
        test.assertEqual(struct.pack("!d", a), struct.pack("!d", b))
    else:
        test.assertEqual(a, b)


def category(name, parameter):
    if "freqs" in name:
        return "fourier_freqs"
    if name.endswith("query") and parameter.dim() == 2:
        return "decoder_query"
    if "in_proj_weight" in name:
        return "mha_in_proj"
    if parameter.dim() == 2 and name.endswith("weight"):
        return "linear_weight"
    return None


def stds(model):
    out = {}
    for name, parameter in model.named_parameters():
        if name.startswith("codec."):
            continue
        key = category(name, parameter)
        if key:
            out.setdefault(key, []).append((name, float(parameter.detach().std()), tuple(parameter.shape)))
    return out


class TinyModel(nn.Module):
    def __init__(self, *unused):
        super().__init__()
        self.linear = nn.Linear(2, 60)
        self.dropout = nn.Dropout(0.1)

    def predict(self, packed):
        return self.linear(self.dropout(packed)).reshape(-1, 30, 2), None

    def loss(self, packed, target):
        return torch.nn.functional.smooth_l1_loss(self.predict(packed)[0], target)


def pack(rows, device):
    return torch.stack(rows).to(device)


def fixture(updates=20):
    generator = torch.Generator().manual_seed(31)
    inputs = list(torch.randn(37, 2, generator=generator))
    targets = torch.randn(37, 30, 2, generator=generator)
    spec = {"seed": 1001, "head": "raw_waypoint", "learning_rate": 3e-4, "updates": updates,
            "q": "full", "shared_resource_timing": False}
    return {}, None, inputs, targets, inputs[:3], targets[:3], spec, None, CPU, lambda: None


class Initialization(unittest.TestCase):
    def test_init_function_ast_equals_captured_original(self):
        original = original_init_function()
        tree = ast.parse(Path(native3.__file__).read_text(encoding="utf-8"))
        mine = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "init_weights")
        self.assertEqual(ast.dump(original, annotate_fields=False), ast.dump(mine, annotate_fields=False))
        REPORT["init_ast_equal"] = True

    def test_v3_equals_original_rule_applied_to_v2_and_codec_untouched(self):
        ns, config = native_namespace()
        namespace = {"torch": torch, "nn": nn, "np": np}
        exec(compile(ast.Module(body=[original_init_function()], type_ignores=[]), str(ORIGINAL), "exec"), namespace)
        for head in ("raw_waypoint", "output_only_frozen_D"):
            codec_a = None if head == "raw_waypoint" else codec_instance(ns)
            codec_b = None if head == "raw_waypoint" else codec_instance(ns)
            before = None if codec_b is None else native3.codec_digest(codec_b)
            torch.manual_seed(1001)
            init_seed = int(torch.randint(0, 2 ** 62, (1,)).item())
            reference = native2.SceneModel(ns, config, "full", head, codec_a)
            with torch.random.fork_rng(devices=[]):
                torch.manual_seed(init_seed)
                reference.backbone.apply(namespace["init_weights"])
                reference.decoder.apply(namespace["init_weights"])
                nn.init.normal_(reference.query, mean=0.0, std=0.01)
                reference.regressor.apply(namespace["init_weights"])
            torch.manual_seed(1001)
            candidate = native3.SceneModel(ns, config, "full", head, codec_b)
            bits(self, reference.state_dict(), candidate.state_dict())
            if codec_b is not None:
                self.assertEqual(native3.codec_digest(codec_b), before)
        REPORT["v3_matches_original_rule_both_heads"] = True
        REPORT["frozen_codec_digest_unchanged"] = True

    def test_distribution_report_and_query_pairing(self):
        ns, config = native_namespace()
        torch.manual_seed(1001)
        old = stds(native2.SceneModel(ns, config, "full", "raw_waypoint", None))
        torch.manual_seed(1001)
        new_model = native3.SceneModel(ns, config, "full", "raw_waypoint", None)
        new = stds(new_model)
        freq = dict((n, s) for n, s, _ in new["fourier_freqs"])
        theory = {n: math.sqrt(2) * math.sqrt(2 / (shape[0] + shape[1])) for n, _, shape in new["fourier_freqs"]}
        for name, value in freq.items():
            self.assertAlmostEqual(value, theory[name], delta=0.25 * theory[name])
        summary = {}
        for key in old:
            summary[key] = {"v2_median_std": float(np.median([s for _, s, _ in old[key]])),
                            "v3_median_std": float(np.median([s for _, s, _ in new[key]])),
                            "tensors": len(old[key])}
        summary["fourier_freqs"]["v3_theory"] = {n: round(t, 4) for n, t in theory.items()}
        REPORT["distribution"] = summary
        # Query pairing across heads under one seed.
        codec = codec_instance(ns)
        torch.manual_seed(1001)
        raw = native3.SceneModel(ns, config, "full", "raw_waypoint", None)
        torch.manual_seed(1001)
        out = native3.SceneModel(ns, config, "full", "output_only_frozen_D", codec)
        shared = [k for k in raw.state_dict() if k.startswith(("backbone.", "decoder."))]
        equal_shared = all(torch.equal(raw.state_dict()[k], out.state_dict()[k]) for k in shared)
        self.assertTrue(equal_shared)
        self.assertTrue(torch.equal(raw.query, out.query))
        REPORT["query_pairing"] = {"backbone_decoder_query_equal_across_heads": equal_shared,
                                   "query_std": float(raw.query.std())}


class Clipping(unittest.TestCase):
    def setup_pair(self, values):
        models = []
        for _ in range(2):
            torch.manual_seed(5)
            model = nn.Sequential(nn.Linear(4, 8), nn.Linear(8, 3))
            for parameter, value in zip(model.parameters(), values):
                parameter.grad = value.clone()
            models.append(model)
        return models

    def test_finite_clip_bitwise_v4(self):
        generator = torch.Generator().manual_seed(9)
        torch.manual_seed(5)
        shapes = [p.shape for p in nn.Sequential(nn.Linear(4, 8), nn.Linear(8, 3)).parameters()]
        for scale in (0.01, 1.0, 1e3, 1e15):
            values = [torch.randn(shape, generator=generator) * scale for shape in shapes]
            a, b = self.setup_pair(values)
            event_a = trainer4.clip_s6_gradients(a, 1)
            optimizer = torch.optim.AdamW(b.parameters(), lr=1e-3)
            event_b = trainer5.clip_s6_gradients(b, optimizer, 1)
            self.assertIsNone(event_a)
            self.assertIsNone(event_b)
            bits(self, [p.grad for p in a.parameters()], [p.grad for p in b.parameters()])
        REPORT["finite_clip_bitwise_v4"] = True

    def test_overflow_rescaled_to_fp64_oracle_direction_kept(self):
        torch.manual_seed(5)
        model = nn.Sequential(nn.Linear(4, 8), nn.Linear(8, 3))
        generator = torch.Generator().manual_seed(11)
        grads = [torch.randn(p.shape, generator=generator) * 3e37 for p in model.parameters()]
        for parameter, grad in zip(model.parameters(), grads):
            parameter.grad = grad.clone()
        self.assertEqual(torch.nn.utils.get_total_norm([g for g in grads]).item(), math.inf)
        optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
        event = trainer5.clip_s6_gradients(model, optimizer, 7)
        flat64 = torch.cat([g.double().flatten() for g in grads])
        total = flat64.norm().item()
        coefficient = 5.0 / (total + 1e-6)
        oracle = [(g.double() * coefficient).float() for g in grads]
        bits(self, [p.grad for p in model.parameters()], oracle)
        after = torch.cat([p.grad.double().flatten() for p in model.parameters()])
        self.assertAlmostEqual(after.norm().item(), 5.0, delta=5e-5)
        cosine = torch.dot(after, flat64) / (after.norm() * flat64.norm())
        self.assertGreater(cosine.item(), 1 - 1e-9)
        self.assertEqual(event["update"], 7)
        self.assertEqual(event["total_gradient_norm_fp32"], "+inf")
        self.assertAlmostEqual(event["total_gradient_norm_fp64"], total, delta=total * 1e-12)
        self.assertEqual(len(event["top_parameter_norms"]), 4)
        REPORT["overflow_fp64_rescale"] = {"fp64_total": total, "after_norm": after.norm().item(),
                                           "cosine": cosine.item()}

    def test_nonfinite_element_and_codec_grad_refused(self):
        for bad in (float("nan"), float("inf"), -float("inf")):
            torch.manual_seed(5)
            model = nn.Sequential(nn.Linear(4, 8))
            for parameter in model.parameters():
                parameter.grad = torch.ones_like(parameter)
            model[0].weight.grad[0, 0] = bad
            with self.assertRaises(ValueError):
                trainer5.clip_s6_gradients(model, torch.optim.AdamW(model.parameters()), 3)

        class WithCodec(nn.Module):
            def __init__(self):
                super().__init__()
                self.body = nn.Linear(2, 2)
                self.codec = nn.Linear(2, 2)
                for parameter in self.codec.parameters():
                    parameter.requires_grad_(False)

        model = WithCodec()
        for parameter in model.body.parameters():
            parameter.grad = torch.ones_like(parameter)
        optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad])
        self.assertIsNone(trainer5.clip_s6_gradients(model, optimizer, 1))
        model.codec.weight.grad = torch.ones_like(model.codec.weight)
        with self.assertRaises(ValueError):
            trainer5.clip_s6_gradients(model, optimizer, 1)
        REPORT["nonfinite_and_codec_grad_refused"] = True


class TrainingLoop(unittest.TestCase):
    def test_loop_bitwise_v4_without_overflow(self):
        with patch.multiple(legacy, pack_inputs=pack), \
                patch.multiple(trainer4, SceneModel=TinyModel, pack_inputs=pack), \
                patch.multiple(trainer5, SceneModel=TinyModel, pack_inputs=pack):
            state4, result4 = trainer4.train_s6(*fixture())
            state5, result5 = trainer5.train_s6(*fixture())
        bits(self, state4, state5)
        for key in ("training_seconds",):
            result4.pop(key), result5.pop(key)
        self.assertEqual(result4.pop("gradient_norm_zeroed_count"), result5.pop("gradient_norm_rescaled_count"))
        self.assertEqual(result4.pop("gradient_norm_zeroed_steps"), result5.pop("gradient_norm_rescaled_steps"))
        result5.pop("initialization")
        self.assertEqual(result5.pop("scheduler_horizon"), 20)
        self.assertGreaterEqual(result5.pop("ordinary_clip_count"), 0)
        self.assertTrue(all(isinstance(row.pop("beta1_used"), float) for row in result5["losses"]))
        bits(self, result4, result5)
        REPORT["loop_bitwise_v4"] = True

    def test_prefix_persisted_and_survives_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            identity = {"run": "synthetic", "updates": 40, "interval": 2}
            writer = prefix.PrefixWriter(Path(tmp) / "prefix", identity, 1 << 20)
            calls = {"n": 0}

            def failing_check():
                calls["n"] += 1
                if calls["n"] > 60:
                    raise ValueError("synthetic failure after some validations")

            args = list(fixture(updates=40))
            args[9] = failing_check
            with patch.multiple(legacy, pack_inputs=pack), \
                    patch.multiple(trainer5, SceneModel=TinyModel, pack_inputs=pack):
                with self.assertRaises(ValueError):
                    trainer5.train_s6(*args, on_validation=writer.record, on_failure=writer.record_failure)
            curve, raw = prefix.read_prefix(Path(tmp) / "prefix", identity)
            failure = json.loads((Path(tmp) / "prefix" / prefix.FAILURE).read_bytes())
            self.assertEqual(failure["status"], "FAILED_RUN_PROGRESS")
            self.assertGreaterEqual(failure["last_completed_update"], curve["validations"][-1]["update"])
            self.assertEqual(len(failure["losses"]), failure["last_completed_update"])
            self.assertEqual(failure["phase"], "training")
            self.assertEqual(len(list((Path(tmp) / "prefix").glob("prefix_best_checkpoint_u*.pt"))), 1)
            self.assertEqual(curve["status"], "CALIBRATION_PREFIX_ONLY")
            self.assertGreaterEqual(len(curve["validations"]), 2)
            self.assertFalse(any(p.name.endswith(".pending") for p in (Path(tmp) / "prefix").iterdir()))
            state = torch.load(__import__("io").BytesIO(raw), weights_only=True)
            self.assertIn("linear.weight", state)
            (Path(tmp) / "prefix" / curve["checkpoint"]["name"]).write_bytes(raw[:-1])
            with self.assertRaises(ValueError):
                prefix.read_prefix(Path(tmp) / "prefix")
            with self.assertRaises(ValueError):
                prefix.read_prefix(Path(tmp) / "prefix", dict(identity, updates=80))
            small = prefix.PrefixWriter(Path(tmp) / "small", {"run": "cap", "updates": 20, "interval": 2}, 10)
            with self.assertRaises(ValueError):
                small.record({"validations": [{"update": 2, "V0_ADE": 1.0}], "best_update": 2,
                              "best_V0_ADE": 1.0, "rescaled_count": 0}, {"w": torch.zeros(100)})
            REPORT["prefix"] = {"validations_kept_after_failure": len(curve["validations"]),
                                "best_update": curve["best_update"]}


class ReviewFixes(unittest.TestCase):
    def summary(self, values, best_update, interval=2):
        validations = [{"update": interval * (i + 1), "V0_ADE": v} for i, v in enumerate(values)]
        return {"validations": validations, "best_update": best_update,
                "best_V0_ADE": min(values), "rescaled_count": 0, "ordinary_clip_count": 0}

    def test_interrupted_commit_keeps_previous_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "p"
            writer = prefix.PrefixWriter(root, {"run": "f", "updates": 20, "interval": 2}, 1 << 20)
            writer.record(self.summary([1.0], 2), {"w": torch.ones(3)})
            real = prefix._atomic_write

            def fail_on_curve(path, raw):
                if path.name == prefix.CURVE:
                    raise OSError("synthetic stop between checkpoint and curve")
                return real(path, raw)

            with patch.object(prefix, "_atomic_write", fail_on_curve):
                with self.assertRaises(OSError):
                    writer.record(self.summary([1.0, 0.5], 4), {"w": torch.zeros(3)})
            curve, raw = prefix.read_prefix(root)
            self.assertEqual(curve["best_update"], 2)
            self.assertTrue(torch.equal(torch.load(io.BytesIO(raw), weights_only=True)["w"], torch.ones(3)))
            writer2 = prefix.PrefixWriter(Path(tmp) / "q", {"run": "g", "updates": 20, "interval": 2}, 1 << 20)
            writer2.record(self.summary([1.0], 2), {"w": torch.ones(3)})
            writer2.record(self.summary([1.0, 1.0], 2), None)
            writer2.record(self.summary([1.0, 1.0, 0.2], 6), {"w": torch.zeros(3)})
            curve, _ = prefix.read_prefix(Path(tmp) / "q")
            self.assertEqual(curve["best_update"], 6)
            self.assertEqual(sorted(p.name for p in (Path(tmp) / "q").glob("*.pt")),
                             ["prefix_best_checkpoint_u6.pt"])
        REPORT["prefix_commit_fault_injection"] = True

    def test_cadence_gaps_and_duplicates_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            writer = prefix.PrefixWriter(Path(tmp) / "p", {"run": "c", "updates": 20, "interval": 2}, 1 << 20)
            gap = {"validations": [{"update": 2, "V0_ADE": 1.0}, {"update": 6, "V0_ADE": 0.9}], "best_update": 6,
                   "best_V0_ADE": 0.9, "rescaled_count": 0}
            with self.assertRaises(ValueError):
                writer.record(gap, {"w": torch.ones(1)})
            dup = {"validations": [{"update": 2, "V0_ADE": 1.0}, {"update": 2, "V0_ADE": 0.9}], "best_update": 2,
                   "best_V0_ADE": 0.9, "rescaled_count": 0}
            with self.assertRaises(ValueError):
                writer.record(dup, {"w": torch.ones(1)})
        REPORT["cadence_refusals"] = True

    def test_candidate_u_rule(self):
        def curve(ades, horizon=19200):
            return {"identity": {"updates": horizon, "interval": 960},
                    "validations": [{"update": 960 * (i + 1), "V0_ADE": v} for i, v in enumerate(ades)]}
        a = [1.0, 0.8, 0.7, 0.6, 0.55, 0.50, 0.499, 0.4975, 0.497, 0.4969, 0.4968, 0.4967]
        b = [1.0, 0.9, 0.8, 0.7, 0.65, 0.60, 0.58, 0.56, 0.55, 0.549, 0.548, 0.5475]
        chosen, table = prefix.candidate_u(curve(a), curve(b))
        self.assertEqual(chosen, 11520)
        self.assertEqual([row["status"] for row in table][:3], ["NOT_CONVERGED", "NOT_CONVERGED", "QUALIFIES"])
        self.assertEqual(table[3]["status"], "PREFIX_INCOMPLETE")
        worse = [1.0, 0.9, 1.0, 1.1]
        chosen, table = prefix.candidate_u(curve(worse), curve(worse))
        self.assertEqual(chosen, 3840)
        self.assertTrue(table[0]["negative_improvement"])
        self.assertIsNone(prefix.candidate_u(curve([1.0]), curve([1.0]))[0])
        with self.assertRaises(ValueError):
            prefix.candidate_u(curve(a, horizon=9600), curve(b))
        REPORT["candidate_u_rule"] = True

    def test_init_does_not_reseed_cuda_and_restores_cpu(self):
        ns, config = native_namespace()
        calls = []
        with patch.object(torch.cuda, "manual_seed_all", lambda *a: calls.append(a)), \
                patch.object(torch.cuda, "manual_seed", lambda *a: calls.append(a)):
            torch.manual_seed(1001)
            model = native2.SceneModel(ns, config, "full", "raw_waypoint", None)
            calls.clear()
            before = torch.random.get_rng_state()
            native3.apply_original_init(model, 12345)
            after = torch.random.get_rng_state()
        self.assertEqual(calls, [])
        self.assertTrue(torch.equal(before, after))
        REPORT["init_rng_isolation"] = {"cuda_seed_calls": len(calls), "cpu_state_restored": True}


class OverflowTiny(TinyModel):
    """Finite elements, FP32 total-norm overflow on the third loss call."""
    calls = 0

    def loss(self, packed, target):
        OverflowTiny.calls += 1
        scale = 1e37 if OverflowTiny.calls == 3 else 1.0
        return super().loss(packed, target) * scale


class ReviewTwoFixes(unittest.TestCase):
    def run_failing(self, patches, check=None, on_validation=None):
        reports = []
        args = list(fixture(updates=20))
        if check is not None:
            args[9] = check
        with patch.multiple(legacy, pack_inputs=pack), \
                patch.multiple(trainer5, SceneModel=patches.pop("SceneModel", TinyModel), pack_inputs=pack, **patches):
            with self.assertRaises(Exception):
                trainer5.train_s6(*args, on_validation=on_validation, on_failure=reports.append)
        self.assertEqual(len(reports), 1)
        return reports[0]

    def test_failure_accounting_every_phase(self):
        def boom(*a, **k):
            raise RuntimeError("synthetic")

        class BadModel(TinyModel):
            def __init__(self, *a):
                raise RuntimeError("synthetic construction failure")

        phases = {}
        phases["setup"] = self.run_failing({"SceneModel": BadModel})["phase"]
        phases["flops_measurement"] = self.run_failing({"measure_flops": boom})["phase"]
        calls = {"n": 0}

        def check_fail_mid():
            calls["n"] += 1
            if calls["n"] == 8:
                raise RuntimeError("synthetic mid-training")
        report = self.run_failing({}, check=check_fail_mid)
        phases["training"] = report["phase"]
        self.assertEqual(len(report["losses"]), report["last_completed_update"])
        phases["validation_persistence"] = self.run_failing({}, on_validation=boom)["phase"]
        phases["finalization"] = self.run_failing({"_finish": boom})["phase"]
        self.assertEqual(phases, {"setup": "setup", "flops_measurement": "flops_measurement",
                                  "training": "training", "validation_persistence": "training",
                                  "finalization": "finalization"})
        REPORT["failure_phases"] = phases

    def test_overflow_then_failure_keeps_event_details(self):
        OverflowTiny.calls = 0
        calls = {"n": 0}

        def check_fail_late():
            calls["n"] += 1
            if calls["n"] == 12:
                raise RuntimeError("synthetic failure after an overflow")
        report = self.run_failing({"SceneModel": OverflowTiny}, check=check_fail_late)
        self.assertEqual(report["rescaled_count"], 1)
        event = report["rescaled_steps"][0]
        self.assertEqual(event["total_gradient_norm_fp32"], "+inf")
        self.assertTrue(math.isfinite(event["total_gradient_norm_fp64"]))
        self.assertGreater(len(event["top_parameter_norms"]), 0)
        self.assertTrue(all("beta1_used" in row for row in report["losses"]))
        self.assertIsNotNone(report["accounting"])
        REPORT["overflow_then_failure"] = {"rescaled_update": event["update"],
                                           "last_completed_update": report["last_completed_update"]}

    def test_ordinary_clip_count_exact_threshold(self):
        for norm, expected in ((5.0, 0), (4.99, 0), (5.01, 1)):
            model = nn.Linear(1, 1, bias=False)
            model.weight.grad = torch.tensor([[norm]])
            counts = {"ordinary_clipped": 0}
            trainer5.clip_s6_gradients(model, torch.optim.AdamW(model.parameters()), 1, counts)
            self.assertEqual(counts["ordinary_clipped"], expected, norm)
        REPORT["ordinary_clip_threshold"] = True

    def test_pending_and_orphan_cleanup(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "p"
            writer = prefix.PrefixWriter(root, {"run": "o", "updates": 20, "interval": 2}, 1 << 20)
            writer.record({"validations": [{"update": 2, "V0_ADE": 1.0}], "best_update": 2,
                           "best_V0_ADE": 1.0, "rescaled_count": 0}, {"w": torch.ones(2)})
            with patch.object(prefix.os, "replace", side_effect=OSError("synthetic replace failure")):
                with self.assertRaises(OSError):
                    writer.record({"validations": [{"update": 2, "V0_ADE": 1.0}, {"update": 4, "V0_ADE": 0.5}],
                                   "best_update": 4, "best_V0_ADE": 0.5, "rescaled_count": 0}, {"w": torch.zeros(2)})
            self.assertEqual([p.name for p in root.iterdir() if p.name.endswith(".pending")], [])
            real = prefix._atomic_write

            def fail_on_curve(path, raw):
                if path.name == prefix.CURVE:
                    raise OSError("synthetic")
                return real(path, raw)
            with patch.object(prefix, "_atomic_write", fail_on_curve):
                with self.assertRaises(OSError):
                    writer.record({"validations": [{"update": 2, "V0_ADE": 1.0}, {"update": 4, "V0_ADE": 0.5}],
                                   "best_update": 4, "best_V0_ADE": 0.5, "rescaled_count": 0}, {"w": torch.zeros(2)})
            self.assertEqual(len(list(root.glob("*.pt"))), 2)  # committed + orphan
            writer.record({"validations": [{"update": 2, "V0_ADE": 1.0}, {"update": 4, "V0_ADE": 0.5},
                                           {"update": 6, "V0_ADE": 0.4}],
                           "best_update": 6, "best_V0_ADE": 0.4, "rescaled_count": 0}, {"w": torch.full((2,), 3.0)})
            self.assertEqual(sorted(p.name for p in root.glob("*.pt")), ["prefix_best_checkpoint_u6.pt"])
            prefix.read_prefix(root)
        REPORT["pending_and_orphan_cleanup"] = True


if __name__ == "__main__":
    assert sys.executable == "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python", sys.executable
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    REPORT["python"] = sys.version.split()[0]
    REPORT["torch"] = torch.__version__
    REPORT["status"] = "PASS" if program.result.wasSuccessful() else "FAIL"
    text = json.dumps(REPORT, indent=1, sort_keys=True)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)
