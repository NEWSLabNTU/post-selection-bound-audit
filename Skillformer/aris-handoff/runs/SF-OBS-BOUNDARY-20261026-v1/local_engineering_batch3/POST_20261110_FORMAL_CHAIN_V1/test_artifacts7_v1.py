# -*- coding: utf-8 -*-
"""Server CPU tests for artifacts v7 (C3 and the recorder part of C7), fed by real producer bytes.

Every record, curve, log and recorder file under test is written by the real writers: trainer v7, the real
PrefixWriter (formal_prefix_artifacts_v3) and the real DiagnosticRecorder (formal_s6_diag_record_v1), on disk.
`produce` repeats run v15's S6 wiring (rescale log, prefix callbacks, failure-record callback, recorder lifetime). Run
v16 is written in step C1; this suite then runs again against its real output. CUDA is hidden. Suite `artifacts7`.
"""
from __future__ import annotations

import os

os.environ["CUDA_VISIBLE_DEVICES"] = ""

import io  # noqa: E402
import json  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402
import unittest  # noqa: E402
from pathlib import Path  # noqa: E402
from unittest.mock import patch  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "POST_20261108_RAW_STAB_DIAG_V1"),
                str(HERE.parent / "POST_20261106_SHARED_GPU_V1")]

import torch  # noqa: E402

import test_raw_stab_diag_wsl_v1 as base  # noqa: E402  (helpers only)
import formal_native_model_v4 as native4  # noqa: E402
import formal_prefix_artifacts_v3 as prefix  # noqa: E402
import formal_s6_diag_record_v1 as rec  # noqa: E402
import formal_s6_train_v7 as trainer7  # noqa: E402
import stabilization_artifacts_v7 as art  # noqa: E402
from a4_action_wire_v3 import canonical, digest  # noqa: E402
from formal_data_boundary_v3 import BoundaryError  # noqa: E402

torch.set_num_threads(4)
RESULTS = {}
PREREG = "a" * 64
CODEC = {"sha256": "c" * 64}
OUTPUT_BYTES = 256 << 20
RECORDER_CAP = 320 << 20  # design C7: the recorder's whole peak quota (steps, diagnostics, snapshots)
FORMAL = {"attention": "standard", "registered_learning_rates": [1e-4, 3e-4, 1e-3], "kind": "s6"}
QUIET = {"diag_every": 1000, "anomaly_norm": 1e30, "anomaly_gap": 10, "snapshot_every": 1000}
REFUSED = (ValueError, KeyError, TypeError, IndexError, AttributeError, StopIteration)


def formal(updates=20, head="raw_waypoint", **extra):
    return base.data(updates, head, **dict(FORMAL, **extra))


