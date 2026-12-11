#!/usr/bin/env python3
"""Minimal synthetic falsification checks for the headroom ordinal candidate.

No project data, database, prediction, oracle ledger, or server access is used.
Compatible with Python 3.9 and intentionally single-process.
"""

import hashlib
import json
import math
import random
from pathlib import Path


SEED = 20261022
SCHEMA = "headroom-ordinal-minimal-synthetic-v1"


def mean(values):
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def midranks(values):
    """One-based average ranks; exact ties receive the same midrank."""
    order = sorted(range(len(values)), key=lambda i: (values[i], i))
    ranks = [0.0] * len(values)
    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and values[order[end]] == values[order[start]]:
            end += 1
        rank = ((start + 1) + end) / 2.0
        for pos in range(start, end):
            ranks[order[pos]] = rank
        start = end
    return ranks


def pearson(x, y):
    if len(x) != len(y) or len(x) < 2:
        return None
    mx, my = mean(x), mean(y)
    dx = [v - mx for v in x]
    dy = [v - my for v in y]
    sx = sum(v * v for v in dx)
    sy = sum(v * v for v in dy)
    if sx == 0.0 or sy == 0.0:
        return None
    return sum(a * b for a, b in zip(dx, dy)) / math.sqrt(sx * sy)


def spearman(x, y):
    """Spearman via Pearson correlation of midranks; constant => None/NA."""
    return pearson(midranks(x), midranks(y))


def aggregate_windows(rows, value):
    """window -> equal recording means -> equal vehicle-day means."""
    by_recording = {}
    for row in rows:
        key = (row["vehicle_day"], row["recording_id"])
        by_recording.setdefault(key, []).append(float(row[value]))
    recording_means = {key: mean(vals) for key, vals in by_recording.items()}
    by_day = {}
    for (day, _recording), val in recording_means.items():
        by_day.setdefault(day, []).append(val)
    return {day: mean(vals) for day, vals in sorted(by_day.items())}


def exact_uniform_legal_gain(legal_gains):
    if not legal_gains:
        return 0.0, "structural_noop"
    return mean(legal_gains), "uniform_over_legal_swaps"


def assert_close(actual, expected, tol=1e-12):
    if actual is None or abs(actual - expected) > tol:
        raise AssertionError("expected %r, got %r" % (expected, actual))


def basic_semantic_checks():
    ranks = midranks([10, 20, 20, 40])
    if ranks != [1.0, 2.5, 2.5, 4.0]:
        raise AssertionError("midrank failure")
    assert_close(spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)
    assert_close(spearman([1, 2, 3, 4], [40, 30, 20, 10]), -1.0)
    if spearman([1, 1, 1], [1, 2, 3]) is not None:
        raise AssertionError("constant H must be NA")
    if spearman([1, 2, 3], [7, 7, 7]) is not None:
        raise AssertionError("constant U must be NA")

    rows = [
        {"vehicle_day": "d1", "recording_id": "r1", "v": 0},
        {"vehicle_day": "d1", "recording_id": "r1", "v": 2},
        {"vehicle_day": "d1", "recording_id": "r2", "v": 9},
        {"vehicle_day": "d2", "recording_id": "r3", "v": 4},
    ]
    day = aggregate_windows(rows, "v")
    assert_close(day["d1"], 5.0)  # mean(mean(0,2), mean(9)), not 11/3
    assert_close(day["d2"], 4.0)
    return {
        "midrank_vector": ranks,
        "spearman_increasing": 1.0,
        "spearman_decreasing": -1.0,
        "constant_H": "NA",
        "constant_U": "NA",
        "aggregation_day_values": day,
        "naive_window_weighted_d1_for_contrast": 11.0 / 3.0,
    }


def counterexamples():
    rows = []
    for h in (1.0, 2.0):
        cases = {
            "raw_U_order_D_zero": {
                "legal_gains": [h, h / 4.0, -h / 4.0, 0.0],
                "policy_gains": [h / 4.0],
            },
            "raw_U_constant_D_order": {
                "legal_gains": [h, 0.5, 1.5 - 1.4 * h, 0.0],
                "policy_gains": [0.5],
            },
            "family_average_masks_harm": {
                "legal_gains": [h, 0.8 * h, -0.4 * h, 0.0],
                "policy_gains": [0.8 * h, -0.4 * h],
            },
        }
        for name, case in cases.items():
            legal = case["legal_gains"]
            if not legal or max(legal) != h:
                raise AssertionError("H must equal exact legal maximum")
            if any(gain > h + 1e-12 for gain in legal + case["policy_gains"]):
                raise AssertionError("policy/legal gain exceeded H")
            r_swap, mode = exact_uniform_legal_gain(legal)
            if mode != "uniform_over_legal_swaps":
                raise AssertionError("legal zero was confused with structural noop")
            for idx, u in enumerate(case["policy_gains"]):
                rows.append({
                    "case": name,
                    "H": h,
                    "policy": idx + 1,
                    "U": u,
                    "R_swap": r_swap,
                    "D": u - r_swap,
                    "legal_action_count": len(legal),
                    "contains_legal_zero_gain": 0.0 in legal,
                    "pmf_mode": mode,
                })
    noop_r, noop_mode = exact_uniform_legal_gain([])
    if noop_r != 0.0 or noop_mode != "structural_noop":
        raise AssertionError("structural noop handling failed")

    summaries = {}
    for name in sorted(set(row["case"] for row in rows)):
        case_rows = [row for row in rows if row["case"] == name]
        by_policy = {}
        for policy in sorted(set(row["policy"] for row in case_rows)):
            selected = [row for row in case_rows if row["policy"] == policy]
            by_policy[str(policy)] = {
                "rho_H_U": spearman([r["H"] for r in selected], [r["U"] for r in selected]),
                "rho_H_D": spearman([r["H"] for r in selected], [r["D"] for r in selected]),
                "values": selected,
            }
        summaries[name] = by_policy
    return {"cases": summaries, "separate_structural_noop": {"R_swap": noop_r, "pmf_mode": noop_mode}}


