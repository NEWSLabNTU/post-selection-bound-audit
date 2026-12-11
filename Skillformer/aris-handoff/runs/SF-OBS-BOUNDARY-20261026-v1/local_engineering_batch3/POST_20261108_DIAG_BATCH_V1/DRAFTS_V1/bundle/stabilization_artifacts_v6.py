"""Checks for trainer v5 products: rescale log, V0 curve, and the Option A prefix (v2).

Replaces raw_rerun_artifacts_v1 / output_only_artifacts_v1 for the stabilized chain. The head is
taken from the approved spec (raw_waypoint or output_only_frozen_D). Success products are
checkpoint.pt, provenance.json, completion.json, plus the rescale log when events exist and the
prefix curve. On failure, readback may return the rescale log, the prefix curve and the failure
record as optional raw evidence; the prefix checkpoint stays on the server (its SHA is in the curve).

v2 (deployment review 1): the failure record written by run v11 has an exact schema; its loss,
validation, timing and accounting fields are checked, rescale events are bound to the progress
actually reached, and the record references the rescale log instead of repeating it. Successful
curves also cross-check their rescale and ordinary-clip counters. The server-only prefix storage
allowance is stated by `storage_scope`, which the launch approval must contain verbatim.

v3 (deployment re-review): the failure record is checked for internal consistency as well as shape:
curve counters may not exceed the record's, the rescale events at or before the curve's last
validation must equal its count, clipping counters are bounded by the updates reached, trainer v5's
accounting must be present with its exact structure once it exists, timing availability follows the
phase, and a nonfinite validation may appear only at the update it evaluated. A parent-side
acceptance failure (run v12) is the parent_acceptance phase.

v4 (Codex review of fix2): one validator covers every returned piece of failure evidence: the
committed curve, the failure record, the rescale log and a finished worker's provenance. Each is
checked alone and against every other returned piece. Provenance is checked as deeply as a success
(curve and earliest minimum, losses, events against its log pin, counters, accounting, prefix pin).
The failure record's log reference separates fsynced bytes, a partly written tail and the one
unlogged in-progress event, so those legitimate states no longer invalidate a committed curve.
LOG_SCOPE names training/provenance.json, which failure readback may return.

v5 (Codex review of fix3): claims that returned pieces make about pieces that were not returned
(the record's and the provenance's descriptions of the log, the curve's count of earlier events) are
compared with the best available event list and with each other; an empty log file equals no bytes;
provenance curve and checkpoint pins are complete on their own; counter increments after the curve's
last validation are bounded by the updates attempted since, and a curve may miss its last validation
only during training, at the failing update. A whole line written but not fsynced is a legitimate tail.

v6 (2026-11-08 diagnostic batch, trainer v6). `validate_prefix_failure(..., trainer6=True)` and
`_record(..., trainer6=True)` check a record from trainer v6 / run v15.
- A record written by the trainer, in the phases setup, flops_measurement, step0_evaluation, training or
  finalization, has exactly the v5 keys plus `V6_KEYS`:
  - step0_V0_ADE: null before or without step-0 evaluation, else finite;
  - diagnostic_variant: B / L / Q;
  - attention: standard / qk_rms, matching the variant;
  - failure_detail: a JSON object;
  - recording_errors: a list.
- A record written by run v15 itself (worker_finalization, parent_acceptance) keeps exactly the v5 keys.
- The new trainer phase step0_evaluation comes after the FLOPs measurement and before training. It has no
  progress, no training time, and accounting with the measured keys only.
Without `trainer6` every check is the v5 check.
"""
from __future__ import annotations

import json
import math

from a4_action_wire_v3 import canonical, digest, require

LOG = "gradient_norm_rescaled.jsonl"
LOG_PATH = "training/" + LOG
CURVE = "prefix/prefix_curve.json"
CURVE_PATH = "training/" + CURVE
FAILURE = "prefix/failure_record.json"
FAILURE_PATH = "training/" + FAILURE
PRODUCTS = ("checkpoint.pt", "provenance.json", "completion.json")
FAILURE_LOG_CAP = 44 << 20
CURVE_CAP = 1 << 20
FAILURE_RECORD_CAP = 16 << 20
HEADS = {"raw": "raw_waypoint", "output_only": "output_only_frozen_D"}
PHASES = ("setup", "flops_measurement", "training", "finalization", "worker_finalization", "parent_acceptance")
PHASES_V6 = PHASES + ("step0_evaluation",)
V6_KEYS = {"step0_V0_ADE", "diagnostic_variant", "attention", "failure_detail", "recording_errors"}
V6_ATTENTION = {"B": "standard", "L": "standard", "Q": "qk_rms"}
NONFINITE = ("NaN", "+inf", "-inf")  # how formal_prefix_artifacts_v3 writes a nonfinite float
RECORD_KEYS = {"status", "identity", "error", "phase", "last_completed_update", "scheduler_horizon", "losses",
               "validations", "rescaled_count", "rescaled_log", "ordinary_clip_count", "accounting",
               "training_seconds", "job_seconds", "worker_seconds", "unlogged_event"}
