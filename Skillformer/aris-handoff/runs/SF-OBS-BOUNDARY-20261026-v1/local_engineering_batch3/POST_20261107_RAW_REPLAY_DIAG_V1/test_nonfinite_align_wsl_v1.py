"""CPU synthetic tests of the actual S6 training loop and Lightning clip behavior."""
from __future__ import annotations

import ast
import copy
import hashlib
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
sys.path[:0] = [str(HERE), str(ROOT / "aris-handoff/tools")]

import torch
from torch import nn

import formal_calibration_run_v8 as calibration
import formal_native_model_v2 as native
import formal_s6_train_v2 as legacy
import formal_s6_train_v4 as aligned
import formal_training_boundary_v9 as boundary
import formal_training_run_v9 as run

torch.set_num_threads(1)
CPU = torch.device("cpu")


def lightning_clip(optimizer):
    # The installed package import fails in torchvision::nms. Execute just the
    # two original methods from the installed source, with no method rewrites.
    site = Path(sys.prefix) / f"lib/python{sys.version_info.major}.{sys.version_info.minor}/site-packages"
    namespace = {"torch": torch}
    for package, name in (("lightning_fabric", "main_params"), ("pytorch_lightning", "clip_grad_by_norm")):
        path = site / package / "plugins/precision/precision.py"
        raw = path.read_bytes()
        tree = ast.parse(raw, filename=str(path))
        cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "Precision")
        method = next(node for node in cls.body if isinstance(node, ast.FunctionDef) and node.name == name)
        future = ast.parse("from __future__ import annotations").body
        selected = ast.Module(body=[*future, method], type_ignores=[])
        exec(compile(selected, str(path), "exec"), namespace)
        print(f"Lightning {name} source {hashlib.sha256(raw).hexdigest()} {path}:{method.lineno}", flush=True)
    original = type("PrecisionMethods", (), {name: namespace[name] for name in ("main_params", "clip_grad_by_norm")})
    original().clip_grad_by_norm(optimizer, 5.0)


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


def fixture():
    generator = torch.Generator().manual_seed(31)
    inputs = list(torch.randn(37, 2, generator=generator))
    targets = torch.randn(37, 30, 2, generator=generator)
    spec = {"seed": 1001, "head": "raw_waypoint", "learning_rate": 3e-4, "updates": 20,
            "q": "full", "shared_resource_timing": False}
    return {}, None, inputs, targets, inputs[:3], targets[:3], spec, None, CPU, lambda: None


