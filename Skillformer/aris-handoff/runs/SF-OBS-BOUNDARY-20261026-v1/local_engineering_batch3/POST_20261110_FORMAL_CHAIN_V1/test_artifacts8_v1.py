# -*- coding: utf-8 -*-
"""Server tests for stabilization_artifacts_v8 (suite `artifacts8`; package 1 round 2). Pure Python, CPU only, no
torch: run on 241 with the formal_data_boundary_v3 bundle on sys.path.

Evidence bytes are built by a synthetic producer that follows the real writers' byte contracts exactly: the prefix
writer's canonical(_finite_json(record + identity + status)), the recorder's line() (== canonical for these rows),
the trainer's report and step-row shapes, run v16/v17's provenance and worker_outputs, and failure_kind_v1's own
classify_exception for every OTHER evidence (real exception objects, not hand-written kinds). Trainer v8 and run v17
are not frozen yet; a real-producer section (trainer v8 + run v17 + recorder v1 bytes) is added once they are
(reported as an open issue).

Covered: F2 bit-pattern comparisons and canonical rows (value mutations on COMPLETE and failure evidence); F5
self-sufficient run-written records, expected_products, provenance agreement and pins; F6 V0 early-stop arithmetic,
OTHER v0_scan rules and the latched-incomplete refusal; F7 verify_kind on every record, relabels, the io_error
lost-row allowance only after re-verification, tier-A retry evidence and tier-B memory-like labels; decision 4
(shared canonical helpers); single-source kind constants; projections round-trip into e_attempt_schema_v1; robustness
(the composites never raise on content)."""
from __future__ import annotations

import copy
import json
import math
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import e_attempt_schema_v1 as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import failure_kind_v1 as fk  # noqa: E402
import formal_data_boundary_v3 as fdb  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
from formal_data_boundary_v3 import BoundaryError, canonical, digest  # noqa: E402

RESULTS = {}
PREREG = "a" * 64
CODEC = {"sha256": "c" * 64}
CKPT = "e" * 64
R, O = "raw_waypoint", "output_only_frozen_D"
ATTEMPT = "att1_q1r1001"
RUN_ID = "q1r1001"
OOM_TYPES = ["torch.OutOfMemoryError", "builtins.RuntimeError", "builtins.Exception", "builtins.BaseException"]
OOM_MESSAGE = "CUDA out of memory. Tried to allocate 2.00 GiB (GPU 0; 31.37 GiB total capacity)"
BUDGET = "training time budget exceeded"
MEASURED = {"fixed_batch_forward_backward_flops": 1000, "fixed_batch_size": 32, "total_parameters": 100,
            "trainable_parameters": 50, "method": "fvcore", "inference_flops": "not measured"}
FAILURE_ROW_KEYS = ("error", "phase", "last_completed_update", "scheduler_horizon", "rescaled_count",
                    "ordinary_clip_count", "accounting", "step0_V0_ADE", "diagnostic_variant", "attention",
                    "failure_detail", "training_seconds", "job_seconds", "failure_class", "failure_kind",
                    "failure_evidence")


