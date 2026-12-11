# -*- coding: utf-8 -*-
"""Content checks for the step-2 formal-chain products of trainer v8 and run v17 (artifacts v8; package 1 round 2,
2026-11-13). Successor of stabilization_artifacts_v7.py (6d063e3f...), which stays as history and is never edited.

Purpose (unchanged from v7): judge the bytes a step-2 S6 run leaves behind (success provenance and its result, the
prefix curve, the rescale log, the failure record and the recorder files) against each other. This module judges
content only; pins of the returned envelope, read scope and transport are the evidence readback's job (C7, package 2).
Pure: standard library, failure_kind_v1 and formal_data_boundary_v3. No torch, no I/O.

What changed vs v7, and what each change closes
- Decision 4 (ENGINEERING_DECISIONS_V1): canonical/digest/require come from formal_data_boundary_v3 (same SHA on both
  sites), not from a4_action_wire_v3. canonical() bytes are identical (ensure_ascii, sort_keys, compact, allow_nan
  False); BoundaryError subclasses ValueError, so existing `except ValueError` callers still hold.
- Finding 7 (OOM label alone; general rule 1-4): every failure record, trainer- or run-written, is re-verified with
  failure_kind_v1.verify_kind before any other use: the class and kind must be a pure function of the recorded
  exception type chain, message and check-origin flag. Kind constants are the shared failure_kind_v1 objects, never
  copies. recorder_evidence re-runs verify_kind on the record it receives before the io_error / flush lost-row
  allowance or the OTHER validation allowance is used. A record whose kind differs from the recomputation is refused
  (stage: OTHER_FAILURE INVALID; C7: EVIDENCE_INCOMPLETE; never FAILED_ACCEPTED, never a retry).
  The validate_prefix_failure summary adds exception_type, retry_evidence (verified OTHER with a tier-A OOM kind) and
  memory_like (tier-B report label, failure_kind_v1.memory_like; changes no kind and grants no retry).
  New failure_projection(): {record_sha256, attempt_id, failure_class, failure_kind, error, failure_evidence}, the
  exact failure projection of e_attempt_schema_v1 (FAILURE_KEYS), produced only from a validated record.
- Finding 6 (V0 numerical failure masked by a later exception; NUMERIC-FIRST) and conflict C6:
  - Evidence key sets are exactly failure_kind_v1's (NUMERIC base + kind keys + ended_by, optional
    classification_error; OTHER {update, phase, check, tensors, exception_types, raised_by_check} or the
    classification_failed fallback form, optional v0_scan). v7-format evidence (no ended_by, no records_examined,
    superset keys) is refused, which keeps the versions separate.
  - V0 early-stop arithmetic: records > 0; failing_batch_start % 32 == 0 and < records; records_examined ==
    min(start + 32, records); 0 <= nonfinite_records <= records_examined - start; nonfinite_records > 0 or
    ade_finite False. The v7 step-0 and validation placement checks are kept.
  - OTHER v0_scan {update, phase, records, records_examined}: required when the record shows an unfinished V0 scan
    (step-0 phase without the step-0 ADE, or a training-phase validation whose point is absent), because otherwise a
    masked numerical observation cannot be excluded; equal update/phase to the evidence; examined a multiple of 32 or
    equal to records; examined == records when the point is present; forbidden outside a V0 evaluation.
  - Latched-incomplete refusal (decision 11): a NUMERIC gradient, post-update or FP64-norm record whose tensor rows are
    empty while the run was ended by something other than NumericFailure raises LatchedEvidenceIncomplete with the
    distinct reason LATCHED_INCOMPLETE. It is neither accepted as NUMERIC nor turned into OTHER. (The FP64-norm kind
    is included as a class extension of the design's B3, which named gradient and post-update kinds.)
- Finding 5 (run-written failure without provenance; general rule: one self-sufficient authenticated artifact):
  - Run-written records (worker_finalization, parent_acceptance) carry the trainer key set plus `worker_outputs`
    ({diagnostic_files pins | null, checkpoint {sha256, published} | null, provenance {sha256, published} | null});
    v16-shaped records and trainer records carrying worker_outputs are refused. step0_V0_ADE is a finite float,
    attention equals the request's, diagnostic_variant is null, failure_detail == {}, recording_errors is [] or one
    close entry (worker_finalization only), worker_outputs respects publication order.
  - expected_products(record): absent / required with SHA / optional-if-present-with-SHA for checkpoint.pt and
    provenance.json. validate_prefix_failure enforces it for the provenance and checks record/provenance agreement
    (step0, attention, variant, diagnostic files, checkpoint SHA, provenance SHA, histories by bits).
  - recorder_evidence takes its source from the record for every failure; for a run-written record the provenance
    result is optional and, when given, must agree. Wherever pins exist (COMPLETE result, run-written record with
    pins), steps.jsonl, diagnostics.jsonl and TRUNCATED.json are returned iff pinned, with the pinned bytes and SHA.
  - failed_run_evidence(): one composite for C7 and stage v19 (validate_prefix_failure with the provenance when
    returned, expected_products, the observed checkpoint, recorder_evidence, projection). Never raises on content.
- Finding 2 (bitwise comparison; recorder values never compared): float_bits / bitwise_equal compare IEEE-754
  binary64 bit patterns of finite Python floats only (-0.0 != +0.0, int != float, strings and non-finite values are
  invalid). Recorder rows must be canonical bytes (refuses NaN tokens, duplicate keys and non-canonical spellings).
  _losses is strict (int update, finite float loss, finite non-negative float lr and beta1). validate_curve validates
  result.losses on the success path. Every step row is compared with the accepted loss history by bits (update, loss,
  learning_rate_used, beta1_used); COMPLETE rescaled rows match the result's rescale events by bits; step-0 ADE and
  validations are compared by bits. loss_lr_bits() gives edet_report_v2 the (update, loss bits, lr bits) sequence.
- Integration (I-BIND): gate_projection() / complete_run_evidence() supply the e_attempt_schema_v1 gate_inputs
  {step0_V0, validations, completed_updates, rescaled_count} from the validated success provenance, so gate inputs are
  never hand-built. Invalid evidence raises (an evidence problem, stop and report), never reads as a gate failure; this
  also serves the amendment v6.1 calibration consumer (diagnostic_gates with horizon 38,400).
- Small tightenings (disclosed): training timestamps must be the canonical isoformat() spelling; step-2 records in
  training/finalization carry the step-0 ADE (the recorder is always on); trainer recording_errors entries are
  {step in failure_row|failure_snapshot|flush, error}; V0 values are floats, never ints.

Interface expectation on run v17 (not built here): a run-written record's failure evidence has update ==
last_completed_update and phase == the record's phase (as run v16's run_failure_fields wrote it).
"""
from __future__ import annotations

import copy
import json
import math
import re
import struct
from datetime import datetime

import failure_kind_v1 as fk
from formal_data_boundary_v3 import BoundaryError, canonical, digest, require

SCHEMA = "skillformer_stabilization_artifacts_v8"
LOG = "gradient_norm_rescaled.jsonl"
LOG_PATH = "training/" + LOG
CURVE = "prefix/prefix_curve.json"
CURVE_PATH = "training/" + CURVE
FAILURE = "prefix/failure_record.json"
FAILURE_PATH = "training/" + FAILURE
PROVENANCE_PATH = "training/provenance.json"
STEPS_NAME, DIAG_NAME, TRUNCATED_NAME, ROLLING_NAME = ("steps.jsonl", "diagnostics.jsonl", "TRUNCATED.json",
                                                       "snapshot_rolling.pt")
STEPS_PATH = "training/diagnostics/" + STEPS_NAME
DIAG_PATH = "training/diagnostics/" + DIAG_NAME
TRUNCATED_PATH = "training/diagnostics/" + TRUNCATED_NAME
RECORDER_PATHS = {STEPS_NAME: STEPS_PATH, DIAG_NAME: DIAG_PATH, TRUNCATED_NAME: TRUNCATED_PATH}
RETURNED_PATHS = (CURVE_PATH, FAILURE_PATH, LOG_PATH, PROVENANCE_PATH, STEPS_PATH, DIAG_PATH, TRUNCATED_PATH)
DIAG_NAMES = (STEPS_NAME, DIAG_NAME, ROLLING_NAME, TRUNCATED_NAME)  # never snapshot_failure.pt, never .pending
REQUIRED_DIAG = (STEPS_NAME, DIAG_NAME)
PREFIX_NAME_RE = re.compile(r"prefix_curve\.json|failure_record\.json|prefix_best_checkpoint_u[1-9][0-9]*\.pt")
PRODUCTS = ("checkpoint.pt", "provenance.json", "completion.json")
FAILURE_LOG_CAP = 44 << 20
CURVE_CAP = 1 << 20
FAILURE_RECORD_CAP = 16 << 20
FAILURE_PROVENANCE_CAP = 44 << 20
HEADS = {"raw": "raw_waypoint", "output_only": "output_only_frozen_D", "joint": "joint_original"}
ATTENTIONS = ("standard", "qk_rms")
TRAINER_PHASES = ("setup", "flops_measurement", "step0_evaluation", "training", "finalization")
AFTER_WORKER = ("worker_finalization", "parent_acceptance")  # written by run v17, not by the trainer
PHASES = TRAINER_PHASES + AFTER_WORKER
EVAL_BATCH = 32  # trainer v8 V0 evaluation batch

