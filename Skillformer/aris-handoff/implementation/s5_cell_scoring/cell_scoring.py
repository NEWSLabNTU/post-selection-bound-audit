"""Score frozen A-fitted cell actions with identical records and weights.

Every arm is scored on one common-valid record set.  Strata and the high/low G
split come from A-side cell statistics only; scoring targets never break ties.
Formal B scoring stays locked until a validated G1 freeze record exists, so this
module accepts synthetic records or explicitly labelled V0 records only.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from typing import Any, Mapping, Sequence

import numpy as np


ARMS = ("a", "b", "p", "s", "u", "v")
# Contrast ``x_minus_y`` is metric(x) - metric(y) per record, in meters for ADE
# and FDE and square meters for the squared displacement.  Negative values
# mean arm x has the lower error.
CONTRASTS = (("p", "a"), ("b", "a"), ("p", "b"), ("p", "s"), ("v", "u"))
RECOVERY_CONTRAST = "p_minus_b"
# High-minus-low G is reported for the recovery, its latent-mean sham, and the
# same-ADE-target v/u control (contract C2 and S9 conditions 3 and 6).
STRATIFIED_CONTRASTS = ("p_minus_b", "p_minus_s", "v_minus_u")
METRICS = ("ade", "fde", "sq")
SIGN_CONVENTION = "x_minus_y = metric(x) - metric(y) per record; negative means x has lower error"
ENGINEERING_SCORING_ROLES = frozenset({"SYNTHETIC", "V0"})
RECORD_FIELDS = frozenset({"record_id", "parent_log_id", "cell_id", "target"})
CONVERGED_PROJECTION_STOPS = frozenset({"GRADIENT_TOLERANCE", "OBJECTIVE_TOLERANCE"})
G_SPLIT_SCOPES = frozenset({"global", "within_vr_stratum"})
POOLED_WEIGHTINGS = frozenset({"records", "equal"})


class ScoringError(ValueError):
    """Fail-closed S5 scoring error."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ScoringError(message)


def _trajectory(value: Any, name: str) -> np.ndarray:
    array = np.asarray(value)
    _require(array.ndim == 2 and array.shape[1] == 2 and len(array) > 0, f"{name} must be nonempty [H,2]")
    _require(array.dtype.kind in "fiu", f"{name} has invalid dtype")
    array = np.asarray(array, dtype=np.float64)
    _require(np.isfinite(array).all(), f"{name} contains NaN or Inf")
    return array


def trajectory_errors(prediction: Any, target: Any) -> dict[str, float]:
    """ADE/FDE in meters and mean_t ||e_t||^2 in square meters (divided by H only)."""
    error = _trajectory(prediction, "prediction") - _trajectory(target, "target")
    distances = np.linalg.norm(error, axis=1)
    return {
        "ade": float(distances.mean()),
        "fde": float(distances[-1]),
        "sq": float(np.sum(error ** 2, axis=1).mean()),
    }


def projection_arm_status(result: Mapping[str, Any] | None) -> str:
    """Map one S4 projection result to ``valid`` or an explicit indeterminate reason."""
    if result is None:
        return "projection_missing"
    if result.get("best_trajectory") is None:
        return "projection_failed"
    if result.get("failure_count", 0):
        return "projection_start_failures"
    best_index = result.get("best_unique_index")
    stops = [item["status"] for item in result.get("start_results", []) if item.get("unique_index") == best_index]
    if len(stops) != 1 or stops[0] not in CONVERGED_PROJECTION_STOPS:
        return "projection_not_converged"
    return "valid"


