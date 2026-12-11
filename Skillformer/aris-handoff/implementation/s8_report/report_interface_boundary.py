"""Record-weighted, parent-log bootstrap report over frozen, scored outputs.

Every estimator is a mean over records.  Bootstrap replicates resample whole
parent logs with replacement and recompute the record-weighted mean over all
records of the drawn logs; they never average per-log means.  This module only
summarizes uncertainty and completeness; claim decisions belong to S9.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from typing import Any, Callable, Mapping, Sequence

import numpy as np

from s5_cell_scoring.cell_scoring import STRATIFIED_CONTRASTS, pooled_g_difference


Q_LEVELS = ("full", "ego_map", "ego_only")
REDUCED_Q = ("ego_map", "ego_only")
RESTRICTED_HEAD = "output_only_frozen_D"
RAW_HEAD = "raw_waypoint"
NO_PHYSICAL_CODEC = "NO_PHYSICAL_CODEC"
METRICS = ("ade", "fde", "sq")
CONFIG_FIELDS = frozenset({
    "interval_method", "level", "replicates", "bootstrap_seed",
    "seed_codec_aggregation", "reduced_q_contrasts", "multiplicity",
})
INTERVAL_METHODS = frozenset({"percentile"})
AGGREGATIONS = frozenset({"mean_over_units_joint_parent_resample"})
MULTIPLICITY_RULES = frozenset({"single_prespecified", "bonferroni", "intersection_union"})
COMPLETED_JOB_STATUSES = frozenset({"COMPLETE", "ENGINEERING_COMPLETE"})
ENGINEERING_SCORING_ROLES = frozenset({"SYNTHETIC", "V0"})
COMMON_POPULATION_RULE = "pairwise_intersection_of_scored_records_UNREGISTERED_engineering_choice"
DELTA_SIGN = "delta_q = ADE(output_only_frozen_D) - ADE(raw_waypoint) on common records; negative means the frozen-decoder arm has lower error"


class ReportError(ValueError):
    """Fail-closed S8 report error."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ReportError(message)


def _validate_config(config: Mapping[str, Any]) -> dict[str, Any]:
    _require(isinstance(config, Mapping), "config must be a mapping")
    _require(set(config) == CONFIG_FIELDS, f"config fields must be exactly {sorted(CONFIG_FIELDS)}")
    _require(config["interval_method"] in INTERVAL_METHODS, "only percentile intervals are implemented")
    level = config["level"]
    _require(isinstance(level, float) and 0.5 < level < 1.0, "level must be a float in (0.5, 1)")
    replicates = config["replicates"]
    _require(isinstance(replicates, int) and not isinstance(replicates, bool) and replicates >= 1, "replicates must be a positive integer")
    seed = config["bootstrap_seed"]
    _require(isinstance(seed, int) and not isinstance(seed, bool) and seed >= 0, "bootstrap_seed must be a nonnegative integer")
    _require(config["seed_codec_aggregation"] in AGGREGATIONS, "unsupported seed/codec aggregation")
    contrasts = config["reduced_q_contrasts"]
    _require(isinstance(contrasts, (list, tuple)) and contrasts, "reduced_q_contrasts must be a nonempty list")
    _require(all(item in REDUCED_Q for item in contrasts) and len(set(contrasts)) == len(contrasts), "reduced_q_contrasts must be distinct reduced q levels")
    _require(config["multiplicity"] in MULTIPLICITY_RULES, "unsupported multiplicity rule")
    _require(config["multiplicity"] != "single_prespecified" or len(contrasts) == 1, "single_prespecified requires exactly one reduced-q contrast")
    return {**dict(config), "reduced_q_contrasts": list(contrasts)}


def _parent_groups(parent_ids: Sequence[str]) -> tuple[list[str], list[np.ndarray]]:
    by_parent: dict[str, list[int]] = defaultdict(list)
    for index, parent in enumerate(parent_ids):
        _require(isinstance(parent, str) and parent, "parent ids must be nonempty text")
        by_parent[parent].append(index)
    parents = sorted(by_parent)
    return parents, [np.asarray(by_parent[parent], dtype=np.int64) for parent in parents]


