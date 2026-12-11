#!/usr/bin/env python3
"""Candidate two-way pigeonhole weighted-rank feasibility checks.

Synthetic/artificial identities only. No project metadata, DB, prediction,
oracle, confirmation outcome, or server access. Python 3.9 compatible.
"""

import hashlib
import json
import math
import random
import time
from collections import Counter
from pathlib import Path


SEED = 20261022
BOOTSTRAP_REPLICATES = 100
PARAMETERS = 6


def weighted_midranks(values, weights):
    """Midranks equivalent to expanding each row by an integer weight."""
    if len(values) != len(weights):
        return None, "length_mismatch"
    if any((not isinstance(w, int)) or w < 0 for w in weights):
        return None, "invalid_weight"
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
        group_weight = sum(order[pos][2] for pos in range(start, end))
        rank = cumulative + (group_weight + 1.0) / 2.0
        for pos in range(start, end):
            ranks[order[pos][1]] = rank
        cumulative += group_weight
        start = end
    return ranks, None


def weighted_pearson(x, y, weights):
    active = [(a, b, w) for a, b, w in zip(x, y, weights) if w > 0]
    total = sum(w for _a, _b, w in active)
    if total <= 0:
        return None, "empty_weight"
    mx = sum(a * w for a, _b, w in active) / total
    my = sum(b * w for _a, b, w in active) / total
    sx = sum(w * (a - mx) ** 2 for a, _b, w in active)
    sy = sum(w * (b - my) ** 2 for _a, b, w in active)
    if sx == 0.0:
        return None, "constant_x"
    if sy == 0.0:
        return None, "constant_y"
    cov = sum(w * (a - mx) * (b - my) for a, b, w in active)
    return cov / math.sqrt(sx * sy), None


def weighted_spearman(x, y, weights):
    rx, reason = weighted_midranks(x, weights)
    if reason:
        return None, reason
    ry, reason = weighted_midranks(y, weights)
    if reason:
        return None, reason
    return weighted_pearson(rx, ry, weights)


def ordinary_spearman_expanded(x, y, weights):
    ex, ey = [], []
    for a, b, w in zip(x, y, weights):
        ex.extend([a] * w)
        ey.extend([b] * w)
    if not ex:
        return None, "empty_weight"
    ones = [1] * len(ex)
    return weighted_spearman(ex, ey, ones)


def pigeonhole_weights(rows, rng):
    vehicles = sorted({row["vehicle"] for row in rows})
    dates = sorted({row["date"] for row in rows})
    sampled_vehicles = [vehicles[rng.randrange(len(vehicles))] for _ in vehicles]
    sampled_dates = [dates[rng.randrange(len(dates))] for _ in dates]
    vehicle_mult = Counter(sampled_vehicles)
    date_mult = Counter(sampled_dates)
    # The exact same immutable vector is passed to all six statistics.
    return tuple(vehicle_mult[row["vehicle"]] * date_mult[row["date"]] for row in rows)


def assert_close(a, b, tol=1e-12):
    if a is None or b is None or abs(a - b) > tol:
        raise AssertionError("not close: %r vs %r" % (a, b))


def unit_tests():
    checks = {}

    x = [1, 2, 2, 5]
    y = [4, 1, 3, 3]
    weights = [2, 1, 3, 2]
    candidate, reason = weighted_spearman(x, y, weights)
    expanded, expanded_reason = ordinary_spearman_expanded(x, y, weights)
    if reason or expanded_reason:
        raise AssertionError((reason, expanded_reason))
    assert_close(candidate, expanded)
    ranks, reason = weighted_midranks(x, weights)
    if reason or ranks != [1.5, 4.5, 4.5, 7.5]:
        raise AssertionError("weighted tie midrank mismatch: %r" % (ranks,))
    checks["integer_expansion_equivalence"] = {"weighted": candidate, "expanded": expanded}
    checks["weighted_tie_ranks"] = ranks

    zero_candidate, reason = weighted_spearman([1, 2, 99], [1, 3, -99], [1, 1, 0])
    assert_close(zero_candidate, 1.0)
    checks["zero_weight_ignored"] = {"rho": zero_candidate, "reason": reason}

    constant, reason = weighted_spearman([1, 1, 1], [1, 2, 3], [1, 2, 1])
    if constant is not None or reason != "constant_x":
        raise AssertionError("constant handling failed")
    checks["constant"] = {"rho": None, "reason": reason}

    empty, reason = weighted_spearman([1, 2], [2, 1], [0, 0])
    if empty is not None or reason != "empty_weight":
        raise AssertionError("empty weight handling failed")
    checks["empty_weight"] = {"rho": None, "reason": reason}

    invalid, reason = weighted_spearman([1], [1], [-1])
    if invalid is not None or reason != "invalid_weight":
        raise AssertionError("invalid weight handling failed")
    checks["negative_weight"] = {"rho": None, "reason": reason}

    # Fixed non-degenerate integer vector isolates the shared-weight contract.
    # Random pigeonhole degeneration is measured, not suppressed, in benchmark().
    common = (1, 2, 1, 3)
    ids = []
    for parameter in range(PARAMETERS):
        # Record the identity of the same tuple, not merely equal copies.
        ids.append(id(common))
        rho, _ = weighted_spearman([0, 1, 2, 3], [parameter + i for i in range(4)], common)
        if rho is None:
            raise AssertionError("unexpected degenerate common-weight unit test")
    if len(set(ids)) != 1:
        raise AssertionError("six parameters did not share one weight object")
    checks["common_weight_vector"] = {"weights": list(common), "same_object_for_six": True}
    return checks