def produce(args, root, *, recorder=True, attempt="t7", **kwargs):
    """Run trainer v7 with run v15's S6 wiring; return {outcome, files, spec, result or None}."""
    ns, config, d0, d0_t, v0, v0_t, spec, codec, device, check = args
    output = Path(root) / "training"
    output.mkdir(parents=True)
    identity = art.expected_identity(attempt, spec, PREREG, None if codec is None else CODEC)
    writer = prefix.PrefixWriter(output / "prefix", identity, OUTPUT_BYTES)
    log_path = output / art.LOG
    log_state = {"bytes": 0, "count": 0}
    started = time.monotonic()

    def record_rescaled(event):  # run v15 lines 258-268
        raw = canonical(event)
        with log_path.open("xb" if log_state["count"] == 0 else "ab") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        log_state["bytes"] += len(raw)
        log_state["count"] += 1

    def bounded_failure(report):  # run v15 lines 302-321
        report = dict(report)
        events = report.pop("rescaled_steps")
        raw = log_path.read_bytes() if log_path.exists() else b""
        logged, complete = log_state["count"], log_state["bytes"]
        unlogged = events[logged] if len(events) == logged + 1 else None
        tail = raw[complete:]
        match = (len(events) in (logged, logged + 1)
                 and raw[:complete] == b"".join(canonical(item) for item in events[:logged])
                 and (not tail or (unlogged is not None and canonical(unlogged).startswith(tail))))
        report["rescaled_log"] = {"name": log_path.name, "count": logged, "complete_bytes": complete,
                                  "bytes": len(raw), "sha256": digest(raw) if raw else None,
                                  "events_match_log": match}
        report["unlogged_event"] = unlogged
        report["worker_seconds"] = time.monotonic() - started
        writer.record_failure(report)

    recorder_obj = rec.DiagnosticRecorder(output / "diagnostics", RECORDER_CAP) if recorder else None
    diag = dict(QUIET, **kwargs.pop("diag", {}))
    result = state = None
    try:
        state, result = trainer7.train_s6(ns, config, d0, d0_t, v0, v0_t, spec, codec, device, check,
                                          record_rescaled=record_rescaled, on_validation=writer.record,
                                          on_failure=bounded_failure, recorder=recorder_obj,
                                          **(diag if recorder else {}), **kwargs)
        outcome = "COMPLETE"
    except BaseException:  # noqa: BLE001 - every failure is evidence here
        outcome = "FAILED"
    finally:
        if recorder_obj is not None:
            try:
                recorder_obj.close()
            except BaseException:  # noqa: BLE001 - run v15 lines 332-336: a close failure never masks the run
                pass
    files = {str(path.relative_to(root)).replace(os.sep, "/"): path.read_bytes()
             for path in Path(root).rglob("*") if path.is_file()}
    provenance = None
    if outcome == "COMPLETE":
        logged = b"".join(canonical(event) for event in result["gradient_norm_rescaled_steps"])
        result["gradient_norm_rescaled_log"] = ({"name": art.LOG, "bytes": len(logged), "sha256": digest(logged)}
                                                if logged else None)
        buffer = io.BytesIO()
        torch.save(state, buffer)
        curve_raw = files[art.CURVE_PATH]
        curve = json.loads(curve_raw)
        provenance = json.loads(canonical({
            "attempt_id": attempt, "training_request": spec, "codec_asset": None if codec is None else CODEC,
            "checkpoint_sha256": digest(buffer.getvalue()), "result": result,
            "prefix": {"curve": {"name": art.CURVE, "bytes": len(curve_raw), "sha256": digest(curve_raw)},
                       "checkpoint": dict(curve["checkpoint"], name="prefix/" + curve["checkpoint"]["name"])}}))
    return {"outcome": outcome, "files": files, "spec": spec, "provenance": provenance}


def failure_summary(run):
    files = run["files"]
    return art.validate_prefix_failure(files.get(art.CURVE_PATH), files.get(art.FAILURE_PATH),
                                       files.get(art.LOG_PATH), run["spec"], PREREG, "t7",
                                       None if run["spec"]["head"] == "raw_waypoint" else CODEC)


def recorder_files(files):
    return {name: raw for name, raw in files.items() if name in (art.STEPS_PATH, art.DIAG_PATH, art.TRUNCATED_PATH)}


def nth_loss(n, make):
    original = native4.SceneModel.loss
    calls = {"n": 0}

    def loss(self, packed, target):
        calls["n"] += 1
        value = original(self, packed, target)
        return make(self, value) if calls["n"] == n else value
    return patch.object(native4.SceneModel, "loss", loss)


def grad_to(fill):
    def make(model, value):
        _, parameter = next((n, p) for n, p in model.named_parameters() if p.requires_grad)
        box = {}

        def hook(grad):
            box["h"].remove()
            return torch.full_like(grad, fill)
        box["h"] = parameter.register_hook(hook)
        return value
    return make


def nan_eval(times):
    original = native4.SceneModel.predict
    calls = {"n": 0}

    def predict(self, packed):
        prediction, latent = original(self, packed)
        if not self.training:
            calls["n"] += 1
            if calls["n"] == times:
                prediction = prediction.clone()
                prediction[0, 0, 0] = float("nan")
        return prediction, latent
    return patch.object(native4.SceneModel, "predict", predict)