def fj(value):
    """formal_prefix_artifacts_v3._finite_json."""
    if isinstance(value, float) and not math.isfinite(value):
        return "NaN" if math.isnan(value) else ("+inf" if value > 0 else "-inf")
    if isinstance(value, dict):
        return {key: fj(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [fj(item) for item in value]
    return value


def lines(rows):
    return b"".join(canonical(row) for row in rows)


def pin(raw):
    return {"bytes": len(raw), "sha256": digest(raw)}


def reference(events):
    raw = lines(events)
    return {"name": art.LOG, "count": len(events), "complete_bytes": len(raw), "bytes": len(raw),
            "sha256": digest(raw) if raw else None, "events_match_log": True}


def other_evidence(exc, update, phase, raised_by_check=False, **extra):
    cls, kind, core, message = fk.classify_exception(exc, raised_by_check=raised_by_check)
    return cls, kind, dict(core, update=update, phase=phase, **extra), message


def tensor_rows():
    return [{"name": "encoder.w", "nan": 2, "posinf": 0, "neginf": 0, "numel": 64}]


class Run:
    """A synthetic step-2 run with the real writers' byte contracts."""

    def __init__(self, updates=40, head=R, lr=3e-4, q="full", seed=1001, attention="qk_rms", attempt=ATTEMPT,
                 rescaled_at=(3, 7), zero_loss_at=None):
        self.updates, self.interval, self.attention, self.attempt = updates, updates // 20, attention, attempt
        self.spec = {"kind": "s6", "head": head, "q": q, "seed": seed, "learning_rate": lr, "updates": updates,
                     "attention": attention, "registered_learning_rates": [lr], "diagnostic_variant": None,
                     "shared_resource_timing": True, "device": "cpu"}
        self.codec = None if head == R else CODEC
        self.identity = art.expected_identity(attempt, self.spec, PREREG, self.codec)
        self.losses = [{"update": u, "loss": 0.5 + 1.0 / u, "learning_rate_used": lr * (0.25 + u / (2.0 * updates)),
                        "beta1_used": 0.95 - 0.1 * u / updates} for u in range(1, updates + 1)]
        if zero_loss_at is not None:
            self.losses[zero_loss_at - 1]["loss"] = 0.0
        self.validations = [{"update": self.interval * k, "V0_ADE": 5.0 - 0.125 * k} for k in range(1, 21)]
        self.events = [{"update": u, "total_gradient_norm_fp32": "+inf", "total_gradient_norm_fp64": 1.0e5 + u,
                        "clip_coefficient": 1.0 / (1.0e5 + u + 1e-6),
                        "top_parameter_norms": [{"parameter": "encoder.w", "norm": 9.0e4}]}
                       for u in rescaled_at if u <= updates]
        self.step0 = 6.0
        by_update = {event["update"]: event for event in self.events}
        self.steps = []
        for row in self.losses:
            event = by_update.get(row["update"])
            step = dict(row, batch=list(range(row["update"], row["update"] + 32)))
            if event is None:
                step.update(grad_norm_fp32=2.0, clip_coefficient=0.5, rescaled=False)
            else:
                step.update(grad_norm_fp32="+inf", grad_norm_fp64=event["total_gradient_norm_fp64"],
                            clip_coefficient=event["clip_coefficient"], rescaled=True)
            self.steps.append(step)
        self.step0_row = {"kind": "step0_V0", "update": 0, "V0_ADE": self.step0, "variant": None,
                          "attention": attention, "d0_record_ids": {"count": 40, "sha256": "b" * 64}}
        self.steps_raw = lines(self.steps)
        self.diag_raw = lines(self.diag_rows(updates))
        self.pins = {art.STEPS_NAME: pin(self.steps_raw), art.DIAG_NAME: pin(self.diag_raw)}
        self.events_raw = lines(self.events)
        accounting = dict(MEASURED, actual_updates=updates, training_flops_proxy=1000 * updates)
        best = min(self.validations, key=lambda item: item["V0_ADE"])
        self.result = {
            "seed": seed, "q": q, "head": head, "learning_rate": lr, "actual_updates": updates, "batch_size": 32,
            "precision": "fp32", "optimizer": "AdamW(weight_decay=1e-4,eps=1e-4)", "gradient_clip": 1.0,
            "initialization": "captured", "attention": attention, "diagnostic_variant": None,
            "diagnostic_observation": False, "step0_V0_ADE": self.step0, "diagnostic_records": 1,
            "scheduler_horizon": updates, "ordinary_clip_count": 0,
            "gradient_norm_rescaled_count": len(self.events), "gradient_norm_rescaled_steps": copy.deepcopy(self.events),
            "scheduler": "OneCycleLR(max_lr=learning_rate,total_steps=U)", "best_update": best["update"],
            "best_V0_ADE": best["V0_ADE"], "validations": copy.deepcopy(self.validations),
            "losses": copy.deepcopy(self.losses), "accounting": accounting, "training_seconds": 12.5,
            "training_started_at_utc": "2026-11-13T10:00:00.000001+00:00",
            "training_finished_at_utc": "2026-11-13T10:00:12.500001+00:00", "shared_resource_timing": True,
            "diagnostic_files": copy.deepcopy(self.pins),
            "gradient_norm_rescaled_log": ({"name": art.LOG, "bytes": len(self.events_raw),
                                            "sha256": digest(self.events_raw)} if self.events else None)}
        self.curve_raw = canonical(self.curve(20))
        self.provenance = {
            "schema": "skillformer_training_provenance_v3", "status": "PENDING_PARENT_ACCEPTANCE",
            "attempt_id": attempt, "training_request": self.spec, "codec_asset": self.codec,
            "input_control_sha256": {"preregistration": PREREG, "request": "1" * 64}, "checkpoint_sha256": CKPT,
            "result": self.result,
            "prefix": {"curve": {"name": art.CURVE, "bytes": len(self.curve_raw), "sha256": digest(self.curve_raw)},
                       "checkpoint": {"name": "prefix/prefix_best_checkpoint_u%d.pt" % best["update"], "sha256": CKPT,
                                      "bytes": 1234, "best_update": best["update"]}}}
        self.prov_raw = canonical(self.provenance)

    def diag_rows(self, upto, validations=None, failure_row=None):
        rows = [dict(self.step0_row)]
        if upto >= 1:
            rows.append({"kind": "scheduled", "update": 1, "grad_norm_fp32": 2.0, "rescaled": False,
                         "gradients": {"encoder.w": {"norm": 2.0}}, "parameters": {}, "attention": {}})
        for row in (self.validations if validations is None else validations):
            if row["update"] <= upto:
                rows.append({"kind": "validation", "update": row["update"], "V0_ADE": row["V0_ADE"]})
        if failure_row is not None:
            rows.append(failure_row)
        return rows

    def curve(self, n, checkpoint_sha=CKPT):
        validations = copy.deepcopy(self.validations[:n])
        best = min(validations, key=lambda item: item["V0_ADE"])
        boundary = validations[-1]["update"]
        return {"schema": "skillformer_calibration_prefix_v1", "status": "CALIBRATION_PREFIX_ONLY",
                "identity": self.identity, "validations": validations, "best_update": best["update"],
                "best_V0_ADE": best["V0_ADE"],
                "rescaled_count": sum(1 for event in self.events if event["update"] <= boundary),
                "ordinary_clip_count": 0,
                "checkpoint": {"name": "prefix_best_checkpoint_u%d.pt" % best["update"],
                               "sha256": checkpoint_sha if n == 20 else "9" * 64, "bytes": 1234,
                               "best_update": best["update"]}}

    def complete_returned(self):
        out = {art.PROVENANCE_PATH: self.prov_raw, art.CURVE_PATH: self.curve_raw, art.STEPS_PATH: self.steps_raw,
               art.DIAG_PATH: self.diag_raw}
        if self.events:
            out[art.LOG_PATH] = self.events_raw
        return out

    # --- trainer-written failures -------------------------------------------------------------------------------
    def trainer_record(self, phase, last, cls, kind, error, evidence, *, detail=None, validations=None,
                       step0="default", recording_errors=()):
        logged = [event for event in self.events if event["update"] <= last]
        if validations is None:
            validations = copy.deepcopy(self.validations[:last // self.interval])
        if step0 == "default":
            step0 = None if phase in ("setup", "flops_measurement") else self.step0
        return {"error": error, "phase": phase, "last_completed_update": last, "scheduler_horizon": self.updates,
                "losses": copy.deepcopy(self.losses[:last]), "validations": validations,
                "rescaled_count": len(logged), "rescaled_log": reference(logged), "unlogged_event": None,
                "ordinary_clip_count": 0, "accounting": None if phase == "setup" else dict(MEASURED),
                "step0_V0_ADE": step0, "diagnostic_variant": None, "attention": self.attention,
                "failure_detail": {} if detail is None else detail,
                "training_seconds": 3.0 if phase in ("training", "finalization") else None,
                "job_seconds": 4.0, "worker_seconds": 5.0, "recording_errors": list(recording_errors),
                "failure_class": cls, "failure_kind": kind, "failure_evidence": evidence}

    def record_raw(self, record):
        return canonical(fj(dict(record, identity=self.identity, status="FAILED_RUN_PROGRESS")))

    def trainer_files(self, record, steps_upto=None, failure_row=True):
        last = record["last_completed_update"]
        n = last if steps_upto is None else steps_upto
        row = ({"kind": "failure", **{key: record[key] for key in FAILURE_ROW_KEYS}} if failure_row else None)
        if record["phase"] in ("setup", "flops_measurement", "step0_evaluation"):
            diags = ([dict(self.step0_row)] if record["step0_V0_ADE"] is not None else []) + ([fj(row)] if row else [])
            return {art.STEPS_PATH: b"", art.DIAG_PATH: lines(diags)}
        diags = self.diag_rows(last, record["validations"], fj(row) if row else None)
        return {art.STEPS_PATH: lines(self.steps[:n]), art.DIAG_PATH: lines(diags)}

    def trainer_returned(self, record, **files):
        raw = self.record_raw(record)
        out = {art.FAILURE_PATH: raw}
        out.update(self.trainer_files(record, **files))
        n = len(record["validations"])
        if n:
            curve = self.curve(n)
            out[art.CURVE_PATH] = canonical(curve)
        logged = lines([event for event in self.events if event["update"] <= record["last_completed_update"]])
        if logged:
            out[art.LOG_PATH] = logged
        return out

    # --- run-written failures -----------------------------------------------------------------------------------
    def outputs(self, checkpoint=None, provenance=None, pins="default"):
        return {"diagnostic_files": copy.deepcopy(self.pins) if pins == "default" else pins,
                "checkpoint": checkpoint, "provenance": provenance}

    def run_record(self, phase="worker_finalization", exc=None, *, raised_by_check=None, outputs=None,
                   recording_errors=()):
        if exc is None:
            exc, raised_by_check = BoundaryError(BUDGET), True
        cls, kind, evidence, message = other_evidence(exc, self.updates, phase, bool(raised_by_check))
        result = self.result
        return {"error": message, "phase": phase, "last_completed_update": self.updates,
                "scheduler_horizon": self.updates, "losses": copy.deepcopy(result["losses"]),
                "validations": copy.deepcopy(result["validations"]), "rescaled_count": len(self.events),
                "rescaled_log": reference(self.events), "unlogged_event": None, "ordinary_clip_count": 0,
                "accounting": copy.deepcopy(result["accounting"]), "step0_V0_ADE": self.step0,
                "diagnostic_variant": None, "attention": self.attention, "failure_detail": {},
                "training_seconds": result["training_seconds"], "job_seconds": None, "worker_seconds": 20.0,
                "recording_errors": list(recording_errors), "failure_class": cls, "failure_kind": kind,
                "failure_evidence": evidence, "worker_outputs": self.outputs() if outputs is None else outputs}

    def run_returned(self, record, provenance=False, steps_raw=None):
        out = {art.FAILURE_PATH: self.record_raw(record), art.CURVE_PATH: self.curve_raw,
               art.STEPS_PATH: self.steps_raw if steps_raw is None else steps_raw, art.DIAG_PATH: self.diag_raw}
        if self.events:
            out[art.LOG_PATH] = self.events_raw
        if provenance:
            out[art.PROVENANCE_PATH] = self.prov_raw if provenance is True else provenance
        return out

    def evidence(self, returned, **kwargs):
        return art.failed_run_evidence(returned, self.spec, PREREG, self.attempt, self.codec, **kwargs)

    def validate(self, record_raw, provenance_raw=None):
        return art.validate_prefix_failure(None, record_raw, None, self.spec, PREREG, self.attempt, self.codec,
                                           provenance_raw=provenance_raw)


def refused(test, fn, *args, **kwargs):
    with test.assertRaises((ValueError, KeyError, TypeError, IndexError, AttributeError)):
        fn(*args, **kwargs)


class Helpers(unittest.TestCase):
    def test_bits_and_strict_json(self):
        self.assertTrue(art.bitwise_equal(0.1, 0.1))
        self.assertFalse(art.bitwise_equal(0.0, -0.0))
        self.assertFalse(art.bitwise_equal(0, 0.0))
        self.assertFalse(art.bitwise_equal(True, 1))
        self.assertFalse(art.bitwise_equal(float("nan"), float("nan")))
        self.assertFalse(art.bitwise_equal("nan", 1.0))
        self.assertFalse(art.bitwise_equal(1e-4, math.nextafter(1e-4, 1.0)))
        self.assertTrue(art.bitwise_equal({"a": [1, 2.5, None, "x"]}, {"a": [1, 2.5, None, "x"]}))
        for bad in (0, "0.1", float("inf"), True, None):
            refused(self, art.float_bits, bad)
        self.assertEqual(art.strict_json(b'{"a":1}\n'), {"a": 1})
        for raw in (b'{"a":1,"a":2}\n', b'{"a":NaN}\n', b'{"a":1e400}\n', b'{"a": 1}\n', b'{"a":1}',
                    b'{"a":1.0e-4}\n', b"\xff\n", "x"):
            refused(self, art.strict_json, raw)
        RESULTS["bits_and_strict_json"] = "ok"

    def test_single_source(self):
        self.assertIs(art.OTHER_KINDS, fk.OTHER_KINDS)
        self.assertIs(art.NUMERIC_KINDS, fk.NUMERIC_KINDS)
        self.assertIs(art.OOM_KINDS, fk.OOM_KINDS)
        self.assertIs(art.EVIDENCE_CHECKS, fk.EVIDENCE_CHECKS)
        self.assertIs(art.canonical, fdb.canonical)
        self.assertIs(art.digest, fdb.digest)
        self.assertIs(art.require, fdb.require)
        self.assertTrue(issubclass(art.LatchedEvidenceIncomplete, BoundaryError))
        self.assertEqual(art.PROJECTION_KEYS, sch.FAILURE_KEYS)
        self.assertEqual(art.GATE_KEYS, sch.GATE_INPUT_KEYS)
        self.assertEqual(art.NUMERIC_ENDED_BY, "NumericFailure")
        RESULTS["single_source"] = "ok"


class Complete(unittest.TestCase):
    def test_accepted(self):
        for head in (R, O):
            run = Run(head=head)
            out = art.complete_run_evidence(run.complete_returned(), run.spec, PREREG, run.attempt, run.codec,
                                            checkpoint_sha256=CKPT)
            self.assertEqual(out["status"], "ACCEPTED", out["reason"])
            self.assertEqual(out["recorder"]["step_rows"], run.updates)
            self.assertEqual(out["gate_inputs"]["completed_updates"], run.updates)
            self.assertEqual(out["gate_inputs"]["rescaled_count"], 2)
            self.assertEqual(art.gate_projection(run.prov_raw, run.spec, PREREG, run.attempt, run.codec),
                             out["gate_inputs"])
        wrong_ckpt = art.complete_run_evidence(run.complete_returned(), run.spec, PREREG, run.attempt, run.codec,
                                               checkpoint_sha256="f" * 64)
        self.assertEqual(wrong_ckpt["status"], "EVIDENCE_INCOMPLETE")
        RESULTS["complete_accepted"] = "ok"

    def recorder(self, run, steps=None, diags=None, *, keep_pins=False, extra=None):
        """Self-consistent edit: new bytes and (unless keep_pins) new pins in the result, so only the value
        cross-check can refuse."""
        steps_raw = lines(steps) if isinstance(steps, list) else (run.steps_raw if steps is None else steps)
        diag_raw = lines(diags) if isinstance(diags, list) else (run.diag_raw if diags is None else diags)
        result = copy.deepcopy(run.result)
        if not keep_pins:
            result["diagnostic_files"] = {art.STEPS_NAME: pin(steps_raw), art.DIAG_NAME: pin(diag_raw)}
        files = {art.STEPS_PATH: steps_raw, art.DIAG_PATH: diag_raw}
        files.update(extra or {})
        return art.recorder_evidence(files, run.attention, result=result)

    def test_value_mutations(self):
        run = Run(zero_loss_at=4)
        self.assertEqual(self.recorder(run)["status"], "ACCEPTED")
        table = {}

        def step_mut(name, fn):
            steps = copy.deepcopy(run.steps)
            fn(steps)
            table[name] = self.recorder(run, steps)["status"]

        step_mut("loss_bit", lambda s: s[9].update(loss=math.nextafter(s[9]["loss"], 2.0)))
        step_mut("signed_zero", lambda s: s[3].update(loss=-0.0))
        step_mut("lr_ulp", lambda s: s[5].update(learning_rate_used=math.nextafter(s[5]["learning_rate_used"], 1.0)))
        step_mut("beta1", lambda s: s[6].update(beta1_used=0.9))
        step_mut("swapped_losses", lambda s: (s[1].update(loss=run.losses[2]["loss"]),
                                              s[2].update(loss=run.losses[1]["loss"])))
        step_mut("int_lr", lambda s: s[0].update(learning_rate_used=0))
        step_mut("rescaled_flag", lambda s: s[2].update(rescaled=False, grad_norm_fp32=2.0) or s[2].pop("grad_norm_fp64"))
        step_mut("fp64_norm", lambda s: s[2].update(grad_norm_fp64=s[2]["grad_norm_fp64"] + 1.0))
        step_mut("missing_row", lambda s: s.pop(10))
        step_mut("extra_key", lambda s: s[0].update(note=1))
        step_mut("batch_31", lambda s: s[0].update(batch=list(range(31))))
        step_mut("string_loss", lambda s: s[0].update(loss="nan"))
        raw = run.steps_raw
        first = raw.split(b"\n", 1)[0]
        table["duplicate_key"] = self.recorder(run, raw.replace(first, first[:-1] + b',"update":1}', 1))["status"]
        table["nan_token"] = self.recorder(run, raw.replace(b'"loss":1.5', b'"loss":NaN', 1))["status"]
        lr_text = json.dumps(run.steps[0]["learning_rate_used"]).encode()
        respelled = b"%.6e" % run.steps[0]["learning_rate_used"]  # same value, non-canonical spelling
        self.assertNotEqual(respelled, lr_text)
        table["number_spelling"] = self.recorder(run, raw.replace(lr_text, respelled, 1))["status"]
        table["partial_line"] = self.recorder(run, raw[:-3])["status"]
        diags = run.diag_rows(run.updates)
        diags[0]["V0_ADE"] = math.nextafter(diags[0]["V0_ADE"], 7.0)
        table["step0_bit"] = self.recorder(run, None, diags)["status"]
        diags = run.diag_rows(run.updates)
        diags[-1]["V0_ADE"] = math.nextafter(diags[-1]["V0_ADE"], 7.0)
        table["validation_bit"] = self.recorder(run, None, diags)["status"]
        diags = run.diag_rows(run.updates)
        diags.append({"kind": "mystery", "update": 3})
        table["unknown_diag_kind"] = self.recorder(run, None, diags)["status"]
        table["pin_mismatch"] = self.recorder(run, raw.replace(b'"batch":[1,', b'"batch":[0,', 1),
                                              keep_pins=True)["status"]
        table["truncated_returned"] = self.recorder(run, extra={art.TRUNCATED_PATH: b"{}"})["status"]
        result = copy.deepcopy(run.result)
        result["diagnostic_files"][art.TRUNCATED_NAME] = pin(b"{}")
        table["truncated_pinned"] = art.recorder_evidence({art.STEPS_PATH: run.steps_raw, art.DIAG_PATH: run.diag_raw,
                                                           art.TRUNCATED_PATH: b"{}"}, run.attention,
                                                          result=result)["status"]
        table["steps_not_returned"] = art.recorder_evidence({art.DIAG_PATH: run.diag_raw}, run.attention,
                                                            result=run.result)["status"]
        self.assertEqual(set(table.values()), {"EVIDENCE_INCOMPLETE"}, table)
        RESULTS["complete_value_mutations"] = table

    def test_validate_curve_refusals(self):
        run = Run()
        art.validate_curve(run.result, run.spec, "raw")
        table = {}

        def mut(name, fn):
            result = copy.deepcopy(run.result)
            fn(result)
            try:
                art.validate_curve(result, run.spec, "raw")
                table[name] = "ACCEPTED"
            except (ValueError, KeyError, TypeError, IndexError):
                table[name] = "REFUSED"

        mut("int_lr", lambda r: r["losses"][4].update(learning_rate_used=0))
        mut("int_loss", lambda r: r["losses"][4].update(loss=1))
        mut("missing_row", lambda r: r["losses"].pop(7))
        mut("numbering", lambda r: [row.update(update=row["update"] - 1) for row in r["losses"]])
        mut("step0_missing", lambda r: r.update(step0_V0_ADE=None))
        mut("diag_files_missing", lambda r: r.pop("diagnostic_files"))
        mut("diag_files_pending", lambda r: r["diagnostic_files"].update({"steps.jsonl.pending": pin(b"")}))
        mut("snapshot_failure", lambda r: r["diagnostic_files"].update({"snapshot_failure.pt": pin(b"x")}))
        mut("int_v0", lambda r: r["validations"][3].update(V0_ADE=4))
        mut("z_timestamp", lambda r: r.update(training_started_at_utc="2026-11-13T10:00:00.000001Z"))
        mut("best_signed_zero", lambda r: (r["validations"][19].update(V0_ADE=0.0), r.update(best_V0_ADE=-0.0)))
        self.assertEqual(set(table.values()), {"REFUSED"}, table)
        RESULTS["validate_curve_refusals"] = table

    def test_projections_into_attempt_schema(self):
        row = [r for r in er.expected_rows("Q", "Q1", 19200) if r["head"] == R and r["seed"] == 1001][0]
        plan_row = {"run_id": RUN_ID, "q": row["q"], "head": row["head"], "learning_rate": row["learning_rate"],
                    "seed": row["seed"], "updates": row["updates"], "role": row["role"]}
        identity = sch.history_identity(er.PLAN_SCHEMA_E, "d" * 64, "Q1", plan_row, er.ATTENTION["Q"])
        big = Run(updates=19200, head=row["head"], lr=row["learning_rate"], q=row["q"], seed=row["seed"],
                  rescaled_at=(5,))
        out = art.complete_run_evidence(big.complete_returned(), big.spec, PREREG, big.attempt, big.codec,
                                        checkpoint_sha256=CKPT)
        self.assertEqual(out["status"], "ACCEPTED", out["reason"])
        attempt = {"schema": sch.SCHEMA_ATTEMPT, "identity": identity, "attempt_id": ATTEMPT, "request_sha256": "1" * 64,
                   "q_lock_sha256": None, "transport_failed": False,
                   "stage1": {"status": "COMPLETE", "readback_entry": "rb1", "summary_sha256": "2" * 64},
                   "stage2": {"status": "COMPLETE_ACCEPTED", "evidence_entry": "ev1", "summary_sha256": "3" * 64,
                              "evidence_rereads_used": 0},
                   "failure": None, "gate_inputs": out["gate_inputs"]}
        sch.validate_attempt(attempt)
        small = Run()
        evidence = {"update": 13, "phase": "forward", "check": "loss_finite", "tensors": [],
                    "ended_by": "NumericFailure", "loss": "nan"}
        record = small.trainer_record("training", 12, "NUMERIC", "nonfinite_loss", "nonfinite S6 loss", evidence,
                                      detail={"update": 13, "phase": "forward", "loss": "nan"})
        projection = art.failure_projection(small.record_raw(record), small.spec, PREREG, small.attempt, small.codec)
        self.assertEqual(set(projection), sch.FAILURE_KEYS)
        failed = dict(attempt, stage1={"status": "FAILED", "readback_entry": "rb1", "summary_sha256": "2" * 64},
                      stage2=dict(attempt["stage2"], status="FAILED_ACCEPTED"), failure=projection, gate_inputs=None)
        sch.validate_attempt(failed)
        self.assertEqual(sch.attempt_disposition(failed), "CLOSED")
        RESULTS["projections_into_attempt_schema"] = {"gate_points": len(out["gate_inputs"]["validations"]),
                                                      "projection_kind": projection["failure_kind"]}


class TrainerFailures(unittest.TestCase):
    def accepted(self, run, record, **files):
        out = run.evidence(run.trainer_returned(record, **files))
        self.assertEqual(out["status"], "ACCEPTED", out["reason"])
        return out

    def status(self, run, record, **files):
        return run.evidence(run.trainer_returned(record, **files))

    def v0_numeric(self, run, **change):
        evidence = {"update": 12, "phase": "validation", "check": "v0_prediction_and_ade_finite", "tensors": [],
                    "ended_by": "NumericFailure", "records": 70, "records_examined": 32, "nonfinite_records": 1,
                    "ade_finite": False, "failing_batch_start": 0}
        evidence.update(change)
        return run.trainer_record("training", 12, "NUMERIC", "nonfinite_v0_prediction",
                                  "nonfinite V0 prediction or ADE at update 12", evidence,
                                  detail={"update": 12, "phase": "validation"},
                                  validations=copy.deepcopy(run.validations[:5]))

    def test_v0_early_stop(self):
        run = Run()
        table = {"masked_budget_case": self.accepted(run, self.v0_numeric(run))["failure"]["failure_kind"],
                 "last_partial_batch": self.accepted(run, self.v0_numeric(
                     run, failing_batch_start=64, records_examined=70))["status"],
                 "ade_overflow": self.accepted(run, self.v0_numeric(run, nonfinite_records=0))["status"],
                 "ended_by_interrupt": self.accepted(run, self.v0_numeric(run, ended_by="KeyboardInterrupt"))["status"]}
        step0 = {"update": 0, "phase": "step0_evaluation", "check": "v0_prediction_and_ade_finite", "tensors": [],
                 "ended_by": "NumericFailure", "records": 70, "records_examined": 32, "nonfinite_records": 3,
                 "ade_finite": False, "failing_batch_start": 0}
        record = run.trainer_record("step0_evaluation", 0, "NUMERIC", "nonfinite_v0_prediction", "nonfinite V0",
                                    step0, step0=None)
        table["step0_variant"] = self.accepted(run, record)["status"]
        bad = {"examined_over_records": {"records_examined": 71}, "misaligned_start": {"failing_batch_start": 16},
               "examined_mismatch": {"records_examined": 64}, "start_beyond": {"failing_batch_start": 96,
                                                                               "records_examined": 70},
               "nonfinite_over_batch": {"nonfinite_records": 33}, "finite_claim": {"nonfinite_records": 0,
                                                                                    "ade_finite": True},
               "bool_records": {"records": True}, "float_examined": {"records_examined": 32.0}}
        for name, change in bad.items():
            table[name] = self.status(run, self.v0_numeric(run, **change))["status"]
        for name, drop in (("missing_ended_by", "ended_by"), ("v7_format", "records_examined")):
            record = self.v0_numeric(run)
            record["failure_evidence"].pop(drop)
            if name == "v7_format":
                record["failure_evidence"].pop("failing_batch_start")
                record["failure_evidence"].pop("ended_by")
            table[name] = self.status(run, record)["status"]
        record = self.v0_numeric(run)
        record["failure_evidence"]["note"] = 1
        table["extra_key"] = self.status(run, record)["status"]
        record = self.v0_numeric(run)
        record["failure_evidence"]["v0_scan"] = {"update": 12, "phase": "validation", "records": 70,
                                                 "records_examined": 32}
        table["numeric_with_v0_scan"] = self.status(run, record)["status"]
        expected_ok = {"masked_budget_case", "last_partial_batch", "ade_overflow", "ended_by_interrupt",
                       "step0_variant"}
        for name, value in table.items():
            want = ("nonfinite_v0_prediction" if name == "masked_budget_case" else "ACCEPTED") if name in expected_ok \
                else "EVIDENCE_INCOMPLETE"
            self.assertEqual(value, want, name)
        RESULTS["v0_early_stop"] = table

    def other_mid_scan(self, run, scan=None, *, point=False, phase="validation", update=12, drop_scan=False):
        cls, kind, evidence, message = other_evidence(BoundaryError(BUDGET), update, phase, True)
        if not drop_scan:
            evidence["v0_scan"] = scan or {"update": update, "phase": phase, "records": 70, "records_examined": 64}
        validations = copy.deepcopy(run.validations[:6 if point else 5])
        return run.trainer_record("training", 12, cls, kind, message, evidence,
                                  detail={"update": 12, "phase": phase}, validations=validations)

    def test_other_v0_scan(self):
        run = Run()
        table = {"mid_scan": self.accepted(run, self.other_mid_scan(run))["failure"]["failure_kind"],
                 "first_batch": self.accepted(run, self.other_mid_scan(
                     run, {"update": 12, "phase": "validation", "records": 70, "records_examined": 0}))["status"],
                 "callback_after_point": self.accepted(run, self.other_mid_scan(run, point=True,
                                                                                drop_scan=True))["status"],
                 "point_and_full_scan": self.accepted(run, self.other_mid_scan(
                     run, {"update": 12, "phase": "validation", "records": 70, "records_examined": 70},
                     point=True))["status"]}
        cls, kind, evidence, message = other_evidence(BoundaryError(BUDGET), 0, "step0_evaluation", True)
        evidence["v0_scan"] = {"update": 0, "phase": "step0_evaluation", "records": 70, "records_examined": 32}
        record = run.trainer_record("step0_evaluation", 0, cls, kind, message, evidence, step0=None)
        table["step0_mid_scan"] = self.accepted(run, record)["status"]
        record["failure_evidence"].pop("v0_scan")
        table["step0_missing_scan"] = self.status(run, record)["status"]
        bad = {
            "missing_scan": self.other_mid_scan(run, drop_scan=True),
            "scan_update": self.other_mid_scan(run, {"update": 10, "phase": "validation", "records": 70,
                                                     "records_examined": 64}),
            "scan_phase": self.other_mid_scan(run, {"update": 12, "phase": "step0_evaluation", "records": 70,
                                                    "records_examined": 64}),
            "examined_33": self.other_mid_scan(run, {"update": 12, "phase": "validation", "records": 70,
                                                     "records_examined": 33}),
            "examined_over": self.other_mid_scan(run, {"update": 12, "phase": "validation", "records": 70,
                                                       "records_examined": 96}),
            "point_partial_scan": self.other_mid_scan(run, point=True),
            "scan_extra_key": self.other_mid_scan(run, {"update": 12, "phase": "validation", "records": 70,
                                                        "records_examined": 64, "bad": 0}),
        }
        cls, kind, evidence, message = other_evidence(BoundaryError(BUDGET), 13, "pre_step_check", True)
        evidence["v0_scan"] = {"update": 13, "phase": "validation", "records": 70, "records_examined": 0}
        bad["scan_outside_eval"] = run.trainer_record("training", 12, cls, kind, message, evidence,
                                                      detail={"update": 13, "phase": "pre_step_check"})
        for name, record in bad.items():
            table[name] = self.status(run, record)["status"]
        for name, value in table.items():
            want = ("time_or_authorization_limit" if name == "mid_scan" else "EVIDENCE_INCOMPLETE"
                    if name in bad or name == "step0_missing_scan" else "ACCEPTED")
            self.assertEqual(value, want, name)
        RESULTS["other_v0_scan"] = table

    def in_loop(self, run, kind, *, rows=True, ended_by="NumericFailure"):
        tensors = tensor_rows() if rows else []
        if kind == "nonfinite_gradient_element":
            evidence = {"update": 13, "phase": "clipping", "check": "gradient_elements_finite", "tensors": tensors,
                        "ended_by": ended_by}
            detail = {"update": 13, "phase": "clipping"}
            if rows:
                detail["nonfinite_gradient_parameters"] = tensor_rows()
        elif kind == "nonfinite_parameter_or_optimizer_state":
            evidence = {"update": 13, "phase": "after_update", "check": "parameters_and_adamw_state_finite",
                        "tensors": tensors, "ended_by": ended_by}
            detail = {"update": 13, "phase": "scheduler_stepped"}
            if rows:
                detail["nonfinite_after_update"] = tensor_rows()
        else:
            evidence = {"update": 13, "phase": "clipping", "check": "total_norm_fp64_finite", "ended_by": ended_by,
                        "total_norm_fp64": "inf",
                        "tensors": [{"name": "encoder.w", "norm_fp64": "inf"}] if rows else []}
            detail = {"update": 13, "phase": "clipping"}
        return run.trainer_record("training", 12, "NUMERIC", kind, "numeric failure", evidence, detail=detail)

    def test_latched_and_in_loop(self):
        run = Run()
        table = {}
        for kind in ("nonfinite_gradient_element", "nonfinite_parameter_or_optimizer_state",
                     "nonfinite_total_norm_fp64"):
            table[kind + "/complete"] = self.accepted(run, self.in_loop(run, kind))["status"]
            latched = run.evidence(run.trainer_returned(self.in_loop(run, kind, rows=False,
                                                                     ended_by="OutOfMemoryError")))
            self.assertEqual((latched["status"], latched["latched_incomplete"]), ("EVIDENCE_INCOMPLETE", True), kind)
            self.assertIn(art.LATCHED_INCOMPLETE, latched["reason"])
            self.assertIsNone(latched["failure"])
            self.assertFalse(latched["retry_evidence"])
            with self.assertRaises(art.LatchedEvidenceIncomplete):
                run.validate(run.record_raw(self.in_loop(run, kind, rows=False, ended_by="OutOfMemoryError")))
            table[kind + "/latched"] = "LATCHED_INCOMPLETE"
        table["gradient_empty_by_numeric"] = self.status(run, self.in_loop(
            run, "nonfinite_gradient_element", rows=False))["status"]
        record = self.in_loop(run, "nonfinite_gradient_element")
        record["failure_detail"]["nonfinite_gradient_parameters"][0]["nan"] = 3
        table["detail_mismatch"] = self.status(run, record)["status"]
        record = self.in_loop(run, "nonfinite_gradient_element")
        record["failure_evidence"]["classification_error"] = "classify raised"
        table["classification_error_allowed"] = self.accepted(run, record)["status"]
        loss = {"update": 13, "phase": "forward", "check": "loss_finite", "tensors": [], "ended_by": "NumericFailure",
                "loss": "nan"}
        record = run.trainer_record("training", 12, "NUMERIC", "nonfinite_loss", "nonfinite S6 loss", loss,
                                    detail={"update": 13, "phase": "forward", "loss": "nan"})
        table["loss"] = self.accepted(run, record)["status"]
        record["failure_evidence"]["update"] = 12
        table["loss_wrong_update"] = self.status(run, record)["status"]
        self.assertEqual(table["gradient_empty_by_numeric"], "EVIDENCE_INCOMPLETE")
        self.assertEqual(table["detail_mismatch"], "EVIDENCE_INCOMPLETE")
        self.assertEqual(table["loss_wrong_update"], "EVIDENCE_INCOMPLETE")
        self.assertEqual(table["loss"], "ACCEPTED")
        RESULTS["latched_and_in_loop"] = table

    def other_record(self, run, cls, kind, evidence, message, **kw):
        return run.trainer_record("training", 12, cls, kind, message, evidence, detail={"update": 13,
                                                                                      "phase": "forward"}, **kw)

    def test_f7_relabels_and_tiers(self):
        run = Run()
        table = {}
        oom = {"update": 13, "phase": "forward", "check": "OutOfMemoryError", "tensors": [],
               "exception_types": list(OOM_TYPES), "raised_by_check": False}
        out = self.accepted(run, self.other_record(run, "OTHER", "gpu_out_of_memory", oom, OOM_MESSAGE))
        table["real_gpu_oom"] = (out["failure"]["failure_kind"], out["retry_evidence"])
        self.assertEqual(table["real_gpu_oom"], ("gpu_out_of_memory", True))
        cls, kind, evidence, message = other_evidence(MemoryError(), 13, "forward")
        out = self.accepted(run, self.other_record(run, cls, kind, evidence, message))
        table["host_oom"] = (kind, out["retry_evidence"])
        self.assertEqual(table["host_oom"], ("host_out_of_memory", True))
        cls, kind, evidence, message = other_evidence(RuntimeError("CUDA error: out of memory"), 13, "forward")
        out = self.accepted(run, self.other_record(run, cls, kind, evidence, message))
        table["memory_like"] = (kind, out["retry_evidence"], out["memory_like"])
        self.assertEqual(table["memory_like"], ("other_exception", False, "cuda_error_out_of_memory"))
        refusals = {}
        cls, kind, evidence, message = other_evidence(OSError(28, "No space left on device"), 13, "forward")
        refusals["oserror_as_gpu_oom"] = self.other_record(run, cls, "gpu_out_of_memory", evidence, message)
        refusals["oom_raised_by_check"] = self.other_record(run, "OTHER", "gpu_out_of_memory",
                                                            dict(oom, raised_by_check=True), OOM_MESSAGE)
        refusals["oom_unanchored"] = self.other_record(run, "OTHER", "gpu_out_of_memory", oom,
                                                       "error: CUDA out of memory")
        refusals["check_chain_mismatch"] = self.other_record(run, "OTHER", "gpu_out_of_memory",
                                                             dict(oom, check="OSError"), OOM_MESSAGE)
        refusals["chain_missing"] = self.other_record(
            run, "OTHER", "gpu_out_of_memory", {k: v for k, v in oom.items() if k != "exception_types"}, OOM_MESSAGE)
        refusals["chain_not_base"] = self.other_record(run, "OTHER", "gpu_out_of_memory",
                                                       dict(oom, exception_types=OOM_TYPES[:-1]), OOM_MESSAGE)
        refusals["raised_by_check_int"] = self.other_record(run, "OTHER", "gpu_out_of_memory",
                                                            dict(oom, raised_by_check=0), OOM_MESSAGE)
        refusals["extra_other_key"] = self.other_record(run, "OTHER", "gpu_out_of_memory", dict(oom, note=1),
                                                        OOM_MESSAGE)
        refusals["fallback_claims_oom"] = self.other_record(
            run, "OTHER", "gpu_out_of_memory", fk.fallback_evidence(13, "forward", RuntimeError("classify")),
            OOM_MESSAGE)
        loss = {"update": 13, "phase": "forward", "check": "loss_finite", "tensors": [], "ended_by": "NumericFailure",
                "loss": "nan"}
        refusals["numeric_relabelled_oom"] = run.trainer_record(
            "training", 12, "OTHER", "gpu_out_of_memory", "nonfinite S6 loss", loss,
            detail={"update": 13, "phase": "forward", "loss": "nan"})
        for name, record in refusals.items():
            out = self.status(run, record)
            table[name] = out["status"]
            self.assertEqual((out["status"], out["retry_evidence"]), ("EVIDENCE_INCOMPLETE", False), name)
        fallback = self.other_record(run, "OTHER", "other_exception",
                                     fk.fallback_evidence(13, "forward", RuntimeError("classify")), "boom")
        table["fallback_other_exception"] = self.accepted(run, fallback)["status"]
        RESULTS["f7_relabels_and_tiers"] = table

    def test_lost_rows_allowance(self):
        run = Run()
        cls, kind, evidence, message = other_evidence(OSError(5, "Input/output error"), 13, "forward")
        record = self.other_record(run, cls, kind, evidence, message)
        genuine = self.status(run, record, steps_upto=10)
        forged = copy.deepcopy(record)
        _, _, value_evidence, value_message = other_evidence(ValueError("bad value"), 13, "forward")
        forged.update(failure_kind="io_error", failure_evidence=value_evidence, error=value_message)
        forged_out = self.status(run, forged, steps_upto=10)
        recorder = art.recorder_evidence(run.trainer_files(forged, steps_upto=10), run.attention, record=forged)
        budget = other_evidence(BoundaryError(BUDGET), 13, "pre_step_check", True)
        budget_record = run.trainer_record("training", 12, budget[0], budget[1], budget[3], budget[2],
                                           detail={"update": 13, "phase": "pre_step_check"})
        lost_budget = self.status(run, budget_record, steps_upto=10)
        flushed = run.trainer_record("training", 12, budget[0], budget[1], budget[3], budget[2],
                                     detail={"update": 13, "phase": "pre_step_check"},
                                     recording_errors=[{"step": "flush", "error": "disk"}])
        flush_ok = self.status(run, flushed, steps_upto=10)
        bad_step = run.trainer_record("training", 12, budget[0], budget[1], budget[3], budget[2],
                                      detail={"update": 13, "phase": "pre_step_check"},
                                      recording_errors=[{"step": "made_up", "error": "x"}])
        table = {"genuine_io_error": genuine["status"], "forged_io_error": forged_out["status"],
                 "forged_recorder_only": recorder["status"], "budget_lost_rows": lost_budget["status"],
                 "flush_error": flush_ok["status"], "unknown_recording_step": self.status(run, bad_step)["status"]}
        self.assertEqual(table, {"genuine_io_error": "ACCEPTED", "forged_io_error": "EVIDENCE_INCOMPLETE",
                                 "forged_recorder_only": "EVIDENCE_INCOMPLETE",
                                 "budget_lost_rows": "EVIDENCE_INCOMPLETE", "flush_error": "ACCEPTED",
                                 "unknown_recording_step": "EVIDENCE_INCOMPLETE"})
        RESULTS["lost_rows_allowance"] = table

    def test_trainer_recorder_prefix(self):
        run = Run()
        budget = other_evidence(BoundaryError(BUDGET), 13, "pre_step_check", True)
        record = run.trainer_record("training", 12, budget[0], budget[1], budget[3], budget[2],
                                    detail={"update": 13, "phase": "pre_step_check"})
        self.accepted(run, record)
        returned = run.trainer_returned(record)
        rows = [json.loads(line) for line in returned[art.STEPS_PATH].splitlines()]
        rows[2]["loss"] = math.nextafter(rows[2]["loss"], 9.0)
        returned[art.STEPS_PATH] = lines(rows)
        table = {"row_loss_differs": run.evidence(returned)["status"]}
        returned = run.trainer_returned(record)
        returned[art.PROVENANCE_PATH] = run.prov_raw
        table["trainer_with_provenance"] = run.evidence(returned)["status"]
        table["trainer_with_worker_outputs"] = run.evidence(
            run.trainer_returned(dict(record, worker_outputs=run.outputs())))["status"]
        table["checkpoint_observed"] = run.evidence(run.trainer_returned(record), checkpoint=CKPT)["status"]
        table["checkpoint_absent_ok"] = run.evidence(run.trainer_returned(record), checkpoint=None)["status"]
        table["step0_missing_in_training"] = self.status(run, run.trainer_record(
            "training", 12, budget[0], budget[1], budget[3], budget[2], detail={"update": 13, "phase": "x"},
            step0=None))["status"]
        self.assertEqual(table, {"row_loss_differs": "EVIDENCE_INCOMPLETE",
                                 "trainer_with_provenance": "EVIDENCE_INCOMPLETE",
                                 "trainer_with_worker_outputs": "EVIDENCE_INCOMPLETE",
                                 "checkpoint_observed": "EVIDENCE_INCOMPLETE", "checkpoint_absent_ok": "ACCEPTED",
                                 "step0_missing_in_training": "EVIDENCE_INCOMPLETE"})
        RESULTS["trainer_recorder_prefix"] = table


class RunWritten(unittest.TestCase):
    def test_budget_after_training(self):
        run = Run()
        record = run.run_record()
        out = run.evidence(run.run_returned(record), checkpoint=None)
        self.assertEqual(out["status"], "ACCEPTED", out["reason"])
        self.assertEqual(out["recorder"]["step_rows"], run.updates)
        self.assertEqual(out["failure"]["failure_kind"], "time_or_authorization_limit")
        self.assertEqual(out["products"], {"checkpoint.pt": {"expect": "absent", "sha256": None},
                                           "provenance.json": {"expect": "absent", "sha256": None}})
        stage = run.evidence(run.run_returned(record), with_recorder=False)
        self.assertEqual((stage["status"], stage["recorder_checked"]), ("ACCEPTED", False))
        summary = run.validate(run.record_raw(record))
        self.assertEqual(summary["failure_record"]["failure_class"], "OTHER")
        self.assertEqual(summary["failure_record"]["exception_type"], fk.BOUNDARY)
        table = {"orphan_checkpoint": run.evidence(run.run_returned(record), checkpoint=CKPT)["status"],
                 "stray_pending_prefix": run.evidence(run.run_returned(record),
                                                      prefix_names=["prefix_curve.json",
                                                                    "failure_record.json.pending"])["status"],
                 "clean_prefix_listing": run.evidence(run.run_returned(record),
                                                      prefix_names=["prefix_curve.json", "failure_record.json",
                                                                    "prefix_best_checkpoint_u40.pt"])["status"]}
        self.assertEqual(table, {"orphan_checkpoint": "EVIDENCE_INCOMPLETE",
                                 "stray_pending_prefix": "EVIDENCE_INCOMPLETE", "clean_prefix_listing": "ACCEPTED"})
        RESULTS["run_written_budget"] = table

    def test_products_and_provenance(self):
        run = Run()
        table = {}
        ck_pub = {"sha256": CKPT, "published": True}
        rec = run.run_record(outputs=run.outputs(checkpoint=ck_pub))
        table["ckpt_published_present"] = run.evidence(run.run_returned(rec), checkpoint=CKPT)["status"]
        table["ckpt_published_missing"] = run.evidence(run.run_returned(rec), checkpoint=None)["status"]
        ck_unpub = {"sha256": CKPT, "published": False}
        rec = run.run_record(outputs=run.outputs(checkpoint=ck_unpub))
        table["ckpt_optional_absent"] = run.evidence(run.run_returned(rec), checkpoint=None)["status"]
        table["ckpt_optional_other_sha"] = run.evidence(run.run_returned(rec), checkpoint="f" * 64)["status"]
        prov_unpub = {"sha256": digest(run.prov_raw), "published": False}
        rec = run.run_record(outputs=run.outputs(checkpoint=ck_pub, provenance=prov_unpub))
        table["prov_optional_absent"] = run.evidence(run.run_returned(rec))["status"]
        table["prov_optional_present"] = run.evidence(run.run_returned(rec, provenance=True))["status"]
        prov_pub = {"sha256": digest(run.prov_raw), "published": True}
        rec = run.run_record(outputs=run.outputs(checkpoint=ck_pub, provenance=prov_pub))
        table["prov_published_present"] = run.evidence(run.run_returned(rec, provenance=True))["status"]
        table["prov_published_missing"] = run.evidence(run.run_returned(rec))["status"]
        rec = run.run_record()
        table["prov_unexpected"] = run.evidence(run.run_returned(rec, provenance=True))["status"]
        altered = copy.deepcopy(run.provenance)
        altered["result"]["step0_V0_ADE"] = 7.0
        altered_raw = canonical(altered)
        rec = run.run_record(outputs=run.outputs(checkpoint=ck_pub, provenance={"sha256": digest(altered_raw),
                                                                                "published": True}))
        table["prov_step0_differs"] = run.evidence(run.run_returned(rec, provenance=altered_raw))["status"]
        rec = run.run_record(outputs=run.outputs(checkpoint=ck_pub, provenance=dict(prov_pub, sha256="0" * 64)))
        table["prov_sha_differs"] = run.evidence(run.run_returned(rec, provenance=True))["status"]
        rec = run.run_record(outputs=run.outputs(checkpoint={"sha256": "0" * 64, "published": True},
                                                 provenance=prov_pub))
        table["ckpt_sha_differs_from_prov"] = run.evidence(run.run_returned(rec, provenance=True))["status"]
        rec = run.run_record(outputs=run.outputs(checkpoint=ck_pub, provenance=prov_pub))
        rec["losses"][4]["loss"] = math.nextafter(rec["losses"][4]["loss"], 9.0)
        table["record_losses_differ"] = run.evidence(run.run_returned(rec, provenance=True))["status"]
        parent = run.run_record("parent_acceptance", BoundaryError("completion receipt exceeds training output budget"),
                                outputs=run.outputs(checkpoint=ck_pub, provenance=prov_pub))
        table["parent_acceptance"] = run.evidence(run.run_returned(parent, provenance=True),
                                                  checkpoint=CKPT)["status"]
        table["parent_kind"] = run.evidence(run.run_returned(parent, provenance=True))["failure"]["failure_kind"]
        want_ok = {"ckpt_published_present", "ckpt_optional_absent", "prov_optional_absent", "prov_optional_present",
                   "prov_published_present", "parent_acceptance"}
        for name, value in table.items():
            if name == "parent_kind":
                self.assertEqual(value, "configuration_or_contract")
            else:
                self.assertEqual(value, "ACCEPTED" if name in want_ok else "EVIDENCE_INCOMPLETE", name)
        RESULTS["products_and_provenance"] = table

    def test_record_mutations(self):
        run = Run()
        ck_pub = {"sha256": CKPT, "published": True}
        prov_pub = {"sha256": digest(run.prov_raw), "published": True}
        table = {}

        def mut(name, fn, base=None):
            record = copy.deepcopy(base or run.run_record())
            fn(record)
            table[name] = run.evidence(run.run_returned(record))["status"]

        mut("v16_shaped", lambda r: [r.pop(key) for key in ("step0_V0_ADE", "diagnostic_variant", "attention",
                                                             "failure_detail", "recording_errors", "worker_outputs")])
        mut("no_worker_outputs", lambda r: r.pop("worker_outputs"))
        mut("step0_null", lambda r: r.update(step0_V0_ADE=None))
        mut("attention_differs", lambda r: r.update(attention="standard"))
        mut("variant_set", lambda r: r.update(diagnostic_variant="v1"))
        mut("detail_non_empty", lambda r: r.update(failure_detail={"update": 40}))
        mut("job_seconds_set", lambda r: r.update(job_seconds=1.0))
        mut("evidence_update", lambda r: r["failure_evidence"].update(update=39))
        mut("evidence_phase", lambda r: r["failure_evidence"].update(phase="training"))
        mut("prov_without_ckpt", lambda r: r["worker_outputs"].update(provenance=prov_pub))
        mut("ckpt_without_pins", lambda r: r["worker_outputs"].update(diagnostic_files=None, checkpoint=ck_pub))
        mut("prov_pub_ckpt_unpub", lambda r: r["worker_outputs"].update(
            checkpoint={"sha256": CKPT, "published": False}, provenance=prov_pub))
        mut("published_not_bool", lambda r: r["worker_outputs"].update(checkpoint={"sha256": CKPT, "published": 1}))
        mut("snapshot_failure_pinned", lambda r: r["worker_outputs"]["diagnostic_files"].update(
            {"snapshot_failure.pt": pin(b"x")}))
        mut("pending_pinned", lambda r: r["worker_outputs"]["diagnostic_files"].update(
            {"diagnostics.jsonl.pending": pin(b"")}))
        mut("truncated_pinned", lambda r: r["worker_outputs"]["diagnostic_files"].update(
            {"TRUNCATED.json": pin(b"{}")}))
        mut("pin_bytes_differ", lambda r: r["worker_outputs"]["diagnostic_files"]["steps.jsonl"].update(bytes=1))
        mut("close_error_with_pins", lambda r: r.update(recording_errors=[{"step": "close", "error": "x"}]))
        mut("flush_error_run_written", lambda r: r.update(recording_errors=[{"step": "flush", "error": "x"}]))
        parent = run.run_record("parent_acceptance", BoundaryError("x"),
                                outputs=run.outputs(checkpoint=ck_pub, provenance=prov_pub))
        mut("parent_with_recording_error", lambda r: r.update(recording_errors=[{"step": "close", "error": "x"}]),
            parent)
        mut("parent_unpublished", lambda r: r["worker_outputs"].update(
            provenance={"sha256": prov_pub["sha256"], "published": False}), parent)
        mut("forged_kind", lambda r: r.update(failure_kind="gpu_out_of_memory"))
        mut("numeric_class", lambda r: r.update(failure_class="NUMERIC"))
        self.assertEqual(set(table.values()), {"EVIDENCE_INCOMPLETE"}, table)
        rows_lost = run.steps_raw[:run.steps_raw.rfind(b"\n", 0, len(run.steps_raw) - 1) + 1]
        rec = run.run_record()
        table["rows_lost_against_pins"] = run.evidence(run.run_returned(rec, steps_raw=rows_lost))["status"]
        self.assertEqual(table["rows_lost_against_pins"], "EVIDENCE_INCOMPLETE")
        RESULTS["run_written_mutations"] = table

    def test_close_error(self):
        run = Run()
        exc = OSError(5, "close failed")
        record = run.run_record(exc=exc, raised_by_check=False, outputs=run.outputs(pins=None),
                                recording_errors=[{"step": "close", "error": "[Errno 5] close failed"}])
        intact = run.evidence(run.run_returned(record))
        rows_lost = run.steps_raw[:run.steps_raw.rfind(b"\n", 0, len(run.steps_raw) - 1) + 1]
        lost = run.evidence(run.run_returned(record, steps_raw=rows_lost))
        listing = run.run_record(exc=BoundaryError("diagnostic pending file left behind"), raised_by_check=False,
                                 outputs=run.outputs(pins=None))
        table = {"intact": intact["status"], "intact_kind": intact["failure"]["failure_kind"],
                 "rows_lost": lost["status"], "listing_failure": run.evidence(run.run_returned(listing))["status"]}
        self.assertEqual(table, {"intact": "ACCEPTED", "intact_kind": "io_error", "rows_lost": "EVIDENCE_INCOMPLETE",
                                 "listing_failure": "ACCEPTED"})
        RESULTS["run_written_close_error"] = table


class Robustness(unittest.TestCase):
    def test_never_raises(self):
        run = Run()
        record_raw = run.record_raw(run.run_record())
        inputs = {"not_dict": [], "unknown_path": {"training/other.json": b"{}"},
                  "non_bytes": {art.FAILURE_PATH: "text"}, "missing_record": {art.CURVE_PATH: run.curve_raw},
                  "non_utf8": {art.FAILURE_PATH: b"\xff\xfe"}, "non_canonical": {art.FAILURE_PATH: record_raw + b" "},
                  "json_list": {art.FAILURE_PATH: b"[]\n"},
                  "over_cap": {art.FAILURE_PATH: b" " * (art.FAILURE_RECORD_CAP + 1)}}
        table = {}
        for name, value in inputs.items():
            out = art.failed_run_evidence(value, run.spec, PREREG, run.attempt, run.codec)
            table[name] = out["status"]
            complete = art.complete_run_evidence(value, run.spec, PREREG, run.attempt, run.codec,
                                                 checkpoint_sha256=CKPT)
            self.assertEqual(complete["status"], "EVIDENCE_INCOMPLETE", name)
        for name, files in (("recorder_bad_map", {"x": b""}), ("recorder_non_bytes", {art.STEPS_PATH: 1})):
            table[name] = art.recorder_evidence(files, run.attention, result=run.result)["status"]
        bad_spec = dict(run.spec, head="unknown")
        table["bad_spec"] = art.failed_run_evidence({art.FAILURE_PATH: record_raw}, bad_spec, PREREG, run.attempt,
                                                    run.codec)["status"]
        self.assertEqual(set(table.values()), {"EVIDENCE_INCOMPLETE"}, table)
        RESULTS["never_raises"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    report = {"suite": "artifacts8", "status": "PASS" if program.result.wasSuccessful() else "FAIL",
              "tests_run": program.result.testsRun, "failures": len(program.result.failures),
              "errors": len(program.result.errors), "results": RESULTS}
    print(json.dumps(report, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