def _run_bootstrap(
    estimate: float | None,
    parent_count: int,
    replicate: Callable[[np.ndarray], float | None],
    *,
    replicates: int,
    level: float,
    seed: int,
    record_count: int,
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "estimate": estimate,
        "estimator": "record_weighted_mean",
        "resampling_unit": "parent_log_with_replacement",
        "interval_method": "percentile",
        "level": level,
        "replicates_requested": replicates,
        "bootstrap_seed": seed,
        "n_records": record_count,
        "n_parents": parent_count,
        "interval": None,
        "interval_excludes_zero": None,
    }
    if estimate is None:
        return {**result, "interval_status": "no_estimate"}
    if parent_count < 2:
        return {**result, "interval_status": "uninformative_fewer_than_two_parents"}
    rng = np.random.default_rng(seed)
    draws = []
    skipped = 0
    for _ in range(replicates):
        value = replicate(rng.integers(0, parent_count, size=parent_count))
        if value is None or not np.isfinite(value):
            skipped += 1
        else:
            draws.append(float(value))
    result.update({"replicates_used": len(draws), "replicates_skipped": skipped})
    if not draws:
        return {**result, "interval_status": "all_replicates_skipped"}
    alpha = 1.0 - level
    lower = float(np.quantile(draws, alpha / 2.0))
    upper = float(np.quantile(draws, 1.0 - alpha / 2.0))
    # Skipped draws make the interval conditional on the statistic being defined.
    status = "ok" if skipped == 0 else "ok_conditional_on_defined_replicates"
    return {**result, "interval": [lower, upper], "interval_status": status, "interval_excludes_zero": bool(lower > 0.0 or upper < 0.0)}


def cluster_bootstrap_mean(values: Any, parent_ids: Sequence[str], *, replicates: int, level: float, seed: int) -> dict[str, Any]:
    """Record-weighted mean with a parent-log percentile interval."""
    array = np.asarray(values, dtype=np.float64)
    _require(array.ndim == 1 and len(array) == len(parent_ids), "values and parent ids must align")
    _require(np.isfinite(array).all(), "bootstrap values must be finite")
    if len(array) == 0:
        return _run_bootstrap(None, 0, lambda chosen: None, replicates=replicates, level=level, seed=seed, record_count=0)
    parents, groups = _parent_groups(parent_ids)
    sums = np.asarray([array[group].sum() for group in groups])
    counts = np.asarray([len(group) for group in groups], dtype=np.float64)
    return _run_bootstrap(
        float(array.mean()), len(parents),
        lambda chosen: float(sums[chosen].sum() / counts[chosen].sum()),
        replicates=replicates, level=level, seed=seed, record_count=len(array),
    )


def joint_cluster_bootstrap_mean(
    units: Sequence[tuple[Any, Sequence[str]]], *, replicates: int, level: float, seed: int
) -> dict[str, Any]:
    """Average of unit record-weighted means; one parent draw is shared by all units."""
    _require(len(units) > 0, "at least one unit is required")
    arrays = []
    for values, parent_ids in units:
        array = np.asarray(values, dtype=np.float64)
        _require(array.ndim == 1 and len(array) == len(parent_ids) and len(array) > 0, "each unit needs aligned nonempty values")
        _require(np.isfinite(array).all(), "bootstrap values must be finite")
        arrays.append((array, list(parent_ids)))
    parents = sorted({parent for _, parent_ids in arrays for parent in parent_ids})
    position = {parent: index for index, parent in enumerate(parents)}
    unit_sums = []
    unit_counts = []
    for array, parent_ids in arrays:
        sums = np.zeros(len(parents))
        counts = np.zeros(len(parents))
        for value, parent in zip(array, parent_ids):
            sums[position[parent]] += value
            counts[position[parent]] += 1.0
        unit_sums.append(sums)
        unit_counts.append(counts)

    def replicate(chosen: np.ndarray) -> float | None:
        means = []
        for sums, counts in zip(unit_sums, unit_counts):
            total = counts[chosen].sum()
            if total == 0:
                return None
            means.append(sums[chosen].sum() / total)
        return float(np.mean(means))

    estimate = float(np.mean([array.mean() for array, _ in arrays]))
    result = _run_bootstrap(
        estimate, len(parents), replicate,
        replicates=replicates, level=level, seed=seed, record_count=sum(len(array) for array, _ in arrays),
    )
    result.update({"units": len(arrays), "aggregation": "mean_over_units_joint_parent_resample"})
    return result


