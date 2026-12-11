#!/usr/bin/env python3
"""Small candidate calibration screen for rank association intervals.

Artificial identities and synthetic outcomes only. No project metadata, DB,
prediction, oracle ledger, confirmation outcome, server, or third-party package.
Python 3.9, single process. This is not a method-adoption or coverage proof.
"""

import argparse
import hashlib
import json
import math
import random
import time
from collections import Counter
from pathlib import Path


SEED = 20261022
OUTER = 50
INNER = 499
PARAMETERS = 6
WALL_BUDGET_SECONDS = 180
SOFT_DEADLINE_SECONDS = 178
SCENARIOS = ("independent_day", "strong_crossed_vehicle_date")
METHODS = ("iid_day_bootstrap", "pigeonhole_vehicle_date")


def canonical_bytes(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def artificial_layout():
    # Entirely artificial: counts are test dimensions, not copied memberships.
    return [
        {"row": i, "vehicle": "synthetic-v%02d" % (i % 27), "date": "synthetic-date%02d" % (i % 86)}
        for i in range(243)
    ]


def prepare(out_dir):
    layout = artificial_layout()
    layout_path = out_dir / "ARTIFICIAL_LAYOUT_V0_1.json"
    layout_path.write_bytes(json.dumps(layout, ensure_ascii=False, indent=2, sort_keys=True).encode("utf-8") + b"\n")
    manifest = {
        "schema_version": "rank-calibration-design-v1",
        "status": "DRAFT_NOT_APPROVED",
        "seed": SEED,
        "single_process": True,
        "wall_budget_seconds": WALL_BUDGET_SECONDS,
        "soft_deadline_seconds": SOFT_DEADLINE_SECONDS,
        "outer_replicates": OUTER,
        "inner_replicates": INNER,
        "parameters": PARAMETERS,
        "methods": list(METHODS),
        "scenarios": {
            "independent_day": {
                "X": "iid N(0,1) per day",
                "Y_p": "iid N(0,1) per day and parameter, independent of X",
            },
            "strong_crossed_vehicle_date": {
                "X": "vehicle N(0,0.9^2)+date N(0,0.7^2)+day N(0,0.4^2)",
                "Y_p": "parameter-specific independent vehicle/date/day effects with same scales; all independent of X",
            },
        },
        "transform": "H=2+Phi(X); U_p=Phi(Y_p), hence H>U_p",
        "truth": "population Spearman(H,U_p)=0 exactly because X is independent of every Y_p; sample rho is not truth",
        "intervals": {
            "basic_95": "[2*rho_hat-q_0.975, 2*rho_hat-q_0.025]",
            "bonferroni_six": "per-parameter alpha=0.05/6; tails=0.05/12",
            "tail_resolution_warning": "499 inner draws leave about 2 observations in each Bonferroni tail",
        },
        "randomness_contract": (
            "Each scenario/outer has a deterministic DGP seed. Each inner replicate has one deterministic seed; "
            "iid-day weights are generated first and pigeonhole vehicle/date weights second. Within each method "
            "the exact same weight tuple is shared by all six parameters. Ranks are recomputed from weighted samples."
        ),
        "layout": {
            "path": layout_path.name,
            "rows": 243,
            "artificial_vehicle_tokens": 27,
            "artificial_dates": 86,
            "sha256": sha256_bytes(layout_path.read_bytes()),
            "canonical_content_sha256": sha256_bytes(canonical_bytes(layout)),
        },
        "prohibitions": [
            "no real metadata or outcomes",
            "no seed selection",
            "no DGP adjustment after results",
            "no coverage or validity pass claim from 50 outer replicates",
        ],
    }
    manifest_path = out_dir / "CALIBRATION_DESIGN_MANIFEST_V0_1.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "prepared", "manifest_sha256": sha256_bytes(manifest_path.read_bytes()), "layout_sha256": manifest["layout"]["sha256"]}, sort_keys=True))


def normal_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def midranks(values, weights):
    total = sum(weights)
    if total <= 0:
        return None, "empty_weight"
    order = sorted((values[i], i, weights[i]) for i in range(len(values)) if weights[i] > 0)
    ranks = [None] * len(values)
    cumulative = 0
    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and order[end][0] == order[start][0]:
            end += 1
        group_weight = sum(order[j][2] for j in range(start, end))
        rank = cumulative + (group_weight + 1.0) / 2.0
        for j in range(start, end):
            ranks[order[j][1]] = rank
        cumulative += group_weight
        start = end
    return ranks, None


def weighted_spearman(x, y, weights):
    rx, reason = midranks(x, weights)
    if reason:
        return None, reason
    ry, reason = midranks(y, weights)
    if reason:
        return None, reason
    active = [(rx[i], ry[i], weights[i]) for i in range(len(weights)) if weights[i] > 0]
    total = sum(w for _a, _b, w in active)
    mx = sum(a * w for a, _b, w in active) / total
    my = sum(b * w for _a, b, w in active) / total
    sx = sum(w * (a - mx) ** 2 for a, _b, w in active)
    sy = sum(w * (b - my) ** 2 for _a, b, w in active)
    if sx == 0.0:
        return None, "constant_H"
    if sy == 0.0:
        return None, "constant_U"
    return sum(w * (a - mx) * (b - my) for a, b, w in active) / math.sqrt(sx * sy), None


def dgp(layout, scenario, rng):
    vehicles = sorted({r["vehicle"] for r in layout})
    dates = sorted({r["date"] for r in layout})
    if scenario == "independent_day":
        x = [rng.gauss(0.0, 1.0) for _ in layout]
        ys = [[rng.gauss(0.0, 1.0) for _ in layout] for _ in range(PARAMETERS)]
    elif scenario == "strong_crossed_vehicle_date":
        xv = {v: rng.gauss(0.0, 0.9) for v in vehicles}
        xd = {d: rng.gauss(0.0, 0.7) for d in dates}
        x = [xv[r["vehicle"]] + xd[r["date"]] + rng.gauss(0.0, 0.4) for r in layout]
        ys = []
        for _p in range(PARAMETERS):
            yv = {v: rng.gauss(0.0, 0.9) for v in vehicles}
            yd = {d: rng.gauss(0.0, 0.7) for d in dates}
            ys.append([yv[r["vehicle"]] + yd[r["date"]] + rng.gauss(0.0, 0.4) for r in layout])
    else:
        raise ValueError(scenario)
    h = [2.0 + normal_cdf(v) for v in x]
    us = [[normal_cdf(v) for v in y] for y in ys]
    if any(u >= hv for hv, series in zip(h, zip(*us)) for u in series):
        raise AssertionError("H>U construction failed")
    return h, us


def iid_weights(n, rng):
    counts = [0] * n
    for _ in range(n):
        counts[rng.randrange(n)] += 1
    return tuple(counts)


def pigeonhole_weights(layout, rng):
    vehicles = sorted({r["vehicle"] for r in layout})
    dates = sorted({r["date"] for r in layout})
    vc = Counter(vehicles[rng.randrange(len(vehicles))] for _ in vehicles)
    dc = Counter(dates[rng.randrange(len(dates))] for _ in dates)
    return tuple(vc[r["vehicle"]] * dc[r["date"]] for r in layout)


def quantile(values, probability):
    ordered = sorted(values)
    if not ordered:
        return None
    # Linear interpolation on positions 0..n-1; fixed before running.
    pos = probability * (len(ordered) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return ordered[lo]
    fraction = pos - lo
    return ordered[lo] * (1.0 - fraction) + ordered[hi] * fraction


def basic_interval(theta, boot, alpha):
    low_q = quantile(boot, alpha / 2.0)
    high_q = quantile(boot, 1.0 - alpha / 2.0)
    if low_q is None or high_q is None:
        return None
    return [2.0 * theta - high_q, 2.0 * theta - low_q]


def wilson(count, total, z=1.959963984540054):
    if total == 0:
        return [None, None]
    p = count / total
    den = 1.0 + z * z / total
    center = (p + z * z / (2.0 * total)) / den
    half = z * math.sqrt(p * (1.0 - p) / total + z * z / (4.0 * total * total)) / den
    return [center - half, center + half]


def empty_accumulator():
    return {
        method: {
            "completed_outer": 0,
            "basic_95_cover_counts": [0] * PARAMETERS,
            "bonferroni_cover_counts": [0] * PARAMETERS,
            "simultaneous_bonferroni_cover_count": 0,
            "outer_degenerate_reasons": [Counter() for _ in range(PARAMETERS)],
            "inner_degenerate_reasons": [Counter() for _ in range(PARAMETERS)],
        }
        for method in METHODS
    }


def serialize_accumulators(accumulators):
    result = {}
    for scenario, methods in accumulators.items():
        result[scenario] = {}
        for method, acc in methods.items():
            n = acc["completed_outer"]
            result[scenario][method] = {
                "completed_outer": n,
                "basic_95_cover_counts": acc["basic_95_cover_counts"],
                "basic_95_cover_rates": [c / n if n else None for c in acc["basic_95_cover_counts"]],
                "basic_95_binomial_wilson": [wilson(c, n) for c in acc["basic_95_cover_counts"]],
                "bonferroni_cover_counts": acc["bonferroni_cover_counts"],
                "bonferroni_cover_rates": [c / n if n else None for c in acc["bonferroni_cover_counts"]],
                "bonferroni_binomial_wilson": [wilson(c, n) for c in acc["bonferroni_cover_counts"]],
                "simultaneous_bonferroni_cover_count": acc["simultaneous_bonferroni_cover_count"],
                "simultaneous_bonferroni_cover_rate": acc["simultaneous_bonferroni_cover_count"] / n if n else None,
                "simultaneous_bonferroni_binomial_wilson": wilson(acc["simultaneous_bonferroni_cover_count"], n),
                "outer_degenerate_reasons": [dict(c) for c in acc["outer_degenerate_reasons"]],
                "inner_degenerate_reasons": [dict(c) for c in acc["inner_degenerate_reasons"]],
            }
    return result


def write_partial(out_dir, manifest_hash, accumulators, status, elapsed, note):
    payload = {
        "schema_version": "rank-calibration-screen-v1",
        "status": status,
        "design_manifest_sha256": manifest_hash,
        "truth": "all six population Spearman parameters are exactly zero by X/Y independence",
        "results": serialize_accumulators(accumulators),
        "elapsed_seconds": elapsed,
        "note": note,
        "limitations": [
            "50 outer replicates give wide Monte Carlo uncertainty; no non-significant deviation is a pass.",
            "499 inner replicates give coarse Bonferroni-tail resolution (about two draws per tail).",
            "Synthetic calibration does not establish validity for real confirmation outcomes or dependencies.",
            "The prior positive relationship example was synthetic by construction, not evidence of real-model learnability.",
        ],
    }
    path = out_dir / "CALIBRATION_SCREEN_RESULTS_V0_1.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


def run(out_dir):
    manifest_path = out_dir / "CALIBRATION_DESIGN_MANIFEST_V0_1.json"
    layout_path = out_dir / "ARTIFICIAL_LAYOUT_V0_1.json"
    if not manifest_path.is_file() or not layout_path.is_file():
        raise RuntimeError("run --prepare first")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if sha256_bytes(layout_path.read_bytes()) != manifest["layout"]["sha256"]:
        raise RuntimeError("layout hash mismatch")
    layout = json.loads(layout_path.read_text(encoding="utf-8"))
    manifest_hash = sha256_bytes(manifest_path.read_bytes())
    accumulators = {scenario: empty_accumulator() for scenario in SCENARIOS}
    start = time.perf_counter()
    deadline = start + SOFT_DEADLINE_SECONDS
    completed_all = True

    for scenario_index, scenario in enumerate(SCENARIOS):
        for outer in range(OUTER):
            if time.perf_counter() >= deadline:
                completed_all = False
                break
            dgp_seed = SEED + 1_000_000 * scenario_index + outer
            h, us = dgp(layout, scenario, random.Random(dgp_seed))
            ones = (1,) * len(layout)
            theta = []
            outer_reasons = []
            for p in range(PARAMETERS):
                value, reason = weighted_spearman(h, us[p], ones)
                theta.append(value)
                outer_reasons.append(reason)

            boot = {method: [[] for _ in range(PARAMETERS)] for method in METHODS}
            inner_reasons = {method: [Counter() for _ in range(PARAMETERS)] for method in METHODS}
            inner_complete = True
            for inner in range(INNER):
                if inner % 25 == 0 and time.perf_counter() >= deadline:
                    inner_complete = False
                    completed_all = False
                    break
                inner_seed = SEED + 10_000_000 * scenario_index + 10_000 * outer + inner
                inner_rng = random.Random(inner_seed)
                weights_by_method = {
                    "iid_day_bootstrap": iid_weights(len(layout), inner_rng),
                    "pigeonhole_vehicle_date": pigeonhole_weights(layout, inner_rng),
                }
                for method in METHODS:
                    weights = weights_by_method[method]
                    for p in range(PARAMETERS):
                        value, reason = weighted_spearman(h, us[p], weights)
                        if reason:
                            inner_reasons[method][p][reason] += 1
                        else:
                            boot[method][p].append(value)
            if not inner_complete:
                break

            for method in METHODS:
                acc = accumulators[scenario][method]
                acc["completed_outer"] += 1
                basic_ok = []
                bonf_ok = []
                for p in range(PARAMETERS):
                    if outer_reasons[p]:
                        acc["outer_degenerate_reasons"][p][outer_reasons[p]] += 1
                    acc["inner_degenerate_reasons"][p].update(inner_reasons[method][p])
                    basic = basic_interval(theta[p], boot[method][p], 0.05)
                    bonf = basic_interval(theta[p], boot[method][p], 0.05 / PARAMETERS)
                    b_ok = basic is not None and basic[0] <= 0.0 <= basic[1]
                    f_ok = bonf is not None and bonf[0] <= 0.0 <= bonf[1]
                    basic_ok.append(b_ok)
                    bonf_ok.append(f_ok)
                    acc["basic_95_cover_counts"][p] += int(b_ok)
                    acc["bonferroni_cover_counts"][p] += int(f_ok)
                acc["simultaneous_bonferroni_cover_count"] += int(all(bonf_ok))

            write_partial(
                out_dir, manifest_hash, accumulators, "running_partial",
                time.perf_counter() - start,
                "Checkpoint after a complete outer replicate; do not interpret until terminal status.",
            )
        if not completed_all:
            break

    elapsed = time.perf_counter() - start
    status = "completed_candidate_screen" if completed_all else "partial_wall_budget"
    note = (
        "Small preliminary calibration screen only. Report Monte Carlo intervals and degeneration; do not label a method passed."
        if completed_all else
        "Stopped at the fixed wall budget with only completed outer replicates retained; budget was not expanded."
    )
    result_path = write_partial(out_dir, manifest_hash, accumulators, status, elapsed, note)
    run_manifest = {
        "schema_version": "rank-calibration-run-manifest-v1",
        "status": status,
        "design_manifest": {"path": manifest_path.name, "sha256": manifest_hash},
        "script": {"path": Path(__file__).name, "sha256": sha256_bytes(Path(__file__).read_bytes())},
        "output": {"path": result_path.name, "sha256": sha256_bytes(result_path.read_bytes())},
        "elapsed_seconds": elapsed,
    }
    (out_dir / "CALIBRATION_RUN_MANIFEST_V0_1.json").write_text(
        json.dumps(run_manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({"status": status, "elapsed_seconds": elapsed, "result_sha256": run_manifest["output"]["sha256"]}, sort_keys=True))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("prepare", "run"))
    args = parser.parse_args()
    out_dir = Path(__file__).resolve().parent
    if args.mode == "prepare":
        prepare(out_dir)
    else:
        run(out_dir)


if __name__ == "__main__":
    main()

