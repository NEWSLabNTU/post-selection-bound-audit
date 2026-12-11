"""Synthetic checks for review only; no server, DB, model, or production adapter."""

import json
import random
from bisect import bisect_left


def grid(lo, hi, stride):
    if stride <= 0:
        raise ValueError("stride must be positive")
    first = -((-lo) // stride)
    last = hi // stride
    return [j * stride for j in range(first, last + 1)]


def complete(points, lo, hi, stride):
    return points == grid(lo, hi, stride)


def evaluate(t, observations, interval, invalid=frozenset()):
    """Frozen toy eligibility; no stride argument and no mutable cursor."""
    i = bisect_left(observations, t)
    candidates = observations[max(0, i - 1): i + 1]
    if not candidates:
        return (False, None, "no_source")
    actual = min(candidates, key=lambda x: (abs(x - t), x))
    if 2 * abs(actual - t) > interval:
        return (False, actual, "mapping_tolerance")
    if actual in invalid:
        return (False, actual, "coverage_failure")
    return (True, actual, "eligible")


def capped(points, limit=500):
    n = len(points)
    if n <= limit:
        return list(points)
    return [points[((2 * i + 1) * n) // (2 * limit)] for i in range(limit)]


def choose_stride(forecasts, limits):
    # Disk availability is deliberately not an input to the scientific choice.
    for s in sorted(forecasts):
        if all(forecasts[s][m] <= limits[m] for m in limits):
            return s
    return None


def run_checks():
    checks = []

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append({"name": name, "passed": True})

    rng = random.Random(20261022)
    for _ in range(1000):
        lo = rng.randint(-50, 100)
        hi = rng.randint(lo, lo + 100)
        s = rng.randint(1, 20)
        reference = [x for x in range(lo, hi + 1) if x % s == 0]
        assert grid(lo, hi, s) == reference
    check("grid_matches_independent_exhaustive_enumeration_1000_cases", True)
    check("closed_endpoints", grid(4, 12, 4) == [4, 8, 12])
    check("empty_grid", grid(5, 7, 4) == [])
    epoch = 1_700_000_000_000_001
    p = grid(epoch, epoch + 20_000_000, 6_000_000)
    check("microsecond_epoch_alignment_without_floats", all(x % 6_000_000 == 0 for x in p))

    missing = [0, 4, 12]
    check("modulus_alone_misses_a_missing_point", all(x % 4 == 0 for x in missing) and not complete(missing, 0, 12, 4))
    dup = [0, 4, 4, 12]
    check("count_alone_misses_duplicate_and_missing_point", len(dup) == 4 and not complete(dup, 0, 12, 4))

    obs = list(range(0, 121))
    invalid = frozenset([4, 12, 26, 60])
    g2 = grid(0, 120, 2)
    e2 = {t: evaluate(t, obs, 1, invalid) for t in g2}
    u2 = {v[1] for v in e2.values() if v[0]}
    for stride in (2, 4, 6, 8, 10, 12, 16, 20):
        gs = grid(0, 120, stride)
        es = {t: evaluate(t, obs, 1, invalid) for t in gs}
        us = {v[1] for v in es.values() if v[0]}
        assert set(gs) <= set(g2) and us <= u2
        assert all(es[t] == e2[t] for t in gs)
    check("cross_stride_nominal_outcomes_and_precap_subset", True)

    reference = {t: (True, t, "eligible") for t in grid(0, 12, 2)}
    drifted = {t: reference[t] for t in grid(0, 12, 4)}
    drifted[4] = (True, 6, "eligible")
    check("subset_alone_does_not_detect_mapping_drift", {v[1] for v in drifted.values()} <= {v[1] for v in reference.values()} and drifted[4] != reference[4])
    check("tie_chooses_earlier_source", evaluate(1, [0, 2], 2) == (True, 0, "eligible"))
    check("invalid_nearest_does_not_fall_forward", evaluate(1, [0, 2], 2, frozenset([0])) == (False, 0, "coverage_failure"))
    check("dedup_image_remains_nested", {evaluate(t, [0, 10, 20], 10)[1] for t in grid(0, 20, 4)} <= {evaluate(t, [0, 10, 20], 10)[1] for t in grid(0, 20, 2)})

    a2, a4 = capped(grid(0, 2000, 2)), capped(grid(0, 2000, 4))
    check("actual_cap500_breaks_postcap_subset", len(a2) == len(a4) == 500 and not set(a4) <= set(a2) and a2[0] == 2 and a4[0] == 0)
    check("4s_and_6s_are_not_mutually_nested", not set(grid(0, 24, 6)) <= set(grid(0, 24, 4)) and not set(grid(0, 24, 4)) <= set(grid(0, 24, 6)))
    check("all_candidates_can_saturate_cap", all(len(capped(grid(0, 10000, s))) == 500 for s in (2, 4, 6, 8, 10, 12, 16, 20)))

    # Unitless toy capacities, not research budgets or pilot observations.
    predictions = {2: {"W": 12, "A": 8}, 4: {"W": 9, "A": 7}, 6: {"W": 11, "A": 6}}
    fixed = {"W": 10, "A": 7}
    selected = choose_stride(predictions, fixed)
    decisions = [(free >= 10, selected) for free in (5, 10, 30)]
    check("disk_changes_run_permission_not_stride", decisions == [(False, 4), (True, 4), (True, 4)])
    check("no_candidate_returns_stop", choose_stride(predictions, {"W": 1, "A": 1}) is None)

    return {
        "purpose": "synthetic logical review only, not production acceptance",
        "production_mapping_tested": False,
        "db_opened": False,
        "server_contacted": False,
        "tests_passed": len(checks),
        "tests": checks,
        "postcap_counterexample": {"interval": [0, 2000], "cap": 500, "A2_first": a2[0], "A4_first": a4[0]},
    }


if __name__ == "__main__":
    print(json.dumps(run_checks(), ensure_ascii=False, indent=2))
