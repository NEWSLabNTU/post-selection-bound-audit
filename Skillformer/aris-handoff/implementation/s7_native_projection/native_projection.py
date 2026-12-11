"""Native raw-output projection and freeze-before-target scoring.

Prediction and projection artifacts are built without any target argument.
Their canonical digest is computed at freeze time, and scoring refuses to read
targets unless the artifact still matches the digest the caller recorded.
Formal B use stays locked until a validated G1 freeze record exists.
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from typing import Any, Callable, Mapping, Sequence

import numpy as np

from s4_projection.decoder_projection import (
    ProjectionError,
    build_native_start_pool,
    project_trajectory,
    to_jsonable_projection,
)
from s5_cell_scoring.cell_scoring import trajectory_errors, projection_arm_status


Q_LEVELS = ("full", "ego_map", "ego_only")
HEADS = ("joint_original", "output_only_frozen_D", "raw_waypoint")
RUN_IDENTITY_FIELDS = frozenset({"run_id", "q", "head", "seed", "codec_id", "trial", "scene_encoder_sha256"})
PREDICTION_FIELDS = frozenset({"record_id", "parent_log_id", "prediction"})
NATIVE_METHODS = frozenset({"adam", "lbfgs"})
ENGINEERING_SCORING_ROLES = frozenset({"SYNTHETIC", "V0"})
NO_PHYSICAL_CODEC = "NO_PHYSICAL_CODEC"
METRICS = ("ade", "fde", "sq")
# ``projected_minus_raw`` = metric(projected) - metric(raw); negative means the
# fixed-decoder projection has lower error than the raw prediction.
SIGN_CONVENTION = "projected_minus_raw = metric(D-projection) - metric(raw); negative means projection has lower error"


class NativeProjectionError(ValueError):
    """Fail-closed S7 error."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise NativeProjectionError(message)


def _locked_formal(mode: str) -> None:
    _require(mode in {"engineering", "formal"}, "mode must be engineering or formal")
    _require(mode != "formal", "formal S7 on B is locked: no validated G1 freeze record and formal_test_unlock is false")


def canonical_digest(payload: Mapping[str, Any]) -> str:
    text = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _jsonable(value: Any):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, Mapping):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    return value


def _validate_run_identity(run_identity: Mapping[str, Any]) -> dict[str, Any]:
    _require(isinstance(run_identity, Mapping), "run_identity must be a mapping")
    _require(set(run_identity) == RUN_IDENTITY_FIELDS, f"run_identity fields must be exactly {sorted(RUN_IDENTITY_FIELDS)}")
    _require(run_identity["q"] in Q_LEVELS, "unknown q")
    _require(run_identity["head"] in HEADS, "unknown head")
    seed = run_identity["seed"]
    _require(isinstance(seed, int) and not isinstance(seed, bool) and seed >= 0, "seed must be a nonnegative integer")
    for key in ("run_id", "codec_id", "trial", "scene_encoder_sha256"):
        _require(isinstance(run_identity[key], str) and run_identity[key], f"{key} must be nonempty text")
    return dict(run_identity)