class Complete(unittest.TestCase):
    def test_complete_raw_and_joint_and_mutations(self):
        out = {}
        for label, args, stage in (("raw", formal(), "raw"),
                                   ("joint", formal(head="joint_original", learning_rate=1e-4,
                                                    registered_learning_rates=[1e-4]), "joint")):
            with tempfile.TemporaryDirectory() as root:
                run = produce(args, root)
            self.assertEqual(run["outcome"], "COMPLETE", label)
            provenance, files = run["provenance"], run["files"]
            result, spec = provenance["result"], provenance["training_request"]
            art.validate_curve(result, spec, stage)
            art.validate_log(provenance, files.get(art.LOG_PATH))
            art.validate_prefix_success(provenance, files[art.CURVE_PATH], provenance["checkpoint_sha256"], PREREG)
            verdict = art.recorder_evidence(recorder_files(files), spec["attention"], result=result)
            self.assertEqual(verdict["status"], "ACCEPTED", verdict)
            self.assertEqual(verdict["step_rows"], 20)
            out[label] = {"best_update": result["best_update"], "step0": verdict["step0"]["V0_ADE"]}
            if label != "raw":
                continue
            mutations = {
                "timing_missing": lambda r, s: r.pop("training_finished_at_utc"),
                "timing_reversed": lambda r, s: r.update(training_started_at_utc="2099-01-01T00:00:00+00:00"),
                "timing_not_utc": lambda r, s: r.update(training_started_at_utc="2026-11-10T01:00:00+08:00"),
                "attention_differs": lambda r, s: r.update(attention="qk_rms"),
                "variant_set": lambda r, s: r.update(diagnostic_variant="L"),
                "observation_set": lambda r, s: r.update(diagnostic_observation=True),
                "lr_not_registered": lambda r, s: s.update(registered_learning_rates=[1e-4, 1e-3]),
                "request_without_attention": lambda r, s: s.pop("attention"),
                "head_stage_mismatch": lambda r, s: s.update(head="joint_original"),
            }
            refused = {}
            for name, mutate in mutations.items():
                r, s = json.loads(json.dumps(result)), json.loads(json.dumps(spec))
                mutate(r, s)
                with self.assertRaises(REFUSED, msg=name):
                    art.validate_curve(r, s, stage)
                refused[name] = True
            # recorder mutations of the complete run
            rf = recorder_files(files)
            steps = rf[art.STEPS_PATH].splitlines(keepends=True)
            cases = {"truncated": dict(rf, **{art.TRUNCATED_PATH: b"{}"}),
                     "row_missing": dict(rf, **{art.STEPS_PATH: b"".join(steps[:-1])}),
                     "partial_line": dict(rf, **{art.STEPS_PATH: rf[art.STEPS_PATH][:-3]}),
                     "short_batch": dict(rf, **{art.STEPS_PATH: b"".join(steps[:-1]) + canonical(
                         dict(json.loads(steps[-1]), batch=[0] * 31))}),
                     "steps_absent": {art.DIAG_PATH: rf[art.DIAG_PATH]}}
            for name, variant in cases.items():
                verdict = art.recorder_evidence(variant, "standard", result=result)
                self.assertEqual(verdict["status"], "EVIDENCE_INCOMPLETE", name)
                refused["recorder_" + name] = verdict["reason"][:80]
            out["refused"] = refused
        RESULTS["complete_raw_joint_accepted_and_mutations_refused"] = out