def assemble_cell_actions(
    s3_result: Mapping[str, Any],
    *,
    p_results: Mapping[str, Mapping[str, Any]],
    v_results: Mapping[str, Mapping[str, Any]],
) -> dict[str, Any]:
    """Join S3 a/b/s/u with S4 p/v; nothing is refitted here."""
    _require(s3_result.get("role") == "A", "cell actions must come from calibration role A")
    cells = {}
    for cell_id, cell in s3_result["cells"].items():
        p_result = p_results.get(cell_id)
        v_result = v_results.get(cell_id)
        for result, kind in ((p_result, "a"), (v_result, "A_samples_for_v")):
            if result is not None:
                _require(result.get("role") == "A", f"{cell_id} projection was not fitted on role A")
                _require(result.get("target_kind") == kind, f"{cell_id} projection has the wrong target kind")
        if p_result is not None and v_result is not None:
            _require(
                p_result.get("requested_to_unique") == v_result.get("requested_to_unique")
                and p_result.get("start_pool_metadata") == v_result.get("start_pool_metadata"),
                f"{cell_id} p and v must use the same start pool",
            )
        statuses = cell["geometric_median"]["statuses"]
        arm_status = {
            "a": "valid",
            "b": "valid",
            "s": "valid",
            "u": "geometric_median_not_converged" if "not_converged" in statuses else "valid",
            "p": projection_arm_status(p_result),
            "v": projection_arm_status(v_result),
        }
        actions = {arm: cell[arm] for arm in ("a", "b", "s", "u")}
        actions["p"] = None if p_result is None else p_result.get("best_trajectory")
        actions["v"] = None if v_result is None else v_result.get("best_trajectory")
        cells[cell_id] = {
            "n_c": cell["n_c"],
            "actions": actions,
            "arm_status": arm_status,
            "V_m2": cell["V_m2"],
            "R_m2": cell["R_m2"],
            "b_minus_a": cell["b_minus_a"],
            "u_nonunique_steps": list(cell["geometric_median"]["nonunique_steps"]),
            "source_record_ids": list(cell["source_record_ids"]),
        }
    return {"cells": cells, "excluded_cells": dict(s3_result.get("excluded_cells", {}))}


def _validate_stratification(config: Mapping[str, Any]) -> dict[str, Any]:
    allowed = {"g_split_quantile", "g_split_scope", "v_quantiles", "r_quantiles", "pooled_stratum_weighting"}
    unknown = sorted(set(config) - allowed)
    _require(not unknown, f"unknown stratification fields: {unknown}")
    g_quantile = config.get("g_split_quantile")
    _require(isinstance(g_quantile, float) and 0.0 < g_quantile < 1.0, "g_split_quantile must be a float in (0,1)")
    _require(config.get("g_split_scope") in G_SPLIT_SCOPES, "g_split_scope must be global or within_vr_stratum")
    for name in ("v_quantiles", "r_quantiles"):
        values = config.get(name)
        _require(isinstance(values, (list, tuple)), f"{name} must be a list")
        _require(all(isinstance(item, float) and 0.0 < item < 1.0 for item in values), f"{name} entries must be floats in (0,1)")
        _require(list(values) == sorted(set(values)), f"{name} must be strictly increasing")
    weighting = config.get("pooled_stratum_weighting")
    _require(weighting is None or weighting in POOLED_WEIGHTINGS, "pooled_stratum_weighting must be records, equal or null")
    return {
        "g_split_quantile": g_quantile,
        "g_split_scope": config["g_split_scope"],
        "v_quantiles": list(config["v_quantiles"]),
        "r_quantiles": list(config["r_quantiles"]),
        "pooled_stratum_weighting": weighting,
        "quantile_weighting": "one_weight_per_valid_A_cell",
        "quantile_method": "numpy_linear",
        "high_g_rule": "G_c > threshold",
    }


def _g_split(cell_ids: list[str], g_values: Mapping[str, float], quantile: float) -> dict[str, Any]:
    values = np.asarray([g_values[cell_id] for cell_id in cell_ids], dtype=np.float64)
    if len(values) == 0:
        return {"threshold": None, "groups": {}, "informative": False, "reason": "no_valid_cells"}
    if float(np.ptp(values)) == 0.0:
        return {"threshold": None, "groups": {}, "informative": False, "reason": "all_G_tied"}
    threshold = float(np.quantile(values, quantile))
    groups = {cell_id: ("high" if g_values[cell_id] > threshold else "low") for cell_id in cell_ids}
    counts = Counter(groups.values())
    if counts["high"] == 0 or counts["low"] == 0:
        return {"threshold": threshold, "groups": {}, "informative": False, "reason": "empty_G_group"}
    return {"threshold": threshold, "groups": groups, "informative": True, "reason": None}


def _record_mean(rows: Sequence[Mapping[str, Any]], getter) -> float | None:
    if not rows:
        return None
    return float(np.mean([getter(row) for row in rows]))


