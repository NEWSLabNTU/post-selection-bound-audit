"""S2 observation erasure and nested input-only grouping.

No function in this module accepts labels, futures, tokens, or record identity.
The caller must provide numeric observation arrays and explicit validity masks.
Formal K/n_min selection remains preregistration-blocked; the grouping code is
therefore an engineering implementation until authenticated D0 inputs and a
frozen configuration are supplied.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from typing import Any, Iterable, Mapping, Sequence

import numpy as np


Q_LEVELS = ("full", "ego_map", "ego_only")
NEIGHBOR_IDENTITY_COLUMN = 4


class ObservationError(ValueError):
    """Fail-closed observation protocol error."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ObservationError(message)


def _finite_float_array(value: Any, name: str, ndim: int) -> np.ndarray:
    array = np.asarray(value)
    _require(array.ndim == ndim, f"{name} must have {ndim} dimensions")
    _require(array.dtype.kind in "fiu", f"{name} must be numeric")
    if array.dtype.kind in "iu":
        array = np.asarray(array, dtype=np.float32)
    elif array.dtype not in (np.dtype("float32"), np.dtype("float64")):
        array = np.asarray(array, dtype=np.float32)
    _require(np.isfinite(array).all(), f"{name} contains NaN or Inf")
    return array


def _bool_array(value: Any, name: str, shape: tuple[int, ...]) -> np.ndarray:
    array = np.asarray(value)
    _require(array.dtype == np.bool_, f"{name} must be boolean")
    _require(array.shape == shape, f"{name} shape mismatch: expected {shape}, got {array.shape}")
    return array.copy()


def _digest_arrays(payload: Mapping[str, np.ndarray | str]) -> str:
    digest = hashlib.sha256()
    for key in sorted(payload):
        digest.update(key.encode("utf-8"))
        value = payload[key]
        if isinstance(value, str):
            digest.update(value.encode("utf-8"))
        else:
            contiguous = np.ascontiguousarray(value)
            digest.update(str(contiguous.shape).encode("ascii"))
            digest.update(str(contiguous.dtype).encode("ascii"))
            digest.update(contiguous.tobytes())
    return digest.hexdigest()


def erase_channels(
    agents: Any,
    matrix: Any,
    *,
    q: str,
    agent_valid_mask: Any,
    map_valid_mask: Any,
) -> dict[str, Any]:
    """Apply one frozen visibility level while closing the matching masks.

    ``agents`` is [agent,time,feature], with ego at row zero. ``matrix`` is
    [map_element,point,feature]. Validity masks use True for present input;
    returned attention masks use True for hidden/padded positions.
    """
    _require(q in Q_LEVELS, f"unknown observation level: {q}")
    agent_array = _finite_float_array(agents, "agents", 3)
    map_array = _finite_float_array(matrix, "matrix", 3)
    _require(agent_array.shape[0] >= 1, "agents must contain ego row zero")
    _require(agent_array.shape[2] == 9, "agents must use the frozen 9-feature schema")
    _require(map_array.shape[2] == 32, "matrix must use the frozen 32-feature schema")
    agent_valid = _bool_array(agent_valid_mask, "agent_valid_mask", agent_array.shape[:2])
    map_valid = _bool_array(map_valid_mask, "map_valid_mask", map_array.shape[:2])
    _require(agent_valid[0].any(), "ego has no valid history")

    visible_agents = agent_valid.copy()
    visible_map = map_valid.copy()
    if q in {"ego_map", "ego_only"}:
        visible_agents[1:, :] = False
    if q == "ego_only":
        visible_map[:, :] = False

    erased_agents = agent_array.copy()
    erased_matrix = map_array.copy()
    erased_agents[~visible_agents] = 0.0
    if erased_agents.shape[0] > 1 and erased_agents.shape[2] > NEIGHBOR_IDENTITY_COLUMN:
        erased_agents[1:, :, NEIGHBOR_IDENTITY_COLUMN] = 0.0
    erased_matrix[~visible_map] = 0.0
    result = {
        "schema": "skillformer_s2_observation_view_v1",
        "q": q,
        "agents": erased_agents,
        "matrix": erased_matrix,
        "agent_visible_mask": visible_agents,
        "map_visible_mask": visible_map,
        "agent_attention_mask": ~visible_agents,
        "map_attention_mask": ~visible_map,
        "ego_unchanged": bool(np.array_equal(erased_agents[0], agent_array[0])),
        "neighbor_attention_closed": bool((~visible_agents[1:]).all()) if q != "full" else False,
        "map_attention_closed": bool((~visible_map).all()) if q == "ego_only" else False,
        "unit": "source_features_unscaled",
    }
    result["visible_input_sha256"] = _digest_arrays(
        {
            "q": q,
            "agents": erased_agents,
            "matrix": erased_matrix,
            "agent_visible_mask": visible_agents,
            "map_visible_mask": visible_map,
        }
    )
    return result


