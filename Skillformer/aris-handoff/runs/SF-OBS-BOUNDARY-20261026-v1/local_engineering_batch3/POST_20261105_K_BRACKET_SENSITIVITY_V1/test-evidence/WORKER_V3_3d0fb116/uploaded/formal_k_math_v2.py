"""Input-only K numerics: user decision 2026-10-29, contract section 6.

K-means follows S2 initialization/assignment/update and adjacent-label stopping.
The approved differences are strict rows/distinct>K, 1000 iterations, literal
seeds 0..4 at each parent, and explicit iteration/invalidity reporting.
"""
from collections import Counter
from itertools import combinations

import numpy as np

from formal_data_boundary_v3 import require

MAX_ITER = 1000
SEEDS = (0, 1, 2, 3, 4)


def nearest(values, centers):
    return np.argmin(((values[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2), axis=1)


def kmeans(values, k, seed, check):
    check()
    if len(values) <= k or len(np.unique(values, axis=0)) <= k:
        return {"valid": False, "reason": "INSUFFICIENT_ROWS_OR_DISTINCT_ROWS", "iterations": 0, "seed": seed}
    rng = np.random.default_rng(seed)
    centers = [values[int(rng.integers(len(values)))]]
    while len(centers) < k:
        check()
        distance = np.min(np.stack([np.sum((values - center) ** 2, axis=1) for center in centers]), axis=0)
        if float(distance.sum()) == 0.0:
            candidate = next(i for i in range(len(values)) if not any(np.array_equal(values[i], c) for c in centers))
        else:
            candidate = int(rng.choice(len(values), p=distance / distance.sum()))
        centers.append(values[candidate])
    centers = np.stack(centers)
    labels = np.zeros(len(values), dtype=np.int64)
    converged = False
    for iteration in range(MAX_ITER):
        check()
        new_labels = nearest(values, centers)
        if np.array_equal(new_labels, labels) and iteration > 0:
            converged = True
            break
        labels = new_labels
        for cluster in range(k):
            members = values[labels == cluster]
            if len(members):
                centers[cluster] = members.mean(axis=0)
    labels = nearest(values, centers)
    nonempty = len(np.unique(labels)) == k
    reason = None if converged and nonempty else ("NOT_CONVERGED_1000" if not converged else "EMPTY_CLUSTER")
    return {"valid": reason is None, "reason": reason, "iterations": iteration + 1,
            "seed": seed, "labels": labels, "centers": centers}


def adjusted_rand(left, right):
    require(len(left) == len(right) and len(left) > 1, "ARI requires paired observations")
    pairs = Counter(zip(map(int, left), map(int, right)))
    rows, cols = Counter(map(int, left)), Counter(map(int, right))
    choose2 = lambda n: n * (n - 1) // 2
    total = choose2(len(left))
    a, b = sum(map(choose2, rows.values())), sum(map(choose2, cols.values()))
    observed = sum(map(choose2, pairs.values()))
    expected = a * b / total
    denominator = (a + b) / 2 - expected
    return 1.0 if denominator == 0 else (observed - expected) / denominator


def parent_candidate(values, k, check):
    runs = [kmeans(values, k, seed, check) for seed in SEEDS]
    audit = [{key: run[key] for key in ("seed", "valid", "reason", "iterations")} for run in runs]
    valid = all(run["valid"] for run in runs)
    pairs = ([{"seed_pair": [a, b], "ARI": adjusted_rand(runs[a]["labels"], runs[b]["labels"])}
              for a, b in combinations(SEEDS, 2)] if valid else [])
    return {"valid": valid, "runs": audit, "pairwise_ARI": pairs,
            "mean_ARI": float(np.mean([row["ARI"] for row in pairs])) if valid else None,
            "seed0": runs[0] if valid else None}


def level_candidate(d0, a, d0_parents, a_parents, parent_ids, k, check):
    parents, centers, d0_labels, a_labels, occupancy = {}, {}, {}, {}, {}
    for parent in parent_ids:
        check()
        d_indices, a_indices = np.flatnonzero(d0_parents == parent), np.flatnonzero(a_parents == parent)
        fit = parent_candidate(d0[d_indices], k, check)
        parents[parent] = {key: value for key, value in fit.items() if key != "seed0"}
        if not fit["valid"]:
            continue
        centers[parent] = fit["seed0"]["centers"]
        d0_labels[parent] = (d_indices, fit["seed0"]["labels"])
        assigned = nearest(a[a_indices], centers[parent]) if len(a_indices) else np.empty(0, dtype=int)
        a_labels[parent] = (a_indices, assigned)
        occupancy.update({parent + "/" + str(i): int(np.count_nonzero(assigned == i)) for i in range(k)})
    valid = all(parent["valid"] for parent in parents.values())
    mean = float(np.mean([parent["mean_ARI"] for parent in parents.values()])) if valid else None
    total = len(parent_ids) * k
    good = sum(count >= 30 for count in occupancy.values())
    coverage = good / total if valid else None
    passed = valid and mean >= 0.8 and 10 * good >= 9 * total
    audit = {"K": k, "valid": valid, "parents": parents, "parent_equal_mean_ARI": mean,
             "seed0_A_occupancy": occupancy, "planned_cells": total, "cells_ge_30": good,
             "occupancy_fraction": coverage, "passes_stability_and_occupancy": passed}
    return audit, centers, d0_labels, a_labels


def select_level(d0, a, d0_parents, a_parents, parent_ids, candidates, check):
    fits = [level_candidate(d0, a, d0_parents, a_parents, parent_ids, k, check) for k in candidates]
    passing = [fit for fit in fits if fit[0]["passes_stability_and_occupancy"]]
    chosen = passing[-1] if passing else fits[0]
    report = {"candidates": [fit[0] for fit in fits], "chosen_K": chosen[0]["K"],
              "fallback": not bool(passing), "valid": chosen[0]["valid"],
              "reason": "LARGEST_PASSING" if passing else "NO_PASSING_CANDIDATE_MINIMUM_FALLBACK"}
    if not chosen[0]["valid"]:
        report["reason"] = "MINIMUM_CANDIDATE_INVALID_STOP"
    return report, chosen[1:]