def pooled_g_difference(
    scored_rows: Sequence[Mapping[str, Any]],
    informative_strata: Sequence[str],
    weighting: str | None,
    contrast: str = RECOVERY_CONTRAST,
) -> dict[str, Any]:
    """High-minus-low mean ADE contrast per stratum and an optional pooled estimate.

    For the default ``p_minus_b`` = ADE(p) - ADE(b), a larger value means b
    recovers more error relative to p.  Exposed so S8 can bootstrap it.
    """
    _require(contrast in STRATIFIED_CONTRASTS, f"unsupported stratified contrast: {contrast}")
    by_stratum: dict[str, dict[str, list[Mapping[str, Any]]]] = defaultdict(lambda: {"high": [], "low": []})
    for row in scored_rows:
        if row["stratum"] in informative_strata and row["g_group"] in ("high", "low"):
            by_stratum[row["stratum"]][row["g_group"]].append(row)
    strata = {}
    for stratum in informative_strata:
        groups = by_stratum[stratum]
        high = _record_mean(groups["high"], lambda row: row["contrasts"][contrast]["ade"])
        low = _record_mean(groups["low"], lambda row: row["contrasts"][contrast]["ade"])
        strata[stratum] = {
            "high_records": len(groups["high"]),
            "low_records": len(groups["low"]),
            "high_mean_ade_contrast": high,
            "low_mean_ade_contrast": low,
            "high_minus_low": None if high is None or low is None else high - low,
        }
    pooled = None
    usable = [name for name, item in strata.items() if item["high_minus_low"] is not None]
    if weighting is not None and usable and len(usable) == len(informative_strata):
        if weighting == "records":
            weights = np.asarray([strata[name]["high_records"] + strata[name]["low_records"] for name in usable], dtype=np.float64)
        else:
            weights = np.ones(len(usable), dtype=np.float64)
        pooled = float(np.sum(weights * np.asarray([strata[name]["high_minus_low"] for name in usable])) / weights.sum())
    return {"contrast": contrast, "strata": strata, "pooled_high_minus_low": pooled, "pooled_weighting": weighting}


