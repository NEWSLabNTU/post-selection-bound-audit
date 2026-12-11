"""(fix4: run v14, artifacts v5; adds Codex fix3 review cases by class: atomic publication, claims about
unreturned pieces, progress increments.)
(fix3: run v13, artifacts v4; adds Codex fix2 review cases: in-flight rescale event, provenance depth.)
(fix2: run v12, prefix v3, artifacts v3; adds re-review B3 consistency and parent-acceptance cases.)
CPU tests for the deployment fixes on the real run v12 worker and prefix v3 (synthetic data).

Blocking 1: storage allowance enforced before every write (peak occupancy measured), failure-record
cap, production-horizon failure history size, nonfinite tokens. Blocking 2: worker_finalization
failure records for post-training deadline, input recheck, output budget and artifact-write faults.
Blocking 3: real failure outputs validated by stabilization_artifacts_v2 and contradictory edits refused.
/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_fix4_worker_wsl_v1.py [REPORT.json]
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
import formal_prefix_artifacts_v3 as prefix  # noqa: E402
import formal_s6_train_v2 as legacy  # noqa: E402
import formal_s6_train_v5 as trainer  # noqa: E402
import formal_training_boundary_v14 as boundary  # noqa: E402
import formal_training_run_v14 as run  # noqa: E402
import stabilization_artifacts_v5 as art  # noqa: E402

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
        if self.calls == OVERFLOW["call"]:  # call 1 is the FLOPs probe; call 3 is update 2
            ARM["log"] = OVERFLOW["arm_log"]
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


OVERFLOW = {"call": 3, "arm_log": False}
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
        raise OSError("synthetic partial write")


class EmptyWriter(HalfWriter):
    """Fails before writing any byte, after the log file was created."""

    def write(self, data):
        raise OSError("synthetic empty log write")


def run_worker(output, *, head="raw_waypoint", output_bytes=1 << 20, fail_call=None, budget=None, write_fault=False,
               overflow_call=3, deadline_at_log=False, partial_log=False, after_provenance=False,
               empty_log=False):
    OVERFLOW.update(call=overflow_call, arm_log=deadline_at_log)
    ARM["log"] = False
    scope, data = scope_for(output, head, output_bytes)
    LAST["scope"] = scope
    FAIL_AT["call"] = fail_call
    CODEC_LOADS.clear()
    state = {"trained": False}
    real_train = trainer.train_s6

    def train(*args, **kwargs):
        value = real_train(*args, **kwargs)
        state["trained"] = True
        return value

    def check_budget(*unused):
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
        mode = args[0] if args else kwargs.get("mode", "r")
        if self.name == "gradient_norm_rescaled.jsonl" and mode in ("xb", "ab"):
            if partial_log:
                return HalfWriter(stream)
            if empty_log:
                return EmptyWriter(stream)
        if write_fault and self.name == ".provenance.json.pending" and mode == "wb":
            return HalfWriter(stream)  # run v14 publishes atomically: half a pending file, then OSError
        return stream

    real_write = pathlib.Path.write_bytes

    def write_bytes(self, data):
        if write_fault and self.name == "provenance.json":
            raise OSError("synthetic artifact write failure")
        return real_write(self, data)

    with patch.object(native, "native_types", return_value=({"TrajectoryVAE": lambda: None}, None)), \
            patch.object(run, "load_d0_v0", return_value=data), patch.object(run, "check_budget", check_budget), \
            patch.object(run, "load_codec_checkpoint", side_effect=lambda *a, **k: CODEC_LOADS.append(1) or object()), \
            patch.multiple(trainer, SceneModel=TinyModel, pack_inputs=pack, train_s6=train), \
            patch.object(legacy, "pack_inputs", pack), patch.object(pathlib.Path, "write_bytes", write_bytes), \
            patch.object(pathlib.Path, "open", opener):
        try:
            return run.training_worker(scope, None), scope["request"]
        except (ValueError, OSError) as exc:
            return exc, scope["request"]


def failure_summary(output, request):
    read = lambda name: (output / name).read_bytes() if (output / name).exists() else None
    return art.validate_prefix_failure(read(art.CURVE), read(art.FAILURE), read(art.LOG), request["training"],
                                       "fixture-prereg", request["attempt_id"], request["codec"],
                                       provenance_raw=read("provenance.json"))


class StorageAllowance(unittest.TestCase):
    def test_formula_matches_acceptance_side(self):
        self.assertEqual(prefix.storage_cap(46137344), art.prefix_storage_bytes(46137344))
        self.assertEqual(prefix.storage_cap(46137344), 110100480)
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
                moved["rescaled_log"].update(bytes=len(future_log), complete_bytes=len(future_log),
                                             sha256=hashlib.sha256(future_log).hexdigest())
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
        self.assertIn("formal_training_run_v14.py", boundary.TRAINING_FILES)
        self.assertIn("formal_prefix_artifacts_v3.py", boundary.TRAINING_FILES)
        REPORT["boundary_v14"] = True


import contextlib  # noqa: E402

LAST = {}


def measured_accounting(updates=None):
    value = {"fixed_batch_forward_backward_flops": 1000, "fixed_batch_size": 32, "total_parameters": 180,
             "trainable_parameters": 180, "method": "m", "inference_flops": "n"}
    if updates is not None:
        value.update(actual_updates=updates, training_flops_proxy=1000 * updates)
    return value


class ReReviewB3(unittest.TestCase):
    """Re-review blocking 1: internal consistency of failure evidence (real worker failure as base)."""

    def test_contradictions_refused_and_legitimate_cases_kept(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            error, request = run_worker(output, fail_call=12)  # rescale at update 2, failure at update 11
            self.assertIsInstance(error, ValueError)
            curve = json.loads((output / art.CURVE).read_bytes())
            record = json.loads((output / art.FAILURE).read_bytes())
            log = (output / art.LOG).read_bytes()
            event = json.loads(log)
            spec, attempt = request["training"], request["attempt_id"]

            def check(curve_value, record_value, log_raw):
                return art.validate_prefix_failure(
                    None if curve_value is None else art.canonical(curve_value),
                    None if record_value is None else art.canonical(record_value), log_raw, spec,
                    "fixture-prereg", attempt, request["codec"])

            def with_log(record_value, events):
                raw = b"".join(art.canonical(item) for item in events)
                changed = copy.deepcopy(record_value)
                changed["rescaled_count"] = len(events)
                changed["rescaled_log"].update(count=len(events), bytes=len(raw), complete_bytes=len(raw),
                                               sha256=hashlib.sha256(raw).hexdigest() if raw else None)
                return changed, raw

            self.assertEqual(record["last_completed_update"], 10)
            check(curve, record, log)  # baseline accepted
            bad = {}
            changed = copy.deepcopy(curve)
            changed["rescaled_count"] = 2
            bad["curve_rescale_count_above_record"] = (changed, record, log)
            bad["curve_rescale_count_above_record_no_log"] = (changed, record, None)
            changed = copy.deepcopy(curve)
            changed["ordinary_clip_count"] = record["ordinary_clip_count"] + 1
            bad["curve_ordinary_clips_above_record"] = (changed, record, log)
            moved, moved_log = with_log(record, [dict(event, update=11)])
            bad["only_event_after_curve_that_counts_it"] = (curve, moved, moved_log)
            changed = copy.deepcopy(record)
            changed["accounting"] = {}
            bad["training_accounting_empty"] = (curve, changed, log)
            changed = copy.deepcopy(record)
            changed["accounting"] = None
            bad["training_accounting_absent"] = (curve, changed, log)
            changed = copy.deepcopy(record)
            changed["ordinary_clip_count"] = 10 ** 6
            bad["ordinary_clips_beyond_progress"] = (curve, changed, log)
            changed = copy.deepcopy(record)
            changed["validations"][3]["V0_ADE"] = "NaN"
            bad["nonfinite_before_last_completed"] = (None, changed, log)
            changed = copy.deepcopy(record)
            changed["training_seconds"] = None
            bad["training_time_absent_after_start"] = (curve, changed, log)
            changed = copy.deepcopy(record)
            changed["job_seconds"] = None
            bad["trainer_phase_without_job_time"] = (curve, changed, log)
            for label, args in bad.items():
                with self.assertRaises((ValueError, KeyError, TypeError), msg=label):
                    check(*args)
            kept = {}
            extra, extra_log = with_log(record, [event, dict(event, update=11)])  # event at last + 1
            kept["event_at_update_in_progress"] = check(curve, extra, extra_log)["rescale_log"]["events"]
            boundary = copy.deepcopy(record)
            boundary["validations"][-1]["V0_ADE"] = "NaN"  # nonfinite evaluation at update 10 == last
            kept["nonfinite_at_failing_update"] = check(None, boundary, log)["failure_record"]["validations"]
            interrupted = copy.deepcopy(record)
            interrupted["validations"] = interrupted["validations"][:-1]  # evaluation at update 10 interrupted
            kept["interrupted_evaluation"] = check(None, interrupted, log)["failure_record"]["validations"]
            REPORT["re_review_b3"] = {"refused": sorted(bad), "kept": kept}

    def test_finished_phase_requires_finished_accounting(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            error, request = run_worker(output, budget="after_training")
            record = json.loads((output / art.FAILURE).read_bytes())
            self.assertEqual(record["phase"], "worker_finalization")
            log = (output / art.LOG).read_bytes()
            spec, attempt = request["training"], request["attempt_id"]
            ok = art.validate_prefix_failure(None, art.canonical(record), log, spec, "fixture-prereg", attempt,
                                             request["codec"])
            refused = []
            for label, edit in (("missing_finished_totals", lambda r: r["accounting"].pop("actual_updates")),
                                ("training_time_absent", lambda r: r.__setitem__("training_seconds", None)),
                                ("job_time_claimed", lambda r: r.__setitem__("job_seconds", 1.0)),
                                ("proxy_inconsistent", lambda r: r["accounting"].__setitem__(
                                    "training_flops_proxy", r["accounting"]["training_flops_proxy"] + 1))):
                changed = copy.deepcopy(record)
                edit(changed)
                with self.assertRaises((ValueError, KeyError, TypeError), msg=label):
                    art.validate_prefix_failure(None, art.canonical(changed), log, spec, "fixture-prereg",
                                                attempt, request["codec"])
                refused.append(label)
            REPORT["finished_accounting"] = {"accepted_phase": ok["failure_record"]["phase"], "refused": refused}


class ParentAcceptance(unittest.TestCase):
    """Re-review blocking 2: failures in the parent's acceptance keep the completed progress."""

    def candidate(self, folder):
        output = Path(folder) / "out"
        result, request = run_worker(output)
        self.assertEqual(result["status"], "CANDIDATE_WRITTEN")
        return output, result, request, LAST["scope"]

    def test_receipt_counted_by_worker(self):
        limit = 1 << 20  # artifacts (about 11 KB) fit; a receipt of the whole cap cannot also fit
        with tempfile.TemporaryDirectory() as folder, \
                patch.object(run, "completion_receipt", lambda *unused: b"r" * limit):
            output = Path(folder) / "out"
            error, request = run_worker(output, output_bytes=limit)
            self.assertIsInstance(error, ValueError)
            self.assertIn("including the completion receipt", str(error))
            record = json.loads((output / art.FAILURE).read_bytes())
            self.assertEqual(record["phase"], "worker_finalization")
            REPORT["receipt_budget_in_worker"] = {"limit": limit, "phase": record["phase"]}

    def test_parent_faults_write_parent_acceptance_record(self):
        cases = {}
        real_open = pathlib.Path.open

        def receipt_open(self, *args, **kwargs):
            if self.name == ".completion.pending":
                raise OSError("synthetic receipt write failure")
            return real_open(self, *args, **kwargs)

        def deadline(*unused):
            raise ValueError("synthetic parent deadline")

        for label in ("receipt_write", "parent_deadline", "parent_budget", "success"):
            with tempfile.TemporaryDirectory() as folder:
                output, result, request, scope = self.candidate(folder)
                candidate = dict(result)
                patches = [patch.object(run, "check_budget", deadline if label == "parent_deadline" else lambda *a: None)]
                if label == "receipt_write":
                    patches.append(patch.object(pathlib.Path, "open", receipt_open))
                if label == "parent_budget":  # simulate a candidate the parent must refuse on bytes
                    candidate["artifact_bytes"] = request["limits"]["output_bytes"]
                with contextlib.ExitStack() as stack:
                    for item in patches:
                        stack.enter_context(item)
                    try:
                        accepted = run.accept_candidate(scope, candidate, None)
                        error = None
                    except (ValueError, OSError) as exc:
                        error = exc
                if label == "success":
                    self.assertIsNone(error)
                    self.assertEqual(accepted["status"], "COMPLETE")
                    self.assertTrue((output / "completion.json").exists())
                    self.assertFalse((output / art.FAILURE).exists())
                    cases[label] = "COMPLETE, no failure record"
                    continue
                self.assertIsNotNone(error, label)
                self.assertFalse((output / "completion.json").exists(), label)
                summary = failure_summary(output, request)
                self.assertEqual(summary["failure_record"]["phase"], "parent_acceptance", label)
                self.assertEqual(summary["failure_record"]["last_completed_update"], 40)
                prefix.read_prefix(output / "prefix")  # committed prefix still intact
                cases[label] = {"error": str(error)[:60], "failure_record": summary["failure_record"]}
        REPORT["parent_acceptance_faults"] = cases