def artificial_layout_and_dgp(rng):
    """243 entirely artificial rows; counts echo only the requested test size."""
    rows = []
    for i in range(243):
        vehicle = "synthetic-v%02d" % (i % 27)
        date = "synthetic-date%02d" % (i % 86)
        opportunity = 1 + (i % 7)
        # Rounded values intentionally create ties.
        h = round(0.12 * opportunity + 0.04 * (i % 5) + rng.uniform(-0.015, 0.015), 2)
        policies = []
        for parameter in range(PARAMETERS):
            u = (0.16 + 0.07 * parameter) * h + 0.015 * opportunity + rng.uniform(-0.035, 0.035)
            policies.append(round(min(h, u), 2))
        rows.append({"vehicle": vehicle, "date": date, "H": h, "U": policies})
    return rows


def benchmark(rows):
    rng = random.Random(SEED + 1)
    reason_counts = [Counter() for _ in range(PARAMETERS)]
    valid_counts = [0] * PARAMETERS
    zero_weight_rows = []
    effective_weight = []
    samples = []
    start = time.perf_counter()
    for replicate in range(BOOTSTRAP_REPLICATES):
        weights = pigeonhole_weights(rows, rng)
        zero_weight_rows.append(sum(w == 0 for w in weights))
        effective_weight.append(sum(weights))
        replicate_values = []
        for parameter in range(PARAMETERS):
            rho, reason = weighted_spearman(
                [row["H"] for row in rows],
                [row["U"][parameter] for row in rows],
                weights,
            )
            if reason:
                reason_counts[parameter][reason] += 1
            else:
                valid_counts[parameter] += 1
            replicate_values.append(rho)
        if replicate < 5:
            samples.append({"replicate": replicate, "rho": replicate_values, "weight_sha256": hashlib.sha256(json.dumps(weights).encode("utf-8")).hexdigest()})
    elapsed = time.perf_counter() - start
    return {
        "rows": len(rows),
        "artificial_unique_vehicles": len({r["vehicle"] for r in rows}),
        "artificial_unique_dates": len({r["date"] for r in rows}),
        "replicates": BOOTSTRAP_REPLICATES,
        "parameters": PARAMETERS,
        "elapsed_seconds": elapsed,
        "valid_counts": valid_counts,
        "degenerate_reason_counts": [dict(c) for c in reason_counts],
        "zero_weight_rows": {"min": min(zero_weight_rows), "max": max(zero_weight_rows), "mean": sum(zero_weight_rows) / len(zero_weight_rows)},
        "total_integer_weight": {"min": min(effective_weight), "max": max(effective_weight), "mean": sum(effective_weight) / len(effective_weight)},
        "first_five_replicates": samples,
    }


def main():
    out_dir = Path(__file__).resolve().parent
    tests = unit_tests()
    rows = artificial_layout_and_dgp(random.Random(SEED))
    bench = benchmark(rows)
    payload = {
        "schema_version": "pigeonhole-weighted-spearman-feasibility-v1",
        "status": "DRAFT_NOT_APPROVED",
        "seed": SEED,
        "scope": "artificial_layout_only_no_project_metadata_or_outcomes",
        "weight_rule": "independent vehicle/date multinomial multiplicities; row weight=vehicle_mult*date_mult",
        "rank_rule": "recompute weighted midranks inside every replicate",
        "common_weights": "one vector shared by all six parameters per replicate",
        "unit_tests": tests,
        "benchmark": bench,
        "interpretation_limit": (
            "Feasibility/runtime and explicit degeneration accounting only; no coverage, validity, or method-adoption claim. "
            "The prior positive relation was synthetic by construction and is not evidence that a real model is learnable."
        ),
    }
    result_path = out_dir / "PIGEONHOLE_FEASIBILITY_RESULTS_V0_1.json"
    result_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    manifest = {
        "schema_version": "pigeonhole-feasibility-manifest-v1",
        "status": "DRAFT_NOT_APPROVED",
        "seed": SEED,
        "bootstrap_replicates": BOOTSTRAP_REPLICATES,
        "single_process": True,
        "inputs": [],
        "script": {"path": Path(__file__).name, "sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
        "output": {"path": result_path.name, "sha256": hashlib.sha256(result_path.read_bytes()).hexdigest()},
    }
    manifest_path = out_dir / "PIGEONHOLE_FEASIBILITY_MANIFEST_V0_1.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "ok", "elapsed_seconds": bench["elapsed_seconds"], "degenerate": bench["degenerate_reason_counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()