class Failures(unittest.TestCase):
    def run_case(self, args, *patches, **kwargs):
        with tempfile.TemporaryDirectory() as root:
            for item in patches:
                item.start()
            try:
                run = produce(args, root, **kwargs)
            finally:
                for item in patches:
                    item.stop()
        self.assertEqual(run["outcome"], "FAILED")
        summary = failure_summary(run)
        record = json.loads(run["files"][art.FAILURE_PATH])
        verdict = art.recorder_evidence(recorder_files(run["files"]), run["spec"]["attention"], record=record)
        return run, summary, record, verdict

    def test_real_failures_validate_and_recorder_accepted(self):
        cases = {
            "nonfinite_loss": [nth_loss(4, lambda m, v: v * float("nan"))],
            "nonfinite_gradient_element": [nth_loss(5, grad_to(float("nan")))],
            "nonfinite_parameter_or_optimizer_state": None,
            "nonfinite_v0_prediction@validation": [nan_eval(3)],
            "nonfinite_v0_prediction@step0": [nan_eval(1)],
            "gpu_out_of_memory": [nth_loss(3, lambda m, v: (_ for _ in ()).throw(
                torch.cuda.OutOfMemoryError("CUDA out of memory")))],
            "configuration_or_contract": "prefix",
        }
        table = {}
        for label, patches in cases.items():
            kwargs = {}
            if patches is None:  # post-update parameter, through a build wrapper
                real = trainer7.build

                def build(*a, **k):
                    model, optimizer, scheduler = real(*a, **k)
                    _, parameter = next((n, p) for n, p in model.named_parameters() if p.requires_grad)
                    count = {"n": 0}

                    def post(*_):
                        count["n"] += 1
                        if count["n"] == 4:
                            with torch.no_grad():
                                parameter.view(-1)[0] = float("nan")
                    optimizer.register_step_post_hook(post)
                    return model, optimizer, scheduler
                patches = [patch.object(trainer7, "build", build)]
            elif patches == "prefix":
                patches = [patch.object(prefix.PrefixWriter, "record",
                                        side_effect=BoundaryError("prefix storage budget exceeded"))]
            run, summary, record, verdict = self.run_case(formal(), *patches, **kwargs)
            kind = label.split("@")[0]
            self.assertEqual(record["failure_kind"], kind, label)
            self.assertEqual(summary["failure_record"]["failure_kind"], kind)
            self.assertEqual(verdict["status"], "ACCEPTED", (label, verdict))
            table[label] = {"class": record["failure_class"], "phase": record["phase"],
                            "last": record["last_completed_update"], "evidence_update": record["failure_evidence"]["update"],
                            "step_rows": verdict["step_rows"]}
        self.assertEqual(table["nonfinite_v0_prediction@step0"]["step_rows"], 0)
        self.assertEqual(table["nonfinite_v0_prediction@step0"]["phase"], "step0_evaluation")
        RESULTS["real_failures_validate_and_recorder_accepted"] = table

    def test_record_mutations_refused(self):
        run, _, record, _ = self.run_case(formal(), nth_loss(5, grad_to(float("nan"))))
        v0_run, _, v0_record, _ = self.run_case(formal(), nan_eval(3))
        other_run, _, other_record, _ = self.run_case(formal(), nth_loss(3, lambda m, v: (_ for _ in ()).throw(
            MemoryError())))

        def refuse(base_record, mutate):
            value = json.loads(json.dumps(base_record))
            mutate(value)
            with self.assertRaises(REFUSED):
                art.validate_prefix_failure(None, canonical(value), None, run["spec"], PREREG, "t7", None)

        mutations = {
            "kind_swapped": (record, lambda r: r.update(failure_kind="nonfinite_loss")),
            "class_other_keeps_tensors": (record, lambda r: r.update(failure_class="OTHER", failure_kind="io_error")),
            "evidence_update_shifted": (record, lambda r: r["failure_evidence"].update(update=r["last_completed_update"])),
            "tensor_renamed": (record, lambda r: r["failure_evidence"]["tensors"][0].update(name="other.weight")),
            "tensor_counts_zero": (record, lambda r: r["failure_evidence"]["tensors"][0].update(nan=0)),
            "detail_disagrees": (record, lambda r: r["failure_detail"].update(phase="forward")),
            "unknown_kind": (record, lambda r: r.update(failure_kind="nonfinite_everything")),
            "evidence_without_tensors_key": (record, lambda r: r["failure_evidence"].pop("tensors")),
            "variant_set": (record, lambda r: r.update(diagnostic_variant="Q")),
            "attention_differs": (record, lambda r: r.update(attention="qk_rms")),
            "extra_key": (record, lambda r: r.update(extra=1)),
            "class_key_missing": (record, lambda r: r.pop("failure_class")),
            "v0_point_present": (v0_record, lambda r: r["validations"].append(
                {"update": r["last_completed_update"], "V0_ADE": 1.0})),
            "v0_records_zero_and_ade_finite": (v0_record, lambda r: r["failure_evidence"].update(
                nonfinite_records=0, ade_finite=True)),
            "v0_wrong_update": (v0_record, lambda r: r["failure_evidence"].update(update=r["last_completed_update"] + 1)),
            "other_with_tensors": (other_record, lambda r: r["failure_evidence"].update(tensors=[{"name": "x"}])),
            "other_unknown_kind": (other_record, lambda r: r.update(failure_kind="cosmic_ray")),
            "other_claims_numeric": (other_record, lambda r: r.update(failure_class="NUMERIC")),
            "nonfinite_validation_row": (other_record, lambda r: r["validations"][-1].update(V0_ADE="NaN")),
        }
        for name, (source, mutate) in mutations.items():
            with self.subTest(name):
                refuse(source, mutate)
        # the unmodified records pass, so every refusal above comes from its mutation
        for source in (record, v0_record, other_record):
            art.validate_prefix_failure(None, canonical(source), None, run["spec"], PREREG, "t7", None)
        RESULTS["record_mutations_refused"] = sorted(mutations)

    def test_recorder_failure_table(self):
        """Design C7 table: legal absences by phase, and what makes evidence incomplete."""
        out = {}
        # step-0 numerical failure: no step-0 row, no step rows; accepted
        run, _, record, verdict = self.run_case(formal(), nan_eval(1))
        rf = recorder_files(run["files"])
        self.assertEqual((verdict["status"], verdict["step0"]), ("ACCEPTED", None))
        out["step0_no_row_accepted"] = True
        self.assertEqual(art.recorder_evidence({}, "standard", record=record)["status"], "ACCEPTED")
        out["step0_files_absent_accepted"] = True
        # setup failure (check raises at once), recorder on: diagnostics hold only the failure row
        args = formal()
        args[9] = lambda: (_ for _ in ()).throw(RuntimeError("deadline"))
        run, summary, record, verdict = self.run_case(args)
        self.assertEqual((record["phase"], record["failure_kind"], verdict["status"]),
                         ("setup", "time_or_authorization_limit", "ACCEPTED"))
        out["setup_failure_row_only_accepted"] = True
        # training failure: removing a step row or the failure row, or a truncation marker, is incomplete
        run, _, record, verdict = self.run_case(formal(), nth_loss(6, lambda m, v: v * float("nan")))
        self.assertEqual((verdict["status"], verdict["step_rows"]), ("ACCEPTED", record["last_completed_update"]))
        rf = recorder_files(run["files"])
        steps = rf[art.STEPS_PATH].splitlines(keepends=True)
        diags = rf[art.DIAG_PATH].splitlines(keepends=True)
        for name, files in {"step_row_lost": dict(rf, **{art.STEPS_PATH: b"".join(steps[:-1])}),
                            "failure_row_lost": dict(rf, **{art.DIAG_PATH: b"".join(diags[:-1])}),
                            "truncated": dict(rf, **{art.TRUNCATED_PATH: b"{}"}),
                            "diagnostics_absent": {art.STEPS_PATH: rf[art.STEPS_PATH]},
                            "failure_row_differs": dict(rf, **{art.DIAG_PATH: b"".join(diags[:-1]) + canonical(
                                dict(json.loads(diags[-1]), failure_kind="nonfinite_gradient_element"))})}.items():
            verdict = art.recorder_evidence(files, "standard", record=record)
            self.assertEqual(verdict["status"], "EVIDENCE_INCOMPLETE", name)
            out[name] = "EVIDENCE_INCOMPLETE"
        # an I/O failure of the recorder's own flush may lose rows: accepted only as OTHER
        class BrokenDrain(rec.DiagnosticRecorder):
            def _drain(self):
                if self.buffer and len(self.buffer) >= self.flush_rows:
                    raise OSError(28, "No space left on device")
                return super()._drain()
        with patch.object(rec, "DiagnosticRecorder", BrokenDrain):
            run, _, record, verdict = self.run_case(formal(updates=60))
        self.assertEqual((record["failure_kind"], verdict["status"]), ("io_error", "ACCEPTED"))
        self.assertLess(verdict["step_rows"], record["last_completed_update"])
        out["io_error_lost_rows_accepted_as_other"] = [verdict["step_rows"], record["last_completed_update"]]
        lying = dict(record, failure_class="NUMERIC")
        self.assertEqual(art.recorder_evidence(recorder_files(run["files"]), "standard", record=lying)["status"],
                         "EVIDENCE_INCOMPLETE")
        RESULTS["recorder_failure_table"] = out

    def test_constants_match_trainer(self):
        self.assertEqual(art.NUMERIC_KINDS, trainer7.NUMERIC_KINDS)
        self.assertEqual(art.OTHER_KINDS, trainer7.OTHER_KINDS)
        self.assertEqual(art.ATTENTIONS, trainer7.ATTENTIONS)
        self.assertEqual(set(art.HEADS.values()), set(trainer7.HEADS))
        self.assertEqual(art.V7_KEYS, set(trainer7.FAILURE_KEYS_V7))
        RESULTS["constants_match_trainer"] = True


if __name__ == "__main__":
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL",
              "tests_run": program.result.testsRun, "failures": len(program.result.failures),
              "errors": len(program.result.errors), "results": RESULTS}
    text = json.dumps(report, indent=1, sort_keys=True, default=str)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)
