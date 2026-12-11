#!/usr/bin/env python3
"""Frozen B-line aggregation and stratified studentized bootstrap candidate.

The implementation follows STAT_INFERENCE_REGISTRATION_V1.md.  It is a
candidate until unit checks, synthetic checks, and the real-data dependency
gate have all passed.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import numpy as np


FAMILY = (("wayformer", "S0"), ("wayformer", "Bstar"), ("autobot", "S0"), ("autobot", "Bstar"))
SEEDS = (20261006, 20261007, 20261008)
BOOTSTRAP_SEED = 20261021
BOOTSTRAP_REPLICATES = 10_000
BONFERRONI_TAIL_QUANTILE = 0.9875
EXPECTED_CITIES = ("boston", "las_vegas", "pittsburgh", "singapore", "未认证")


def utf8_key(value: str) -> bytes:
    return value.encode("utf-8")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _mean(rows: Iterable[float]) -> float:
    values = list(rows)
    if not values:
        raise ValueError("cannot average an empty group")
    return math.fsum(values) / len(values)


def aggregate_window_rows(rows: list[dict[str, str]]) -> list[dict[str, str | float]]:
    """Aggregate window losses recording -> vehicle-day with equal day weight.

    Seed losses are arithmetically averaged as losses.  Predictions are never
    ensembled.  Any eligible row with a non-finite required loss is fatal.
    """
    required = {
        "model", "city", "vehicle_day", "recording_id", "window_id", "eligible",
        "loss_s0", "loss_bstar", *(f"loss_policy_seed_{seed}" for seed in SEEDS),
    }
    if not rows:
        return []
    missing = required - set(rows[0])
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")

    window_values: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for row in rows:
        eligible_text = row["eligible"].strip().lower()
        if eligible_text not in {"0", "1", "false", "true", "no", "yes"}:
            raise ValueError(f"invalid eligible value {row['eligible']!r}")
        eligible = eligible_text in {"1", "true", "yes"}
        if not eligible:
            continue
        key = (row["model"].lower(), row["window_id"])
        if key in seen:
            raise ValueError(f"duplicate model/window: {key}")
        seen.add(key)
        numeric = [float(row["loss_s0"]), float(row["loss_bstar"])] + [
            float(row[f"loss_policy_seed_{seed}"]) for seed in SEEDS
        ]
        if not all(math.isfinite(v) for v in numeric):
            raise ValueError(f"non-finite required loss for {key}; do not drop failed rows")
        s0, bstar = numeric[:2]
        policy = _mean(numeric[2:])
        window_values.append(
            {
                "model": key[0], "city": row["city"], "vehicle_day": row["vehicle_day"],
                "recording_id": row["recording_id"], "B": s0,
                "D0": s0 - policy, "Dstar": bstar - policy,
            }
        )

    recording_groups: dict[tuple[str, str, str, str], list[dict]] = {}
    for row in window_values:
        key = (row["model"], row["city"], row["vehicle_day"], row["recording_id"])
        recording_groups.setdefault(key, []).append(row)
    recording_values: list[dict] = []
    for key, group in recording_groups.items():
        recording_values.append(
            {"model": key[0], "city": key[1], "vehicle_day": key[2], "recording_id": key[3],
             "B": _mean(r["B"] for r in group), "D0": _mean(r["D0"] for r in group),
             "Dstar": _mean(r["Dstar"] for r in group)}
        )

    day_groups: dict[tuple[str, str, str], list[dict]] = {}
    for row in recording_values:
        key = (row["model"], row["city"], row["vehicle_day"])
        day_groups.setdefault(key, []).append(row)
    output: list[dict[str, str | float]] = []
    for key, group in day_groups.items():
        b = _mean(r["B"] for r in group)
        for comparison, dfield in (("S0", "D0"), ("Bstar", "Dstar")):
            output.append(
                {"model": key[0], "comparison": comparison, "city": key[1],
                 "vehicle_day": key[2], "B": b, "D": _mean(r[dfield] for r in group)}
            )
    return sorted(output, key=lambda r: (utf8_key(str(r["model"])), utf8_key(str(r["comparison"])),
                                          utf8_key(str(r["city"])), utf8_key(str(r["vehicle_day"]))))


@dataclass
class IndexBundle:
    cities: tuple[str, ...]
    indices: dict[str, np.ndarray]
    sha256: str
    seed: int
    replicates: int


def make_index_bundle(city_sizes: dict[str, int], replicates: int = BOOTSTRAP_REPLICATES,
                      seed: int = BOOTSTRAP_SEED,
                      rng: np.random.Generator | None = None) -> IndexBundle:
    if rng is None:
        rng = np.random.Generator(np.random.PCG64(seed))
    cities = tuple(sorted(city_sizes, key=utf8_key))
    indices: dict[str, np.ndarray] = {}
    h = hashlib.sha256()
    h.update(b"stratified-bootstrap-index-v1\0PCG64\0")
    h.update(str(seed).encode("ascii") + b"\0" + str(replicates).encode("ascii") + b"\0")
    for city in cities:
        n = city_sizes[city]
        if n < 1:
            raise ValueError(f"city {city!r} has no rows")
        arr = rng.integers(0, n, size=(replicates, n), dtype=np.int32)
        indices[city] = arr
        h.update(city.encode("utf-8") + b"\0" + str(n).encode("ascii") + b"\0")
        h.update(arr.tobytes(order="C"))
    return IndexBundle(cities, indices, h.hexdigest(), seed, replicates)


def ratio_and_se(groups: dict[str, tuple[np.ndarray, np.ndarray]]) -> tuple[float, float]:
    n_total = sum(len(v[0]) for v in groups.values())
    if n_total == 0:
        return math.nan, math.nan
    numerator = 0.0
    denominator = 0.0
    for b, d in groups.values():
        w = len(b) / n_total
        numerator += w * float(np.mean(d))
        denominator += w * float(np.mean(b))
    if not math.isfinite(denominator) or denominator <= 0:
        return numerator / denominator if denominator != 0 else math.nan, math.nan
    theta = numerator / denominator
    variance = 0.0
    for b, d in groups.values():
        n = len(b)
        if n <= 1:
            return theta, math.nan
        w = n / n_total
        residual = d - theta * b
        variance += (w * w) * float(np.var(residual, ddof=1)) / n
    se = math.sqrt(variance) / denominator
    return theta, se


def analyze_effect(rows: list[dict[str, str | float]], *, replicates: int = BOOTSTRAP_REPLICATES,
                   seed: int = BOOTSTRAP_SEED, expected_cities: Iterable[str] | None = None,
                   bundle: IndexBundle | None = None) -> dict:
    ordered = sorted(rows, key=lambda r: (utf8_key(str(r["city"])), utf8_key(str(r["vehicle_day"]))))
    seen_days: set[str] = set()
    raw_groups: dict[str, list[tuple[float, float]]] = {}
    for row in ordered:
        day = str(row["vehicle_day"])
        if day in seen_days:
            raise ValueError(f"duplicate vehicle_day in one effect: {day}")
        seen_days.add(day)
        b, d = float(row["B"]), float(row["D"])
        if not math.isfinite(b) or not math.isfinite(d):
            raise ValueError(f"non-finite B/D for {day}; do not silently drop")
        raw_groups.setdefault(str(row["city"]), []).append((b, d))
    absent = sorted(set(expected_cities or []) - set(raw_groups), key=utf8_key)
    groups = {c: (np.array([x[0] for x in vals], dtype=np.float64),
                  np.array([x[1] for x in vals], dtype=np.float64)) for c, vals in raw_groups.items()}
    sizes = {c: len(v[0]) for c, v in groups.items()}
    theta, se = ratio_and_se(groups)
    base = {
        "n_days": len(rows), "city_sizes": dict(sorted(sizes.items())), "absent_expected_cities": absent,
        "theta_hat": theta, "se": se, "bootstrap_seed": seed, "bootstrap_replicates": replicates,
        "interval_quantile": BONFERRONI_TAIL_QUANTILE,
    }
    reasons = []
    if absent:
        reasons.append("one or more expected city strata have no evaluable days; estimand scope changed")
    if any(n == 1 for n in sizes.values()):
        reasons.append("a city has effective n=1")
    if not math.isfinite(theta) or not math.isfinite(se) or se <= 0:
        reasons.append("nonpositive denominator, zero SE, or non-finite original statistic")
    if reasons:
        return {**base, "usable": False, "reasons": reasons, "ci_low": -math.inf, "ci_high": math.inf,
                "p_raw_approx": 1.0, "p_adj_approx": 1.0, "invalid_bootstrap_replicates": replicates}

    if bundle is None:
        bundle = make_index_bundle(sizes, replicates, seed)
    if bundle.replicates != replicates or bundle.seed != seed or set(bundle.cities) != set(sizes):
        raise ValueError("bootstrap index bundle does not match effect")
    for city in bundle.cities:
        if bundle.indices[city].shape != (replicates, sizes[city]):
            raise ValueError("bootstrap index shape does not match effect")

    n_total = sum(sizes.values())
    numerator = np.zeros(replicates, dtype=np.float64)
    denominator = np.zeros(replicates, dtype=np.float64)
    selected: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    for city in bundle.cities:
        b, d = groups[city]
        idx = bundle.indices[city]
        bs, ds = b[idx], d[idx]
        selected[city] = (bs, ds)
        w = sizes[city] / n_total
        denominator += w * np.mean(bs, axis=1)
        numerator += w * np.mean(ds, axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        theta_star = numerator / denominator
    variance = np.zeros(replicates, dtype=np.float64)
    for city in bundle.cities:
        bs, ds = selected[city]
        w = sizes[city] / n_total
        residual = ds - theta_star[:, None] * bs
        variance += (w * w) * np.var(residual, axis=1, ddof=1) / sizes[city]
    with np.errstate(divide="ignore", invalid="ignore"):
        se_star = np.sqrt(variance) / denominator
        t_star = (theta_star - theta) / se_star
    invalid = (~np.isfinite(t_star)) | (~np.isfinite(se_star)) | (se_star <= 0) | (denominator <= 0)
    invalid_count = int(np.sum(invalid))
    if invalid_count:
        return {**base, "usable": False,
                "reasons": ["at least one bootstrap replicate had denominator<=0, SE*=0, or non-finite value"],
                "bootstrap_index_sha256": bundle.sha256, "ci_low": -math.inf, "ci_high": math.inf,
                "p_raw_approx": 1.0, "p_adj_approx": 1.0,
                "invalid_bootstrap_replicates": invalid_count}
    abs_t = np.sort(np.abs(t_star))
    quantile_index = math.ceil(BONFERRONI_TAIL_QUANTILE * replicates) - 1
    q = float(abs_t[quantile_index])
    t_obs = theta / se
    p_raw = (1 + int(np.sum(np.abs(t_star) >= abs(t_obs)))) / (replicates + 1)
    return {
        **base, "usable": True, "reasons": [], "bootstrap_index_sha256": bundle.sha256,
        "quantile_zero_based_index": quantile_index, "q": q,
        "ci_low": theta - q * se, "ci_high": theta + q * se,
        "p_raw_approx": p_raw, "p_adj_approx": min(1.0, 4 * p_raw),
        "invalid_bootstrap_replicates": 0,
    }


def analyze_family(day_rows: list[dict[str, str | float]], *, replicates: int = BOOTSTRAP_REPLICATES,
                   seed: int = BOOTSTRAP_SEED, expected_cities: Iterable[str] | None = None) -> dict:
    if expected_cities is None:
        expected_cities = EXPECTED_CITIES
    output: dict[str, dict] = {}
    rows_by_effect: dict[tuple[str, str], list[dict[str, str | float]]] = {}
    signature_by_effect: dict[tuple[str, str], tuple[tuple[str, str], ...]] = {}
    for model, comparison in FAMILY:
        rows = [r for r in day_rows if r["model"] == model and r["comparison"] == comparison]
        rows_by_effect[(model, comparison)] = rows
        signature_by_effect[(model, comparison)] = tuple(sorted(
            ((str(r["city"]), str(r["vehicle_day"])) for r in rows),
            key=lambda x: (utf8_key(x[0]), utf8_key(x[1])),
        ))

    # Within a model, both registered comparisons must use exactly the same days.
    for model in ("wayformer", "autobot"):
        if signature_by_effect[(model, "S0")] != signature_by_effect[(model, "Bstar")]:
            raise ValueError(f"{model} S0 and Bstar comparisons do not use identical vehicle-days")

    # Exact eligibility signatures share an index bundle. Different signatures
    # draw sequentially from one PCG64 stream instead of restarting the seed and
    # accidentally forcing identical relative indices for unequal samples.
    signatures = sorted({s for s in signature_by_effect.values() if s}, key=repr)
    stream = np.random.Generator(np.random.PCG64(seed))
    bundle_by_signature: dict[tuple[tuple[str, str], ...], IndexBundle] = {}
    for signature in signatures:
        sizes: dict[str, int] = {}
        for city, _ in signature:
            sizes[city] = sizes.get(city, 0) + 1
        bundle_by_signature[signature] = make_index_bundle(sizes, replicates, seed, rng=stream)

    for model, comparison in FAMILY:
        key = f"{model}:{comparison}"
        rows = rows_by_effect[(model, comparison)]
        if not rows:
            output[key] = {
                "usable": False, "family_position_retained": True, "reasons": ["missing model/comparison"],
                "p_raw_approx": 1.0, "p_adj_approx": 1.0, "ci_low": -math.inf, "ci_high": math.inf,
            }
            continue
        output[key] = analyze_effect(
            rows, replicates=replicates, seed=seed, expected_cities=expected_cities,
            bundle=bundle_by_signature[signature_by_effect[(model, comparison)]],
        )
        output[key]["family_position_retained"] = True
    return output


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader(); writer.writerows(rows)


def json_safe(value):
    """Convert infinities/NaNs to explicit strings so output remains strict JSON."""
    if isinstance(value, float) and not math.isfinite(value):
        if math.isnan(value):
            return "NaN"
        return "Infinity" if value > 0 else "-Infinity"
    if isinstance(value, dict):
        return {k: json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(v) for v in value]
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--window-results", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--replicates", type=int, default=BOOTSTRAP_REPLICATES)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    day_rows = aggregate_window_rows(read_csv(args.window_results))
    day_path = args.output_dir / "b_line_day_effects.csv"
    write_csv(day_path, day_rows)
    result = {
        "schema_version": "stat-inference-v1-candidate",
        "source": {"path": str(args.window_results), "sha256": sha256_file(args.window_results)},
        "day_table": {"path": str(day_path), "sha256": sha256_file(day_path)},
        "family": analyze_family(day_rows, replicates=args.replicates),
    }
    (args.output_dir / "stat_inference.json").write_text(
        json.dumps(json_safe(result), ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