# Shared kind constants: the failure_kind_v1 objects themselves (finding 7: one source of truth, no copies).
NUMERIC_KINDS = fk.NUMERIC_KINDS
OTHER_KINDS = fk.OTHER_KINDS
OOM_KINDS = fk.OOM_KINDS
EVIDENCE_CHECKS = fk.EVIDENCE_CHECKS
NUMERIC_ENDED_BY = fk.NumericFailure.__name__
LATCHED_INCOMPLETE = "numeric observation latched; tensor evidence incomplete"

RECORD_KEYS = frozenset({"status", "identity", "error", "phase", "last_completed_update", "scheduler_horizon",
                         "losses", "validations", "rescaled_count", "rescaled_log", "ordinary_clip_count",
                         "accounting", "training_seconds", "job_seconds", "worker_seconds", "unlogged_event"})
V6_KEYS = frozenset({"step0_V0_ADE", "diagnostic_variant", "attention", "failure_detail", "recording_errors"})
V7_KEYS = frozenset({"failure_class", "failure_kind", "failure_evidence"})
TRAINER_RECORD_KEYS = RECORD_KEYS | V6_KEYS | V7_KEYS
RUN_RECORD_KEYS = TRAINER_RECORD_KEYS | {"worker_outputs"}
WORKER_OUTPUT_KEYS = frozenset({"diagnostic_files", "checkpoint", "provenance"})
PRODUCT_KEYS = frozenset({"sha256", "published"})
PIN_KEYS = frozenset({"bytes", "sha256"})
LOSS_KEYS = frozenset({"update", "loss", "learning_rate_used", "beta1_used"})
VALIDATION_KEYS = frozenset({"update", "V0_ADE"})
TENSOR_ROW_KEYS = frozenset({"name", "nan", "posinf", "neginf", "numel"})
FP64_ROW_KEYS = frozenset({"name", "norm_fp64"})
V0_SCAN_KEYS = frozenset({"update", "phase", "records", "records_examined"})
STEP_ROW_KEYS = frozenset({"update", "loss", "learning_rate_used", "beta1_used", "grad_norm_fp32",
                           "clip_coefficient", "rescaled", "batch"})
RESCALED_ROW_KEYS = STEP_ROW_KEYS | {"grad_norm_fp64"}
STEP0_ROW_KEYS = frozenset({"kind", "update", "V0_ADE", "variant", "attention", "d0_record_ids"})
VALIDATION_ROW_KEYS = frozenset({"kind", "update", "V0_ADE"})
DIAG_KINDS = ("step0_V0", "scheduled", "anomaly", "validation", "failure")
TRAINER_RECORDING_STEPS = ("failure_row", "failure_snapshot", "flush")
RUN_RECORDING_STEPS = ("close",)
RECORDING_ERROR_KEYS = frozenset({"step", "error"})
PROJECTION_KEYS = frozenset({"record_sha256", "attempt_id", "failure_class", "failure_kind", "error",
                             "failure_evidence"})
GATE_KEYS = frozenset({"step0_V0", "validations", "completed_updates", "rescaled_count"})
# trainer step phase (failure_detail["phase"]) and evidence phase of each in-loop NUMERIC kind (as v7)
IN_LOOP = {"nonfinite_loss": ("forward", "forward"), "nonfinite_gradient_element": ("clipping", "clipping"),
           "nonfinite_total_norm_fp64": ("clipping", "clipping"),
           "nonfinite_parameter_or_optimizer_state": ("scheduler_stepped", "after_update")}
DETAIL_TENSORS = {"nonfinite_gradient_element": "nonfinite_gradient_parameters",
                  "nonfinite_parameter_or_optimizer_state": "nonfinite_after_update"}
NONFINITE = ("nan", "inf", "-inf", "NaN", "+inf")  # repr() and formal_prefix_artifacts_v3 spellings
LOG_SCOPE = ("read training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, "
             "training/prefix/failure_record.json and training/provenance.json as optional raw evidence "
             "within the approved caps")
REFUSALS = (ValueError, KeyError, TypeError, IndexError, AttributeError, RecursionError, OverflowError)


class LatchedEvidenceIncomplete(BoundaryError):
    """A latched NUMERIC observation whose tensor evidence could not be built (decision 11): stop and report."""


class _Unobserved:
    def __repr__(self):
        return "UNOBSERVED"


UNOBSERVED = _Unobserved()  # failed_run_evidence: the caller did not observe checkpoint.pt


# ---------------------------------------------------------------------------------------------------------------
# Value helpers (finding 2: bit patterns, strict JSON)

def float_bits(value):
    """IEEE-754 binary64 big-endian bytes of a finite Python float; anything else is invalid evidence."""
    require(type(value) is float and math.isfinite(value), "not a finite float: %r" % (value,))
    return struct.pack(">d", value)


def bitwise_equal(a, b):
    """Deep equality where floats compare by bit pattern (finite only), ints never equal floats, bools never equal
    ints, and any other type differs. -0.0 != +0.0."""
    if type(a) is not type(b):
        return False
    if type(a) is float:
        return math.isfinite(a) and math.isfinite(b) and struct.pack(">d", a) == struct.pack(">d", b)
    if type(a) is dict:
        return set(a) == set(b) and all(bitwise_equal(a[key], b[key]) for key in a)
    if type(a) is list:
        return len(a) == len(b) and all(bitwise_equal(x, y) for x, y in zip(a, b))
    if a is None or type(a) in (bool, int, str):
        return a == b
    return False


_same = bitwise_equal


def _pairs(pairs):
    keys = [key for key, _ in pairs]
    require(len(set(keys)) == len(keys), "duplicate JSON key")
    return dict(pairs)


def _no_constant(name):
    raise BoundaryError("non-finite JSON token " + name)


def strict_json(raw, *, canonical_bytes=True):
    """Parse bytes strictly: UTF-8, no duplicate keys, no NaN/Infinity tokens; canonical bytes unless told otherwise."""
    require(isinstance(raw, (bytes, bytearray)), "evidence is not bytes")
    data = bytes(raw)
    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=_pairs, parse_constant=_no_constant)
        again = canonical(value) if canonical_bytes else None
    except BoundaryError:
        raise
    except (UnicodeDecodeError, ValueError, TypeError, RecursionError, OverflowError) as exc:
        raise BoundaryError("not strict JSON: %s" % exc) from exc
    require(not canonical_bytes or again == data, "evidence is not canonical bytes")
    return value


def _sha(value):
    return isinstance(value, str) and len(value) == 64 and all(char in "0123456789abcdef" for char in value)


def _finite(value):
    return type(value) in (float, int) and math.isfinite(value)


def _finite_nonneg(value):
    return _finite(value) and value >= 0


def _float(value):
    return type(value) is float and math.isfinite(value)


def _ade(value):
    """A V0 ADE: a finite non-negative float (never an int)."""
    return _float(value) and value >= 0


def _utc(value):
    """A UTC time exactly as datetime.isoformat() writes it, else None."""
    try:
        moment = datetime.fromisoformat(value) if isinstance(value, str) else None
    except ValueError:
        return None
    if moment is None or moment.utcoffset() is None or moment.utcoffset().total_seconds() != 0:
        return None
    if moment.isoformat() != value:
        return None
    return moment


def stage_of(spec):
    """The stage name of the request's head."""
    head = spec.get("head") if isinstance(spec, dict) else None
    for name, value in HEADS.items():
        if head == value:
            return name
    raise BoundaryError("unregistered head")


def loss_lr_bits(losses):
    """[(update, loss bits, learning-rate bits)] of a validated loss history or of recorder step rows."""
    return [(row["update"], float_bits(row["loss"]), float_bits(row["learning_rate_used"])) for row in losses]


# ---------------------------------------------------------------------------------------------------------------
# Storage scope (unchanged from v7)

def prefix_storage_bytes(output_bytes):
    """Same formula as formal_prefix_artifacts_v3.storage_cap."""
    return 2 * output_bytes + CURVE_CAP + FAILURE_RECORD_CAP


def storage_scope(output_bytes):
    return ("server prefix storage under training/prefix up to %d bytes (two best-so-far checkpoints, "
            "the curve and the failure record); the prefix checkpoints are never returned, the curve and "
            "failure record only as approved readback evidence" % prefix_storage_bytes(output_bytes))


# ---------------------------------------------------------------------------------------------------------------
# Rescale log (v7, strict per-line parse)

