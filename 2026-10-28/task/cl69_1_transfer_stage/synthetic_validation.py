#!/usr/bin/env python3
"""CPU-only synthetic validation for the frozen B-line output layer.

This script does not touch nuPlan data.  It deliberately separates the
pre-registered independent finite-variance release scenario from dependence
stress scenarios that are not expected to retain nominal coverage.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from pathlib import Path

import numpy as np

from stat_inference import analyze_effect, make_index_bundle


CITY_COUNTS = {"boston": 21, "las_vegas": 141, "pittsburgh": 19, "singapore": 40, "未认证": 22}
FAMILY_SIZE = 4
OUTER_SEED = 20261022


def read_confirmation_structure(path: Path | None) -> list[dict[str, str]]:
    if path is None:
        rows = []
        for city, n in CITY_COUNTS.items():
            rows.extend({"city": city, "vehicle_day": f"{city}-{i:03d}", "date": f"date-{i:03d}",
                         "vehicle": f"vehicle-{i:03d}"} for i in range(n))
        return rows
    rows = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            day = row["vehicle_day"]
            date, vehicle = day.split("_veh-", 1)
            rows.append({"city": row["city"], "vehicle_day": day, "date": date, "vehicle": vehicle})
    counts = {city: sum(r["city"] == city for r in rows) for city in CITY_COUNTS}
    if counts != CITY_COUNTS:
        raise ValueError(f"confirmation city counts do not match frozen plan: {counts}")
    return sorted(rows, key=lambda r: (r["city"].encode("utf-8"), r["vehicle_day"].encode("utf-8")))


def simulate_family(structure: list[dict[str, str]], effect: float, scenario: str,
                    rng: np.random.Generator) -> list[list[dict]]:
    n = len(structure)
    city_levels = {city: rng.normal(0, 0.08) for city in CITY_COUNTS}
    day_latent = rng.normal(0, 1, n)
    # Positive, heterogeneous baseline with a shared J0 source across all four comparisons.
    log_b = np.array([math.log(1.7) + city_levels[r["city"]] for r in structure])
    b = np.exp(log_b + 0.18 * rng.normal(size=n))

    if scenario == "iid_normal":
        common = 0.04 * day_latent + 0.03 * rng.normal(size=n)
    elif scenario == "iid_heavy_tail":
        common = 0.035 * rng.standard_t(df=3, size=n)
    elif scenario == "skew_shared_j0":
        common = 0.035 * (rng.lognormal(0, 0.7, size=n) - math.exp(0.7**2 / 2)) + 0.02 * (b - b.mean())
    elif scenario == "sparse_swap":
        active = rng.random(n) < 0.25
        common = active * (0.08 * day_latent + 0.04 * rng.normal(size=n))
    elif scenario == "vehicle_date_dependence":
        vehicles = sorted({r["vehicle"] for r in structure})
        dates = sorted({r["date"] for r in structure})
        vlatent = {v: rng.normal(0, 0.045) for v in vehicles}
        dlatent = {d: rng.normal(0, 0.035) for d in dates}
        common = np.array([vlatent[r["vehicle"]] + dlatent[r["date"]] for r in structure])
        common += 0.015 * rng.normal(size=n)
    else:
        raise ValueError(f"unknown scenario {scenario}")

    family = []
    for parameter in range(FAMILY_SIZE):
        # Correlated, non-identical effects: shared common term plus parameter-specific noise.
        noise = common + 0.025 * rng.normal(size=n) + (parameter - 1.5) * 0.002 * day_latent
        d = effect * b + noise
        family.append([
            {"city": row["city"], "vehicle_day": row["vehicle_day"], "B": float(b[i]), "D": float(d[i])}
            for i, row in enumerate(structure)
        ])
    return family


def run_scenario(structure: list[dict[str, str]], scenario: str, effect: float, outer: int,
                 replicates: int, rng: np.random.Generator) -> dict:
    city_sizes = dict(CITY_COUNTS)
    bundle = make_index_bundle(city_sizes, replicates=replicates)
    family_miss = 0
    family_false_positive = 0
    all_usable = 0
    widths: list[float] = []
    started = time.perf_counter()
    for _ in range(outer):
        effects = simulate_family(structure, effect, scenario, rng)
        results = [analyze_effect(rows, replicates=replicates, bundle=bundle,
                                  expected_cities=CITY_COUNTS) for rows in effects]
        usable = all(r["usable"] for r in results)
        all_usable += int(usable)
        if not usable:
            family_miss += 1
            continue
        covered = all(r["ci_low"] <= effect <= r["ci_high"] for r in results)
        family_miss += int(not covered)
        if effect == 0:
            family_false_positive += int(any(r["ci_low"] > 0 or r["ci_high"] < 0 for r in results))
        widths.extend(r["ci_high"] - r["ci_low"] for r in results)
    elapsed = time.perf_counter() - started
    error_rate = family_miss / outer
    mcse = math.sqrt(error_rate * (1 - error_rate) / outer)
    fwer = family_false_positive / outer if effect == 0 else None
    return {
        "scenario": scenario, "effect": effect, "outer": outer, "bootstrap_replicates": replicates,
        "all_four_usable": all_usable, "family_noncoverage_rate": error_rate,
        "family_noncoverage_mcse": mcse, "family_false_positive_rate": fwer,
        "mean_marginal_interval_width": float(np.mean(widths)) if widths else None,
        "elapsed_seconds": elapsed, "bootstrap_index_sha256": bundle.sha256,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--confirmation-manifest", type=Path)
    parser.add_argument("--outer", type=int, default=2000)
    parser.add_argument("--replicates", type=int, default=10_000)
    parser.add_argument("--scenarios", nargs="+", default=["iid_normal", "iid_heavy_tail", "skew_shared_j0", "sparse_swap", "vehicle_date_dependence"])
    parser.add_argument("--effects", nargs="+", type=float, default=[0.0, 0.005, 0.01, 0.02])
    args = parser.parse_args()
    structure = read_confirmation_structure(args.confirmation_manifest)
    rng = np.random.Generator(np.random.PCG64(OUTER_SEED))
    results = []
    for scenario in args.scenarios:
        for effect in args.effects:
            results.append(run_scenario(structure, scenario, effect, args.outer, args.replicates, rng))
    threshold = 0.05 + 3 * math.sqrt(0.05 * 0.95 / 2000)
    iid_null = next((r for r in results if r["scenario"] == "iid_normal" and r["effect"] == 0), None)
    release = None if args.outer != 2000 or args.replicates != 10_000 or iid_null is None else (
        iid_null["family_false_positive_rate"] <= threshold and iid_null["all_four_usable"] == 2000
    )
    payload = {
        "schema_version": "synthetic-validation-v1", "outer_seed": OUTER_SEED,
        "frozen_city_counts": CITY_COUNTS, "release_threshold": threshold,
        "formal_scale_completed": args.outer == 2000 and args.replicates == 10_000,
        "independent_finite_variance_release_gate_passed": release,
        "note": "dependence scenarios are failure stresses, not nominal-coverage requirements",
        "results": results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
