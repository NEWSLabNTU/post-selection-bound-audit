"""Checks for trainer v7 / step-2 formal-chain products (artifacts v7; FORMAL_GRID_CHAIN_DESIGN_V5, C3 and the
recorder part of C7).

v7 is a copy of artifacts v6 restricted to the step-2 chain (trainer v7 only; the diagnostic batch keeps v6). Every
v6 check is kept. The v5/v6 compatibility switches (`trainer6`) are gone because the chain never produces those
records. Changes:

1. Heads. The joint arm is added: stage `joint`, head `joint_original`. Its identity carries the loaded codec's SHA,
   like output_only.
2. Success result (`validate_curve`):
   - attention equals the request's attention;
   - no diagnostic variant and no diagnostic observation;
   - the learning rate is one of the request's `registered_learning_rates`;
   - `training_started_at_utc` and `training_finished_at_utc` are UTC ISO times, started <= finished.
3. Failure record (`_record`):
   - Key sets.
     - A record written by the trainer (setup, flops_measurement, step0_evaluation, training, finalization) has
       exactly the v6 keys plus `failure_class`, `failure_kind` and `failure_evidence`.
     - A record written by run v16 itself (worker_finalization, parent_acceptance) has exactly the v5 keys plus
       those three, with class OTHER.
   - `diagnostic_variant` is null and `attention` equals the request's.
   - Every validation in the record is finite. Trainer v7 raises a NUMERIC failure instead of recording a
     non-finite validation, so v6's allowance for one non-finite last point is gone.
   - Class, kind and evidence are checked against the record's own progress (`_failure_v7`):
     - the four in-loop NUMERIC kinds name the update in progress (last_completed_update + 1), the step phase the
       trainer was in, and, for the gradient and post-update kinds, the same tensor rows as `failure_detail`;
     - the V0 kind is either a step-0 failure (update 0, nothing trained, no step-0 ADE) or a scheduled validation
       at last_completed_update, whose own point is not in the record;
     - OTHER kinds carry no tensors.
4. Recorder evidence (`recorder_evidence`): the step-2 runs keep the recorder on, so its files are part of the
   evidence. Given the returned recorder files, the run's outcome and its result or failure record, the function
   returns ACCEPTED or EVIDENCE_INCOMPLETE with a reason. The rules follow the design's table of legitimately
   missing files (C7), corrected to what trainer v7 and recorder v1 actually write:
   - Setup or FLOPs-phase failure: no step-0 row and no step rows; the diagnostics file holds at most the failure
     row.
   - Step-0 evaluation failure: no step rows; the diagnostics file holds at most an optional step-0 row and the
     failure row. The step-0 row is written only after the evaluation succeeded, so a step-0 numerical failure has
     none.
   - Training-phase failure: the step-0 row, consecutive step rows 1..n with 32 batch indices each, and the failure
     row last, which must agree with the record.
     - n equals last_completed_update when the recorder flushed normally.
     - n may be smaller only when the record shows the recorder losing rows: the failure itself is an I/O error, or
       a recording error is reported for the flush. Even then the run's numerical class is not established from
       its steps, and the result is EVIDENCE_INCOMPLETE for a NUMERIC claim.
   - Finalization failure, or COMPLETE: step-0 row, exactly actual_updates step rows, validations equal to the
     result's. A trainer-written finalization failure also ends with its failure row.
   - Run-written failures (worker_finalization, parent_acceptance): as for COMPLETE, with no failure row, because the
     trainer had returned.
   - `TRUNCATED.json` makes every required piece unverifiable, so the result is EVIDENCE_INCOMPLETE.
   This function judges content only. Pins, SHA and the read scope are the evidence readback's job (C7).
"""
from __future__ import annotations

import json
import math
from datetime import datetime

from a4_action_wire_v3 import canonical, digest, require

