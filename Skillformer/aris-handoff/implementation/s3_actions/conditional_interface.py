"""Fit a/b/s/u and V/R on calibration role A only."""

from __future__ import annotations

from collections import defaultdict
import json
from typing import Any, Callable, Mapping, Sequence

import numpy as np


class ActionError(ValueError):
    """Fail-closed S3 action fitting error."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ActionError(message)


def _array(value: Any, name: str, ndim: int) -> np.ndarray:
    result = np.asarray(value)
    _require(result.ndim == ndim and result.dtype.kind in "fiu", f"{name} has invalid shape or dtype")
    result = np.asarray(result, dtype=np.float64)
    _require(np.isfinite(result).all(), f"{name} contains NaN or Inf")
    return result


def geometric_median_2d(
    points: Any, *, tolerance: float = 1e-9, max_iter: int = 1000
) -> dict[str, Any]:
    """Compute one two-dimensional geometric median with explicit status."""
    values = _array(points, "points", 2)
    _require(values.shape[1] == 2 and len(values) > 0, "points must be nonempty [N,2]")
    _require(isinstance(tolerance, (int, float)) and np.isfinite(tolerance) and tolerance > 0, "invalid geometric-median tolerance")
    _require(isinstance(max_iter, int) and not isinstance(max_iter, bool) and max_iter > 0, "invalid geometric-median max_iter")
    unique = np.unique(values, axis=0)
    if len(unique) == 1:
        return {"point": unique[0], "status": "converged_repeated", "iterations": 0, "nonunique": False}
    centered = values - values.mean(axis=0)
    if np.linalg.matrix_rank(centered, tol=tolerance) <= 1:
        _, _, vh = np.linalg.svd(centered, full_matrices=False)
        direction = vh[0]
        projections = np.sort(values @ direction)
        lower = projections[(len(values) - 1) // 2]
        upper = projections[len(values) // 2]
        midpoint_projection = (lower + upper) / 2.0
        orthogonal = values.mean(axis=0) - (values.mean(axis=0) @ direction) * direction
        point = orthogonal + midpoint_projection * direction
        return {
            "point": point,
            "status": "converged_nonunique_segment" if upper - lower > tolerance else "converged_collinear",
            "iterations": 0,
            "nonunique": bool(upper - lower > tolerance),
        }
    current = np.median(values, axis=0)
    for iteration in range(1, max_iter + 1):
        distances = np.linalg.norm(values - current, axis=1)
        coincident = distances <= tolerance
        nonzero = ~coincident
        if coincident.any():
            residual = np.sum((values[nonzero] - current) / distances[nonzero, None], axis=0)
            residual_norm = np.linalg.norm(residual)
            multiplicity = int(coincident.sum())
            if residual_norm <= multiplicity + tolerance:
                return {"point": current, "status": "converged_at_sample", "iterations": iteration, "nonunique": False}
            weights = 1.0 / distances[nonzero]
            weiszfeld = np.sum(values[nonzero] * weights[:, None], axis=0) / weights.sum()
            ratio = multiplicity / residual_norm
            updated = (1.0 - ratio) * weiszfeld + ratio * current
        else:
            weights = 1.0 / distances
            updated = np.sum(values * weights[:, None], axis=0) / weights.sum()
        if np.linalg.norm(updated - current) <= tolerance:
            final_distances = np.linalg.norm(values - updated, axis=1)
            if np.all(final_distances > tolerance):
                subgradient = np.sum((updated - values) / final_distances[:, None], axis=0)
                if np.linalg.norm(subgradient) <= max(tolerance, 1e-8):
                    return {"point": updated, "status": "converged", "iterations": iteration, "nonunique": False}
        current = updated
    return {"point": current, "status": "not_converged", "iterations": max_iter, "nonunique": False}


def fit_cell_actions(
    *,
    role: str,
    trajectories_y: Any,
    reconstructions: Any,
    posterior_means: Any,
    cell_ids: Sequence[str],
    source_record_ids: Sequence[str | int],
    decode_latents: Callable[[np.ndarray], Any],
    n_min: int,
    geometric_median_tolerance: float = 1e-9,
    geometric_median_max_iter: int = 1000,
) -> dict[str, Any]:
    """Fit unrestricted calibration actions without p/v projection.

    ``role`` must be exactly ``A``.  The decoder is used only for the sham
    action s = D(mean posterior).  It receives one [latent_dim] vector at a
    time and must return [H,2].
    """
    _require(role == "A", "S3 actions may be fitted on role A only")
    y = _array(trajectories_y, "trajectories_y", 3)
    reconstruction = _array(reconstructions, "reconstructions", 3)
    posterior = _array(posterior_means, "posterior_means", 2)
    _require(y.shape == reconstruction.shape, "Y and reconstruction shapes differ")
    _require(y.shape[2] == 2 and y.shape[1] > 0, "trajectories must be [N,H,2]")
    _require(len(y) == len(posterior) == len(cell_ids) == len(source_record_ids), "record counts differ")
    _require(isinstance(n_min, int) and not isinstance(n_min, bool) and n_min > 0, "n_min must be positive")
    _require(len(y) > 0, "calibration role A is empty")
    _require(
        all(isinstance(value, (str, int)) and not isinstance(value, bool) for value in source_record_ids),
        "source identities must be scalar strings or integers",
    )
    _require(len(set(source_record_ids)) == len(source_record_ids), "source record identities must be unique")

    grouped: dict[str, list[int]] = defaultdict(list)
    for index, cell_id in enumerate(cell_ids):
        _require(isinstance(cell_id, str) and cell_id, "cell_id must be nonempty text")
        grouped[cell_id].append(index)
    cells = {}
    excluded_cells = {}
    blockers = []
    horizon = y.shape[1]
    for cell_id in sorted(grouped):
        indices = np.asarray(grouped[cell_id], dtype=np.int64)
        n_c = len(indices)
        if n_c < n_min:
            blockers.append(f"{cell_id} occupancy {n_c} below n_min {n_min}")
            excluded_cells[cell_id] = {
                "status": "EXCLUDED_LOW_OCCUPANCY",
                "n_c": n_c,
                "source_record_ids": [source_record_ids[int(index)] for index in indices],
            }
            continue
        cell_y = y[indices]
        cell_reconstruction = reconstruction[indices]
        cell_posterior = posterior[indices]
        action_a = cell_y.mean(axis=0)
        action_b = cell_reconstruction.mean(axis=0)
        posterior_mean = cell_posterior.mean(axis=0)
        action_s = _array(decode_latents(posterior_mean.copy()), "decoded latent mean", 2)
        _require(action_s.shape == (horizon, 2), "decoder returned wrong trajectory shape")
        medians = [
            geometric_median_2d(
                cell_y[:, time_index, :],
                tolerance=geometric_median_tolerance,
                max_iter=geometric_median_max_iter,
            )
            for time_index in range(horizon)
        ]
        action_u = np.stack([item["point"] for item in medians])
        median_failures = [index for index, item in enumerate(medians) if item["status"] == "not_converged"]
        if median_failures:
            blockers.append(f"{cell_id} geometric median did not converge at {median_failures}")
        variance = float(np.mean(np.sum((cell_y - action_a) ** 2, axis=(1, 2)) / horizon))
        reconstruction_error = float(
            np.mean(np.sum((cell_reconstruction - cell_y) ** 2, axis=(1, 2)) / horizon)
        )
        cells[cell_id] = {
            "n_c": n_c,
            "a": action_a,
            "b": action_b,
            "s": action_s,
            "u": action_u,
            "b_minus_a": action_b - action_a,
            "V_m2": variance,
            "R_m2": reconstruction_error,
            "posterior_means": cell_posterior.copy(),
            "posterior_mean": posterior_mean,
            "source_record_ids": [source_record_ids[int(index)] for index in indices],
            "geometric_median": {
                "statuses": [item["status"] for item in medians],
                "iterations": [item["iterations"] for item in medians],
                "nonunique_steps": [index for index, item in enumerate(medians) if item["nonunique"]],
            },
        }
    return {
        "schema": "skillformer_s3_cell_actions_engineering_v1",
        "role": "A",
        "status": "ENGINEERING_READY" if not blockers else "PRECONDITION_BLOCKED",
        "formal_ready": False,
        "formal_blockers": ["authenticated formal A and frozen codec provenance are not supplied to this API"],
        "blockers": blockers,
        "unit_actions": "meters",
        "unit_V_R": "meters_squared",
        "horizon_steps": horizon,
        "n_min": n_min,
        "cells": cells,
        "excluded_cells": excluded_cells,
    }


def to_jsonable_actions(result: Mapping[str, Any]) -> dict[str, Any]:
    """Convert an in-memory S3 result into strict JSON-compatible values."""
    def convert(value: Any):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        if isinstance(value, Mapping):
            return {str(key): convert(item) for key, item in value.items()}
        if isinstance(value, (list, tuple)):
            return [convert(item) for item in value]
        return value

    converted = convert(result)
    json.dumps(converted, allow_nan=False, sort_keys=True)
    return converted
