"""Compare D5/T3 implementations on generated values only."""

import argparse
import importlib.util
import json
import math
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
DELTA = 3.1852250056378315


def load_named(name):
    spec = importlib.util.spec_from_file_location("cl770_test_" + name, HERE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def table(prefix, n, sign):
    # Reversed insertion order exposes code that uses insertion order instead of day identity.
    return {f"{prefix}-{i:02d}": sign * (0.13 * i * i + (i % 4) * 0.31 + i / 997)
            for i in range(n - 1, -1, -1)}


def check_row(label, actual, expected, fields):
    got = {field: actual[field] for field in fields}
    want = {field: expected[field] for field in fields}
    for field in fields:
        if isinstance(want[field], float):
            # Scalar and vector calculations can differ in summation by a few ULP.
            if isinstance(got[field], bool) or not math.isclose(
                    got[field], want[field], rel_tol=2e-12, abs_tol=2e-12):
                raise AssertionError(f"{label} {field}: {got[field]!r} != {want[field]!r}")
        elif got[field] != want[field]:
            raise AssertionError(f"{label} {field}: {got[field]!r} != {want[field]!r}")
    print(json.dumps({"case": label, "observed": got, "expected": want}, sort_keys=True))


def test_bands(oracle, production):
    fields = ("point", "lower", "upper", "usable", "reason", "discarded")
    blocks = (table("X", 16, 1), table("Y", 10, -1), table("O", 14, 1))
    both = (0.5, 0.5, 0.0)
    y_only = (0.0, 1.0, 0.0)
    zero, one = (0.0,) * 5, (0.0,) * 4 + (1.0,)

    def make_x(values):
        return (dict(zip(("a", "b", "c", "d", "e"), values)), {}, {})

    unilateral = (1.0, 0.0, 0.0)
    missing_common = (blocks[0], {k: v for k, v in blocks[1].items() if k != "Y-05"}, blocks[2])
    cases = (
        ("main_16_10_14", blocks, both, None),
        ("other_in_contrast", blocks, (-0.5, 0.5, 1.0), None),
        ("active_y_after_inactive_x", blocks, y_only, None),
        ("active_y_after_empty_x", ({}, blocks[1], blocks[2]), y_only, None),
        ("day_without_common_windows", missing_common, both, None),
        ("five_days_eligible", make_x((0.0, 1.0, 2.0, 3.0, 4.0)), unilateral, None),
        ("empty_active_block", (blocks[0], {}, blocks[2]), both, "empty_support"),
        ("four_days_point_only", make_x((0.0, 1.0, 2.0, 3.0)), unilateral, "insufficient_days"),
        ("observed_se_exact_zero", make_x(zero), unilateral, "observed_se_zero"),
        ("degenerate_redraws_gt_1pct", make_x(one), unilateral, "degenerate_redraws"),
    )
    results = {}
    for label, tables, weights, reason in cases:
        reference = oracle.band(tables, weights)
        assert reference["reason"] == reason, (label, reference, reason)
        active = [i for i, weight in enumerate(weights) if weight]
        expected_point = None if any(not tables[i] for i in active) else sum(
            weights[i] * math.fsum(tables[i].values()) / len(tables[i]) for i in active
        )
        check_row(label + "_point", reference, {"point": expected_point}, ("point",))
        if reference["usable"]:
            assert reference["lower"] <= reference["upper"], reference
        else:
            assert reference["lower"] is reference["upper"] is None, reference
        if production is not None:
            check_row(label, production.band(tables, weights), reference, fields)
        results[label] = reference
    assert results["degenerate_redraws_gt_1pct"]["discarded"] * 100 > 9999
    assert results["five_days_eligible"]["discarded"] * 100 <= 9999
    assert results["active_y_after_inactive_x"]["upper"] != results["active_y_after_empty_x"]["upper"]

    main = results["main_16_10_14"]
    insertion_only = (blocks[0], dict(reversed(tuple(blocks[1].items()))), blocks[2])
    check_row("insertion_order_invariance", (production or oracle).band(insertion_only, both), main, fields)
    y_days = sorted(blocks[1], key=lambda key: key.encode("utf-8"))
    corrupted = (blocks[0], {key: blocks[1][val] for key, val in zip(y_days, reversed(y_days))}, blocks[2])
    wrong_order = oracle.band(corrupted, both)
    if production is not None:
        check_row("reversed_day_order_mutant", production.band(corrupted, both), wrong_order, fields)
    assert math.isclose(wrong_order["point"], main["point"], abs_tol=2e-12)
    assert not math.isclose(wrong_order["upper"], main["upper"], abs_tol=2e-12)
    print(json.dumps(
        {"case": "reversed_day_order_rejected", "expected_band_differs": True,
         "observed_band_differs": True, "point_kept": True}, sort_keys=True))
    return results


def test_daily_pairing(production):
    if production is None:
        return
    source = (
        ("a", "rx1", "x1", 9, 7),
        ("b", "rx1", "x1", 8, 4),
        ("c", "rx1", "x1", 8, 2),
        ("d", "rx2", "x1", 18, 6),
        ("e", "ry1", "y1", 9, 2),
        ("f", "ry2", "y2", 4, None),
        ("g", "ro1", "o1", 2, 1),
    )
    roster = {"x1": "X", "x2": "X", "y1": "Y", "y2": "Y", "o1": "other"}
    left = {key: {"recording": rec, "vehicle_day": day, "J": x} for key, rec, day, x, _ in source}
    right = {key: {"recording": rec, "vehicle_day": day, "J": y} for key, rec, day, _, y in source
             if key != "g"}
    expected = {"tables": ({"x1": 8.0}, {"y1": -7.0}, {}),
                "coverage": {"X": {"windows": 4, "recordings": 2, "valid_days": 1, "assigned_days": 2},
                             "Y": {"windows": 1, "recordings": 1, "valid_days": 1, "assigned_days": 2},
                             "other": {"windows": 0, "recordings": 0, "valid_days": 0, "assigned_days": 1}}}
    actual, coverage = production.daily_tables(left, right, roster, "J")
    check_row("equal_recordings_within_vehicle_day", {"tables": actual, "coverage": coverage},
              expected, ("tables", "coverage"))
    wrong = dict(right, c=dict(right["c"], recording="rx2"))
    try:
        production.daily_tables(left, wrong, roster, "J")
    except ValueError:
        print(json.dumps({"case": "changed_pair_identity", "observed": "rejected", "expected": "rejected"}))
    else:
        raise AssertionError("changed paired recording was accepted")


def test_decisions(oracle, production, results):
    fields = ("branch", "append", "half_width", "comparison")
    bands = [dict(usable=True, lower=-value, upper=value) for value in (
        math.nextafter(DELTA, 0.0), DELTA, math.nextafter(DELTA, math.inf)
    )]
    basic = (True, True)
    current = results["main_16_10_14"]
    cases = (
        ("failed_arm", ((False, True), True, current), {}, ("f3_not_eligible", False, None, None)),
        ("failed_seal", ((False, True), True, current), {"sealed": False}, ("integrity_stop", False, None, None)),
        ("failed_integrity", (basic, False, current), {"integrity_ok": False}, ("integrity_stop", False, None, None)),
        ("scoring_not_ready", (basic, False, current), {}, ("scoring_not_ready", False, None, None)),
        ("no_band_zero", (basic, True, results["observed_se_exact_zero"]), {},
         ("precision_undetermined", False, None, None)),
        ("no_band_redraws", (basic, True, results["degenerate_redraws_gt_1pct"]), {},
         ("precision_undetermined", False, None, None)),
        ("delta_minus_one_ulp", (basic, True, bands[0]), {},
         ("precision_met", False, math.nextafter(DELTA, 0.0), "<")),
        ("delta_exact", (basic, True, bands[1]), {}, ("precision_met", False, DELTA, "=")),
        ("delta_plus_one_ulp", (basic, True, bands[2]), {},
         ("append", True, math.nextafter(DELTA, math.inf), ">")),
    )
    for label, args, kwargs, expected in cases:
        reference = oracle.decide(*args, **kwargs)
        want = dict(zip(fields, expected))
        check_row(label + "_reference", reference, want, fields)
        assert reference["half_width"] == want["half_width"], label
        if production is not None:
            actual = production.decide(*args, **kwargs)
            check_row(label, actual, reference, fields)
            assert actual["half_width"] == reference["half_width"], label


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production", action="store_true", help="compare the sibling d5.py")
    options = parser.parse_args()
    oracle = load_named("d5_oracle")
    production = load_named("d5") if options.production else None
    print(json.dumps({"fixture": "synthetic", "numpy": np.__version__, "with_production": options.production}))
    results = test_bands(oracle, production)
    test_daily_pairing(production)
    test_decisions(oracle, production, results)
    print("CL770_D5_T3_SYNTHETIC_ORACLE_PASS")