class CodexFix2Review(unittest.TestCase):
    """Codex review of fix2: B3 in-flight rescale event, B2 provenance depth and cross-checks."""

    def check(self, request, curve=None, record=None, log=None, provenance=None):
        return art.validate_prefix_failure(curve, record, log, request["training"], "fixture-prereg",
                                           request["attempt_id"], request["codec"], provenance_raw=provenance)

    def test_unlogged_event_keeps_committed_curve(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            # update 2 is validated and committed; update 3 overflows and the deadline fires in the
            # log callback before the event is written (Codex's B3 path, on the real worker)
            error, request = run_worker(output, overflow_call=4, deadline_at_log=True)
            self.assertIn("synthetic deadline before the log write", str(error))
            self.assertFalse((output / art.LOG).exists())
            curve, record = (output / art.CURVE).read_bytes(), json.loads((output / art.FAILURE).read_bytes())
            self.assertEqual((record["last_completed_update"], record["rescaled_count"],
                              record["rescaled_log"]["count"], record["unlogged_event"]["update"]), (2, 1, 0, 3))
            summary = self.check(request, curve, art.canonical(record), None)
            self.assertEqual(summary["failure_record"]["unlogged_event_update"], 3)
            refused = []
            for label, edit in (("unlogged_beyond_in_progress", lambda r: r["unlogged_event"].__setitem__("update", 4)),
                                ("unlogged_without_count", lambda r: r.__setitem__("rescaled_count", 0)),
                                ("unlogged_after_training", lambda r: r.__setitem__("phase", "finalization")),
                                ("log_claims_unlogged_event", lambda r: r["rescaled_log"].__setitem__("count", 1))):
                changed = copy.deepcopy(record)
                edit(changed)
                with self.assertRaises((ValueError, KeyError, TypeError), msg=label):
                    self.check(request, curve, art.canonical(changed), None)
                refused.append(label)
            REPORT["codex_b3_unlogged"] = {"summary": summary["failure_record"], "refused": refused}

    def test_partly_written_event_keeps_committed_curve(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            error, request = run_worker(output, overflow_call=4, partial_log=True)
            self.assertIn("synthetic partial write", str(error))
            curve, record = (output / art.CURVE).read_bytes(), json.loads((output / art.FAILURE).read_bytes())
            log = (output / art.LOG).read_bytes()
            reference = record["rescaled_log"]
            self.assertEqual((reference["count"], reference["complete_bytes"], reference["bytes"]), (0, 0, len(log)))
            self.assertTrue(0 < len(log) < len(art.canonical(record["unlogged_event"])))
            summary = self.check(request, curve, art.canonical(record), log)
            self.assertEqual(summary["rescale_log"]["partial_tail_bytes"], len(log))
            other = bytes([log[0] ^ 1]) + log[1:]  # same length, not a prefix of the unlogged event
            changed = copy.deepcopy(record)
            changed["rescaled_log"]["sha256"] = hashlib.sha256(other).hexdigest()
            with self.assertRaises(ValueError):
                self.check(request, curve, art.canonical(changed), other)
            REPORT["codex_b3_partial"] = {"tail_bytes": len(log), "foreign_tail_refused": True}

    def test_provenance_deep_and_cross_checked(self):
        with tempfile.TemporaryDirectory() as folder:
            output, result, request, scope = ParentAcceptance.candidate(self, folder)
            prov, curve, log = ((output / name).read_bytes() for name in ("provenance.json", art.CURVE, art.LOG))
            ok = self.check(request, curve, None, log, prov)
            self.assertEqual(ok["provenance"]["actual_updates"], 40)
            value = json.loads(prov)

            def edited(edit, *, repin=False):
                changed = copy.deepcopy(value)
                edit(changed)
                if repin:  # keep the provenance's own log pin consistent with its edited events
                    raw = b"".join(art.canonical(e) for e in changed["result"]["gradient_norm_rescaled_steps"])
                    changed["result"]["gradient_norm_rescaled_log"] = {"name": art.LOG, "bytes": len(raw),
                                                                       "sha256": hashlib.sha256(raw).hexdigest()}
                return art.canonical(changed)

            probes = {  # Codex's four probes, each injected alone
                "loss_field_deleted": edited(lambda v: v["result"]["losses"][0].pop("loss")),
                "v0_ade_nan_string": edited(lambda v: v["result"]["validations"][0].__setitem__("V0_ADE", "NaN")),
                "best_update_999": edited(lambda v: v["result"].__setitem__("best_update", 999)),
                "event_update_999": edited(lambda v: v["result"]["gradient_norm_rescaled_steps"][0].__setitem__(
                    "update", 999), repin=True),
                "event_update_999_unpinned": edited(lambda v: v["result"]["gradient_norm_rescaled_steps"][0]
                                                    .__setitem__("update", 999)),
                "best_v0_differs": edited(lambda v: v["result"].__setitem__("best_V0_ADE", 0.0)),
                "codec_asset_differs": edited(lambda v: v.__setitem__("codec_asset", None)),
                "training_time_absent": edited(lambda v: v["result"].__setitem__("training_seconds", None)),
            }
            for label, raw in probes.items():
                with self.assertRaises((ValueError, KeyError, TypeError, AttributeError), msg=label):
                    self.check(request, None, None, None, raw)
            cross = {"curve_differs": (curve.replace(b'"rescaled_count":1', b'"rescaled_count":0'), log),
                     "log_differs": (curve, log + log)}
            for label, (curve_raw, log_raw) in cross.items():
                with self.assertRaises((ValueError, KeyError, TypeError), msg=label):
                    self.check(request, curve_raw, None, log_raw, prov)
        with tempfile.TemporaryDirectory() as folder:  # a trainer-phase record cannot coexist with provenance
            failed = Path(folder) / "failed"
            run_worker(failed, fail_call=12)
            with self.assertRaises(ValueError):
                self.check(request, None, (failed / art.FAILURE).read_bytes(), None, prov)
        REPORT["codex_b2_provenance"] = {"accepted": ok["provenance"], "probes_refused": sorted(probes),
                                         "cross_refused": sorted(cross) + ["trainer_record_with_provenance"]}

    def test_record_after_provenance_coexists(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            error, request = run_worker(output, after_provenance=True)
            self.assertIn("synthetic deadline after provenance", str(error))
            files = {name: (output / name).read_bytes() for name in (art.CURVE, art.FAILURE, art.LOG, "provenance.json")}
            summary = self.check(request, files[art.CURVE], files[art.FAILURE], files[art.LOG], files["provenance.json"])
            self.assertEqual(summary["failure_record"]["phase"], "worker_finalization")
            changed = json.loads(files[art.FAILURE])
            changed["losses"][5]["loss"] += 1.0
            with self.assertRaises(ValueError):
                self.check(request, files[art.CURVE], art.canonical(changed), files[art.LOG], files["provenance.json"])
            REPORT["record_with_provenance"] = {"phase": summary["failure_record"]["phase"],
                                                "history_mismatch_refused": True}


def truncated_curve(curve_raw, keep):
    """The real curve cut to its first `keep` validations, re-deriving its best (as an earlier commit)."""
    curve = json.loads(curve_raw)
    curve["validations"] = curve["validations"][:keep]
    best = min(curve["validations"], key=lambda item: item["V0_ADE"])
    curve.update(best_update=best["update"], best_V0_ADE=best["V0_ADE"])
    curve["checkpoint"] = dict(curve["checkpoint"], best_update=best["update"],
                               name="prefix_best_checkpoint_u%d.pt" % best["update"])
    return curve


class CodexFix3Review(unittest.TestCase):
    """Codex review of fix3, by class: A atomic publication, B claims about unreturned pieces, C increments."""

    def check(self, request, curve=None, record=None, log=None, provenance=None):
        return art.validate_prefix_failure(curve, record, log, request["training"], "fixture-prereg",
                                           request["attempt_id"], request["codec"], provenance_raw=provenance)

    def test_a_partial_provenance_never_published(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            error, request = run_worker(output, write_fault=True)  # half of the pending provenance, then OSError
            self.assertIn("synthetic partial write", str(error))
            self.assertFalse((output / "provenance.json").exists())
            self.assertFalse((output / ".provenance.json.pending").exists())
            self.assertTrue((output / "checkpoint.pt").exists() and not (output / ".checkpoint.pt.pending").exists())
            summary = failure_summary(output, request)
            self.assertEqual(summary["failure_record"]["phase"], "worker_finalization")
            REPORT["class_a_atomic_provenance"] = {"final_absent": True, "pending_removed": True,
                                                   "evidence": summary["failure_record"]["phase"]}

    def test_b_empty_log_equals_no_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            error, request = run_worker(output, overflow_call=4, empty_log=True)
            self.assertIn("synthetic empty log write", str(error))
            self.assertEqual((output / art.LOG).read_bytes(), b"")
            curve, record = (output / art.CURVE).read_bytes(), (output / art.FAILURE).read_bytes()
            reference = json.loads(record)["rescaled_log"]
            self.assertEqual((reference["bytes"], reference["sha256"]), (0, None))
            with_empty = self.check(request, curve, record, b"")
            without = self.check(request, curve, record, None)
            self.assertEqual(with_empty["failure_record"], without["failure_record"])
            REPORT["class_b_empty_log"] = {"accepted_with_empty_log": True, "accepted_without_log": True}

    def test_b_claims_about_unreturned_pieces(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            run_worker(output, after_provenance=True)
            files = {name: (output / name).read_bytes() for name in (art.CURVE, art.FAILURE, art.LOG, "provenance.json")}
            self.check(request_of(output), files[art.CURVE], files[art.FAILURE], None, files["provenance.json"])
            record = json.loads(files[art.FAILURE])
            record["rescaled_log"]["sha256"] = "0" * 64
            refused = {}
            with self.assertRaises(ValueError) as caught:  # log omitted: record vs provenance claims still compared
                self.check(request_of(output), files[art.CURVE], art.canonical(record), None, files["provenance.json"])
            refused["record_log_sha_vs_provenance_without_log"] = str(caught.exception)[:60]
            value = json.loads(files["provenance.json"])
            for label, edit in (("curve_pin_name_only", lambda v: v["prefix"].__setitem__("curve", {"name": art.CURVE})),
                                ("checkpoint_pin_without_bytes", lambda v: v["prefix"]["checkpoint"].pop("bytes")),
                                ("curve_pin_bad_sha", lambda v: v["prefix"]["curve"].__setitem__("sha256", "x" * 64))):
                changed = copy.deepcopy(value)
                edit(changed)
                with self.assertRaises((ValueError, KeyError, TypeError), msg=label) as caught:
                    self.check(request_of(output), None, None, None, art.canonical(changed))
                refused[label] = str(caught.exception)[:60]
            REPORT["class_b_claims"] = refused

    def test_c_progress_increments_and_done_phase_lag(self):
        refused, kept = {}, {}
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            run_worker(output, fail_call=12)  # last completed 10, validations at 2..10
            request = request_of(output)
            curve_raw, record_raw, log = ((output / name).read_bytes() for name in (art.CURVE, art.FAILURE, art.LOG))
            curve, record = json.loads(curve_raw), json.loads(record_raw)
            self.assertEqual(record["last_completed_update"], 10)
            changed = copy.deepcopy(record)
            changed["ordinary_clip_count"] = curve["ordinary_clip_count"] + 2  # only update 11 was attempted after 10
            with self.assertRaisesRegex(ValueError, "progress differ"):
                self.check(request, curve_raw, art.canonical(changed), log)
            refused["two_increments_after_curve_with_one_update"] = True
            earlier = truncated_curve(curve_raw, 4)  # commit of validation 10 failed: legitimate lag during training
            kept["training_lag_at_failing_update"] = self.check(request, art.canonical(earlier), record_raw, log)[
                "prefix_curve"]["validations"]
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            run_worker(output, fail_call=13)  # last completed 11; last validation at 10
            request = request_of(output)
            curve_raw, record_raw = ((output / name).read_bytes() for name in (art.CURVE, art.FAILURE))
            with self.assertRaisesRegex(ValueError, "progress differ"):
                self.check(request, art.canonical(truncated_curve(curve_raw, 4)), record_raw, None)
            refused["lag_when_failure_is_after_the_validation"] = True
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            run_worker(output, budget="after_training")  # worker_finalization at update 40
            request = request_of(output)
            curve_raw, record_raw = ((output / name).read_bytes() for name in (art.CURVE, art.FAILURE))
            self.check(request, curve_raw, record_raw, None)
            with self.assertRaisesRegex(ValueError, "progress differ"):
                self.check(request, art.canonical(truncated_curve(curve_raw, 19)), record_raw, None)
            refused["done_phase_curve_missing_last_validation"] = True
        REPORT["class_c_increments"] = {"refused": refused, "kept": kept}


def request_of(output):
    """The request used for the last run_worker call (identity, codec and spec for the validators)."""
    return LAST["scope"]["request"]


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
