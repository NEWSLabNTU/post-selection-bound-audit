#!/usr/bin/env python3

import math
import unittest

from stat_inference import aggregate_window_rows, analyze_effect, analyze_family, make_index_bundle, ratio_and_se


class AggregationTests(unittest.TestCase):
    def row(self, model, city, day, recording, window, s0, bstar, seeds, eligible="true"):
        return {
            "model": model, "city": city, "vehicle_day": day, "recording_id": recording,
            "window_id": window, "eligible": eligible, "loss_s0": str(s0), "loss_bstar": str(bstar),
            "loss_policy_seed_20261006": str(seeds[0]),
            "loss_policy_seed_20261007": str(seeds[1]),
            "loss_policy_seed_20261008": str(seeds[2]),
        }

    def test_seed_average_then_recording_then_day(self):
        rows = [
            self.row("wayformer", "x", "d1", "r1", "w1", 2, 1.5, (1, 2, 3)),
            self.row("wayformer", "x", "d1", "r1", "w2", 4, 3.5, (2, 3, 4)),
            self.row("wayformer", "x", "d1", "r2", "w3", 10, 8, (4, 5, 6)),
            self.row("wayformer", "x", "d2", "r3", "w4", 1, 0.5, (0, 0, 0)),
        ]
        out = aggregate_window_rows(rows)
        s0 = [r for r in out if r["comparison"] == "S0"]
        d1 = next(r for r in s0 if r["vehicle_day"] == "d1")
        # r1: B=3,D=0.5; r2: B=10,D=5; equal-recording day mean => B=6.5,D=2.75
        self.assertAlmostEqual(d1["B"], 6.5)
        self.assertAlmostEqual(d1["D"], 2.75)

    def test_ineligible_row_is_not_converted_to_zero(self):
        rows = [self.row("wayformer", "x", "d1", "r1", "w1", 2, 1, (1, 1, 1), eligible="false")]
        self.assertEqual(aggregate_window_rows(rows), [])

    def test_nonfinite_eligible_is_fatal(self):
        rows = [self.row("wayformer", "x", "d1", "r1", "w1", 2, 1, (1, math.nan, 1))]
        with self.assertRaises(ValueError):
            aggregate_window_rows(rows)


class InferenceTests(unittest.TestCase):
    def test_ratio_is_ratio_of_means_not_mean_of_ratios(self):
        import numpy as np
        theta, _ = ratio_and_se({"x": (np.array([1.0, 9.0]), np.array([1.0, 0.0]))})
        self.assertAlmostEqual(theta, 0.1)  # (1+0)/(1+9), not (1/1+0/9)/2

    def test_index_hash_is_deterministic(self):
        a = make_index_bundle({"b": 3, "a": 2}, replicates=100)
        b = make_index_bundle({"a": 2, "b": 3}, replicates=100)
        self.assertEqual(a.sha256, b.sha256)

    def test_city_n_one_is_unusable(self):
        rows = [
            {"city": "a", "vehicle_day": "d1", "B": 1.0, "D": 0.1},
            {"city": "b", "vehicle_day": "d2", "B": 1.0, "D": 0.1},
            {"city": "b", "vehicle_day": "d3", "B": 2.0, "D": 0.2},
        ]
        result = analyze_effect(rows, replicates=100)
        self.assertFalse(result["usable"])
        self.assertTrue(math.isinf(result["ci_low"]))

    def test_zero_se_is_unusable(self):
        rows = [{"city": "a", "vehicle_day": f"d{i}", "B": 1.0, "D": 0.0} for i in range(3)]
        result = analyze_effect(rows, replicates=100)
        self.assertFalse(result["usable"])
        self.assertEqual(result["p_adj_approx"], 1.0)

    def test_quantile_boundary_for_10000(self):
        rows = []
        for city in ("a", "b"):
            for i in range(8):
                rows.append({"city": city, "vehicle_day": f"{city}{i}", "B": 1.0 + i / 10,
                             "D": (-1) ** i * (0.02 + i / 1000)})
        result = analyze_effect(rows, replicates=10_000)
        self.assertTrue(result["usable"])
        self.assertEqual(result["quantile_zero_based_index"], 9874)

    def test_family_keeps_missing_positions(self):
        family = analyze_family([], replicates=100)
        self.assertEqual(len(family), 4)
        self.assertTrue(all(item["family_position_retained"] for item in family.values()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