LOSS_KEYS = {"update", "loss", "learning_rate_used", "beta1_used"}
LOG_SCOPE = ("read training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, "
             "training/prefix/failure_record.json and training/provenance.json as optional raw evidence "
             "within the approved caps")
PROVENANCE_PATH = "training/provenance.json"
FAILURE_PROVENANCE_CAP = 44 << 20


def prefix_storage_bytes(output_bytes):
    """Same formula as formal_prefix_artifacts_v3.storage_cap (checked by the WSL test)."""
    return 2 * output_bytes + CURVE_CAP + FAILURE_RECORD_CAP


def storage_scope(output_bytes):
    return ("server prefix storage under training/prefix up to %d bytes (two best-so-far checkpoints, "
            "the curve and the failure record); the prefix checkpoints are never returned, the curve and "
            "failure record only as approved readback evidence" % prefix_storage_bytes(output_bytes))


def _finite_nonneg(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def _finite(value):
    return type(value) in (float, int) and math.isfinite(value)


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


def validate_curve(result, spec, stage):
    updates, validations = spec["updates"], result["validations"]
    require(result["actual_updates"] == updates and result["head"] == spec["head"] == HEADS[stage]
            and all(result[key] == spec[key] for key in ("q", "seed", "learning_rate"))
            and result["batch_size"] == 32 and result["precision"] == "fp32"
            and result.get("scheduler_horizon") == updates
            and type(result.get("ordinary_clip_count")) is int and result["ordinary_clip_count"] >= 0
            and [item["update"] for item in validations] == list(range(updates // 20, updates + 1, updates // 20))
            and all(_finite_nonneg(item["V0_ADE"]) for item in validations),
            stage + " V0 curve or training identity differs")
    best = min(validations, key=lambda item: item["V0_ADE"])  # first minimum = earliest
    require(best["update"] == result["best_update"] and best["V0_ADE"] == result["best_V0_ADE"],
            stage + " checkpoint does not match the registered V0 selection")


def expected_identity(attempt_id, spec, prereg_sha, codec):
    """The identity run v10/v11 writes. Its codec SHA is the codec actually loaded: the worker loads
    the codec only for an S6 head other than raw_waypoint, so raw records None even though its
    request carries the codec pin. Success and failure checks both use this one rule."""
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
AFTER_WORKER = {"worker_finalization", "parent_acceptance"}  # written by run v13, not by the trainer
LOG_REFERENCE_KEYS = {"name", "count", "complete_bytes", "bytes", "sha256", "events_match_log"}


def _accounting(value, updates, *, finished):
    """Trainer v5 accounting: measure_flops keys, plus the two keys _finish adds once training is done."""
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


def _record_v6_fields(record):
    phase = record["phase"]
    if phase in AFTER_WORKER:
        require(set(record) == RECORD_KEYS, "a run-written failure record has exactly the v5 keys")
        return
    require(set(record) == RECORD_KEYS | V6_KEYS, "a trainer v6 failure record has exactly the v6 keys")
    step0 = record["step0_V0_ADE"]
    require(record["diagnostic_variant"] in V6_ATTENTION
            and record["attention"] == V6_ATTENTION[record["diagnostic_variant"]]
            and isinstance(record["failure_detail"], dict) and isinstance(record["recording_errors"], list)
            and (step0 is None or _finite_nonneg(step0))
            # the trainer stores the step-0 ADE before recording it, so a failure while recording keeps it
            and (step0 is None or phase not in {"setup", "flops_measurement"}),
            "trainer v6 failure fields differ")


def _record(record, identity, updates, *, trainer6=False):
    interval = updates // 20
    require(isinstance(record, dict) and isinstance(record.get("phase"), str), "failure record shape differs")
    if trainer6:
        _record_v6_fields(record)
    require(isinstance(record, dict) and (trainer6 or set(record) == RECORD_KEYS)
            and record["status"] == "FAILED_RUN_PROGRESS" and record["identity"] == identity
            and isinstance(record["error"], str) and record["phase"] in (PHASES_V6 if trainer6 else PHASES)
            and record["scheduler_horizon"] == updates
            and type(record["last_completed_update"]) is int and 0 <= record["last_completed_update"] <= updates,
            "failure record identity or progress differs")
    last, phase = record["last_completed_update"], record["phase"]
    _losses(record["losses"], last)
    validations = record["validations"]
    count = last // interval
    require(isinstance(validations, list)
            and all(isinstance(row, dict) and set(row) == {"update", "V0_ADE"} for row in validations)
            and [row["update"] for row in validations] == list(range(interval, interval * len(validations) + 1,
                                                                     interval))
            and (len(validations) == count
                 or (phase == "training" and last % interval == 0 and len(validations) == count - 1))
            and all(_finite_nonneg(row["V0_ADE"]) for row in validations[:-1])
            # a nonfinite evaluation stops training at the update it evaluated
            and all(_finite_nonneg(row["V0_ADE"])
                    or (phase == "training" and row["V0_ADE"] in NONFINITE and row["update"] == last)
                    for row in validations[-1:]),
            "failure record validation progress differs")
    require((phase not in {"setup", "flops_measurement", "step0_evaluation"} or (last == 0 and not validations))
            and (phase not in DONE_PHASES or (last == updates and count == 20 and len(validations) == 20)),
            "failure record phase does not match its progress")
    # The log reference describes the whole file: complete_bytes were written and fsynced as `count`
    # events; any tail is the in-flight event whose write or fsync failed (a part of its line, or the
    # whole line when only the fsync failed). `unlogged_event` is the one event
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
    # availability by phase: accounting exists once FLOPs are measured; timing once training starts;
    # job_seconds is the trainer's own clock (None when the worker or parent writes the record)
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
    return record


def _sha(value):
    return isinstance(value, str) and len(value) == 64 and all(char in "0123456789abcdef" for char in value)


def _provenance(raw, spec, prereg_sha, attempt_id, codec, stage):
    """The finished worker's provenance (published atomically and last by run v14), checked with the
    same depth as a success: identity, V0 curve and earliest-minimum selection, loss history, rescale
    events reconstructed from its own event list and bound to its log pin, counters, finished
    accounting, and complete curve/checkpoint pins."""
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
                            provenance_raw=None, *, trainer6=False):
    """Optional failure evidence: the committed curve, the failure record, the rescale log and the
    finished worker's provenance, each when returned. Returns a summary; never establishes a product.

    Every piece is checked alone and against every other returned piece. Pieces also make claims about
    pieces that were not returned (the record and the provenance both describe the log; the curve claims
    how many events precede its last validation); those claims are compared with the best available
    event list (the returned log, else the provenance's own events) and with each other. Legitimate
    in-flight states (one uncommitted validation during training; one unlogged event, possibly partly
    or wholly written but not fsynced) are accepted; any other disagreement makes the whole set invalid,
    because it is then unknown which piece is right. An empty log file and an absent one carry the
    same claim (no bytes)."""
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
        record = _record(json.loads(failure_raw), identity, updates, trainer6=trainer6)
        if curve is not None:
            boundary, last = curve["validations"][-1]["update"], record["last_completed_update"]
            lag = len(record["validations"]) - len(curve["validations"])
            rescaled = record["rescaled_count"] - curve["rescaled_count"]
            ordinary = record["ordinary_clip_count"] - curve["ordinary_clip_count"]
            require(curve["validations"] == record["validations"][:len(curve["validations"])] and lag in (0, 1)
                    # only the validation whose own commit failed can be missing, and only during training
                    and (lag == 0 or (record["phase"] == "training" and record["validations"][-1]["update"] == last))
                    # after the curve's last validation at most min(H, last + 1) - boundary updates were attempted,
                    # each counted as rescaled or ordinarily clipped at most once
                    and rescaled >= 0 and ordinary >= 0 and rescaled + ordinary <= min(updates, last + 1) - boundary,
                    "prefix curve and failure record progress differ")
        summary["failure_record"] = {"sha256": digest(failure_raw), "phase": record["phase"],
                                     "last_completed_update": record["last_completed_update"],
                                     "validations": len(record["validations"]),
                                     "rescaled_count": record["rescaled_count"],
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
                    # both describe the same log, whether or not the log itself was returned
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