def _validate_records(records: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    _require(len(records) > 0, "at least one prediction record is required")
    seen = set()
    rows = []
    horizon = None
    for index, record in enumerate(records):
        _require(isinstance(record, Mapping), f"record {index} must be a mapping")
        unknown = sorted(set(record) - PREDICTION_FIELDS)
        _require(not unknown, f"record {index} has unapproved fields (targets are read only after freeze): {unknown}")
        _require(set(record) == PREDICTION_FIELDS, f"record {index} is missing required fields")
        record_id = record["record_id"]
        _require(isinstance(record_id, (str, int)) and not isinstance(record_id, bool), "record_id must be text or integer")
        _require(record_id not in seen, f"duplicate prediction record {record_id}")
        seen.add(record_id)
        _require(isinstance(record["parent_log_id"], str) and record["parent_log_id"], "parent_log_id must be nonempty text")
        prediction = np.asarray(record["prediction"])
        _require(prediction.ndim == 2 and prediction.shape[1] == 2 and len(prediction) > 0, f"record {index} prediction must be [H,2]")
        _require(prediction.dtype.kind in "fiu", f"record {index} prediction has invalid dtype")
        horizon = horizon if horizon is not None else prediction.shape[0]
        _require(prediction.shape[0] == horizon, "all predictions must share one horizon")
        prediction = np.asarray(prediction, dtype=np.float64)
        rows.append({
            "record_id": record_id,
            "parent_log_id": record["parent_log_id"],
            "prediction": prediction if np.isfinite(prediction).all() else None,
        })
    return rows


def _seal(artifact: dict[str, Any]) -> dict[str, Any]:
    body = _jsonable(artifact)
    body["frozen_digest"] = canonical_digest(body)
    return body


def _verify_seal(artifact: Mapping[str, Any], expected_digest: str, schema: str) -> None:
    _require(artifact.get("schema") == schema, f"artifact schema must be {schema}")
    _require(isinstance(expected_digest, str) and len(expected_digest) == 64, "expected digest must be recorded before scoring")
    body = {key: value for key, value in artifact.items() if key != "frozen_digest"}
    actual = canonical_digest(body)
    _require(actual == artifact.get("frozen_digest") == expected_digest, "artifact changed after freeze or digest was not recorded")
    _require(artifact.get("target_read") is False, "artifact claims targets were read before freeze")


def freeze_prediction_set(
    *, mode: str, run_identity: Mapping[str, Any], records: Sequence[Mapping[str, Any]]
) -> dict[str, Any]:
    """Freeze one head's predictions before any target is supplied."""
    _locked_formal(mode)
    identity = _validate_run_identity(run_identity)
    rows = _validate_records(records)
    finite = [row["prediction"] for row in rows if row["prediction"] is not None]
    return _seal({
        "schema": "skillformer_s7_frozen_prediction_set_v1",
        "mode": mode,
        "run_identity": identity,
        "horizon_steps": len(finite[0]) if finite else None,
        "target_read": False,
        "records": [
            {**row, "status": "valid" if row["prediction"] is not None else "prediction_nonfinite"}
            for row in rows
        ],
    })


def _validate_solver(
    *, method, learning_rate, max_iter, objective_tolerance, gradient_tolerance,
    gaussian_count, gaussian_seed, gaussian_mean, gaussian_std, dedup_tolerance,
) -> None:
    def integer(value, minimum):
        return isinstance(value, int) and not isinstance(value, bool) and value >= minimum

    def real(value):
        return isinstance(value, (int, float)) and not isinstance(value, bool) and np.isfinite(value)

    _require(method in NATIVE_METHODS, "unsupported optimization method")
    _require(real(learning_rate) and learning_rate > 0, "learning_rate must be finite and positive")
    _require(integer(max_iter, 1), "max_iter must be a positive integer")
    _require(real(objective_tolerance) and objective_tolerance >= 0, "objective_tolerance must be finite and nonnegative")
    _require(real(gradient_tolerance) and gradient_tolerance >= 0, "gradient_tolerance must be finite and nonnegative")
    _require(integer(gaussian_count, 0), "gaussian_count must be a nonnegative integer")
    _require(integer(gaussian_seed, 0), "gaussian_seed must be a nonnegative integer")
    _require(real(gaussian_mean), "gaussian_mean must be finite")
    _require(real(gaussian_std) and gaussian_std > 0, "gaussian_std must be finite and positive")
    _require(real(dedup_tolerance) and dedup_tolerance >= 0, "dedup_tolerance must be finite and nonnegative")


def run_native_projection(
    *,
    mode: str,
    run_identity: Mapping[str, Any],
    projection_codec_id: str,
    records: Sequence[Mapping[str, Any]],
    decoder: Any,
    encode_raw_prediction: Callable[[np.ndarray], Any],
    global_posterior_mean: Any,
    gaussian_count: int,
    gaussian_seed: int,
    gaussian_mean: float,
    gaussian_std: float,
    dedup_tolerance: float,
    method: str,
    learning_rate: float,
    max_iter: int,
    objective_tolerance: float,
    gradient_tolerance: float,
) -> dict[str, Any]:
    """Project every raw prediction of one raw run onto one codec's fixed decoder range.

    Starts are exactly mu(raw), the A global posterior mean, and the same R
    fixed Gaussian starts for every record.  No target is accepted here.  All
    solver and Gaussian controls are required: they are unregistered
    preregistration items, so no default may stand in for them.
    """
    _locked_formal(mode)
    identity = _validate_run_identity(run_identity)
    _require(identity["head"] == "raw_waypoint", "native projection consumes raw_waypoint predictions only")
    _require(identity["codec_id"] == NO_PHYSICAL_CODEC, "a raw_waypoint run has no physical codec")
    _require(
        isinstance(projection_codec_id, str) and projection_codec_id and projection_codec_id != NO_PHYSICAL_CODEC,
        "projection_codec_id must name the physical codec whose decoder is used",
    )
    _validate_solver(
        method=method, learning_rate=learning_rate, max_iter=max_iter, objective_tolerance=objective_tolerance,
        gradient_tolerance=gradient_tolerance, gaussian_count=gaussian_count, gaussian_seed=gaussian_seed,
        gaussian_mean=gaussian_mean, gaussian_std=gaussian_std, dedup_tolerance=dedup_tolerance,
    )
    posterior_mean = np.asarray(global_posterior_mean, dtype=np.float64)
    _require(posterior_mean.ndim == 1 and np.isfinite(posterior_mean).all(), "global posterior mean must be a finite vector")
    rows = _validate_records(records)
    entries = []
    for row in rows:
        entry = {"record_id": row["record_id"], "parent_log_id": row["parent_log_id"], "raw_prediction": row["prediction"]}
        if row["prediction"] is None:
            entries.append({**entry, "status": "raw_prediction_nonfinite", "projected_trajectory": None, "projection": None})
            continue
        try:
            pool = build_native_start_pool(
                raw_prediction=row["prediction"],
                encode_raw_prediction=encode_raw_prediction,
                global_posterior_mean=posterior_mean,
                gaussian_count=gaussian_count,
                gaussian_seed=gaussian_seed,
                gaussian_mean=gaussian_mean,
                gaussian_std=gaussian_std,
                dedup_tolerance=dedup_tolerance,
            )
            result = project_trajectory(
                decoder,
                target=row["prediction"],
                start_pool=pool,
                objective="squared_frobenius_over_h",
                method=method,
                learning_rate=learning_rate,
                max_iter=max_iter,
                objective_tolerance=objective_tolerance,
                gradient_tolerance=gradient_tolerance,
                role="engineering",
                target_kind="raw_prediction",
            )
        except ProjectionError as exc:
            if "decoder parameters changed" in str(exc):
                raise
            entries.append({**entry, "status": "projection_failed", "error": str(exc), "projected_trajectory": None, "projection": None})
            continue
        status = projection_arm_status(result)
        entries.append({
            **entry,
            "status": status,
            "projected_trajectory": result["best_trajectory"],
            "best_latent": result["best_latent"],
            "best_objective": result["best_objective"],
            "requested_start_count": result["requested_start_count"],
            "unique_start_count": result["unique_start_count"],
            "decoder_parameters_unchanged": result["decoder_parameters_unchanged"],
            "projection": to_jsonable_projection(result),
        })
    return _seal({
        "schema": "skillformer_s7_native_projection_v1",
        "mode": mode,
        "run_identity": identity,
        "projection_codec_id": projection_codec_id,
        "solver": {
            "objective": "squared_frobenius_over_h",
            "method": method,
            "learning_rate": learning_rate,
            "max_iter": max_iter,
            "objective_tolerance": objective_tolerance,
            "gradient_tolerance": gradient_tolerance,
            "gaussian_count_R": gaussian_count,
            "gaussian_seed": gaussian_seed,
            "gaussian_mean": gaussian_mean,
            "gaussian_std": gaussian_std,
            "dedup_tolerance": dedup_tolerance,
            "start_pool": "mu(raw) + global_A_posterior_mean + R fixed Gaussian",
            "latent_box_used": False,
        },
        "global_posterior_mean": posterior_mean,
        "target_read": False,
        "status_counts": dict(sorted(Counter(entry["status"] for entry in entries).items())),
        "records": entries,
    })


def _targets(targets: Mapping[Any, Any]) -> dict[Any, np.ndarray | None]:
    _require(isinstance(targets, Mapping), "targets must be a mapping from record_id to [H,2]")
    parsed = {}
    for record_id, value in targets.items():
        array = np.asarray(value)
        valid = array.ndim == 2 and array.shape[1:] == (2,) and array.dtype.kind in "fiu" and np.isfinite(array).all()
        parsed[record_id] = np.asarray(array, dtype=np.float64) if valid else None
    return parsed


def _mean(rows: Sequence[Mapping[str, Any]], key: str, metric: str) -> float | None:
    return float(np.mean([row[key][metric] for row in rows])) if rows else None


def _scoring_role(scoring_role: str) -> str:
    _require(scoring_role in ENGINEERING_SCORING_ROLES, "engineering scoring accepts SYNTHETIC or labelled V0 targets only; B is locked")
    return scoring_role


def score_frozen_prediction_set(
    *, artifact: Mapping[str, Any], targets: Mapping[Any, Any], expected_digest: str, scoring_role: str
) -> dict[str, Any]:
    """Score a frozen head prediction set; record-weighted over valid records."""
    role = _scoring_role(scoring_role)
    _verify_seal(artifact, expected_digest, "skillformer_s7_frozen_prediction_set_v1")
    parsed = _targets(targets)
    rows = []
    for record in artifact["records"]:
        row = {"record_id": record["record_id"], "parent_log_id": record["parent_log_id"]}
        target = parsed.get(record["record_id"])
        if record["status"] != "valid":
            row["status"] = record["status"]
        elif record["record_id"] not in parsed:
            row["status"] = "missing_target"
        elif target is None or len(target) != len(record["prediction"]):
            row["status"] = "invalid_target"
        else:
            row["status"] = "scored"
            row["metrics"] = trajectory_errors(record["prediction"], target)
        rows.append(row)
    scored = [row for row in rows if row["status"] == "scored"]
    known = {record["record_id"] for record in artifact["records"]}
    return {
        "schema": "skillformer_s7_head_prediction_scores_v1",
        "mode": artifact["mode"],
        "scoring_role": role,
        "run_identity": artifact["run_identity"],
        "frozen_digest": artifact["frozen_digest"],
        "scored_after_freeze": True,
        "formal_evidence": False,
        "estimator": "record_weighted_mean",
        "coverage": {
            "input_records": len(rows),
            "scored_records": len(scored),
            "by_status": dict(sorted(Counter(row["status"] for row in rows).items())),
            "targets_without_prediction": sum(1 for record_id in parsed if record_id not in known),
        },
        "summary": {metric: _mean(scored, "metrics", metric) for metric in METRICS},
        "per_record": rows,
    }


def score_native_pairs(
    *, artifact: Mapping[str, Any], targets: Mapping[Any, Any], expected_digest: str, scoring_role: str
) -> dict[str, Any]:
    """Score raw and projected outputs of one frozen native artifact.

    Raw-only results cover every record with a finite raw prediction; the
    paired comparison uses records whose projection is ``valid``.  The paired
    subset never replaces the raw-only population result.
    """
    role = _scoring_role(scoring_role)
    _verify_seal(artifact, expected_digest, "skillformer_s7_native_projection_v1")
    parsed = _targets(targets)
    rows = []
    for record in artifact["records"]:
        row = {"record_id": record["record_id"], "parent_log_id": record["parent_log_id"], "projection_status": record["status"]}
        target = parsed.get(record["record_id"])
        if record["record_id"] not in parsed:
            row["status"] = "missing_target"
        elif record["raw_prediction"] is None:
            row["status"] = "raw_prediction_nonfinite"
        elif target is None or len(target) != len(record["raw_prediction"]):
            row["status"] = "invalid_target"
        else:
            row["raw_metrics"] = trajectory_errors(record["raw_prediction"], target)
            if record["status"] == "valid":
                row["status"] = "paired"
                row["projected_metrics"] = trajectory_errors(record["projected_trajectory"], target)
                row["projected_minus_raw"] = {
                    metric: row["projected_metrics"][metric] - row["raw_metrics"][metric] for metric in METRICS
                }
            else:
                row["status"] = "raw_only_projection_" + record["status"]
        rows.append(row)
    raw_rows = [row for row in rows if "raw_metrics" in row]
    paired = [row for row in rows if row["status"] == "paired"]
    known = {record["record_id"] for record in artifact["records"]}
    return {
        "schema": "skillformer_s7_native_pair_scores_v1",
        "mode": artifact["mode"],
        "scoring_role": role,
        "run_identity": artifact["run_identity"],
        "projection_codec_id": artifact["projection_codec_id"],
        "frozen_digest": artifact["frozen_digest"],
        "scored_after_freeze": True,
        "formal_evidence": False,
        "sign_convention": SIGN_CONVENTION,
        "estimator": "record_weighted_mean",
        "coverage": {
            "input_records": len(rows),
            "raw_scored_records": len(raw_rows),
            "paired_records": len(paired),
            "by_status": dict(sorted(Counter(row["status"] for row in rows).items())),
            "projection_status_counts": dict(artifact["status_counts"]),
            "targets_without_prediction": sum(1 for record_id in parsed if record_id not in known),
        },
        "raw_all": {metric: _mean(raw_rows, "raw_metrics", metric) for metric in METRICS},
        "paired": {
            "raw": {metric: _mean(paired, "raw_metrics", metric) for metric in METRICS},
            "projected": {metric: _mean(paired, "projected_metrics", metric) for metric in METRICS},
            "projected_minus_raw": {metric: _mean(paired, "projected_minus_raw", metric) for metric in METRICS},
        },
        "per_record": rows,
    }