def cluster_bootstrap_statistic(
    rows: Sequence[Mapping[str, Any]],
    statistic: Callable[[list[Mapping[str, Any]]], float | None],
    *,
    replicates: int,
    level: float,
    seed: int,
) -> dict[str, Any]:
    """Generic parent-log bootstrap for statistics over record rows."""
    if not rows:
        return _run_bootstrap(None, 0, lambda chosen: None, replicates=replicates, level=level, seed=seed, record_count=0)
    parents, groups = _parent_groups([row["parent_log_id"] for row in rows])
    return _run_bootstrap(
        statistic(list(rows)), len(parents),
        lambda chosen: statistic([rows[int(index)] for parent in chosen for index in groups[parent]]),
        replicates=replicates, level=level, seed=seed, record_count=len(rows),
    )


class _ParentRegistry:
    def __init__(self) -> None:
        self.parent_of: dict[Any, str] = {}

    def check(self, record_id: Any, parent: str, source: str) -> None:
        previous = self.parent_of.setdefault(record_id, parent)
        _require(previous == parent, f"record {record_id} has conflicting parent logs ({source})")


def _unit_key(identity: Mapping[str, Any]) -> tuple[str, str, int, str]:
    return (identity["q"], identity["head"], identity["seed"], identity["codec_id"])


def _unit_label(key: tuple[str, str, int, str]) -> str:
    return f"{key[0]}|{key[1]}|seed{key[2]}|{key[3]}"


