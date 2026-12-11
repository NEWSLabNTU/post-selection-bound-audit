"""CPU tests for the deployment-review-1 fixes on the real run v11 worker and prefix v2 (synthetic data).

Blocking 1: storage allowance enforced before every write (peak occupancy measured), failure-record
cap, production-horizon failure history size, nonfinite tokens. Blocking 2: worker_finalization
failure records for post-training deadline, input recheck, output budget and artifact-write faults.
Blocking 3: real failure outputs validated by stabilization_artifacts_v2 and contradictory edits refused.
/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_fix1_worker_wsl_v1.py [REPORT.json]
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import pathlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
STAB = HERE.parent / "POST_20261107_STABILIZATION_V1"
sys.path[:0] = [str(HERE), str(STAB), str(ROOT / "aris-handoff/tools"), str(HERE.parent / "POST_20261106_SHARED_GPU_V1")]

import torch  # noqa: E402
from torch import nn  # noqa: E402

import formal_native_model_v2 as native  # noqa: E402
import formal_prefix_artifacts_v2 as prefix  # noqa: E402
import formal_s6_train_v2 as legacy  # noqa: E402
import formal_s6_train_v5 as trainer  # noqa: E402
import formal_training_boundary_v11 as boundary  # noqa: E402
import formal_training_run_v11 as run  # noqa: E402
import stabilization_artifacts_v2 as art  # noqa: E402

torch.set_num_threads(1)
PREREG = json.loads((ROOT / "aris-handoff/config/preregistration.json").read_bytes())
CODEC = {"sha256": "c" * 64, "path": "/synthetic/checkpoint.pt"}
REPORT = {}


class TinyModel(nn.Module):
    def __init__(self, *unused):
        super().__init__()
        self.linear = nn.Linear(2, 60)
        self.dropout = nn.Dropout(0.1)
        self.codec = None
        self.calls = 0
        self.linear.weight.register_hook(self.inject)

    def inject(self, grad):
        self.calls += 1
        if self.calls == 3:  # call 1 is the FLOPs probe; overflow the FP32 total norm at update 2
            return torch.full_like(grad, 1e20)
        if FAIL_AT["call"] is not None and self.calls == FAIL_AT["call"]:
            return torch.full_like(grad, float("inf"))
        return grad

    def predict(self, packed):
        return self.linear(self.dropout(packed)).reshape(-1, 30, 2), None

    def loss(self, packed, target):
        return torch.nn.functional.smooth_l1_loss(self.predict(packed)[0], target)


FAIL_AT = {"call": None}
CODEC_LOADS = []


def pack(rows, device):
    return torch.stack(rows).to(device)


class Inputs(list):
    fail_recheck = False

    @property
    def record_ids(self):
        return [f"fixture-{i}" for i in range(len(self))]

    def recheck(self):
        if Inputs.fail_recheck:
            raise ValueError("synthetic input recheck failure")


def scope_for(output, head, output_bytes):
    generator = torch.Generator().manual_seed(31)
    d0 = Inputs(torch.randn(37, 2, generator=generator))
    dy = torch.randn(37, 30, 2, generator=generator)
    v0, vy = Inputs(list(d0[:3])), dy[:3]
    spec = {"seed": 1001, "head": head, "learning_rate": 3e-4, "updates": 40, "q": "full",
            "shared_resource_timing": False, "kind": "s6", "device": "cpu"}
    request = {"training": spec, "model_sources": {}, "attempt_id": "fix1-test", "contract_id": "test",
               "training_code_sha256": {}, "code_sha256": {}, "data_artifacts": {}, "codec": dict(CODEC),
               "limits": {"seconds": 60, "output_bytes": output_bytes}}
    scope = {"request": request, "prereg": PREREG, "authorization_key": "calibration_pilot",
             "output": str(output), "auth": {"expires_at": None},
             "hashes": {"freeze": "fixture", "request": "fixture", "preregistration": "fixture-prereg"}}
    return scope, {"D0": (d0, dy), "V0": (v0, vy)}


def run_worker(output, *, head="raw_waypoint", output_bytes=1 << 20, fail_call=None, budget=None, write_fault=False):
    scope, data = scope_for(output, head, output_bytes)
    FAIL_AT["call"] = fail_call
    CODEC_LOADS.clear()
    state = {"trained": False}
    real_train = trainer.train_s6

    def train(*args, **kwargs):
        value = real_train(*args, **kwargs)
        state["trained"] = True
        return value

    def check_budget(*unused):
        if budget == "after_training" and state["trained"]:
            raise ValueError("synthetic deadline after training")

    real_write = pathlib.Path.write_bytes

    def write_bytes(self, data):
        if write_fault and self.name == "provenance.json":
            raise OSError("synthetic artifact write failure")
        return real_write(self, data)

    with patch.object(native, "native_types", return_value=({"TrajectoryVAE": lambda: None}, None)), \
            patch.object(run, "load_d0_v0", return_value=data), patch.object(run, "check_budget", check_budget), \
            patch.object(run, "load_codec_checkpoint", side_effect=lambda *a, **k: CODEC_LOADS.append(1) or object()), \
            patch.multiple(trainer, SceneModel=TinyModel, pack_inputs=pack, train_s6=train), \
            patch.object(legacy, "pack_inputs", pack), patch.object(pathlib.Path, "write_bytes", write_bytes):
        try:
            return run.training_worker(scope, None), scope["request"]
        except (ValueError, OSError) as exc:
            return exc, scope["request"]


def failure_summary(output, request):
    read = lambda name: (output / name).read_bytes() if (output / name).exists() else None
    return art.validate_prefix_failure(read(art.CURVE), read(art.FAILURE), read(art.LOG), request["training"],
                                       "fixture-prereg", request["attempt_id"], request["codec"])


class StorageAllowance(unittest.TestCase):
    def test_formula_matches_acceptance_side(self):
        self.assertEqual(prefix.storage_cap(46137344), art.prefix_storage_bytes(46137344), 110100480)
        REPORT["storage_formula"] = 110100480

    def test_peak_occupancy_bounded_and_preflight_refusal(self):
        with tempfile.TemporaryDirectory() as folder:
            identity = {"updates": 40, "interval": 2}
            writer = prefix.PrefixWriter(Path(folder) / "p", identity, 4096)
            peaks = []
            real = prefix._atomic_write

            def measured(path, raw):
                pending_peak = writer._usage() + len(raw)
                peaks.append(pending_peak)
                return real(path, raw)

            with patch.object(prefix, "_atomic_write", measured):
                state = {"w": torch.zeros(64)}
                writer.record({"validations": [{"update": 2, "V0_ADE": 3.0}], "best_update": 2, "best_V0_ADE": 3.0,
                               "rescaled_count": 0, "ordinary_clip_count": 0}, state)
                writer.record({"validations": [{"update": 2, "V0_ADE": 3.0}, {"update": 4, "V0_ADE": 2.0}],
                               "best_update": 4, "best_V0_ADE": 2.0, "rescaled_count": 0, "ordinary_clip_count": 0},
                              {"w": torch.ones(64)})
            self.assertLessEqual(max(peaks), writer.storage_cap)
            committed = sorted(p.name for p in writer.root.iterdir())
            writer.storage_cap = writer._usage() + 10  # the next checkpoint cannot fit
            with self.assertRaisesRegex(ValueError, "prefix storage budget exceeded"):
                writer.record({"validations": [{"update": 2, "V0_ADE": 3.0}, {"update": 4, "V0_ADE": 2.0},
                                               {"update": 6, "V0_ADE": 1.0}], "best_update": 6, "best_V0_ADE": 1.0,
                               "rescaled_count": 0, "ordinary_clip_count": 0}, {"w": torch.full((64,), 2.0)})
            self.assertEqual(sorted(p.name for p in writer.root.iterdir()), committed)  # nothing new written
            prefix.read_prefix(writer.root)
            REPORT["peak_occupancy"] = {"max_bytes": max(peaks), "storage_cap": 2 * 4096 + (17 << 20),
                                        "refused_before_write": True}

    def test_interrupted_commit_then_failure_record_within_allowance(self):
        with tempfile.TemporaryDirectory() as folder:
            identity = {"updates": 19200, "interval": 960}
            writer = prefix.PrefixWriter(Path(folder) / "p", identity, 1 << 16)
            first = {"validations": [{"update": 960, "V0_ADE": 3.0}], "best_update": 960, "best_V0_ADE": 3.0,
                     "rescaled_count": 0, "ordinary_clip_count": 0}
            writer.record(first, {"w": torch.zeros(4000)})
            real = prefix._atomic_write

            def fail_curve(path, raw):
                if path.name == prefix.CURVE:
                    raise OSError("synthetic interruption before curve publication")
                return real(path, raw)

            with patch.object(prefix, "_atomic_write", fail_curve), self.assertRaises(OSError):
                writer.record(dict(first, validations=first["validations"] + [{"update": 1920, "V0_ADE": 2.0}],
                                   best_update=1920, best_V0_ADE=2.0), {"w": torch.ones(4000)})
            self.assertEqual(len(list(writer.root.glob("prefix_best_checkpoint_u*.pt"))), 2)  # committed + orphan
            losses = [{"update": i, "loss": 1.0 + i * 1e-6, "learning_rate_used": 3e-4, "beta1_used": 0.95}
                      for i in range(1, 19201)]
            writer.record_failure({"error": "synthetic", "phase": "training", "last_completed_update": 19200,
                                   "scheduler_horizon": 19200, "losses": losses,
                                   "validations": [{"update": 960 * k, "V0_ADE": 1.0} for k in range(1, 20)]
                                   + [{"update": 19200, "V0_ADE": float("nan")}],
                                   "rescaled_count": 0, "ordinary_clip_count": 5, "accounting": {},
                                   "training_seconds": 1.0, "job_seconds": 2.0, "worker_seconds": 3.0,
                                   "rescaled_log": {"name": art.LOG, "count": 0, "bytes": 0, "sha256": None,
                                                    "events_match_log": True}})
            size = (writer.root / prefix.FAILURE).stat().st_size
            self.assertLess(size, prefix.FAILURE_RECORD_CAP)
            self.assertLessEqual(writer._usage(), writer.storage_cap)
            record = json.loads((writer.root / prefix.FAILURE).read_bytes())
            self.assertEqual(record["validations"][-1]["V0_ADE"], "NaN")
            with self.assertRaisesRegex(ValueError, "failure record exceeds its cap"):
                writer.record_failure({"error": "x" * (prefix.FAILURE_RECORD_CAP + 1)})
            REPORT["production_horizon_failure_record"] = {"bytes": size, "two_checkpoints_kept": True,
                                                           "nonfinite_token": "NaN"}


class WorkerFinalization(unittest.TestCase):
    def check_record(self, output, request, label):
        self.assertTrue((output / art.FAILURE).exists(), label)
        record = json.loads((output / art.FAILURE).read_bytes())
        self.assertEqual(record["phase"], "worker_finalization", label)
        self.assertEqual(record["last_completed_update"], 40)
        self.assertEqual(len(record["losses"]), 40)
        self.assertEqual(len(record["validations"]), 20)
        self.assertTrue(record["rescaled_log"]["events_match_log"])
        summary = failure_summary(output, request)
        self.assertEqual(summary["rescale_log"]["events"], 1)
        return summary

    def test_four_post_training_faults_record_progress(self):
        Inputs.fail_recheck = False
        with tempfile.TemporaryDirectory() as folder:
            ok, _ = run_worker(Path(folder) / "ok")
            checkpoint = (Path(folder) / "ok" / "checkpoint.pt").stat().st_size
        cases = {}
        for label, kwargs in (("deadline", {"budget": "after_training"}), ("recheck", {}),
                              ("output_budget", {"output_bytes": checkpoint + 600}),
                              ("artifact_write", {"write_fault": True})):
            Inputs.fail_recheck = label == "recheck"
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "out"
                error, request = run_worker(output, **kwargs)
                Inputs.fail_recheck = False
                self.assertIsInstance(error, (ValueError, OSError), label)
                cases[label] = {"error": str(error)[:80], "summary": self.check_record(output, request, label)["failure_record"]}
        self.assertEqual(ok["status"], "CANDIDATE_WRITTEN")
        REPORT["worker_finalization_faults"] = cases


class FailureEvidence(unittest.TestCase):
    def test_real_training_failure_validates_and_contradictions_refused(self):
        for head in ("raw_waypoint", "output_only_frozen_D"):
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "out"
                error, request = run_worker(output, head=head, fail_call=12)
                self.assertIsInstance(error, ValueError)
                summary = failure_summary(output, request)
                self.assertEqual(summary["failure_record"]["phase"], "training")
                self.assertEqual(summary["failure_record"]["last_completed_update"], 10)
                curve, record = (output / art.CURVE).read_bytes(), json.loads((output / art.FAILURE).read_bytes())
                log = (output / art.LOG).read_bytes()
                spec, attempt = request["training"], request["attempt_id"]

                def check(curve_raw, record_value, log_raw):
                    return art.validate_prefix_failure(curve_raw, None if record_value is None else
                                                       art.canonical(record_value), log_raw, spec,
                                                       "fixture-prereg", attempt, request["codec"])

                future = json.loads(log)
                future["update"] = 30  # beyond last completed (10) + the one update in progress
                future_log = art.canonical(future)
                moved = copy.deepcopy(record)
                moved["rescaled_log"].update(bytes=len(future_log), sha256=hashlib.sha256(future_log).hexdigest())
                bad = {"future_event": (curve, moved, future_log)}
                for key in ("worker_seconds", "ordinary_clip_count", "accounting"):
                    changed = copy.deepcopy(record)
                    del changed[key]
                    bad["missing_" + key] = (curve, changed, log)
                changed = copy.deepcopy(record)
                del changed["losses"][3]["loss"]
                bad["loss_row_incomplete"] = (curve, changed, log)
                changed = copy.deepcopy(record)
                changed["validations"] = changed["validations"][:-2]
                bad["validation_progress"] = (curve, changed, log)
                changed = copy.deepcopy(record)
                changed["phase"] = "setup"
                bad["phase_progress"] = (curve, changed, log)
                changed = copy.deepcopy(record)
                changed["rescaled_log"]["events_match_log"] = False
                bad["events_not_logged"] = (curve, changed, log)
                bad["log_differs_from_reference"] = (curve, record, log + log)
                for label, args in bad.items():
                    with self.assertRaises((ValueError, KeyError, TypeError), msg=label):
                        check(*args)
                partial = check(curve, None, log + b'{"update":')  # killed writer: no record, partial tail
                self.assertEqual(partial["rescale_log"]["partial_tail_bytes"], len(b'{"update":'))
                REPORT["failure_" + head] = {"summary": summary, "refused": sorted(bad),
                                             "partial_tail_accepted_without_record": True}


class Boundary(unittest.TestCase):
    def test_closure_and_rules(self):
        boundary.require_stabilization_rules(PREREG)
        self.assertIn("formal_training_run_v11.py", boundary.TRAINING_FILES)
        self.assertIn("formal_prefix_artifacts_v2.py", boundary.TRAINING_FILES)
        REPORT["boundary_v11"] = True


if __name__ == "__main__":
    assert sys.executable == "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python", sys.executable
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    REPORT.update(status="PASS" if program.result.wasSuccessful() else "FAIL", python=sys.version.split()[0],
                  torch=torch.__version__)
    text = json.dumps(REPORT, indent=1, sort_keys=True, default=str)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)