def validate_events(raw, updates):
    require(isinstance(raw, (bytes, bytearray)) and raw and bytes(raw).endswith(b"\n"), "rescale log is incomplete")
    events, last = [], 0
    for line in bytes(raw).splitlines(keepends=True):
        event = strict_json(line)
        require(isinstance(event, dict)
                and set(event) == {"update", "total_gradient_norm_fp32", "total_gradient_norm_fp64",
                                   "clip_coefficient", "top_parameter_norms"}
                and type(event["update"]) is int
                and last < event["update"] <= updates and event["total_gradient_norm_fp32"] == "+inf"
                and _float(event["total_gradient_norm_fp64"]) and event["total_gradient_norm_fp64"] > 0
                and _float(event["clip_coefficient"]) and 0 < event["clip_coefficient"] <= 1,
                "rescale event differs")
        norms = event["top_parameter_norms"]
        require(isinstance(norms, list) and 1 <= len(norms) <= 10
                and all(isinstance(item, dict) and set(item) == {"parameter", "norm"}
                        and isinstance(item["parameter"], str) and item["parameter"]
                        and _finite_nonneg(item["norm"]) for item in norms)
                and len({item["parameter"] for item in norms}) == len(norms)
                and norms == sorted(norms, key=lambda item: (-item["norm"], item["parameter"])),
                "rescale parameter evidence differs")
        last = event["update"]
        events.append(event)
    return events


def validate_log(provenance, raw):
    result = provenance["result"]
    count, events, pin = (result["gradient_norm_rescaled_count"], result["gradient_norm_rescaled_steps"],
                          result["gradient_norm_rescaled_log"])
    require(type(count) is int and count >= 0 and isinstance(events, list) and len(events) == count,
            "rescale count differs")
    if count == 0:
        require(raw is None and pin is None, "unexpected rescale log")
        return
    require(raw is not None and pin == {"name": LOG, "bytes": len(raw), "sha256": digest(raw)}
            and bitwise_equal(validate_events(raw, result["actual_updates"]), events), "rescale log/provenance differs")


# ---------------------------------------------------------------------------------------------------------------
# Success result, identity and prefix curve

def _request_identity(spec):
    """The step-2 request fields trainer v8 resolves; refuses a request it would refuse."""
    require(isinstance(spec, dict), "request is not an object")
    rates = spec.get("registered_learning_rates")
    require(spec.get("attention") in ATTENTIONS and spec.get("diagnostic_variant") is None
            and spec.get("diagnostic_observation") is not True
            and isinstance(rates, list) and rates and len(set(rates)) == len(rates)
            and all(type(rate) is float for rate in rates)
            and type(spec.get("learning_rate")) is float and spec["learning_rate"] in rates
            and type(spec.get("updates")) is int and spec["updates"] >= 20 and spec["updates"] % 20 == 0,
            "step-2 request attention, horizon or learning-rate registration differs")


def _losses(losses, last):
    """Strict loss history 1..last: int update, finite float loss, finite non-negative float lr and beta1 (F2)."""
    require(isinstance(losses, list) and len(losses) == last, "loss history length differs")
    for number, row in enumerate(losses, 1):
        require(isinstance(row, dict) and set(row) == LOSS_KEYS and type(row["update"]) is int
                and row["update"] == number and _float(row["loss"])
                and _float(row["learning_rate_used"]) and row["learning_rate_used"] >= 0
                and _float(row["beta1_used"]) and row["beta1_used"] >= 0,
                "loss history differs at row %d" % number)


def _validation_rows(validations, interval, count=None):
    require(isinstance(validations, list)
            and all(isinstance(row, dict) and set(row) == VALIDATION_KEYS and type(row["update"]) is int
                    and _ade(row["V0_ADE"]) for row in validations)
            and [row["update"] for row in validations]
            == list(range(interval, interval * len(validations) + 1, interval))
            and (count is None or len(validations) == count),
            "V0 validations differ from the scheduled cadence or are not finite non-negative floats")


def _pin_map(pins, label):
    """Recorder file pins {name: {bytes, sha256}}: steps and diagnostics required, only registered names."""
    require(isinstance(pins, dict) and all(isinstance(name, str) for name in pins)
            and set(pins) <= set(DIAG_NAMES) and set(REQUIRED_DIAG) <= set(pins),
            label + " names differ (steps.jsonl and diagnostics.jsonl required; no snapshot_failure.pt or .pending)")
    for name, pin in pins.items():
        require(isinstance(pin, dict) and set(pin) == PIN_KEYS and type(pin["bytes"]) is int and pin["bytes"] >= 0
                and _sha(pin["sha256"]), label + " pin of %s differs" % name)
    return pins