def build_report(
    *,
    mode: str,
    config: Mapping[str, Any],
    expected_units: Sequence[Mapping[str, Any]],
    head_scores: Sequence[Mapping[str, Any]],
    cell_scoring: Mapping[str, Any] | None = None,
    native_scores: Sequence[Mapping[str, Any]] = (),
    job_ledger: Sequence[Mapping[str, Any]] = (),
) -> dict[str, Any]:
    """Aggregate frozen scored outputs; never select, refit, or decide claims."""
    _require(mode in {"engineering", "formal"}, "mode must be engineering or formal")
    _require(mode != "formal", "formal S8 over B is locked: no validated G1 freeze record and formal_test_unlock is false")
    cfg = _validate_config(config)
    boot = {"replicates": cfg["replicates"], "level": cfg["level"], "seed": cfg["bootstrap_seed"]}
    registry = _ParentRegistry()

    units: dict[tuple[str, str, int, str], Mapping[str, Any]] = {}
    for score in head_scores:
        _require(score.get("schema") == "skillformer_s7_head_prediction_scores_v1", "head scores must come from score_frozen_prediction_set")
        _require(score.get("scored_after_freeze") is True, "head scores must be produced after freeze")
        _require(score.get("mode") == "engineering", "engineering report accepts engineering scores only")
        _require(score.get("scoring_role") in ENGINEERING_SCORING_ROLES, "engineering report accepts SYNTHETIC or V0 scores only")
        key = _unit_key(score["run_identity"])
        _require(key not in units, f"duplicate scored unit {_unit_label(key)}")
        units[key] = score
        for row in score["per_record"]:
            registry.check(row["record_id"], row["parent_log_id"], _unit_label(key))
    expected = set()
    for unit in expected_units:
        key = _unit_key(unit)
        _require(key not in expected, f"duplicate expected unit {_unit_label(key)}")
        expected.add(key)

    def scored_rows(key):
        return {row["record_id"]: row for row in units[key]["per_record"] if row["status"] == "scored"}

    risk_table = {}
    for key in sorted(units):
        rows = list(scored_rows(key).values())
        risk_table[_unit_label(key)] = {
            "q": key[0], "head": key[1], "seed": key[2], "codec_id": key[3],
            "run_id": units[key]["run_identity"]["run_id"],
            "trial": units[key]["run_identity"]["trial"],
            "coverage": units[key]["coverage"],
            "means": {metric: (float(np.mean([row["metrics"][metric] for row in rows])) if rows else None) for metric in METRICS},
            "ade": cluster_bootstrap_mean([row["metrics"]["ade"] for row in rows], [row["parent_log_id"] for row in rows], **boot),
        }

    delta = {}
    missing_pairs = []
    empty_pairs = []
    pair_values: dict[str, list[tuple[np.ndarray, list[str]]]] = {}
    for q in Q_LEVELS:
        pairs = {}
        raw_use = Counter()
        pair_values[q] = []
        for key in sorted(k for k in units if k[0] == q and k[1] == RESTRICTED_HEAD):
            raw_key = (q, RAW_HEAD, key[2], NO_PHYSICAL_CODEC)
            if raw_key not in units:
                missing_pairs.append({"restricted": _unit_label(key), "missing_raw": _unit_label(raw_key)})
                continue
            restricted = scored_rows(key)
            raw = scored_rows(raw_key)
            common = sorted(set(restricted) & set(raw), key=str)
            values = np.asarray([restricted[r]["metrics"]["ade"] - raw[r]["metrics"]["ade"] for r in common])
            parents = [restricted[r]["parent_log_id"] for r in common]
            raw_use[_unit_label(raw_key)] += 1
            if not common:
                empty_pairs.append({"restricted": _unit_label(key), "raw": _unit_label(raw_key)})
            pairs[_unit_label(key)] = {
                "raw_unit": _unit_label(raw_key),
                "common_records": len(common),
                "restricted_only_records": len(set(restricted) - set(raw)),
                "raw_only_records": len(set(raw) - set(restricted)),
                "delta_ade": cluster_bootstrap_mean(values, parents, **boot),
            }
            if len(common):
                pair_values[q].append((values, parents))
        delta[q] = {
            "sign_convention": DELTA_SIGN,
            "pairs": pairs,
            "independent_raw_runs": len(raw_use),
            "raw_reuse_declared": {label: count for label, count in sorted(raw_use.items()) if count > 1},
            "aggregate": joint_cluster_bootstrap_mean(pair_values[q], **boot) if pair_values[q] else None,
        }

    contrasts = cfg["reduced_q_contrasts"]
    adjusted_level = 1.0 - (1.0 - cfg["level"]) / len(contrasts) if cfg["multiplicity"] == "bonferroni" else cfg["level"]
    reduced = {
        q: (
            joint_cluster_bootstrap_mean(pair_values[q], replicates=cfg["replicates"], level=adjusted_level, seed=cfg["bootstrap_seed"])
            if pair_values[q] else None
        )
        for q in contrasts
    }

    cell_section = None
    if cell_scoring is not None:
        _require(cell_scoring.get("schema") == "skillformer_s5_cell_scoring_engineering_v1", "cell scoring must come from S5")
        rows = [row for row in cell_scoring["per_record"] if row["status"] == "scored"]
        for row in cell_scoring["per_record"]:
            registry.check(row["record_id"], row["parent_log_id"], "S5")
        _require(cell_scoring.get("scoring_role") in ENGINEERING_SCORING_ROLES, "engineering report accepts SYNTHETIC or V0 cell scoring only")
        parents = [row["parent_log_id"] for row in rows]
        informative = list(cell_scoring["stratified"]["informative_strata"])
        weighting = cell_scoring["stratification"]["pooled_stratum_weighting"]

        def pooled_statistic(contrast):
            return lambda subset: pooled_g_difference(subset, informative, weighting, contrast)["pooled_high_minus_low"]

        cell_section = {
            "status": cell_scoring["status"],
            "scoring_role": cell_scoring["scoring_role"],
            "sign_convention": cell_scoring["sign_convention"],
            "coverage": cell_scoring["coverage"],
            "contrasts_ade": {
                name: cluster_bootstrap_mean([row["contrasts"][name]["ade"] for row in rows], parents, **boot)
                for name in cell_scoring["contrasts"]
            },
            "contrasts_point": cell_scoring["contrasts"],
            "pooled_high_minus_low_by_contrast": {
                contrast: (
                    cluster_bootstrap_statistic(rows, pooled_statistic(contrast), **boot)
                    if weighting is not None and informative else {"interval_status": "not_requested_or_no_informative_stratum"}
                )
                for contrast in STRATIFIED_CONTRASTS
            },
            "continuous": cell_scoring["continuous"],
        }

    native_section = {}
    native_present = set()
    empty_native = []
    for score in native_scores:
        _require(score.get("schema") == "skillformer_s7_native_pair_scores_v1", "native scores must come from score_native_pairs")
        _require(score.get("scored_after_freeze") is True, "native scores must be produced after freeze")
        _require(score.get("scoring_role") in ENGINEERING_SCORING_ROLES, "engineering report accepts SYNTHETIC or V0 native scores only")
        raw_key = _unit_key(score["run_identity"])
        _require(raw_key[1] == RAW_HEAD, "native projection must come from a raw_waypoint run")
        _require(raw_key in units, f"native projection has no scored raw unit {_unit_label(raw_key)}")
        _require(score["run_identity"] == units[raw_key]["run_identity"], f"native projection is not from the scored raw run {_unit_label(raw_key)}")
        # One native output per q, seed and projection codec (the raw run itself has no codec).
        key = (raw_key[0], RAW_HEAD, raw_key[2], score["projection_codec_id"])
        _require(key not in native_present, f"duplicate native unit {_unit_label(key)}")
        native_present.add(key)
        for row in score["per_record"]:
            registry.check(row["record_id"], row["parent_log_id"], f"native {_unit_label(key)}")
        paired = [row for row in score["per_record"] if row["status"] == "paired"]
        raw_rows = [row for row in score["per_record"] if "raw_metrics" in row]
        if not paired or not raw_rows:
            empty_native.append(_unit_label(key))
        native_section[_unit_label(key)] = {
            "raw_unit": _unit_label(raw_key),
            "sign_convention": score["sign_convention"],
            "coverage": score["coverage"],
            "raw_all_ade": cluster_bootstrap_mean([row["raw_metrics"]["ade"] for row in raw_rows], [row["parent_log_id"] for row in raw_rows], **boot),
            "paired_projected_minus_raw_ade": cluster_bootstrap_mean(
                [row["projected_minus_raw"]["ade"] for row in paired], [row["parent_log_id"] for row in paired], **boot,
            ),
            "paired_point": score["paired"],
        }

    failed_jobs = []
    costs = []
    for entry in job_ledger:
        _require(isinstance(entry, Mapping) and isinstance(entry.get("run_id"), str) and "status" in entry, "job ledger entries need run_id and status")
        if entry["status"] not in COMPLETED_JOB_STATUSES:
            failed_jobs.append({"run_id": entry["run_id"], "status": entry["status"], "error": entry.get("error")})
        costs.append({key: entry.get(key) for key in ("run_id", "status", "updates", "elapsed_seconds", "total_parameters", "trainable_parameters", "flops")})
    expected_native = {(key[0], RAW_HEAD, key[2], key[3]) for key in expected if key[1] == RESTRICTED_HEAD}
    missing_units = sorted(_unit_label(key) for key in expected - set(units))
    unexpected_units = sorted(_unit_label(key) for key in set(units) - expected)
    empty_units = sorted(_unit_label(key) for key, score in units.items() if score["coverage"]["scored_records"] == 0)
    missing_native = sorted(_unit_label(key) for key in expected_native - native_present)
    unexpected_native = sorted(_unit_label(key) for key in native_present - expected_native)
    cell_blocked = cell_section is None or cell_section["status"] != "ENGINEERING_COMPLETE"
    complete = not (
        missing_units or unexpected_units or empty_units or missing_pairs or empty_pairs
        or failed_jobs or missing_native or unexpected_native or empty_native or cell_blocked
    )
    return {
        "schema": "skillformer_s8_interface_boundary_report_engineering_v1",
        "mode": mode,
        "status": "ENGINEERING_COMPLETE" if complete else "ENGINEERING_EVIDENCE_INCOMPLETE",
        "formal_ready": False,
        "formal_evidence": False,
        "claim_decision": "not_made_by_S8_deferred_to_S9",
        "config": {**cfg, "common_population_rule": COMMON_POPULATION_RULE, "registered_in_preregistration": False},
        "risk_table": risk_table,
        "delta_q": delta,
        "reduced_q_confirmatory": {
            "contrasts": contrasts,
            "multiplicity": cfg["multiplicity"],
            "nominal_level": cfg["level"],
            "interval_level_used": adjusted_level,
            "results": reduced,
        },
        "cell_actions": cell_section,
        "native_projection": native_section,
        "completeness": {
            "evidence_complete": complete,
            "expected_units": len(expected),
            "scored_units": len(units),
            "missing_units": missing_units,
            "unexpected_units": unexpected_units,
            "empty_units": empty_units,
            "missing_pairs": missing_pairs,
            "empty_pairs": empty_pairs,
            "failed_jobs": failed_jobs,
            "missing_native_projection_units": missing_native,
            "unexpected_native_projection_units": unexpected_native,
            "empty_native_projection_units": empty_native,
            "cell_scoring_present": cell_section is not None,
            "cell_scoring_blocked": cell_blocked,
        },
        "costs": costs,
    }


def to_jsonable_report(result: Mapping[str, Any]) -> dict[str, Any]:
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
