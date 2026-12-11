"""CPU tests of the real run v10 training_worker and boundary v10 rule check (synthetic data).

/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_worker_layer_wsl_v1.py [REPORT.json]
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
STAB = HERE.parent / "POST_20261107_STABILIZATION_V1"
sys.path[:0] = [str(HERE), str(STAB), str(ROOT / "aris-handoff/tools")]

import torch
from torch import nn

import formal_native_model_v2 as native
import formal_prefix_artifacts_v1 as prefix
import formal_s6_train_v2 as legacy
import formal_s6_train_v5 as trainer
import formal_training_boundary_v10 as boundary
import formal_training_run_v10 as run

torch.set_num_threads(1)
PREREG = json.loads((ROOT / "aris-handoff/config/preregistration.json").read_bytes())
REPORT = {}


class TinyModel(nn.Module):
    def __init__(self, *unused):
        super().__init__()
        self.linear = nn.Linear(2, 60)
        self.dropout = nn.Dropout(0.1)
        self.codec = None

    def predict(self, packed):
        return self.linear(self.dropout(packed)).reshape(-1, 30, 2), None

    def loss(self, packed, target):
        return torch.nn.functional.smooth_l1_loss(self.predict(packed)[0], target)


def pack(rows, device):
    return torch.stack(rows).to(device)


class Inputs(list):
    @property
    def record_ids(self):
        return [f"fixture-{i}" for i in range(len(self))]

    def recheck(self):
        pass


def make_model(fail_at=None):
    class WorkerModel(TinyModel):
        def __init__(self, *unused):
            super().__init__()
            self.calls = 0
            self.linear.weight.register_hook(self.inject)

        def inject(self, grad):
            self.calls += 1
            if self.calls == 3:  # call 1 is the FLOPs probe; overflow the FP32 total norm once
                return torch.full_like(grad, 1e20)
            if fail_at is not None and self.calls == fail_at:
                return torch.full_like(grad, float("inf"))
            return grad
    return WorkerModel


def scope_for(output):
    generator = torch.Generator().manual_seed(31)
    d0 = Inputs(torch.randn(37, 2, generator=generator))
    dy = torch.randn(37, 30, 2, generator=generator)
    v0, vy = Inputs(list(d0[:3])), dy[:3]
    spec = {"seed": 1001, "head": "raw_waypoint", "learning_rate": 3e-4, "updates": 40, "q": "full",
            "shared_resource_timing": False, "kind": "s6", "device": "cpu"}
    request = {"training": spec, "model_sources": {}, "attempt_id": "worker-test", "contract_id": "test",
               "training_code_sha256": {}, "code_sha256": {}, "data_artifacts": {},
               "limits": {"seconds": 60, "output_bytes": 1 << 20}}
    scope = {"request": request, "prereg": PREREG, "authorization_key": "calibration_pilot",
             "output": str(output), "auth": {"expires_at": None},
             "hashes": {"freeze": "fixture", "request": "fixture", "preregistration": "fixture-prereg"}}
    return scope, {"D0": (d0, dy), "V0": (v0, vy)}


def run_worker(output, fail_at=None):
    scope, data = scope_for(output)
    with patch.object(native, "native_types", return_value=({}, None)), \
            patch.object(run, "load_d0_v0", return_value=data), patch.object(run, "check_budget"), \
            patch.multiple(trainer, SceneModel=make_model(fail_at), pack_inputs=pack), \
            patch.object(legacy, "pack_inputs", pack):
        return run.training_worker(scope, None)


class WorkerLayer(unittest.TestCase):
    def test_success_with_rescale_prefix_and_provenance(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            result = run_worker(output)
            self.assertEqual(result["status"], "CANDIDATE_WRITTEN")
            names = {p.name for p in output.iterdir()}
            self.assertEqual(names, {"checkpoint.pt", "provenance.json", "gradient_norm_rescaled.jsonl", "prefix"})
            log = (output / "gradient_norm_rescaled.jsonl").read_bytes()
            events = [json.loads(line) for line in log.splitlines()]
            self.assertEqual([e["update"] for e in events], [2])  # hook call 1 = FLOPs probe, 3 = update 2
            self.assertEqual(events[0]["total_gradient_norm_fp32"], "+inf")
            provenance = json.loads((output / "provenance.json").read_bytes())
            res = provenance["result"]
            self.assertEqual(res["gradient_norm_rescaled_count"], 1)
            self.assertEqual(res["gradient_norm_rescaled_log"]["sha256"], hashlib.sha256(log).hexdigest())
            checkpoint = (output / "checkpoint.pt").read_bytes()
            pin = provenance["prefix"]
            self.assertEqual(pin["checkpoint"]["sha256"], hashlib.sha256(checkpoint).hexdigest())
            curve_raw = (output / "prefix" / "prefix_curve.json").read_bytes()
            self.assertEqual(pin["curve"]["sha256"], hashlib.sha256(curve_raw).hexdigest())
            curve, _ = prefix.read_prefix(output / "prefix")
            self.assertEqual(curve["validations"], res["validations"])
            self.assertEqual(len(curve["validations"]), 20)
            self.assertEqual(curve["identity"]["interval"], 2)
            self.assertEqual(result["artifact_bytes"],
                             sum(p.stat().st_size for p in output.iterdir() if p.is_file()))
            self.assertTrue(all("beta1_used" in row for row in res["losses"]))
            REPORT["success"] = {"files": sorted(names), "torch_save_bytes_identical": True,
                                 "best_update": res["best_update"], "rescaled": 1}

    def test_failure_keeps_prefix_failure_record_and_log(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            with self.assertRaisesRegex(ValueError, r"nonfinite S6 gradient element.*rescaled_count=1"):
                run_worker(output, fail_at=12)
            names = {p.name for p in output.iterdir()}
            self.assertEqual(names, {"gradient_norm_rescaled.jsonl", "prefix"})
            curve, _ = prefix.read_prefix(output / "prefix")
            failure = json.loads((output / "prefix" / prefix.FAILURE).read_bytes())
            self.assertEqual(failure["status"], "FAILED_RUN_PROGRESS")
            self.assertEqual(failure["phase"], "training")
            self.assertEqual(failure["rescaled_count"], 1)
            self.assertGreaterEqual(failure["last_completed_update"], curve["validations"][-1]["update"])
            REPORT["failure"] = {"files": sorted(names), "validations_kept": len(curve["validations"]),
                                 "last_completed_update": failure["last_completed_update"]}


class BoundaryRules(unittest.TestCase):
    def test_live_prereg_accepted_and_changes_refused(self):
        boundary.require_stabilization_rules(PREREG)
        boundary.registered_constants(PREREG)
        for key in boundary.STABILIZATION_RULES:
            changed = copy.deepcopy(PREREG)
            decision = changed["unresolved"]["training_updates_optimizer_scheduler_precision"]["decision"]
            decision[key] = "tampered"
            with self.assertRaises(ValueError):
                boundary.require_stabilization_rules(changed)
        old = copy.deepcopy(PREREG)
        old_decision = old["unresolved"]["training_updates_optimizer_scheduler_precision"]["decision"]
        del old_decision["initialization"]
        with self.assertRaises(ValueError):
            boundary.require_stabilization_rules(old)
        self.assertIn("formal_s6_train_v5.py", boundary.TRAINING_FILES)
        self.assertIn("formal_native_model_v3.py", boundary.TRAINING_FILES)
        self.assertIn("formal_prefix_artifacts_v1.py", boundary.TRAINING_FILES)
        REPORT["boundary_rules"] = True


if __name__ == "__main__":
    assert sys.executable == "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python", sys.executable
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    REPORT.update(status="PASS" if program.result.wasSuccessful() else "FAIL",
                  python=sys.version.split()[0], torch=torch.__version__)
    text = json.dumps(REPORT, indent=1, sort_keys=True)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)