def _masked_summary(values: np.ndarray, mask: np.ndarray) -> np.ndarray:
    selected = values[mask]
    if selected.size == 0:
        return np.zeros(values.shape[-1] * 2 + 1, dtype=np.float64)
    return np.concatenate(
        [selected.mean(axis=0), selected.std(axis=0), np.array([float(mask.sum())])]
    )


def observation_features(view: Mapping[str, Any]) -> dict[str, np.ndarray]:
    """Produce identity-free E/M/N summaries from one erased observation."""
    allowed = {
        "schema", "q", "agents", "matrix", "agent_visible_mask", "map_visible_mask",
        "agent_attention_mask", "map_attention_mask", "ego_unchanged",
        "neighbor_attention_closed", "map_attention_closed", "unit", "visible_input_sha256",
    }
    _require(set(view) <= allowed, "observation view contains unapproved fields")
    agents = _finite_float_array(view.get("agents"), "agents", 3)
    matrix = _finite_float_array(view.get("matrix"), "matrix", 3)
    agent_mask = _bool_array(view.get("agent_visible_mask"), "agent_visible_mask", agents.shape[:2])
    map_mask = _bool_array(view.get("map_visible_mask"), "map_visible_mask", matrix.shape[:2])
    _require(agents.shape[0] >= 1, "agents must contain ego")
    neighbor_features = np.delete(agents[1:], NEIGHBOR_IDENTITY_COLUMN, axis=2)
    return {
        "E": _masked_summary(np.asarray(agents[0], dtype=np.float64), agent_mask[0]),
        "M": _masked_summary(np.asarray(matrix, dtype=np.float64), map_mask),
        "N": _masked_summary(np.asarray(neighbor_features, dtype=np.float64), agent_mask[1:]),
    }