def validate_curve(result, spec, stage):
    """A finished step-2 result against its request (v7 checks plus the strict loss history, the step-0 ADE and the
    recorder file pins, which every step-2 run has because the recorder is always on)."""
    _request_identity(spec)
    require(isinstance(result, dict) and stage in HEADS, "result or stage malformed")
    updates, validations = spec["updates"], result["validations"]
    require(result["actual_updates"] == updates and type(result["actual_updates"]) is int
            and result["head"] == spec["head"] == HEADS[stage]
            and all(result[key] == spec[key] for key in ("q", "seed", "learning_rate", "attention"))
            and result["diagnostic_variant"] is None and result["diagnostic_observation"] is False
            and result["batch_size"] == 32 and result["precision"] == "fp32"
            and result.get("scheduler_horizon") == updates
            and type(result.get("ordinary_clip_count")) is int and result["ordinary_clip_count"] >= 0,
            stage + " V0 curve or training identity differs")
    _validation_rows(validations, updates // 20, 20)
    started, finished = _utc(result.get("training_started_at_utc")), _utc(result.get("training_finished_at_utc"))
    require(started is not None and finished is not None and started <= finished,
            stage + " training timestamps are missing, non-canonical or out of order")
    best = min(validations, key=lambda item: item["V0_ADE"])  # first minimum = earliest
    require(best["update"] == result["best_update"] and bitwise_equal(best["V0_ADE"], result["best_V0_ADE"]),
            stage + " checkpoint does not match the registered V0 selection")
    _losses(result["losses"], updates)
    require(_ade(result.get("step0_V0_ADE")), stage + " step-0 V0 missing: a step-2 run records it")
    _pin_map(result.get("diagnostic_files"), "result diagnostic_files")


def expected_identity(attempt_id, spec, prereg_sha, codec):
    """The identity run v17 writes. Its codec SHA is the codec actually loaded: raw_waypoint records None."""
    require(isinstance(spec, dict) and spec.get("kind") == "s6" and spec.get("head") in HEADS.values(),
            "prefix identity head differs")
    return {"attempt_id": attempt_id, "head": spec["head"], "q": spec["q"], "seed": spec["seed"],
            "learning_rate": spec["learning_rate"], "updates": spec["updates"], "interval": spec["updates"] // 20,
            "preregistration_sha256": prereg_sha,
            "codec_sha256": None if spec["head"] == "raw_waypoint" else codec["sha256"]}


def _curve_shape(curve, identity):
    require(isinstance(curve, dict) and curve.get("schema") == "skillformer_calibration_prefix_v1"
            and curve.get("status") == "CALIBRATION_PREFIX_ONLY" and curve.get("identity") == identity,
            "prefix schema or identity differs")
    interval, updates = identity["interval"], identity["updates"]
    _validation_rows(curve["validations"], interval)
    steps = [item["update"] for item in curve["validations"]]
    require(steps and steps[-1] <= updates
            and type(curve.get("rescaled_count")) is int and curve["rescaled_count"] >= 0
            and type(curve.get("ordinary_clip_count")) is int and curve["ordinary_clip_count"] >= 0,
            "prefix cadence or counters differ")
    best = min(curve["validations"], key=lambda item: item["V0_ADE"])
    checkpoint = curve["checkpoint"]
    require(isinstance(checkpoint, dict) and set(checkpoint) == {"name", "sha256", "bytes", "best_update"}
            and best["update"] == curve["best_update"] == checkpoint["best_update"]
            and bitwise_equal(best["V0_ADE"], curve["best_V0_ADE"])
            and checkpoint["name"] == "prefix_best_checkpoint_u%d.pt" % checkpoint["best_update"]
            and _sha(checkpoint["sha256"]) and type(checkpoint["bytes"]) is int and checkpoint["bytes"] > 0,
            "prefix best differs")


def validate_prefix_success(provenance, curve_raw, checkpoint_sha, prereg_sha):
    spec, result, pin = provenance["training_request"], provenance["result"], provenance["prefix"]
    require(curve_raw is not None and pin["curve"] == {"name": CURVE, "bytes": len(curve_raw),
                                                        "sha256": digest(curve_raw)},
            "prefix curve pin differs")
    curve = strict_json(curve_raw)
    _curve_shape(curve, expected_identity(provenance["attempt_id"], spec, prereg_sha, provenance["codec_asset"]))
    require(bitwise_equal(curve["validations"], result["validations"]) and curve["best_update"] == result["best_update"]
            and bitwise_equal(curve["best_V0_ADE"], result["best_V0_ADE"])
            and curve["rescaled_count"] == result["gradient_norm_rescaled_count"]
            and curve["ordinary_clip_count"] == result["ordinary_clip_count"],
            "prefix curve differs from the result")
    require(curve["checkpoint"]["sha256"] == checkpoint_sha == provenance["checkpoint_sha256"]
            and pin["checkpoint"] == dict(curve["checkpoint"], name="prefix/" + curve["checkpoint"]["name"]),
            "prefix checkpoint differs from the final product")
    return curve


# ---------------------------------------------------------------------------------------------------------------
# Failure records

MEASURED = {"fixed_batch_forward_backward_flops", "fixed_batch_size", "total_parameters", "trainable_parameters",
            "method", "inference_flops"}
FINISHED = MEASURED | {"actual_updates", "training_flops_proxy"}
DONE_PHASES = {"finalization", "worker_finalization", "parent_acceptance"}
LOG_REFERENCE_KEYS = {"name", "count", "complete_bytes", "bytes", "sha256", "events_match_log"}


def _accounting(value, updates, *, finished):
    """Trainer accounting: measure_flops keys, plus the two keys _finish adds once training is done."""
    require(isinstance(value, dict), "accounting absent")
    keys = set(value)
    require(keys == FINISHED if finished else keys in (MEASURED, FINISHED), "accounting fields differ")
    flops = value["fixed_batch_forward_backward_flops"]
    require(type(flops) is int and flops > 0 and value["fixed_batch_size"] == 32
            and type(value["total_parameters"]) is int and type(value["trainable_parameters"]) is int
            and 0 < value["trainable_parameters"] <= value["total_parameters"]
            and isinstance(value["method"], str) and isinstance(value["inference_flops"], str)
            and (keys == MEASURED or (value["actual_updates"] == updates
                                      and value["training_flops_proxy"] == flops * updates)),
            "accounting values differ")


def _counters(rescaled, ordinary, reached, label):
    """An update is either rescaled or ordinarily clipped, never both; only attempted updates can count."""
    require(type(rescaled) is int and type(ordinary) is int and rescaled >= 0 and ordinary >= 0
            and rescaled + ordinary <= reached, label + " clipping counters exceed the progress reached")


def _event_bytes(events):
    return b"".join(canonical(event) for event in events)


def _tensor_rows(rows):
    require(isinstance(rows, list) and rows
            and all(isinstance(row, dict) and set(row) == TENSOR_ROW_KEYS and isinstance(row["name"], str)
                    and row["name"] and all(type(row[key]) is int and row[key] >= 0
                                            for key in ("nan", "posinf", "neginf", "numel"))
                    and 0 < row["nan"] + row["posinf"] + row["neginf"] <= row["numel"] for row in rows)
            and len({row["name"] for row in rows}) == len(rows), "non-finite tensor evidence differs")


def verified_class(record):
    """failure_kind_v1.verify_kind on the record's own fields (finding 7); returns NUMERIC or OTHER, else refuses."""
    if not isinstance(record, dict):
        raise BoundaryError("failure record is not an object")
    try:
        return fk.verify_kind(record.get("failure_class"), record.get("failure_kind"), record.get("error"),
                              record.get("failure_evidence"))
    except (fk.KindEvidenceError, fk.KindInputError) as exc:
        raise BoundaryError("failure class/kind not reproduced by failure_kind_v1.verify_kind: %s" % exc) from exc
    except (KeyError, TypeError, AttributeError) as exc:
        raise BoundaryError("failure class/kind not verifiable: %s" % exc) from exc


def _v0_scan_rules(record, evidence, interval):
    """F6 B4: the OTHER v0_scan is required inside an unfinished V0 scan, consistent when present, absent elsewhere."""
    phase, last, scan = record["phase"], record["last_completed_update"], evidence.get("v0_scan")
    if phase == "step0_evaluation":
        expected, present = (0, "step0_evaluation"), record["step0_V0_ADE"] is not None
    elif phase == "training" and evidence["phase"] == "validation":
        require(last > 0 and last % interval == 0, "a validation-phase failure is not at a scheduled validation")
        validations = record["validations"]
        expected, present = (last, "validation"), bool(validations) and validations[-1]["update"] == last
    else:
        require(scan is None, "v0_scan outside a V0 evaluation")
        return
    if scan is None:
        require(present, "an OTHER failure inside an unfinished V0 scan carries no v0_scan: a masked numerical "
                         "observation cannot be excluded")
        return
    require(isinstance(scan, dict) and set(scan) == V0_SCAN_KEYS, "v0_scan keys differ")
    records, examined = scan["records"], scan["records_examined"]
    require(scan["update"] == evidence["update"] == expected[0] and scan["phase"] == evidence["phase"] == expected[1]
            and type(scan["update"]) is int,
            "v0_scan update/phase differ from the failure evidence")
    require(type(records) is int and records > 0 and type(examined) is int and 0 <= examined <= records
            and (examined % EVAL_BATCH == 0 or examined == records),
            "v0_scan progress differs (examined must be a whole number of batches or all records)")
    require(not present or examined == records, "a finished V0 scan reports fewer records examined than it holds")


def _failure_v8(record, interval):
    """Class, kind and evidence: verify_kind first, then the record-context rules of findings 5, 6 and 7."""
    cls = verified_class(record)
    kind, evidence = record["failure_kind"], record["failure_evidence"]
    phase, last, detail = record["phase"], record["last_completed_update"], record["failure_detail"]
    require(isinstance(evidence["phase"], str) and evidence["phase"]
            and (evidence["update"] is None or (type(evidence["update"]) is int and evidence["update"] >= 0)),
            "failure evidence update or phase differs")
    if phase in AFTER_WORKER:
        require(cls == "OTHER" and evidence["update"] == last and evidence["phase"] == phase
                and "v0_scan" not in evidence,
                "a run-written failure is class OTHER at the last completed update, without a V0 scan")
        return cls
    if cls == "OTHER":
        require(evidence["update"] is None or evidence["update"] <= last + 1, "OTHER failure update differs")
        _v0_scan_rules(record, evidence, interval)
        return cls
    ended_by = evidence["ended_by"]
    if kind in IN_LOOP:
        detail_phase, evidence_phase = IN_LOOP[kind]
        require(phase == "training" and evidence["update"] == last + 1 and evidence["phase"] == evidence_phase
                and detail.get("update") == last + 1 and detail.get("phase") == detail_phase,
                "numeric failure is not at the update in progress")
        if kind == "nonfinite_loss":
            require(evidence["tensors"] == [] and evidence["loss"] in NONFINITE
                    and detail.get("loss") == evidence["loss"], "non-finite loss evidence differs")
            return cls
        rows = evidence["tensors"]
        if rows == [] and ended_by != NUMERIC_ENDED_BY:
            raise LatchedEvidenceIncomplete("%s (%s, ended by %s)" % (LATCHED_INCOMPLETE, kind, ended_by))
        if kind == "nonfinite_total_norm_fp64":
            require(evidence["total_norm_fp64"] in NONFINITE and isinstance(rows, list)
                    and all(isinstance(row, dict) and set(row) == FP64_ROW_KEYS and isinstance(row["name"], str)
                            and row["name"] and row["norm_fp64"] in NONFINITE for row in rows)
                    and len({row["name"] for row in rows}) == len(rows), "FP64 norm evidence differs")
            return cls
        _tensor_rows(rows)
        require(bitwise_equal(detail.get(DETAIL_TENSORS[kind]), rows),
                "tensor evidence differs from the failure detail")
        return cls
    records, examined, bad = evidence["records"], evidence["records_examined"], evidence["nonfinite_records"]
    start, ade = evidence["failing_batch_start"], evidence["ade_finite"]
    require(type(records) is int and records > 0 and type(start) is int and 0 <= start < records
            and start % EVAL_BATCH == 0 and type(examined) is int and examined == min(start + EVAL_BATCH, records)
            and type(bad) is int and 0 <= bad <= examined - start
            and type(ade) is bool and (bad > 0 or ade is False) and evidence["tensors"] == [],
            "V0 early-stop evidence differs")
    if phase == "step0_evaluation":
        require(evidence["update"] == 0 and evidence["phase"] == "step0_evaluation" and last == 0
                and record["step0_V0_ADE"] is None, "step-0 V0 failure evidence differs")
    else:
        require(phase == "training" and evidence["update"] == last and evidence["phase"] == "validation"
                and last > 0 and last % interval == 0 and len(record["validations"]) == last // interval - 1
                and detail.get("phase") == "validation" and detail.get("update") == last,
                "validation failure evidence differs")
    return cls


def _recording_errors(errors, phase):
    require(isinstance(errors, list)
            and all(isinstance(item, dict) and set(item) == RECORDING_ERROR_KEYS and isinstance(item["step"], str)
                    and isinstance(item["error"], str) and len(item["error"]) <= fk.MESSAGE_LIMIT for item in errors),
            "recording_errors entries differ")
    steps = [item["step"] for item in errors]
    require(len(set(steps)) == len(steps), "a recording step is reported twice")
    if phase in AFTER_WORKER:
        require(not errors or (phase == "worker_finalization" and steps == list(RUN_RECORDING_STEPS)),
                "a run-written record reports at most the recorder close error, and only in worker_finalization")
    else:
        require(set(steps) <= set(TRAINER_RECORDING_STEPS), "trainer recording_errors name an unknown step")


def _product(value, label):
    if value is None:
        return None
    require(isinstance(value, dict) and set(value) == PRODUCT_KEYS and _sha(value["sha256"])
            and type(value["published"]) is bool, "worker_outputs %s differs" % label)
    return value


def _worker_outputs(record):
    """F5: the run-written record's own account of what the worker computed and published, in publication order."""
    outputs = record.get("worker_outputs")
    require(isinstance(outputs, dict) and set(outputs) == WORKER_OUTPUT_KEYS, "worker_outputs keys differ")
    pins = outputs["diagnostic_files"]
    if pins is not None:
        _pin_map(pins, "worker_outputs diagnostic_files")
    checkpoint = _product(outputs["checkpoint"], "checkpoint")
    provenance = _product(outputs["provenance"], "provenance")
    require((provenance is None or checkpoint is not None) and (checkpoint is None or pins is not None),
            "worker_outputs out of publication order (provenance needs a checkpoint, a checkpoint needs the pins)")
    require(provenance is None or not provenance["published"] or checkpoint["published"],
            "a published provenance needs a published checkpoint")
    errors = record.get("recording_errors")
    require(not errors or pins is None, "a recorder close error leaves the diagnostic files unpinned")
    if record.get("phase") == "parent_acceptance":
        require(pins is not None and checkpoint is not None and provenance is not None and checkpoint["published"]
                and provenance["published"] and not errors,
                "a parent_acceptance record follows a published candidate")
    return outputs


def _record(record, identity, updates, attention):
    """A trainer v8 or run v17 failure record (v7 progress checks; F5 run-written fields; F6/F7 class and kind)."""
    interval = updates // 20
    require(isinstance(record, dict) and record.get("phase") in PHASES, "failure record shape differs")
    phase = record["phase"]
    run_written = phase in AFTER_WORKER
    if run_written:
        require(set(record) == RUN_RECORD_KEYS,
                "a run-written record has the trainer key set plus worker_outputs (v16-shaped records are refused)")
    else:
        require(set(record) == TRAINER_RECORD_KEYS,
                "a trainer-written record has exactly the trainer key set (worker_outputs only on run-written records)")
    step0 = record["step0_V0_ADE"]
    require(record["diagnostic_variant"] is None and record["attention"] == attention
            and isinstance(record["failure_detail"], dict)
            and (step0 is None or _ade(step0))
            # the trainer stores the step-0 ADE before recording it, so a failure while recording keeps it
            and (step0 is None or phase not in {"setup", "flops_measurement"})
            # step 2 always has the recorder, so step 0 was evaluated before training started
            and (step0 is not None or phase not in {"training", "finalization"}),
            "failure record trainer fields differ")
    _recording_errors(record["recording_errors"], phase)
    if run_written:
        require(step0 is not None and record["failure_detail"] == {} and record["unlogged_event"] is None,
                "a run-written record carries the returned step-0 V0, an empty failure_detail and no unlogged event")
        _worker_outputs(record)
    require(record["status"] == "FAILED_RUN_PROGRESS" and record["identity"] == identity
            and isinstance(record["error"], str) and record["scheduler_horizon"] == updates
            and type(record["scheduler_horizon"]) is int
            and type(record["last_completed_update"]) is int and 0 <= record["last_completed_update"] <= updates,
            "failure record identity or progress differs")
    last = record["last_completed_update"]
    _losses(record["losses"], last)
    validations = record["validations"]
    count = last // interval
    _validation_rows(validations, interval)
    require(len(validations) == count or (phase == "training" and last % interval == 0
                                          and len(validations) == count - 1),
            "failure record validation progress differs")
    require((phase not in {"setup", "flops_measurement", "step0_evaluation"} or (last == 0 and not validations))
            and (phase not in DONE_PHASES or (last == updates and count == 20 and len(validations) == 20)),
            "failure record phase does not match its progress")
    log, unlogged = record["rescaled_log"], record["unlogged_event"]
    require(isinstance(log, dict) and set(log) == LOG_REFERENCE_KEYS and log["name"] == LOG
            and all(type(log[key]) is int and log[key] >= 0 for key in ("count", "complete_bytes", "bytes"))
            and log["complete_bytes"] <= log["bytes"]
            and (log["count"] == 0) == (log["complete_bytes"] == 0)
            and (log["bytes"] == 0) == (log["sha256"] is None)
            and (log["sha256"] is None or _sha(log["sha256"]))
            and (log["bytes"] == log["complete_bytes"] or unlogged is not None)
            and log["events_match_log"] is True
            and type(record["rescaled_count"]) is int
            and record["rescaled_count"] == log["count"] + (unlogged is not None),
            "failure record rescale log reference differs")
    if unlogged is not None:
        require(phase == "training" and last < updates, "an unlogged rescale event exists only during training")
        event, = validate_events(canonical(unlogged), last + 1)
        require(event["update"] == last + 1, "the unlogged rescale event is not the update in progress")
    _counters(record["rescaled_count"], record["ordinary_clip_count"], min(updates, last + 1), "failure record")
    accounting, training_seconds, job_seconds = (record[key] for key in ("accounting", "training_seconds",
                                                                         "job_seconds"))
    if phase == "setup":
        require(accounting is None and training_seconds is None, "setup failure claims later measurements")
    elif phase == "flops_measurement":
        require(training_seconds is None, "FLOPs-phase failure claims a training time")
        if accounting is not None:
            _accounting(accounting, updates, finished=False)
            require(set(accounting) == MEASURED, "FLOPs-phase accounting claims finished totals")
    elif phase == "step0_evaluation":
        require(training_seconds is None and accounting is not None, "step-0 failure timing/accounting differs")
        _accounting(accounting, updates, finished=False)
        require(set(accounting) == MEASURED, "step-0 accounting claims finished totals")
    else:
        require(_finite_nonneg(training_seconds), "failure after training started lacks its training time")
        _accounting(accounting, updates, finished=phase in AFTER_WORKER)
        if phase == "training":
            require(set(accounting) == MEASURED, "training-phase accounting claims finished totals")
    require((job_seconds is None) == run_written
            and (job_seconds is None or _finite_nonneg(job_seconds))
            and _finite_nonneg(record["worker_seconds"]),
            "failure record timing differs")
    _failure_v8(record, interval)
    return record


def validate_failure_record(record_raw, spec, prereg_sha, attempt_id, codec):
    """The parsed, fully validated failure record (strict canonical bytes). Raises BoundaryError or
    LatchedEvidenceIncomplete."""
    _request_identity(spec)
    identity = expected_identity(attempt_id, spec, prereg_sha, codec)
    require(record_raw is not None and len(record_raw) <= FAILURE_RECORD_CAP, "failure record missing or over its cap")
    return _record(strict_json(record_raw), identity, spec["updates"], spec["attention"])


def expected_products(record):
    """For checkpoint.pt and provenance.json: {"expect": "absent" | "required" | "optional", "sha256": hex | None}.
    A trainer-written failure publishes neither (the trainer raised before the worker publishes). A run-written
    failure states each product: null -> absent; published -> required with its SHA; computed but not confirmed
    published -> optional, and if present it must carry the recorded SHA."""
    require(isinstance(record, dict) and record.get("phase") in PHASES, "failure record shape differs")
    absent = {"expect": "absent", "sha256": None}
    if record["phase"] not in AFTER_WORKER:
        return {"checkpoint.pt": dict(absent), "provenance.json": dict(absent)}
    outputs = _worker_outputs(record)
    products = {}
    for name, key in (("checkpoint.pt", "checkpoint"), ("provenance.json", "provenance")):
        item = outputs[key]
        if item is None:
            products[name] = dict(absent)
        else:
            products[name] = {"expect": "required" if item["published"] else "optional", "sha256": item["sha256"]}
    return products


def check_product(expectation, observed_sha256, name):
    """Compare one product expectation with what the readback observed (None = the file is absent)."""
    expect = expectation["expect"]
    if expect == "absent":
        require(observed_sha256 is None, "%s exists although the record says it was never written" % name)
    elif expect == "required":
        require(observed_sha256 == expectation["sha256"], "%s published by the worker is missing or differs" % name)
    else:
        require(observed_sha256 is None or observed_sha256 == expectation["sha256"],
                "%s present with another SHA than the record states" % name)


def _provenance(raw, spec, prereg_sha, attempt_id, codec, stage):
    """The finished worker's provenance, checked with the same depth as a success."""
    require(raw is not None and len(raw) <= FAILURE_PROVENANCE_CAP, "provenance missing or over its cap")
    value = strict_json(raw)
    require(isinstance(value, dict)
            and value.get("schema") == "skillformer_training_provenance_v3"
            and value.get("status") == "PENDING_PARENT_ACCEPTANCE"
            and value.get("attempt_id") == attempt_id and value.get("training_request") == spec
            and value.get("codec_asset") == codec
            and isinstance(value.get("input_control_sha256"), dict)
            and value["input_control_sha256"].get("preregistration") == prereg_sha
            and _sha(value.get("checkpoint_sha256")) and isinstance(value.get("result"), dict),
            "provenance identity differs")
    result, updates = value["result"], spec["updates"]
    validate_curve(result, spec, stage)
    events = result["gradient_norm_rescaled_steps"]
    require(isinstance(events, list) and type(result["gradient_norm_rescaled_count"]) is int
            and len(events) == result["gradient_norm_rescaled_count"], "provenance rescale count differs")
    logged = _event_bytes(events)
    require(bitwise_equal(validate_events(logged, updates) if logged else [], events)
            and result["gradient_norm_rescaled_log"] == ({"name": LOG, "bytes": len(logged), "sha256": digest(logged)}
                                                         if logged else None),
            "provenance rescale events differ from their log pin")
    _counters(len(events), result["ordinary_clip_count"], updates, "provenance")
    _accounting(result["accounting"], updates, finished=True)
    pin = value["prefix"]
    require(_finite_nonneg(result["training_seconds"]) and isinstance(pin, dict)
            and set(pin) == {"curve", "checkpoint"}, "provenance prefix pin differs")
    curve_pin, checkpoint_pin = pin["curve"], pin["checkpoint"]
    require(isinstance(curve_pin, dict) and set(curve_pin) == {"name", "bytes", "sha256"}
            and curve_pin["name"] == CURVE and type(curve_pin["bytes"]) is int and 0 < curve_pin["bytes"] <= CURVE_CAP
            and _sha(curve_pin["sha256"])
            and isinstance(checkpoint_pin, dict) and set(checkpoint_pin) == {"name", "sha256", "bytes", "best_update"}
            and checkpoint_pin["sha256"] == value["checkpoint_sha256"]
            and type(checkpoint_pin["bytes"]) is int and checkpoint_pin["bytes"] > 0
            and checkpoint_pin["best_update"] == result["best_update"]
            and checkpoint_pin["name"] == "prefix/prefix_best_checkpoint_u%d.pt" % result["best_update"],
            "provenance curve or checkpoint pin differs")
    return value, logged


def _record_agrees_with_result(record, result):
    """A run-written record against the finished worker's result: every shared field, histories by bits."""
    outputs = record["worker_outputs"]
    require(record["phase"] in AFTER_WORKER and record["unlogged_event"] is None
            and all(bitwise_equal(record[key], result[source]) for key, source in (
                ("losses", "losses"), ("validations", "validations"),
                ("rescaled_count", "gradient_norm_rescaled_count"),
                ("ordinary_clip_count", "ordinary_clip_count"), ("accounting", "accounting"),
                ("training_seconds", "training_seconds"), ("step0_V0_ADE", "step0_V0_ADE"),
                ("attention", "attention"), ("diagnostic_variant", "diagnostic_variant"),
                ("last_completed_update", "actual_updates")))
            and bitwise_equal(outputs["diagnostic_files"], result.get("diagnostic_files")),
            "failure record differs from the finished worker's result")


def validate_prefix_failure(curve_raw, failure_raw, log_raw, spec, prereg_sha, attempt_id, codec,
                            provenance_raw=None):
    """Optional failure evidence: the committed curve, the failure record, the rescale log and the finished worker's
    provenance, each when returned. Returns a summary; never establishes a product. Every piece is checked alone and
    against every other returned piece. With a record, the provenance must be returned iff the record says it was
    published, may be returned if computed, and must hash to the recorded SHA (F5)."""
    _request_identity(spec)
    summary = {"prefix_curve": None, "failure_record": None, "rescale_log": None, "provenance": None,
               "products": None}
    identity = expected_identity(attempt_id, spec, prereg_sha, codec)
    updates = spec["updates"]
    stage = stage_of(spec)
    curve = record = provenance = provenance_events = None
    if curve_raw is not None:
        require(len(curve_raw) <= CURVE_CAP, "prefix curve over its cap")
        curve = strict_json(curve_raw)
        _curve_shape(curve, identity)
        _counters(curve["rescaled_count"], curve["ordinary_clip_count"], curve["validations"][-1]["update"],
                  "prefix curve")
        summary["prefix_curve"] = {"sha256": digest(curve_raw), "validations": len(curve["validations"]),
                                   "best_update": curve["best_update"],
                                   "checkpoint_sha256_on_server": curve["checkpoint"]["sha256"]}
    if failure_raw is not None:
        record = validate_failure_record(failure_raw, spec, prereg_sha, attempt_id, codec)
        if curve is not None:
            boundary, last = curve["validations"][-1]["update"], record["last_completed_update"]
            lag = len(record["validations"]) - len(curve["validations"])
            rescaled = record["rescaled_count"] - curve["rescaled_count"]
            ordinary = record["ordinary_clip_count"] - curve["ordinary_clip_count"]
            require(bitwise_equal(curve["validations"], record["validations"][:len(curve["validations"])])
                    and lag in (0, 1)
                    # only the validation whose own commit failed can be missing, and only during training
                    and (lag == 0 or (record["phase"] == "training" and record["validations"][-1]["update"] == last))
                    and rescaled >= 0 and ordinary >= 0 and rescaled + ordinary <= min(updates, last + 1) - boundary,
                    "prefix curve and failure record progress differ")
        products = expected_products(record)
        expectation = products["provenance.json"]
        check_product(expectation, None if provenance_raw is None else digest(provenance_raw), "provenance.json")
        evidence = record["failure_evidence"]
        types = evidence.get("exception_types")
        summary["products"] = products
        summary["failure_record"] = {"sha256": digest(failure_raw), "phase": record["phase"],
                                     "last_completed_update": record["last_completed_update"],
                                     "validations": len(record["validations"]),
                                     "rescaled_count": record["rescaled_count"],
                                     "failure_class": record["failure_class"], "failure_kind": record["failure_kind"],
                                     "unlogged_event_update": (record["unlogged_event"] or {}).get("update"),
                                     "exception_type": types[0] if record["failure_class"] == "OTHER" and types
                                     else None,
                                     "retry_evidence": (record["failure_class"] == "OTHER"
                                                        and record["failure_kind"] in OOM_KINDS),
                                     "memory_like": (fk.memory_like(types, record["error"])
                                                     if record["failure_class"] == "OTHER" and types else None)}
    if provenance_raw is not None:
        provenance, provenance_events = _provenance(provenance_raw, spec, prereg_sha, attempt_id, codec, stage)
        result = provenance["result"]
        if curve is not None:  # the worker finished, so the committed curve is the final one
            require(provenance["prefix"]["curve"] == {"name": CURVE, "bytes": len(curve_raw),
                                                      "sha256": digest(curve_raw)}
                    and bitwise_equal(curve["validations"], result["validations"])
                    and curve["best_update"] == result["best_update"]
                    and curve["rescaled_count"] == result["gradient_norm_rescaled_count"]
                    and curve["ordinary_clip_count"] == result["ordinary_clip_count"]
                    and dict(curve["checkpoint"], name="prefix/" + curve["checkpoint"]["name"])
                    == provenance["prefix"]["checkpoint"],
                    "prefix curve differs from the failure provenance")
        if record is not None:  # only a run-written record can coexist with a finished provenance
            _record_agrees_with_result(record, result)
            outputs, reference = record["worker_outputs"], record["rescaled_log"]
            require(outputs["checkpoint"]["sha256"] == provenance["checkpoint_sha256"]
                    and outputs["provenance"]["sha256"] == digest(provenance_raw),
                    "failure record product SHAs differ from the provenance")
            require(reference["count"] == len(result["gradient_norm_rescaled_steps"])
                    and reference["complete_bytes"] == reference["bytes"] == len(provenance_events)
                    and reference["sha256"] == (digest(provenance_events) if provenance_events else None),
                    "failure record differs from the failure provenance")
        summary["provenance"] = {"sha256": digest(provenance_raw), "actual_updates": updates,
                                 "best_update": result["best_update"],
                                 "rescaled_count": result["gradient_norm_rescaled_count"],
                                 "checkpoint_sha256": provenance["checkpoint_sha256"]}
    events = None  # best available complete event list
    if log_raw is not None:
        require(len(log_raw) <= FAILURE_LOG_CAP, "rescale log over its cap")
        if record is not None:
            reference, unlogged = record["rescaled_log"], record["unlogged_event"]
            require(reference["bytes"] == len(log_raw)
                    and reference["sha256"] == (digest(log_raw) if log_raw else None),
                    "rescale log differs from the failure record reference")
            complete, tail = log_raw[:reference["complete_bytes"]], log_raw[reference["complete_bytes"]:]
            require(not tail or canonical(unlogged).startswith(tail),
                    "rescale log tail is not the unlogged event")
            limit = min(updates, record["last_completed_update"] + 1)
        else:
            cut = log_raw.rfind(b"\n") + 1  # a killed writer may leave one partial line
            complete, tail = log_raw[:cut], log_raw[cut:]
            limit = updates  # no record: progress beyond the committed curve is unknown
        events = validate_events(complete, limit) if complete else []
        if record is not None:
            require(len(events) == record["rescaled_log"]["count"]
                    and (record["unlogged_event"] is None
                         or not events or events[-1]["update"] < record["unlogged_event"]["update"]),
                    "rescale log count differs from the failure record")
        if provenance_events is not None:
            require(log_raw == provenance_events, "rescale log differs from the failure provenance")
        summary["rescale_log"] = {"sha256": digest(log_raw) if log_raw else None, "events": len(events),
                                  "partial_tail_bytes": len(tail),
                                  "last_event_update": events[-1]["update"] if events else None}
    elif provenance is not None:
        events = provenance["result"]["gradient_norm_rescaled_steps"]
    if curve is not None and events is not None:
        boundary = curve["validations"][-1]["update"]
        require(sum(1 for event in events if event["update"] <= boundary) == curve["rescaled_count"],
                "rescale events before the committed curve differ from its count")
    return summary


# ---------------------------------------------------------------------------------------------------------------
# Recorder evidence

def _rows(raw, label):
    """Canonical JSON-lines rows. A partial last line (a killed writer) is not a row and makes the file incomplete; a
    non-canonical line (NaN token, duplicate key, other number spelling) is refused (F2)."""
    if raw is None:
        return None
    require(isinstance(raw, (bytes, bytearray)), label + " is not bytes")
    data = bytes(raw)
    require(data == b"" or data.endswith(b"\n"), label + " ends with a partial line")
    rows = []
    for line in data.splitlines(keepends=True):
        row = strict_json(line)
        require(isinstance(row, dict), label + " holds a row that is not an object")
        rows.append(row)
    return rows


def _check_pins(files, pins):
    """Wherever pins exist: steps, diagnostics and TRUNCATED are returned iff pinned, with the pinned bytes and SHA."""
    require(TRUNCATED_NAME not in pins, "the recorder skipped writes (TRUNCATED.json pinned)")
    for name, path in RECORDER_PATHS.items():
        pinned, returned = name in pins, path in files
        require(pinned == returned, "%s is %s but %s" % (name, "pinned" if pinned else "not pinned",
                                                           "returned" if returned else "not returned"))
        if pinned:
            raw = files[path]
            require(len(raw) == pins[name]["bytes"] and digest(raw) == pins[name]["sha256"],
                    "%s bytes differ from their pin" % name)


def _step0_row(row, attention, step0):
    require(isinstance(row, dict) and set(row) == STEP0_ROW_KEYS and row["kind"] == "step0_V0"
            and row["update"] == 0 and type(row["update"]) is int and row["variant"] is None
            and row["attention"] == attention and _ade(row["V0_ADE"]) and bitwise_equal(row["V0_ADE"], step0),
            "step-0 row differs from the run")
    ids = row["d0_record_ids"]
    require(isinstance(ids, dict) and set(ids) == {"count", "sha256"} and type(ids["count"]) is int
            and ids["count"] > 0 and _sha(ids["sha256"]), "step-0 row D0 record-id summary differs")


def _step_rows(steps, history):
    """Consecutive canonical step rows, each bit-identical to the accepted loss history (F2). Returns the rescaled
    rows."""
    require(len(steps) <= len(history), "more step rows than loss history rows")
    rescaled_rows = []
    for index, row in enumerate(steps):
        expected = history[index]
        rescaled = row.get("rescaled")
        require(set(row) == (RESCALED_ROW_KEYS if rescaled is True else STEP_ROW_KEYS), "step row keys differ")
        require(type(row["update"]) is int and row["update"] == index + 1 == expected["update"],
                "step rows are not consecutive from update 1")
        require(isinstance(row["batch"], list) and len(row["batch"]) == 32
                and all(type(i) is int and i >= 0 for i in row["batch"]), "step row batch is not 32 indices")
        require(all(bitwise_equal(row[key], expected[key]) for key in ("loss", "learning_rate_used", "beta1_used")),
                "step row %d loss/lr/beta1 differ from the accepted loss history by bit pattern" % (index + 1))
        require(_float(row["clip_coefficient"]) and 0 < row["clip_coefficient"] <= 1, "step row clip coefficient")
        if rescaled is True:
            require(row["grad_norm_fp32"] == "+inf" and _float(row["grad_norm_fp64"]) and row["grad_norm_fp64"] > 0,
                    "rescaled step row norms differ")
            rescaled_rows.append(row)
        else:
            require(rescaled is False and _float(row["grad_norm_fp32"]) and row["grad_norm_fp32"] >= 0,
                    "step row norm differs")
    return rescaled_rows


def _rescaled_match(rows, events):
    require([row["update"] for row in rows] == [event["update"] for event in events]
            and all(bitwise_equal(row["grad_norm_fp64"], event["total_gradient_norm_fp64"])
                    and bitwise_equal(row["clip_coefficient"], event["clip_coefficient"])
                    for row, event in zip(rows, events)),
            "rescaled step rows differ from the accepted rescale events")


def recorder_evidence(files, attention, *, result=None, record=None):
    """Recorder files of one step-2 run against what the run reported.

    `files` maps the returned paths (STEPS_PATH, DIAG_PATH, TRUNCATED_PATH) to bytes; an absent key is a file that
    does not exist. The caller passes:
    - a COMPLETE run: `result` (the validated provenance result);
    - a trainer-written failure: `record` (the validated failure record) and no result;
    - a run-written failure: `record`, and optionally `result` from a returned provenance, which must then agree.
    Returns {"status": "ACCEPTED" or "EVIDENCE_INCOMPLETE", "reason", "step_rows", "step0"}. Never raises for
    content: malformed, missing or disagreeing content is EVIDENCE_INCOMPLETE with the reason.
    """
    require(result is not None or record is not None, "recorder evidence needs the run's result or record")
    try:
        return _recorder_evidence(files, attention, result, record)
    except REFUSALS as exc:
        return {"status": "EVIDENCE_INCOMPLETE", "reason": (str(exc) or type(exc).__name__)[:512],
                "step_rows": None, "step0": None}


def _recorder_evidence(files, attention, result, record):
    require(isinstance(files, dict) and set(files) <= set(RECORDER_PATHS.values())
            and all(isinstance(raw, (bytes, bytearray)) for raw in files.values()), "recorder file map differs")
    require(TRUNCATED_PATH not in files, "the recorder skipped writes (TRUNCATED.json)")
    if record is not None:
        cls = verified_class(record)  # F7: re-verified before any allowance below relies on the kind
        require(record.get("phase") in PHASES and record.get("attention") == attention,
                "failure record phase or attention differs")
        if record["phase"] in AFTER_WORKER:
            _worker_outputs(record)
            if result is not None:
                _record_agrees_with_result(record, result)
            pins = record["worker_outputs"]["diagnostic_files"]
        else:
            require(result is None, "a trainer-written failure has no result")
            pins = None
        source = record
    else:
        cls = None
        pins = _pin_map(result.get("diagnostic_files"), "result diagnostic_files")
        source = result
    if pins is not None:
        _check_pins(files, pins)
    steps, diags = _rows(files.get(STEPS_PATH), "steps.jsonl"), _rows(files.get(DIAG_PATH), "diagnostics.jsonl")
    kinds = [row.get("kind") for row in diags or []]
    require(all(kind in DIAG_KINDS for kind in kinds) and "step0_V0" not in kinds[1:],
            "diagnostics hold an unknown row kind or a misplaced step-0 row")
    phase = "complete" if record is None else record["phase"]
    if phase in {"setup", "flops_measurement", "step0_evaluation"}:
        require(not steps, "step rows before training started")
        diags = diags or []
        require(kinds in ([], ["failure"]) or (phase == "step0_evaluation" and kinds == ["step0_V0", "failure"]),
                "diagnostics before training hold more than the step-0 and failure rows")
        step0 = diags[0] if kinds[:1] == ["step0_V0"] else None
        if step0 is not None:
            require(record["step0_V0_ADE"] is not None, "a step-0 row exists but the record has no step-0 V0")
            _step0_row(step0, attention, record["step0_V0_ADE"])
        if kinds[-1:] == ["failure"]:
            _failure_row(diags[-1], record)
        return {"status": "ACCEPTED", "reason": None, "step_rows": 0, "step0": step0}
    require(steps is not None and diags, "step rows or diagnostics missing after training started")
    step0 = diags[0]
    require(source["attention"] == attention, "run attention differs")
    _step0_row(step0, attention, source["step0_V0_ADE"])
    history = source["losses"]
    rescaled_rows = _step_rows(steps, history)
    validations = []
    for row in diags:
        if row.get("kind") == "validation":
            require(set(row) == VALIDATION_ROW_KEYS and type(row["update"]) is int and _ade(row["V0_ADE"]),
                    "validation row differs")
            validations.append({"update": row["update"], "V0_ADE": row["V0_ADE"]})
    expected = source["validations"]
    # the trainer appends a validation before on_validation and the recorder row; an OTHER failure in either leaves
    # the point in the record but not in the recorder (cls is the verified class)
    require(bitwise_equal(validations, expected)
            or (record is not None and phase == "training" and cls == "OTHER"
                and record["failure_evidence"]["phase"] == "validation"
                and bitwise_equal(validations, expected[:-1])),
            "diagnostic validations differ from the run")
    failures = [index for index, row in enumerate(diags) if row.get("kind") == "failure"]
    if record is None:
        require(not failures and len(steps) == result["actual_updates"] == len(history),
                "a finished run's step rows do not cover every update")
        _rescaled_match(rescaled_rows, result["gradient_norm_rescaled_steps"])
        return {"status": "ACCEPTED", "reason": None, "step_rows": len(steps), "step0": step0}
    last = record["last_completed_update"]
    if phase in AFTER_WORKER:
        require(not failures and len(steps) == last == len(history),
                "a run-written failure's step rows do not cover every update, or hold a trainer failure row")
        require(len(rescaled_rows) == record["rescaled_count"], "rescaled step rows differ from the record count")
        if result is not None:
            _rescaled_match(rescaled_rows, result["gradient_norm_rescaled_steps"])
        return {"status": "ACCEPTED", "reason": None, "step_rows": len(steps), "step0": step0}
    require(failures == [len(diags) - 1], "the trainer's failure row is missing or not last")
    _failure_row(diags[-1], record)
    if len(steps) != last:
        errors = record["recording_errors"]
        lost = ((cls == "OTHER" and record["failure_kind"] == "io_error")
                or any(isinstance(error, dict) and error.get("step") == "flush" for error in errors))
        require(lost and len(steps) < last and cls == "OTHER",
                "step rows differ from the completed updates")
    else:
        # the record's count may include one event for the update in progress (last + 1), which has no step row
        require(record["rescaled_count"] - len(rescaled_rows) in (0, 1),
                "rescaled step rows differ from the record count")
    return {"status": "ACCEPTED", "reason": None, "step_rows": len(steps), "step0": step0}


def _failure_row(row, record):
    """The recorder's failure row is the trainer's report without the histories; it must agree with the record."""
    for key in ("error", "phase", "last_completed_update", "failure_class", "failure_kind", "failure_evidence",
                "step0_V0_ADE", "attention", "diagnostic_variant", "rescaled_count", "ordinary_clip_count"):
        require(key in row and bitwise_equal(row[key], record[key]),
                "failure row differs from the failure record: " + key)


# ---------------------------------------------------------------------------------------------------------------
# Projections and composites

def _projection(record, record_raw):
    projection = {"record_sha256": digest(record_raw), "attempt_id": record["identity"]["attempt_id"],
                  "failure_class": record["failure_class"], "failure_kind": record["failure_kind"],
                  "error": record["error"], "failure_evidence": copy.deepcopy(record["failure_evidence"])}
    verified_class(projection)  # the projection reproduces its own class and kind
    return projection


def failure_projection(record_raw, spec, prereg_sha, attempt_id, codec):
    """The e_attempt_schema_v1 failure projection {record_sha256, attempt_id, failure_class, failure_kind, error,
    failure_evidence} of a fully validated record. Raises BoundaryError / LatchedEvidenceIncomplete."""
    record = validate_failure_record(record_raw, spec, prereg_sha, attempt_id, codec)
    return _projection(record, bytes(record_raw))


def _gate(result):
    return {"step0_V0": result["step0_V0_ADE"],
            "validations": [{"update": row["update"], "V0_ADE": row["V0_ADE"]} for row in result["validations"]],
            "completed_updates": result["actual_updates"], "rescaled_count": result["gradient_norm_rescaled_count"]}


def gate_projection(provenance_raw, spec, prereg_sha, attempt_id, codec):
    """e_attempt_schema_v1 gate_inputs {step0_V0, validations, completed_updates, rescaled_count} of a validated
    success provenance. Raises on invalid evidence (an evidence problem: stop and report, never a gate failure)."""
    provenance, _ = _provenance(provenance_raw, spec, prereg_sha, attempt_id, codec, stage_of(spec))
    return _gate(provenance["result"])


def _returned(returned):
    require(isinstance(returned, dict) and all(path in RETURNED_PATHS for path in returned)
            and all(isinstance(raw, (bytes, bytearray)) for raw in returned.values()),
            "returned evidence map names unknown paths or holds non-bytes")
    return {path: bytes(raw) for path, raw in returned.items()}


def _prefix_names(names):
    require(isinstance(names, (list, tuple)) and all(isinstance(name, str) for name in names)
            and all(PREFIX_NAME_RE.fullmatch(name) for name in names),
            "training/prefix holds a stray or pending file")


def complete_run_evidence(returned, spec, prereg_sha, attempt_id, codec, *, checkpoint_sha256):
    """C7 content check of a COMPLETE run: provenance, curve, rescale log and recorder files, plus the gate inputs.
    `checkpoint_sha256` is the readback's observed checkpoint.pt SHA. Never raises on content."""
    out = {"status": "EVIDENCE_INCOMPLETE", "reason": None, "provenance_sha256": None, "checkpoint_sha256": None,
           "gate_inputs": None, "recorder": None}
    try:
        returned = _returned(returned)
        require(FAILURE_PATH not in returned, "a COMPLETE run returned a failure record")
        provenance_raw = returned.get(PROVENANCE_PATH)
        provenance, _ = _provenance(provenance_raw, spec, prereg_sha, attempt_id, codec, stage_of(spec))
        require(checkpoint_sha256 == provenance["checkpoint_sha256"], "checkpoint.pt differs from the provenance")
        validate_log(provenance, returned.get(LOG_PATH))
        validate_prefix_success(provenance, returned.get(CURVE_PATH), checkpoint_sha256, prereg_sha)
        files = {path: returned[path] for path in RECORDER_PATHS.values() if path in returned}
        recorder = recorder_evidence(files, spec["attention"], result=provenance["result"])
        out["recorder"] = recorder
        require(recorder["status"] == "ACCEPTED", "recorder: %s" % recorder["reason"])
        out.update(status="ACCEPTED", provenance_sha256=digest(provenance_raw), checkpoint_sha256=checkpoint_sha256,
                   gate_inputs=_gate(provenance["result"]))
    except REFUSALS as exc:
        out["reason"] = (str(exc) or type(exc).__name__)[:512]
    return out


def failed_run_evidence(returned, spec, prereg_sha, attempt_id, codec, *, with_recorder=True,
                        checkpoint=UNOBSERVED, prefix_names=None):
    """C7 / stage v19 content check of a failed run (F5 C5). `returned` maps RETURNED_PATHS to bytes (the failure
    record is required: it is the failed run's self-sufficient artifact). `checkpoint` is the observed checkpoint.pt
    SHA (None = absent; UNOBSERVED = not looked at). `prefix_names` is the observed training/prefix listing, when the
    readback has one. Stage v19 passes with_recorder=False (no recorder files server-side in classification).

    Returns {status ACCEPTED | EVIDENCE_INCOMPLETE, reason, latched_incomplete, recorder_checked, summary, products,
    recorder, failure (the projection, ACCEPTED only), retry_evidence, memory_like}. Never raises on content."""
    out = {"status": "EVIDENCE_INCOMPLETE", "reason": None, "latched_incomplete": False,
           "recorder_checked": bool(with_recorder), "summary": None, "products": None, "recorder": None,
           "failure": None, "retry_evidence": False, "memory_like": None}
    try:
        returned = _returned(returned)
        if prefix_names is not None:
            _prefix_names(prefix_names)
        failure_raw = returned.get(FAILURE_PATH)
        require(failure_raw is not None, "failure record missing: a failed run's self-sufficient artifact")
        provenance_raw = returned.get(PROVENANCE_PATH)
        summary = validate_prefix_failure(returned.get(CURVE_PATH), failure_raw, returned.get(LOG_PATH), spec,
                                          prereg_sha, attempt_id, codec, provenance_raw=provenance_raw)
        record = strict_json(failure_raw)
        products = summary["products"]
        out.update(summary=summary, products=products)
        if checkpoint is not UNOBSERVED:
            check_product(products["checkpoint.pt"], checkpoint, "checkpoint.pt")
        if with_recorder:
            result = strict_json(provenance_raw)["result"] if provenance_raw is not None else None
            files = {path: returned[path] for path in RECORDER_PATHS.values() if path in returned}
            recorder = recorder_evidence(files, spec["attention"], record=record, result=result)
            out["recorder"] = recorder
            require(recorder["status"] == "ACCEPTED", "recorder: %s" % recorder["reason"])
        failure = _projection(record, failure_raw)
        out.update(status="ACCEPTED", failure=failure,
                   retry_evidence=summary["failure_record"]["retry_evidence"],
                   memory_like=summary["failure_record"]["memory_like"])
    except LatchedEvidenceIncomplete as exc:
        out.update(reason=str(exc)[:512], latched_incomplete=True)
    except REFUSALS as exc:
        out["reason"] = (str(exc) or type(exc).__name__)[:512]
    return out