class NonfiniteAlignment(unittest.TestCase):
    def bits(self, a, b):
        self.assertIs(type(a), type(b))
        if isinstance(a, torch.Tensor):
            self.assertEqual((a.dtype, a.shape), (b.dtype, b.shape))
            self.assertEqual(a.detach().numpy().tobytes(), b.detach().numpy().tobytes())
        elif isinstance(a, dict):
            self.assertEqual(set(a), set(b))
            for key in a:
                self.bits(a[key], b[key])
        elif isinstance(a, (tuple, list)):
            self.assertEqual(len(a), len(b))
            for x, y in zip(a, b):
                self.bits(x, y)
        elif isinstance(a, float):
            self.assertEqual(struct.pack("!d", a), struct.pack("!d", b))
        else:
            self.assertEqual(a, b)

    def test_finite_steps_v2_bitwise(self):
        with patch.multiple(legacy, SceneModel=TinyModel, pack_inputs=pack), \
                patch.multiple(aligned, SceneModel=TinyModel, pack_inputs=pack):
            first, old = legacy.train_s6(*fixture())
            second, new = aligned.train_s6(*fixture())
        self.bits(first, second)
        self.assertEqual(new.pop("gradient_norm_zeroed_count"), 0)
        self.assertEqual(new.pop("gradient_norm_zeroed_steps"), [])
        old.pop("training_seconds")
        new.pop("training_seconds")
        self.bits(old, new)

    def test_overflow_bitwise_lightning_adamw_onecycle(self):
        models = [nn.ParameterList([nn.Parameter(torch.tensor([1.0, -2.0])) for _ in range(12)])
                  for _ in range(3)]
        opts = [torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-4, eps=1e-4) for model in models]
        schedules = [torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=3e-4, total_steps=20) for opt in opts]
        for model, opt, schedule in zip(models, opts, schedules):
            for param in model:
                param.grad = torch.tensor([3., -4.])
            torch.nn.utils.clip_grad_norm_(model.parameters(), 5., error_if_nonfinite=True)
            opt.step()
            schedule.step()
            opt.zero_grad()
            for index, param in enumerate(model, 1):
                param.grad = torch.tensor([index * 1e20, -index * 1e20])
        prior = [p.detach().clone() for p in models[0]]
        self.assertTrue(all(bool(torch.isfinite(p.grad).all()) for p in models[0]))
        self.assertTrue(torch.nn.utils.get_total_norm([p.grad for p in models[0]]).isinf())
        event = aligned.clip_s6_gradients(models[0], 2)
        lightning_clip(opts[1])
        torch.nn.utils.clip_grad_norm_(models[2].parameters(), 5., error_if_nonfinite=False)
        for group in zip(*[list(model.parameters()) for model in models]):
            self.assertEqual(group[0].grad.count_nonzero().item(), 0)
            self.bits(group[0].grad, group[1].grad)
            self.bits(group[0].grad, group[2].grad)
        for opt, schedule in zip(opts, schedules):
            opt.step()
            schedule.step()
        self.assertFalse(torch.equal(prior[0], models[0][0]))
        for i in (1, 2):
            self.bits(models[0].state_dict(), models[i].state_dict())
            self.bits(opts[0].state_dict(), opts[i].state_dict())
            self.bits(schedules[0].state_dict(), schedules[i].state_dict())
        self.assertEqual(schedules[0].last_epoch, 2)
        self.assertEqual((event["update"], event["total_gradient_norm"]), (2, "+inf"))
        top = event["top_parameter_norms"]
        self.assertEqual([entry["parameter"] for entry in top], [str(i) for i in range(11, 1, -1)])
        self.assertAlmostEqual(top[0]["norm"] / 1e20, 12 * math.sqrt(2), places=5)

    def test_real_loop_reports_overflow_and_continues(self):
        class Overflow(TinyModel):
            def __init__(self, *unused):
                super().__init__()
                self.step = 0
                self.linear.weight.register_hook(self.inject)

            def inject(self, grad):
                self.step += 1
                # First call is the existing FLOPs measurement.
                return torch.full_like(grad, 1e20) if self.step in (2, 4) else grad

        seen = []
        with patch.multiple(aligned, SceneModel=Overflow, pack_inputs=pack), patch.object(legacy, "pack_inputs", pack):
            _, result = aligned.train_s6(*fixture(), record_zeroed=seen.append)
        self.assertEqual(result["actual_updates"], 20)
        self.assertEqual(result["gradient_norm_zeroed_count"], 2)
        self.assertEqual([r["update"] for r in seen], [1, 3])
        self.assertEqual(result["gradient_norm_zeroed_steps"], seen)
        self.assertEqual(len(result["validations"]), 20)

    def test_nonfinite_elements_refused_before_clip(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            model = nn.ParameterList([nn.Parameter(torch.ones(2))])
            model[0].grad = torch.tensor([1.0, bad])
            with self.subTest(bad=bad), patch.object(torch.nn.utils, "clip_grad_norm_") as clip:
                with self.assertRaisesRegex(ValueError, "nonfinite S6 gradient element at update 9"):
                    aligned.clip_s6_gradients(model, 9)
                clip.assert_not_called()

    def test_actual_loop_stops_before_step_on_nonfinite_loss_or_gradient(self):
        class BadLoss(TinyModel):
            def loss(self, packed, target):
                return super().loss(packed, target) * float("inf")

        class BadGradient(TinyModel):
            def __init__(self, *unused):
                super().__init__()
                self.linear.weight.register_hook(lambda grad: torch.full_like(grad, float("nan")))

        for model, message in ((BadLoss, "nonfinite S6 loss"), (BadGradient, "nonfinite S6 gradient element")):
            with self.subTest(model=model), patch.multiple(aligned, SceneModel=model, pack_inputs=pack,
                                                          measure_flops=lambda *_: {}), \
                    patch.object(torch.optim.AdamW, "step", autospec=True) as step:
                with self.assertRaisesRegex(ValueError, message):
                    aligned.train_s6(*fixture())
                step.assert_not_called()

    def test_amendment_gate_refuses_live_preregistration_before_worker_load(self):
        prereg = json.loads((ROOT / "aris-handoff/config/preregistration.json").read_bytes())
        for entry in (boundary.registered_constants, lambda doc: run.training_worker({"prereg": doc}, None)):
            with self.assertRaisesRegex(ValueError, "exact nonfinite amendment"):
                entry(prereg)
        trial = copy.deepcopy(prereg)
        trial["unresolved"]["training_updates_optimizer_scheduler_precision"]["decision"][
            "nonfinite_step_handling"] = boundary.NONFINITE_RULE
        boundary.registered_constants(trial)
        self.assertIs(calibration.training_worker, run.training_worker)

    def test_actual_worker_persists_log_and_marks_failed_candidate(self):
        class Inputs(list):
            @property
            def record_ids(self):
                return [f"fixture-{i}" for i in range(len(self))]

            def recheck(self):
                pass

        class WorkerModel(TinyModel):
            def __init__(self, *_):
                super().__init__()
                self.calls = 0
                self.linear.weight.register_hook(self.inject)

            def inject(self, grad):
                self.calls += 1
                # First call belongs to the FLOPs measurement.
                if self.calls == 2:
                    return torch.full_like(grad, 1e20)
                if fail and self.calls == 3:
                    return torch.full_like(grad, float("inf"))
                return grad

        _, _, d0, dy, v0, vy, spec, *_ = fixture()
        spec = dict(spec, kind="s6", device="cpu")
        prereg = {"unresolved": {"training_updates_optimizer_scheduler_precision": {
            "decision": {"nonfinite_step_handling": boundary.NONFINITE_RULE}}}}
        request = {"training": spec, "model_sources": {}, "limits": {"output_bytes": 1 << 20},
                   "attempt_id": "test", "contract_id": "test", "training_code_sha256": {},
                   "code_sha256": {}, "data_artifacts": {}}
        with tempfile.TemporaryDirectory() as folder:
            for fail in (False, True):
                output = Path(folder) / str(fail)
                scope = {"request": request, "prereg": prereg, "authorization_key": "calibration_pilot",
                         "output": str(output), "auth": {"expires_at": None},
                         "hashes": {"freeze": "fixture", "request": "fixture"}}
                with patch.object(native, "native_types", return_value=({}, None)), \
                        patch.object(run, "load_d0_v0", return_value={"D0": (Inputs(d0), dy), "V0": (Inputs(v0), vy)}), \
                        patch.object(run, "check_budget"), patch.multiple(aligned, SceneModel=WorkerModel, pack_inputs=pack), \
                        patch.object(legacy, "pack_inputs", pack):
                    if fail:
                        with self.assertRaisesRegex(ValueError, r"nonfinite S6 gradient element.*zeroed_count=1"):
                            run.training_worker(scope, None)
                    else:
                        result = run.training_worker(scope, None)
                raw = (output / "gradient_norm_zeroed.jsonl").read_bytes()
                records = [json.loads(line) for line in raw.splitlines()]
                self.assertEqual([row["update"] for row in records], [1])
                if fail:
                    self.assertEqual({p.name for p in output.iterdir()}, {"gradient_norm_zeroed.jsonl"})
                else:
                    provenance = json.loads((output / "provenance.json").read_bytes())["result"]
                    self.assertEqual(provenance["gradient_norm_zeroed_count"], 1)
                    self.assertEqual(provenance["gradient_norm_zeroed_steps"], records)
                    self.assertEqual(provenance["gradient_norm_zeroed_log"]["sha256"], hashlib.sha256(raw).hexdigest())
                    self.assertEqual(result["artifact_bytes"], sum(p.stat().st_size for p in output.iterdir()))


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}, torch {torch.__version__}, CPU, {sys.executable}", flush=True)
    unittest.main(verbosity=2)