LOG = "gradient_norm_rescaled.jsonl"
LOG_PATH = "training/" + LOG
CURVE = "prefix/prefix_curve.json"
CURVE_PATH = "training/" + CURVE
FAILURE = "prefix/failure_record.json"
FAILURE_PATH = "training/" + FAILURE
STEPS_PATH = "training/diagnostics/steps.jsonl"
DIAG_PATH = "training/diagnostics/diagnostics.jsonl"
TRUNCATED_PATH = "training/diagnostics/TRUNCATED.json"
PRODUCTS = ("checkpoint.pt", "provenance.json", "completion.json")
FAILURE_LOG_CAP = 44 << 20
CURVE_CAP = 1 << 20
FAILURE_RECORD_CAP = 16 << 20
HEADS = {"raw": "raw_waypoint", "output_only": "output_only_frozen_D", "joint": "joint_original"}
ATTENTIONS = ("standard", "qk_rms")
TRAINER_PHASES = ("setup", "flops_measurement", "step0_evaluation", "training", "finalization")
AFTER_WORKER = ("worker_finalization", "parent_acceptance")  # written by run v16, not by the trainer
PHASES = TRAINER_PHASES + AFTER_WORKER
V6_KEYS = {"step0_V0_ADE", "diagnostic_variant", "attention", "failure_detail", "recording_errors"}
V7_KEYS = {"failure_class", "failure_kind", "failure_evidence"}
NUMERIC_KINDS = ("nonfinite_loss", "nonfinite_gradient_element", "nonfinite_total_norm_fp64",
                 "nonfinite_parameter_or_optimizer_state", "nonfinite_v0_prediction")
OTHER_KINDS = ("time_or_authorization_limit", "interrupted", "gpu_out_of_memory", "host_out_of_memory", "io_error",
               "invalid_total_norm", "configuration_or_contract", "other_exception")
# the trainer's step phase (failure_detail["phase"]) and the evidence phase of each in-loop NUMERIC kind
IN_LOOP = {"nonfinite_loss": ("forward", "forward"), "nonfinite_gradient_element": ("clipping", "clipping"),
           "nonfinite_total_norm_fp64": ("clipping", "clipping"),
           "nonfinite_parameter_or_optimizer_state": ("scheduler_stepped", "after_update")}
EVIDENCE_CHECKS = {"nonfinite_loss": "loss_finite", "nonfinite_gradient_element": "gradient_elements_finite",
                   "nonfinite_total_norm_fp64": "total_norm_fp64_finite",
                   "nonfinite_parameter_or_optimizer_state": "parameters_and_adamw_state_finite",
                   "nonfinite_v0_prediction": "v0_prediction_and_ade_finite"}
NONFINITE = ("nan", "inf", "-inf", "NaN", "+inf")  # repr() and formal_prefix_artifacts_v3 spellings
RECORD_KEYS = {"status", "identity", "error", "phase", "last_completed_update", "scheduler_horizon", "losses",
               "validations", "rescaled_count", "rescaled_log", "ordinary_clip_count", "accounting",
               "training_seconds", "job_seconds", "worker_seconds", "unlogged_event"}
LOSS_KEYS = {"update", "loss", "learning_rate_used", "beta1_used"}
TENSOR_ROW_KEYS = {"name", "nan", "posinf", "neginf", "numel"}
LOG_SCOPE = ("read training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, "
             "training/prefix/failure_record.json and training/provenance.json as optional raw evidence "
             "within the approved caps")
PROVENANCE_PATH = "training/provenance.json"
FAILURE_PROVENANCE_CAP = 44 << 20


def prefix_storage_bytes(output_bytes):
    """Same formula as formal_prefix_artifacts_v3.storage_cap."""
    return 2 * output_bytes + CURVE_CAP + FAILURE_RECORD_CAP


def storage_scope(output_bytes):
    return ("server prefix storage under training/prefix up to %d bytes (two best-so-far checkpoints, "
            "the curve and the failure record); the prefix checkpoints are never returned, the curve and "
            "failure record only as approved readback evidence" % prefix_storage_bytes(output_bytes))