def noop_sensitivity():
    full = [
        {"day": "d0", "H": 0.0, "U": 0.0, "legal": False},
        {"day": "d1", "H": 1.0, "U": 0.4, "legal": True},
        {"day": "d2", "H": 2.0, "U": 0.8, "legal": True},
        {"day": "d3", "H": 3.0, "U": 0.7, "legal": True},
    ]
    eligible = [r for r in full if r["legal"]]
    return {
        "full_population": {"n": len(full), "rho_H_U": spearman([r["H"] for r in full], [r["U"] for r in full])},
        "legal_swap_population": {"n": len(eligible), "rho_H_U": spearman([r["H"] for r in eligible], [r["U"] for r in eligible])},
        "interpretation": "Different populations; neither estimate substitutes for the other.",
    }


def relationship_examples(rng):
    positive = []
    shared = []
    for i in range(60):
        opportunity = 1 + (i % 5)
        baseline = 0.8 + 0.15 * opportunity + rng.uniform(-0.04, 0.04)

        h_pos = 0.25 * opportunity + rng.uniform(0.0, 0.08)
        r_pos = 0.05 * opportunity + rng.uniform(-0.02, 0.02)
        u_pos = min(h_pos, 0.62 * h_pos + rng.uniform(-0.025, 0.025))
        positive.append({"H": h_pos, "U": u_pos, "R": r_pos, "L": opportunity, "B": baseline})

        # No direct H->U term: both are generated from baseline/opportunity.
        h_shared = 0.42 * baseline + 0.10 * opportunity + rng.uniform(-0.025, 0.025)
        u_shared = 0.20 * baseline + 0.045 * opportunity + rng.uniform(-0.025, 0.025)
        r_shared = 0.18 * baseline + 0.040 * opportunity + rng.uniform(-0.02, 0.02)
        u_shared = min(h_shared, u_shared)
        r_shared = min(h_shared, r_shared)
        shared.append({"H": h_shared, "U": u_shared, "R": r_shared, "L": opportunity, "B": baseline})

    def diagnostics(rows):
        raw = spearman([r["H"] for r in rows], [r["U"] for r in rows])
        chance = spearman([r["H"] for r in rows], [r["R"] for r in rows])
        directed = spearman([r["H"] for r in rows], [r["U"] - r["R"] for r in rows])
        within = []
        for level in sorted(set(r["L"] for r in rows)):
            group = [r for r in rows if r["L"] == level]
            within.append({"opportunity": level, "n": len(group), "rho_H_U": spearman([r["H"] for r in group], [r["U"] for r in group])})
        return {"n": len(rows), "rho_H_U_raw": raw, "rho_H_Rswap": chance, "rho_H_D": directed, "within_opportunity": within}

    return {
        "positive_learnable_relation": diagnostics(positive),
        "shared_baseline_opportunity_only": diagnostics(shared),
        "limits": [
            "Raw rho can detect held-out ordinal association.",
            "H-Rswap, H-D, and opportunity strata can expose alternative explanations but do not prove independent information.",
            "Neither positive rho nor these diagnostics establish causality or positive/practical utility.",
        ],
    }


def main():
    out_dir = Path(__file__).resolve().parent
    rng = random.Random(SEED)
    result = {
        "schema_version": SCHEMA,
        "seed": SEED,
        "scope": "synthetic_only_no_project_data_no_server",
        "basic_semantics": basic_semantic_checks(),
        "noop_sensitivity": noop_sensitivity(),
        "counterexamples": counterexamples(),
        "relationship_examples": relationship_examples(rng),
        "overall_conclusion": (
            "Checks support the intended arithmetic and show that raw rank association answers a held-out association question only. "
            "Opportunity/baseline diagnostics can reveal, but cannot by themselves eliminate, alternative coupling explanations."
        ),
    }
    result_path = out_dir / "MINIMAL_SYNTHETIC_RESULTS_V0_1.json"
    result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    script_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result_hash = hashlib.sha256(result_path.read_bytes()).hexdigest()
    manifest = {
        "schema_version": "headroom-ordinal-minimal-manifest-v1",
        "status": "DRAFT_NOT_APPROVED",
        "seed": SEED,
        "single_process": True,
        "inputs": [],
        "script": {"path": Path(__file__).name, "sha256": script_hash},
        "output": {"path": result_path.name, "sha256": result_hash},
    }
    (out_dir / "MINIMAL_SYNTHETIC_MANIFEST_V0_1.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({"status": "ok", "result": result_path.name, "result_sha256": result_hash}, sort_keys=True))


if __name__ == "__main__":
    main()

