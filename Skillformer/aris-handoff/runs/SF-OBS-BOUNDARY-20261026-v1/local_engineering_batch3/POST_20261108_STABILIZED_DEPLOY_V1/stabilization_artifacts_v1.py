"""Checks for trainer v5 products: rescale log, V0 curve, and the Option A prefix.

Replaces raw_rerun_artifacts_v1 / output_only_artifacts_v1 for the stabilized chain. The head is
taken from the approved spec (raw_waypoint or output_only_frozen_D). Success products are
checkpoint.pt, provenance.json, completion.json, plus the rescale log when events exist and the
prefix curve. On failure, readback may return the rescale log, the prefix curve and the failure
record as optional raw evidence; the prefix checkpoint stays on the server (its SHA is in the curve).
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
LOG_SCOPE = ("read training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json and "
             "training/prefix/failure_record.json as optional raw evidence within the approved caps")


def _finite_nonneg(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def validate_events(raw, updates):
    require(raw and raw.endswith(b"\n"), "rescale log is incomplete")
    events, last = [], 0
    for line in raw.splitlines(keepends=True):
        event = json.loads(line)
        require(set(event) == {"update", "total_gradient_norm_fp32", "total_gradient_norm_fp64",
                               "clip_coefficient", "top_parameter_norms"}
                and line == canonical(event) and type(event["update"]) is int
                and last < event["update"] <= updates and event["total_gradient_norm_fp32"] == "+inf"
                and _finite_nonneg(event["total_gradient_norm_fp64"]) and event["total_gradient_norm_fp64"] > 0
                and type(event["clip_coefficient"]) in (float, int) and 0 < event["clip_coefficient"] <= 1,
                "rescale event differs")
        norms = event["top_parameter_norms"]
        require(isinstance(norms, list) and 1 <= len(norms) <= 10
                and all(set(item) == {"parameter", "norm"} and isinstance(item["parameter"], str)
                        and item["parameter"] and _finite_nonneg(item["norm"]) for item in norms)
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
    """The identity run v10 writes. Its codec SHA is the codec actually loaded: run v10 loads the
    codec only for an S6 head other than raw_waypoint, so raw records None even though its request
    carries the codec pin. Success and failure checks both use this one rule."""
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
            and all(_finite_nonneg(item["V0_ADE"]) for item in curve["validations"]),
            "prefix cadence differs")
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
            and curve["best_V0_ADE"] == result["best_V0_ADE"], "prefix curve differs from the result")
    require(curve["checkpoint"]["sha256"] == checkpoint_sha == provenance["checkpoint_sha256"]
            and pin["checkpoint"] == dict(curve["checkpoint"], name="prefix/" + curve["checkpoint"]["name"]),
            "prefix checkpoint differs from the final product")
    return curve


def validate_prefix_failure(curve_raw, failure_raw, spec, prereg_sha, attempt_id, codec):
    """Optional failure evidence. Returns a summary; never establishes a training product.

    The committed curve may lag the failure record by at most the validation whose commit was
    interrupted, so the curve's validations must be a prefix of the record's."""
    summary = {"prefix_curve": None, "failure_record": None}
    identity = expected_identity(attempt_id, spec, prereg_sha, codec)
    curve = None
    if curve_raw is not None:
        curve = json.loads(curve_raw)
        _curve_shape(curve, identity)
        summary["prefix_curve"] = {"sha256": digest(curve_raw), "validations": len(curve["validations"]),
                                   "best_update": curve["best_update"],
                                   "checkpoint_sha256_on_server": curve["checkpoint"]["sha256"]}
    if failure_raw is not None:
        record = json.loads(failure_raw)
        updates, interval = spec["updates"], spec["updates"] // 20
        require(isinstance(record, dict) and record.get("status") == "FAILED_RUN_PROGRESS"
                and record.get("identity") == identity
                and record.get("phase") in {"setup", "flops_measurement", "training", "finalization"}
                and record.get("scheduler_horizon") == updates
                and type(record.get("last_completed_update")) is int
                and 0 <= record["last_completed_update"] <= updates
                and isinstance(record.get("losses"), list)
                and [row["update"] for row in record["losses"]]
                == list(range(1, record["last_completed_update"] + 1))
                and isinstance(record.get("validations"), list)
                and [row["update"] for row in record["validations"]]
                == list(range(interval, interval * len(record["validations"]) + 1, interval))
                and all(row["update"] <= record["last_completed_update"] for row in record["validations"])
                and isinstance(record.get("rescaled_steps"), list)
                and record.get("rescaled_count") == len(record["rescaled_steps"])
                and isinstance(record.get("error"), str),
                "failure record differs")
        if curve is not None:
            require(curve["validations"] == record["validations"][:len(curve["validations"])]
                    and len(record["validations"]) - len(curve["validations"]) in (0, 1),
                    "prefix curve is not a prefix of the failure record")
        summary["failure_record"] = {"sha256": digest(failure_raw), "phase": record["phase"],
                                     "last_completed_update": record["last_completed_update"],
                                     "validations": len(record["validations"]),
                                     "rescaled_count": record["rescaled_count"]}
    return summary