def _finite_nonneg(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def _finite(value):
    return type(value) in (float, int) and math.isfinite(value)


def _utc(value):
    """A UTC ISO time as datetime.isoformat() writes it, else None."""
    try:
        moment = datetime.fromisoformat(value) if isinstance(value, str) else None
    except ValueError:
        return None
    if moment is None or moment.utcoffset() is None or moment.utcoffset().total_seconds() != 0:
        return None
    return moment


def validate_events(raw, updates):
    require(raw and raw.endswith(b"\n"), "rescale log is incomplete")
    events, last = [], 0
    for line in raw.splitlines(keepends=True):
        event = json.loads(line)
        require(isinstance(event, dict)
                and set(event) == {"update", "total_gradient_norm_fp32", "total_gradient_norm_fp64",
                                   "clip_coefficient", "top_parameter_norms"}
                and line == canonical(event) and type(event["update"]) is int
                and last < event["update"] <= updates and event["total_gradient_norm_fp32"] == "+inf"
                and _finite_nonneg(event["total_gradient_norm_fp64"]) and event["total_gradient_norm_fp64"] > 0
                and type(event["clip_coefficient"]) in (float, int) and 0 < event["clip_coefficient"] <= 1,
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
            and validate_events(raw, result["actual_updates"]) == events, "rescale log/provenance differs")


def _request_identity(spec):
    """The step-2 request fields trainer v7 resolves; refuses a request it would refuse."""
    rates = spec.get("registered_learning_rates")
    require(spec.get("attention") in ATTENTIONS and spec.get("diagnostic_variant") is None
            and spec.get("diagnostic_observation") is not True
            and isinstance(rates, list) and rates and len(set(rates)) == len(rates)
            and all(type(rate) is float for rate in rates)
            and type(spec.get("learning_rate")) is float and spec["learning_rate"] in rates,
            "step-2 request attention or learning-rate registration differs")


def validate_curve(result, spec, stage):
    _request_identity(spec)
    updates, validations = spec["updates"], result["validations"]
    require(result["actual_updates"] == updates and result["head"] == spec["head"] == HEADS[stage]
            and all(result[key] == spec[key] for key in ("q", "seed", "learning_rate", "attention"))
            and result["diagnostic_variant"] is None and result["diagnostic_observation"] is False
            and result["batch_size"] == 32 and result["precision"] == "fp32"
            and result.get("scheduler_horizon") == updates
            and type(result.get("ordinary_clip_count")) is int and result["ordinary_clip_count"] >= 0
            and [item["update"] for item in validations] == list(range(updates // 20, updates + 1, updates // 20))
            and all(_finite_nonneg(item["V0_ADE"]) for item in validations),
            stage + " V0 curve or training identity differs")
    started, finished = _utc(result.get("training_started_at_utc")), _utc(result.get("training_finished_at_utc"))
    require(started is not None and finished is not None and started <= finished,
            stage + " training timestamps are missing or out of order")
    best = min(validations, key=lambda item: item["V0_ADE"])  # first minimum = earliest
    require(best["update"] == result["best_update"] and best["V0_ADE"] == result["best_V0_ADE"],
            stage + " checkpoint does not match the registered V0 selection")


def expected_identity(attempt_id, spec, prereg_sha, codec):
    """The identity run v16 writes. Its codec SHA is the codec actually loaded: the worker loads the codec only for
    a head other than raw_waypoint, so raw records None even though its request carries the codec pin."""
    require(spec["kind"] == "s6" and spec["head"] in HEADS.values(), "prefix identity head differs")
    return {"attempt_id": attempt_id, "head": spec["head"], "q": spec["q"], "seed": spec["seed"],
            "learning_rate": spec["learning_rate"], "updates": spec["updates"], "interval": spec["updates"] // 20,
            "preregistration_sha256": prereg_sha,
            "codec_sha256": None if spec["head"] == "raw_waypoint" else codec["sha256"]}


def _curve_shape(curve, identity):
    require(isinstance(curve, dict) and curve.get("schema") == "skillformer_calibration_prefix_v1"
            and curve.get("status") == "CALIBRATION_PREFIX_ONLY" and curve.get("identity") == identity,
            "prefix schema or identity differs")
    interval, updates = identity["interval"], identity["updates"]
    steps = [item["update"] for item in curve["validations"]]
    require(steps and steps == list(range(interval, interval * len(steps) + 1, interval)) and steps[-1] <= updates
            and all(_finite_nonneg(item["V0_ADE"]) for item in curve["validations"])
            and type(curve.get("rescaled_count")) is int and curve["rescaled_count"] >= 0
            and type(curve.get("ordinary_clip_count")) is int and curve["ordinary_clip_count"] >= 0,
            "prefix cadence or counters differ")
    best = min(curve["validations"], key=lambda item: item["V0_ADE"])
    checkpoint = curve["checkpoint"]
    require(best["update"] == curve["best_update"] == checkpoint["best_update"]
            and best["V0_ADE"] == curve["best_V0_ADE"]
            and checkpoint["name"] == "prefix_best_checkpoint_u%d.pt" % checkpoint["best_update"]
            and isinstance(checkpoint["sha256"], str) and len(checkpoint["sha256"]) == 64
            and type(checkpoint["bytes"]) is int and checkpoint["bytes"] > 0, "prefix best differs")


def validate_prefix_success(provenance, curve_raw, checkpoint_sha, prereg_sha):
    spec, result, pin = provenance["training_request"], provenance["result"], provenance["prefix"]
    require(curve_raw is not None and pin["curve"] == {"name": CURVE, "bytes": len(curve_raw),
                                                        "sha256": digest(curve_raw)},
            "prefix curve pin differs")
    curve = json.loads(curve_raw)
    _curve_shape(curve, expected_identity(provenance["attempt_id"], spec, prereg_sha, provenance["codec_asset"]))
    require(curve["validations"] == result["validations"] and curve["best_update"] == result["best_update"]
            and curve["best_V0_ADE"] == result["best_V0_ADE"]
            and curve["rescaled_count"] == result["gradient_norm_rescaled_count"]
            and curve["ordinary_clip_count"] == result["ordinary_clip_count"],
            "prefix curve differs from the result")
    require(curve["checkpoint"]["sha256"] == checkpoint_sha == provenance["checkpoint_sha256"]
            and pin["checkpoint"] == dict(curve["checkpoint"], name="prefix/" + curve["checkpoint"]["name"]),
            "prefix checkpoint differs from the final product")
    return curve


def _complete_lines(raw):
    """A killed writer may leave one partial line after the last fsynced event."""
    cut = raw.rfind(b"\n") + 1
    return raw[:cut], len(raw) - cut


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
    """An update is either rescaled (FP32 total norm overflow) or ordinarily clipped, never both, and
    only updates already attempted can be counted."""
    require(type(rescaled) is int and type(ordinary) is int and rescaled >= 0 and ordinary >= 0
            and rescaled + ordinary <= reached, label + " clipping counters exceed the progress reached")


def _losses(losses, last):
    require(isinstance(losses, list) and all(isinstance(row, dict) and set(row) == LOSS_KEYS for row in losses)
            and [row["update"] for row in losses] == list(range(1, last + 1))
            and all(_finite(row["loss"]) and _finite_nonneg(row["learning_rate_used"])
                    and _finite_nonneg(row["beta1_used"]) for row in losses),
            "loss history differs")


def _event_bytes(events):
    return b"".join(canonical(event) for event in events)


def _tensor_rows(rows):
    require(isinstance(rows, list) and rows
            and all(isinstance(row, dict) and set(row) == TENSOR_ROW_KEYS and isinstance(row["name"], str)
                    and row["name"] and all(type(row[key]) is int and row[key] >= 0
                                            for key in ("nan", "posinf", "neginf", "numel"))
                    and 0 < row["nan"] + row["posinf"] + row["neginf"] <= row["numel"] for row in rows)
            and len({row["name"] for row in rows}) == len(rows), "non-finite tensor evidence differs")


def _failure_v7(record, interval):
    """Class, kind and evidence against the record's own progress (trainer v7 and run v16 contracts)."""
    cls, kind, evidence = record["failure_class"], record["failure_kind"], record["failure_evidence"]
    phase, last, detail = record["phase"], record["last_completed_update"], record.get("failure_detail")
    require(isinstance(evidence, dict) and {"update", "phase", "check", "tensors"} <= set(evidence)
            and isinstance(evidence["phase"], str) and isinstance(evidence["check"], str) and evidence["check"]
            and isinstance(evidence["tensors"], list)
            and (evidence["update"] is None or (type(evidence["update"]) is int and evidence["update"] >= 0)),
            "failure evidence shape differs")
    if phase in AFTER_WORKER:
        require(cls == "OTHER" and kind in OTHER_KINDS and evidence["tensors"] == [],
                "a run-written failure is class OTHER without tensors")
        return
    if cls == "OTHER":
        require(kind in OTHER_KINDS and evidence["tensors"] == []
                and (evidence["update"] is None or evidence["update"] <= last + 1),
                "OTHER failure kind or evidence differs")
        return
    require(cls == "NUMERIC" and kind in NUMERIC_KINDS and evidence["check"] == EVIDENCE_CHECKS[kind],
            "failure class or kind differs")
    if kind in IN_LOOP:
        detail_phase, evidence_phase = IN_LOOP[kind]
        require(phase == "training" and evidence["update"] == last + 1 and evidence["phase"] == evidence_phase
                and detail.get("update") == last + 1 and detail.get("phase") == detail_phase,
                "numeric failure is not at the update in progress")
        if kind == "nonfinite_loss":
            require(evidence["tensors"] == [] and evidence.get("loss") in NONFINITE
                    and detail.get("loss") == evidence["loss"], "non-finite loss evidence differs")
        elif kind == "nonfinite_gradient_element":
            _tensor_rows(evidence["tensors"])
            require(detail.get("nonfinite_gradient_parameters") == evidence["tensors"],
                    "gradient evidence differs from the failure detail")
        elif kind == "nonfinite_parameter_or_optimizer_state":
            _tensor_rows(evidence["tensors"])
            require(detail.get("nonfinite_after_update") == evidence["tensors"],
                    "post-update evidence differs from the failure detail")
        else:
            require(evidence.get("total_norm_fp64") in NONFINITE
                    and all(isinstance(row, dict) and set(row) == {"name", "norm_fp64"} and row["norm_fp64"] in NONFINITE
                            for row in evidence["tensors"]), "FP64 norm evidence differs")
        return
    records, bad = evidence.get("records"), evidence.get("nonfinite_records")
    require(type(records) is int and records > 0 and type(bad) is int and 0 <= bad <= records
            and type(evidence.get("ade_finite")) is bool and (bad > 0 or evidence["ade_finite"] is False)
            and evidence["tensors"] == [], "V0 failure evidence differs")
    if phase == "step0_evaluation":
        require(evidence["update"] == 0 and evidence["phase"] == "step0_evaluation" and last == 0
                and record["step0_V0_ADE"] is None, "step-0 V0 failure evidence differs")
    else:
        require(phase == "training" and evidence["update"] == last and evidence["phase"] == "validation"
                and last > 0 and last % interval == 0 and len(record["validations"]) == last // interval - 1
                and detail.get("phase") == "validation" and detail.get("update") == last,
                "validation failure evidence differs")


def _record(record, identity, updates, attention):
    """A trainer v7 or run v16 failure record (v6 progress checks; v7 fields and class)."""
    interval = updates // 20
    require(isinstance(record, dict) and record.get("phase") in PHASES, "failure record shape differs")
    phase = record["phase"]
    if phase in AFTER_WORKER:
        require(set(record) == RECORD_KEYS | V7_KEYS, "a run-written failure record has the v5 keys plus the v7 class")
    else:
        require(set(record) == RECORD_KEYS | V6_KEYS | V7_KEYS, "a trainer v7 failure record has the v6 and v7 keys")
        step0 = record["step0_V0_ADE"]
        require(record["diagnostic_variant"] is None and record["attention"] == attention
                and isinstance(record["failure_detail"], dict) and isinstance(record["recording_errors"], list)
                and (step0 is None or _finite_nonneg(step0))
                # the trainer stores the step-0 ADE before recording it, so a failure while recording keeps it
                and (step0 is None or phase not in {"setup", "flops_measurement"}),
                "trainer v7 failure fields differ")
    require(record["status"] == "FAILED_RUN_PROGRESS" and record["identity"] == identity
            and isinstance(record["error"], str) and record["scheduler_horizon"] == updates
            and type(record["last_completed_update"]) is int and 0 <= record["last_completed_update"] <= updates,
            "failure record identity or progress differs")
    last = record["last_completed_update"]
    _losses(record["losses"], last)
    validations = record["validations"]
    count = last // interval
    require(isinstance(validations, list)
            and all(isinstance(row, dict) and set(row) == {"update", "V0_ADE"} for row in validations)
            and [row["update"] for row in validations] == list(range(interval, interval * len(validations) + 1,
                                                                     interval))
            and (len(validations) == count
                 or (phase == "training" and last % interval == 0 and len(validations) == count - 1))
            and all(_finite_nonneg(row["V0_ADE"]) for row in validations),
            "failure record validation progress differs")
    require((phase not in {"setup", "flops_measurement", "step0_evaluation"} or (last == 0 and not validations))
            and (phase not in DONE_PHASES or (last == updates and count == 20 and len(validations) == 20)),
            "failure record phase does not match its progress")
    # The log reference describes the whole file: complete_bytes were written and fsynced as `count`
    # events; any tail is the in-flight event whose write or fsync failed. `unlogged_event` is the one event
    # the trainer recorded in memory but whose log write did not complete (it is the update in progress).
    log, unlogged = record["rescaled_log"], record["unlogged_event"]
    require(isinstance(log, dict) and set(log) == LOG_REFERENCE_KEYS and log["name"] == LOG
            and all(type(log[key]) is int and log[key] >= 0 for key in ("count", "complete_bytes", "bytes"))
            and log["complete_bytes"] <= log["bytes"]
            and (log["count"] == 0) == (log["complete_bytes"] == 0)
            and (log["bytes"] == 0) == (log["sha256"] is None)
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
    require((job_seconds is None) == (phase in AFTER_WORKER)
            and (job_seconds is None or _finite_nonneg(job_seconds))
            and _finite_nonneg(record["worker_seconds"]),
            "failure record timing differs")
    _failure_v7(record, interval)
    return record


def _sha(value):
    return isinstance(value, str) and len(value) == 64 and all(char in "0123456789abcdef" for char in value)


def _provenance(raw, spec, prereg_sha, attempt_id, codec, stage):
    """The finished worker's provenance, checked with the same depth as a success."""
    value = json.loads(raw)
    require(isinstance(value, dict) and raw == canonical(value)
            and value.get("schema") == "skillformer_training_provenance_v3"
            and value.get("status") == "PENDING_PARENT_ACCEPTANCE"
            and value.get("attempt_id") == attempt_id and value.get("training_request") == spec
            and value.get("codec_asset") == codec
            and isinstance(value.get("input_control_sha256"), dict)
            and value["input_control_sha256"].get("preregistration") == prereg_sha
            and _sha(value.get("checkpoint_sha256")),
            "failure provenance identity differs")
    result, updates = value["result"], spec["updates"]
    validate_curve(result, spec, stage)
    _losses(result["losses"], updates)
    events = result["gradient_norm_rescaled_steps"]
    require(isinstance(events, list) and type(result["gradient_norm_rescaled_count"]) is int
            and len(events) == result["gradient_norm_rescaled_count"], "failure provenance rescale count differs")
    logged = _event_bytes(events)
    require((validate_events(logged, updates) if logged else []) == events
            and result["gradient_norm_rescaled_log"] == ({"name": LOG, "bytes": len(logged), "sha256": digest(logged)}
                                                         if logged else None),
            "failure provenance rescale events differ from their log pin")
    _counters(len(events), result["ordinary_clip_count"], updates, "failure provenance")
    _accounting(result["accounting"], updates, finished=True)
    pin = value["prefix"]
    require(_finite_nonneg(result["training_seconds"]) and isinstance(pin, dict)
            and set(pin) == {"curve", "checkpoint"}, "failure provenance prefix pin differs")
    curve_pin, checkpoint_pin = pin["curve"], pin["checkpoint"]
    require(isinstance(curve_pin, dict) and set(curve_pin) == {"name", "bytes", "sha256"}
            and curve_pin["name"] == CURVE and type(curve_pin["bytes"]) is int and 0 < curve_pin["bytes"] <= CURVE_CAP
            and _sha(curve_pin["sha256"])
            and isinstance(checkpoint_pin, dict) and set(checkpoint_pin) == {"name", "sha256", "bytes", "best_update"}
            and checkpoint_pin["sha256"] == value["checkpoint_sha256"]
            and type(checkpoint_pin["bytes"]) is int and checkpoint_pin["bytes"] > 0
            and checkpoint_pin["best_update"] == result["best_update"]
            and checkpoint_pin["name"] == "prefix/prefix_best_checkpoint_u%d.pt" % result["best_update"],
            "failure provenance curve or checkpoint pin differs")
    return value, logged


def validate_prefix_failure(curve_raw, failure_raw, log_raw, spec, prereg_sha, attempt_id, codec,
                            provenance_raw=None):
    """Optional failure evidence: the committed curve, the failure record, the rescale log and the finished worker's
    provenance, each when returned. Returns a summary; never establishes a product. Every piece is checked alone and
    against every other returned piece, as in v6."""
    _request_identity(spec)
    summary = {"prefix_curve": None, "failure_record": None, "rescale_log": None, "provenance": None}
    identity = expected_identity(attempt_id, spec, prereg_sha, codec)
    updates = spec["updates"]
    stage = next(name for name, head in HEADS.items() if head == spec["head"])
    curve = record = provenance = provenance_events = None
    if curve_raw is not None:
        curve = json.loads(curve_raw)
        _curve_shape(curve, identity)
        _counters(curve["rescaled_count"], curve["ordinary_clip_count"], curve["validations"][-1]["update"],
                  "prefix curve")
        summary["prefix_curve"] = {"sha256": digest(curve_raw), "validations": len(curve["validations"]),
                                   "best_update": curve["best_update"],
                                   "checkpoint_sha256_on_server": curve["checkpoint"]["sha256"]}
    if failure_raw is not None:
        record = _record(json.loads(failure_raw), identity, updates, spec["attention"])
        if curve is not None:
            boundary, last = curve["validations"][-1]["update"], record["last_completed_update"]
            lag = len(record["validations"]) - len(curve["validations"])
            rescaled = record["rescaled_count"] - curve["rescaled_count"]
            ordinary = record["ordinary_clip_count"] - curve["ordinary_clip_count"]
            require(curve["validations"] == record["validations"][:len(curve["validations"])] and lag in (0, 1)
                    # only the validation whose own commit failed can be missing, and only during training
                    and (lag == 0 or (record["phase"] == "training" and record["validations"][-1]["update"] == last))
                    and rescaled >= 0 and ordinary >= 0 and rescaled + ordinary <= min(updates, last + 1) - boundary,
                    "prefix curve and failure record progress differ")
        summary["failure_record"] = {"sha256": digest(failure_raw), "phase": record["phase"],
                                     "last_completed_update": record["last_completed_update"],
                                     "validations": len(record["validations"]),
                                     "rescaled_count": record["rescaled_count"],
                                     "failure_class": record["failure_class"], "failure_kind": record["failure_kind"],
                                     "unlogged_event_update": (record["unlogged_event"] or {}).get("update")}
    if provenance_raw is not None:
        provenance, provenance_events = _provenance(provenance_raw, spec, prereg_sha, attempt_id, codec, stage)
        result = provenance["result"]
        if curve is not None:  # the worker finished, so the committed curve is the final one
            require(provenance["prefix"]["curve"] == {"name": CURVE, "bytes": len(curve_raw),
                                                      "sha256": digest(curve_raw)}
                    and curve["validations"] == result["validations"]
                    and curve["best_update"] == result["best_update"]
                    and curve["rescaled_count"] == result["gradient_norm_rescaled_count"]
                    and curve["ordinary_clip_count"] == result["ordinary_clip_count"]
                    and dict(curve["checkpoint"], name="prefix/" + curve["checkpoint"]["name"])
                    == provenance["prefix"]["checkpoint"],
                    "prefix curve differs from the failure provenance")
        if record is not None:  # only a post-worker record can coexist with a finished provenance
            reference = record["rescaled_log"]
            require(record["phase"] in AFTER_WORKER and record["unlogged_event"] is None
                    and all(record[key] == result[source] for key, source in (
                        ("losses", "losses"), ("validations", "validations"),
                        ("rescaled_count", "gradient_norm_rescaled_count"),
                        ("ordinary_clip_count", "ordinary_clip_count"), ("accounting", "accounting"),
                        ("training_seconds", "training_seconds")))
                    and reference["count"] == len(result["gradient_norm_rescaled_steps"])
                    and reference["complete_bytes"] == reference["bytes"] == len(provenance_events)
                    and reference["sha256"] == (digest(provenance_events) if provenance_events else None),
                    "failure record differs from the failure provenance")
        summary["provenance"] = {"sha256": digest(provenance_raw), "actual_updates": updates,
                                 "best_update": result["best_update"],
                                 "rescaled_count": result["gradient_norm_rescaled_count"]}
    events = None  # best available complete event list
    if log_raw is not None:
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
            complete, _ = _complete_lines(log_raw)
            tail = log_raw[len(complete):]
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


def _rows(raw, label):
    """JSON-lines rows; a partial last line (a killed writer) is not a row and makes the file incomplete."""
    if raw is None:
        return None
    require(raw == b"" or raw.endswith(b"\n"), label + " ends with a partial line")
    return [json.loads(line) for line in raw.splitlines()]


def recorder_evidence(files, attention, *, result=None, record=None):
    """Recorder files of one step-2 run against what the run reported.

    `files` maps the returned paths (STEPS_PATH, DIAG_PATH, TRUNCATED_PATH) to bytes; an absent key is a file that
    does not exist. The caller passes:
    - a COMPLETE run: `result` (the provenance result);
    - a trainer-written failure: `record` (the validated failure record);
    - a run-written failure (worker_finalization, parent_acceptance): `record` and `result`, the result of the
      finished worker's provenance. That record holds no attention or step-0 value of its own.
    Returns {"status": "ACCEPTED" or "EVIDENCE_INCOMPLETE", "reason", "step_rows", "step0"}. Never raises for
    content: malformed or missing content is EVIDENCE_INCOMPLETE with the reason.
    """
    require(result is not None or record is not None, "recorder evidence needs the run's result or record")
    try:
        return _recorder_evidence(files, attention, result, record)
    except (ValueError, KeyError, TypeError, IndexError, AttributeError) as exc:
        return {"status": "EVIDENCE_INCOMPLETE", "reason": (str(exc) or type(exc).__name__)[:512],
                "step_rows": None, "step0": None}


def _recorder_evidence(files, attention, result, record):
    require(TRUNCATED_PATH not in files, "the recorder skipped writes (TRUNCATED.json)")
    if record is not None and record["phase"] in AFTER_WORKER:
        require(result is not None, "a run-written failure needs the finished worker's provenance result")
    elif record is not None:
        require(result is None, "a trainer-written failure has no result")
    steps, diags = _rows(files.get(STEPS_PATH), "steps.jsonl"), _rows(files.get(DIAG_PATH), "diagnostics.jsonl")
    phase = "complete" if record is None else record["phase"]
    if phase in {"setup", "flops_measurement", "step0_evaluation"}:
        require(not steps, "step rows before training started")
        diags = diags or []
        allowed = ["failure"] if phase != "step0_evaluation" else ["step0_V0", "failure"]
        kinds = [row.get("kind") for row in diags]
        require(kinds in ([], ["failure"]) or (phase == "step0_evaluation" and kinds == allowed),
                "diagnostics before training hold more than the step-0 and failure rows")
        step0 = diags[0] if kinds[:1] == ["step0_V0"] else None
        if step0 is not None:
            require(step0["V0_ADE"] == record["step0_V0_ADE"] and step0["update"] == 0, "step-0 row differs")
        if kinds[-1:] == ["failure"]:
            _failure_row(diags[-1], record)
        return {"status": "ACCEPTED", "reason": None, "step_rows": 0, "step0": step0}
    require(steps is not None and diags, "step rows or diagnostics missing after training started")
    step0 = diags[0]
    source = result if result is not None else record
    require(step0.get("kind") == "step0_V0" and step0["update"] == 0 and step0.get("variant") is None
            and step0.get("attention") == attention == source["attention"]
            and _finite_nonneg(step0.get("V0_ADE")) and step0["V0_ADE"] == source["step0_V0_ADE"],
            "step-0 row differs from the run")
    require([row.get("update") for row in steps] == list(range(1, len(steps) + 1))
            and all(isinstance(row.get("batch"), list) and len(row["batch"]) == 32
                    and all(type(i) is int and i >= 0 for i in row["batch"]) for row in steps),
            "step rows are not consecutive 32-index batches")
    validations = [{"update": row["update"], "V0_ADE": row["V0_ADE"]} for row in diags if row.get("kind") == "validation"]
    expected = source["validations"]
    # the trainer appends a validation before on_validation and the recorder row; an OTHER failure in either leaves
    # the point in the record but not in the recorder
    require(validations == expected
            or (result is None and record["failure_class"] == "OTHER"
                and record["failure_evidence"]["phase"] == "validation" and validations == expected[:-1]),
            "diagnostic validations differ from the run")
    failures = [index for index, row in enumerate(diags) if row.get("kind") == "failure"]
    if result is not None:
        require(not failures and len(steps) == result["actual_updates"],
                "a finished run's step rows do not cover every update")
        return {"status": "ACCEPTED", "reason": None, "step_rows": len(steps), "step0": step0}
    require(failures == [len(diags) - 1], "the trainer's failure row is missing or not last")
    _failure_row(diags[-1], record)
    last = record["last_completed_update"]
    if len(steps) != last:
        lost = (record["failure_kind"] == "io_error"
                or any(error.get("step") == "flush" for error in record["recording_errors"]))
        require(lost and len(steps) < last and record["failure_class"] == "OTHER",
                "step rows differ from the completed updates")
    return {"status": "ACCEPTED", "reason": None, "step_rows": len(steps), "step0": step0}


def _failure_row(row, record):
    """The recorder's failure row is the trainer's report without the histories; it must agree with the record."""
    for key in ("error", "phase", "last_completed_update", "failure_class", "failure_kind", "failure_evidence",
                "step0_V0_ADE", "attention", "diagnostic_variant", "rescaled_count", "ordinary_clip_count"):
        require(row.get(key) == record[key], "failure row differs from the failure record: " + key)