def _fit_normalizer(values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    mean = values.mean(axis=0)
    scale = values.std(axis=0)
    scale[scale < 1e-12] = 1.0
    return mean, scale


def _kmeans(values: np.ndarray, k: int, seed: int, max_iter: int) -> tuple[np.ndarray, np.ndarray, bool]:
    _require(1 <= k <= len(values), "k exceeds available rows")
    _require(len(np.unique(values, axis=0)) >= k, "k exceeds distinct feature rows")
    rng = np.random.default_rng(seed)
    first = int(rng.integers(len(values)))
    centers = [values[first]]
    while len(centers) < k:
        distance = np.min(
            np.stack([np.sum((values - center) ** 2, axis=1) for center in centers]), axis=0
        )
        if float(distance.sum()) == 0.0:
            candidate = next(index for index in range(len(values)) if not any(np.array_equal(values[index], c) for c in centers))
        else:
            candidate = int(rng.choice(len(values), p=distance / distance.sum()))
        centers.append(values[candidate])
    center_array = np.stack(centers)
    labels = np.zeros(len(values), dtype=np.int64)
    converged = False
    for iteration in range(max_iter):
        new_labels = np.argmin(((values[:, None, :] - center_array[None, :, :]) ** 2).sum(axis=2), axis=1)
        if np.array_equal(new_labels, labels) and iteration > 0:
            converged = True
            break
        labels = new_labels
        for cluster in range(k):
            members = values[labels == cluster]
            if len(members):
                center_array[cluster] = members.mean(axis=0)
    labels = np.argmin(((values[:, None, :] - center_array[None, :, :]) ** 2).sum(axis=2), axis=1)
    return labels, center_array, converged


def fit_nested_cells(
    views: Sequence[Mapping[str, Any]],
    *,
    k_e: int,
    k_m: int,
    k_n: int,
    n_min: int,
    seed: int,
    max_iter: int = 100,
) -> dict[str, Any]:
    """Fit deterministic E→M→N engineering cells from input-only views.

    Occupancy below ``n_min`` blocks the result; this function does not invent
    a merge rule. Formal use additionally requires preregistered K/n_min and
    authenticated D0 provenance, neither of which this API claims to provide.
    """
    _require(len(views) > 0, "no D0 observation views supplied")
    for name, value in {"k_e": k_e, "k_m": k_m, "k_n": k_n, "n_min": n_min, "max_iter": max_iter}.items():
        _require(isinstance(value, int) and not isinstance(value, bool) and value > 0, f"{name} must be positive integer")
    _require(isinstance(seed, int) and not isinstance(seed, bool) and seed >= 0, "seed must be nonnegative integer")
    features = [observation_features(view) for view in views]
    raw = {level: np.stack([item[level] for item in features]) for level in ("E", "M", "N")}
    normalizers = {}
    normalized = {}
    for level, values in raw.items():
        mean, scale = _fit_normalizer(values)
        normalizers[level] = {"mean": mean, "scale": scale}
        normalized[level] = (values - mean) / scale

    e_labels, e_centers, e_converged = _kmeans(normalized["E"], k_e, seed, max_iter)
    cell_ids: list[str | None] = [None] * len(views)
    hierarchy: dict[str, Any] = {"E": e_centers, "M": {}, "N": {}}
    convergence = {"E": e_converged, "M": {}, "N": {}}
    for e in range(k_e):
        e_indices = np.flatnonzero(e_labels == e)
        _require(len(e_indices) >= k_m, f"E{e} has insufficient rows for k_m")
        m_local, m_centers, m_converged = _kmeans(normalized["M"][e_indices], k_m, seed + 1000 + e, max_iter)
        hierarchy["M"][str(e)] = m_centers
        convergence["M"][str(e)] = m_converged
        for m in range(k_m):
            em_indices = e_indices[m_local == m]
            _require(len(em_indices) >= k_n, f"E{e}/M{m} has insufficient rows for k_n")
            n_local, n_centers, n_converged = _kmeans(normalized["N"][em_indices], k_n, seed + 2000 + e * 100 + m, max_iter)
            hierarchy["N"][f"{e}:{m}"] = n_centers
            convergence["N"][f"{e}:{m}"] = n_converged
            for local_position, source_index in enumerate(em_indices):
                cell_ids[int(source_index)] = f"E{e}:M{m}:N{int(n_local[local_position])}"

    occupancy: dict[str, int] = {}
    for cell_id in cell_ids:
        _require(cell_id is not None, "internal cell assignment failure")
        occupancy[cell_id] = occupancy.get(cell_id, 0) + 1
    low_occupancy = {cell: count for cell, count in occupancy.items() if count < n_min}
    all_converged = bool(convergence["E"] and all(convergence["M"].values()) and all(convergence["N"].values()))
    payload = {
        "schema": "skillformer_s2_nested_cells_engineering_v1",
        "status": "ENGINEERING_READY" if not low_occupancy and all_converged else "PRECONDITION_BLOCKED",
        "formal_ready": False,
        "formal_blockers": [
            "K_E/K_M/K_N/n_min are not preregistered",
            "authenticated D0 provenance is not supplied to this API",
        ],
        "configuration": {"k_e": k_e, "k_m": k_m, "k_n": k_n, "n_min": n_min, "seed": seed, "max_iter": max_iter},
        "cell_ids": cell_ids,
        "occupancy": dict(sorted(occupancy.items())),
        "low_occupancy": dict(sorted(low_occupancy.items())),
        "convergence": convergence,
        "normalizers": normalizers,
        "hierarchy": hierarchy,
    }
    return payload


def _nearest(values: np.ndarray, centers: np.ndarray) -> np.ndarray:
    return np.argmin(((values[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2), axis=1)


def assign_nested_cells(
    views: Sequence[Mapping[str, Any]], fitted: Mapping[str, Any]
) -> dict[str, Any]:
    """Assign later-role inputs using frozen D0 normalizers and centers only."""
    _require(fitted.get("schema") == "skillformer_s2_nested_cells_engineering_v1", "unsupported fitted model")
    _require(fitted.get("status") == "ENGINEERING_READY", "fitted model is not engineering-ready")
    _require(len(views) > 0, "no observation views supplied")
    features = [observation_features(view) for view in views]
    normalized = {}
    for level in ("E", "M", "N"):
        values = np.stack([item[level] for item in features])
        mean = np.asarray(fitted["normalizers"][level]["mean"])
        scale = np.asarray(fitted["normalizers"][level]["scale"])
        _require(values.shape[1:] == mean.shape == scale.shape, f"{level} feature shape mismatch")
        normalized[level] = (values - mean) / scale
    hierarchy = fitted["hierarchy"]
    e_labels = _nearest(normalized["E"], np.asarray(hierarchy["E"]))
    ids = {"ego_only": [], "ego_map": [], "full": []}
    for index, e_value in enumerate(e_labels):
        e = int(e_value)
        m = int(_nearest(normalized["M"][index:index + 1], np.asarray(hierarchy["M"][str(e)]))[0])
        n = int(_nearest(normalized["N"][index:index + 1], np.asarray(hierarchy["N"][f"{e}:{m}"]))[0])
        ids["ego_only"].append(f"E{e}")
        ids["ego_map"].append(f"E{e}:M{m}")
        ids["full"].append(f"E{e}:M{m}:N{n}")
    return {
        "schema": "skillformer_s2_frozen_assignment_v1",
        "fit_statistics_reused": True,
        "refit_performed": False,
        "cell_ids_by_q": ids,
    }