def _continuous_relation(scored_rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    if len(scored_rows) < 5:
        return {"informative": False, "reason": "fewer_than_five_scored_records"}
    design = np.asarray([[1.0, row["G_m2"], row["V_m2"], row["R_m2"]] for row in scored_rows], dtype=np.float64)
    response = np.asarray([row["contrasts"][RECOVERY_CONTRAST]["ade"] for row in scored_rows], dtype=np.float64)
    if np.linalg.matrix_rank(design) < design.shape[1]:
        return {"informative": False, "reason": "rank_deficient_G_V_R_design", "records": len(scored_rows)}
    coefficients, *_ = np.linalg.lstsq(design, response, rcond=None)
    return {
        "informative": True,
        "kind": "descriptive_record_level_least_squares_no_inference",
        "response": "ADE(p)-ADE(b)",
        "records": len(scored_rows),
        "coefficients": dict(zip(("intercept", "G_m2", "V_m2", "R_m2"), (float(value) for value in coefficients))),
    }


def evaluate_cell_arms(
    *,
    mode: str,
    scoring_role: str,
    cells: Mapping[str, Mapping[str, Any]],
    excluded_cells: Mapping[str, Mapping[str, Any]],
    records: Sequence[Mapping[str, Any]],
    stratification: Mapping[str, Any],
) -> dict[str, Any]:
    """Score frozen cell actions; never refit, select, or tune from targets."""
    _require(mode in {"engineering", "formal"}, "mode must be engineering or formal")
    _require(
        mode != "formal",
        "formal S5 scoring of B is locked: no validated G1 freeze record and formal_test_unlock is false",
    )
    _require(scoring_role in ENGINEERING_SCORING_ROLES, "engineering S5 accepts SYNTHETIC or labelled V0 records only")
    config = _validate_stratification(stratification)

    horizon = None
    a_record_ids = set()
    cell_table: dict[str, dict[str, Any]] = {}
    for cell_id, cell in cells.items():
        _require(isinstance(cell_id, str) and cell_id, "cell ids must be nonempty text")
        _require(cell_id not in excluded_cells, f"{cell_id} is both fitted and excluded")
        arm_status = cell.get("arm_status")
        _require(isinstance(arm_status, Mapping) and set(arm_status) == set(ARMS), f"{cell_id} arm_status must cover all six arms")
        actions = {}
        for arm in ARMS:
            if arm_status[arm] == "valid":
                actions[arm] = _trajectory(cell["actions"][arm], f"{cell_id}.{arm}")
                horizon = horizon if horizon is not None else actions[arm].shape[0]
                _require(actions[arm].shape[0] == horizon, "all actions must share one horizon")
        a_record_ids.update(cell.get("source_record_ids", []))
        invalid = sorted(f"{arm}:{status}" for arm, status in arm_status.items() if status != "valid")
        entry: dict[str, Any] = {
            "n_c": cell["n_c"],
            "arm_status": dict(arm_status),
            "invalid_arms": invalid,
            "valid": not invalid,
            "V_m2": float(cell["V_m2"]),
            "R_m2": float(cell["R_m2"]),
            "b_minus_a": np.asarray(cell["b_minus_a"], dtype=np.float64),
            "u_nonunique_steps": list(cell.get("u_nonunique_steps", [])),
            "actions": actions,
        }
        entry["bias_b_minus_a_m2"] = float(np.sum(entry["b_minus_a"] ** 2) / entry["b_minus_a"].shape[0])
        entry["G_m2"] = (
            float(np.sum((actions["p"] - actions["a"]) ** 2) / horizon) if "p" in actions and "a" in actions else None
        )
        cell_table[cell_id] = entry
    _require(horizon is not None, "no valid action exists in any cell")
    for cell in excluded_cells.values():
        a_record_ids.update(cell.get("source_record_ids", []))

    valid_cells = sorted(cell_id for cell_id, entry in cell_table.items() if entry["valid"])
    v_edges = [float(np.quantile([cell_table[c]["V_m2"] for c in valid_cells], q)) for q in config["v_quantiles"]] if valid_cells else []
    r_edges = [float(np.quantile([cell_table[c]["R_m2"] for c in valid_cells], q)) for q in config["r_quantiles"]] if valid_cells else []
    for cell_id in valid_cells:
        entry = cell_table[cell_id]
        v_index = int(np.searchsorted(v_edges, entry["V_m2"], side="right"))
        r_index = int(np.searchsorted(r_edges, entry["R_m2"], side="right"))
        entry["stratum"] = f"V{v_index}_R{r_index}"
    strata_cells: dict[str, list[str]] = defaultdict(list)
    for cell_id in valid_cells:
        strata_cells[cell_table[cell_id]["stratum"]].append(cell_id)
    g_values = {cell_id: cell_table[cell_id]["G_m2"] for cell_id in valid_cells}
    stratum_splits = {}
    if config["g_split_scope"] == "global":
        split = _g_split(valid_cells, g_values, config["g_split_quantile"])
        for stratum, members in strata_cells.items():
            groups = {cell_id: split["groups"][cell_id] for cell_id in members if cell_id in split["groups"]}
            counts = Counter(groups.values())
            informative = split["informative"] and counts["high"] > 0 and counts["low"] > 0
            reason = split["reason"] if not split["informative"] else (None if informative else "empty_G_group")
            stratum_splits[stratum] = {"threshold": split["threshold"], "groups": groups if informative else {}, "informative": informative, "reason": reason}
    else:
        for stratum, members in strata_cells.items():
            stratum_splits[stratum] = _g_split(members, g_values, config["g_split_quantile"])
    for stratum, split in stratum_splits.items():
        for cell_id in strata_cells[stratum]:
            cell_table[cell_id]["g_group"] = split["groups"].get(cell_id)

    record_ids = set()
    coverage = Counter()
    per_record = []
    scored_rows = []
    for index, record in enumerate(records):
        _require(isinstance(record, Mapping), f"record {index} must be a mapping")
        unknown = sorted(set(record) - RECORD_FIELDS)
        _require(not unknown, f"record {index} has unapproved fields: {unknown}")
        _require(set(record) == RECORD_FIELDS, f"record {index} is missing required fields")
        record_id = record["record_id"]
        _require(isinstance(record_id, (str, int)) and not isinstance(record_id, bool), "record_id must be text or integer")
        _require(record_id not in record_ids, f"duplicate scoring record {record_id}")
        record_ids.add(record_id)
        parent = record["parent_log_id"]
        _require(isinstance(parent, str) and parent, "parent_log_id must be nonempty text")
        cell_id = record["cell_id"]
        _require(isinstance(cell_id, str) and cell_id, "cell_id must be nonempty text")
        row: dict[str, Any] = {"record_id": record_id, "parent_log_id": parent, "cell_id": cell_id}
        try:
            target = _trajectory(record["target"], "target")
            _require(target.shape[0] == horizon, "target horizon differs from actions")
        except ScoringError:
            target = None
        if target is None:
            row["status"] = "invalid_target"
        elif cell_id in excluded_cells:
            row["status"] = "cell_excluded_low_occupancy"
        elif cell_id not in cell_table:
            row["status"] = "cell_unknown"
        elif not cell_table[cell_id]["valid"]:
            row["status"] = "cell_arm_invalid:" + ";".join(cell_table[cell_id]["invalid_arms"])
        else:
            entry = cell_table[cell_id]
            row["status"] = "scored"
            row["metrics"] = {arm: trajectory_errors(entry["actions"][arm], target) for arm in ARMS}
            row["contrasts"] = {
                f"{first}_minus_{second}": {
                    metric: row["metrics"][first][metric] - row["metrics"][second][metric] for metric in METRICS
                }
                for first, second in CONTRASTS
            }
            row.update({"G_m2": entry["G_m2"], "V_m2": entry["V_m2"], "R_m2": entry["R_m2"], "stratum": entry["stratum"], "g_group": entry["g_group"]})
            scored_rows.append(row)
        coverage[row["status"]] += 1
        per_record.append(row)
    overlap = record_ids & a_record_ids
    _require(not overlap, f"scoring records overlap calibration A: {sorted(map(str, overlap))[:5]}")

    arm_summary = {
        arm: {metric: _record_mean(scored_rows, lambda row, a=arm, m=metric: row["metrics"][a][m]) for metric in METRICS}
        for arm in ARMS
    }
    contrast_summary = {
        f"{first}_minus_{second}": {
            metric: _record_mean(scored_rows, lambda row, n=f"{first}_minus_{second}", m=metric: row["contrasts"][n][m])
            for metric in METRICS
        }
        for first, second in CONTRASTS
    }
    informative_strata = sorted(name for name, split in stratum_splits.items() if split["informative"])
    stratified = {
        "strata": {
            stratum: {
                "informative": split["informative"],
                "uninformative_reason": split["reason"],
                "g_threshold_from_A": split["threshold"],
                "high_cells": sum(1 for value in split["groups"].values() if value == "high"),
                "low_cells": sum(1 for value in split["groups"].values() if value == "low"),
                "valid_cells": len(strata_cells[stratum]),
            }
            for stratum, split in sorted(stratum_splits.items())
        },
        "informative_strata": informative_strata,
        "by_contrast": {
            name: pooled_g_difference(scored_rows, informative_strata, config["pooled_stratum_weighting"], name)
            for name in STRATIFIED_CONTRASTS
        },
    }
    for cell_id, entry in cell_table.items():
        entry["scored_records"] = sum(1 for row in scored_rows if row["cell_id"] == cell_id)
    excluded_counts = {cell_id: {"n_c": cell.get("n_c"), "status": cell.get("status")} for cell_id, cell in excluded_cells.items()}
    return {
        "schema": "skillformer_s5_cell_scoring_engineering_v1",
        "mode": mode,
        "scoring_role": scoring_role,
        "status": "ENGINEERING_COMPLETE" if scored_rows else "PRECONDITION_BLOCKED",
        "formal_ready": False,
        "formal_evidence": False,
        "sign_convention": SIGN_CONVENTION,
        "recovery_contrast": "p_minus_b = ADE(p)-ADE(b); larger means b recovers more relative to p",
        "estimator": "record_weighted_mean_over_common_valid_records",
        "horizon_steps": horizon,
        "stratification": {**config, "v_edges_from_A": v_edges, "r_edges_from_A": r_edges},
        "coverage": {
            "input_records": len(per_record),
            "scored_records": len(scored_rows),
            "scored_parents": len({row["parent_log_id"] for row in scored_rows}),
            "by_status": dict(sorted(coverage.items())),
            "cells_fitted": len(cell_table),
            "cells_valid": len(valid_cells),
            "cells_excluded_low_occupancy": len(excluded_cells),
            "u_nonunique_cells": sorted(c for c, e in cell_table.items() if e["u_nonunique_steps"]),
        },
        "arms": arm_summary,
        "contrasts": contrast_summary,
        "stratified": stratified,
        "continuous": _continuous_relation(scored_rows),
        "cells": {cell_id: {key: value for key, value in entry.items() if key != "actions"} for cell_id, entry in cell_table.items()},
        "excluded_cells": excluded_counts,
        "per_record": per_record,
    }


def to_jsonable_scoring(result: Mapping[str, Any]) -> dict[str, Any]:
    """Convert an in-memory S5 result into strict JSON-compatible values."""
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
