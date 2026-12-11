"""K rule tests on constructed partitions and input features, no real data."""
import unittest
from unittest.mock import patch

import numpy as np

import formal_k_math_v2 as km
from formal_k_select_v2 import feature_functions, S2_SHA256
from test_training_fixtures_v2 import HANDOFF


class KMathTests(unittest.TestCase):
    def test_ARI_label_invariance_and_known_disagreement(self):
        self.assertEqual(km.adjusted_rand([0, 0, 1, 1], [8, 8, 3, 3]), 1.0)
        self.assertAlmostEqual(km.adjusted_rand([0, 0, 1, 1], [0, 1, 0, 1]), -.5)

    def test_equal_rows_or_equal_distinct_rows_to_K_are_invalid(self):
        for x in (np.array([[0.], [1.]]), np.array([[0.], [0.], [1.], [1.]])):
            result = km.kmeans(x, 2, 0, lambda: None)
            self.assertFalse(result["valid"]); self.assertEqual(result["iterations"], 0)
        self.assertTrue(km.kmeans(np.array([[0.], [.1], [10.], [10.1]]), 2, 0, lambda: None)["valid"])

    def test_kmeans_matches_S2_with_1000_limit_and_reports_iterations(self):
        source = HANDOFF / "implementation/s2_observations/interface_observations.py"
        old = feature_functions({"path": str(source), "sha256": S2_SHA256})["_kmeans"]
        x = np.random.default_rng(31).normal(size=(70, 3))
        for seed in km.SEEDS:
            expected = old(x, 4, seed, 1000)
            result = km.kmeans(x, 4, seed, lambda: None)
            np.testing.assert_array_equal(result["labels"], expected[0])
            np.testing.assert_array_equal(result["centers"], expected[1])
            self.assertEqual(result["valid"], expected[2])
            self.assertTrue(2 <= result["iterations"] <= 1000)

    def test_nonconvergence_stops_at_1000_without_retry(self):
        calls = []
        def alternate(values, centers):
            calls.append(1)
            return np.array([0, 0, 1, 1]) if len(calls) % 2 else np.array([1, 1, 0, 0])
        with patch.object(km, "nearest", side_effect=alternate):
            result = km.kmeans(np.array([[0.], [1.], [10.], [11.]]), 2, 0, lambda: None)
        self.assertEqual(result["reason"], "NOT_CONVERGED_1000")
        self.assertEqual(result["iterations"], 1000)
        self.assertEqual(len(calls), 1001)  # Final S2 reassignment is not another fit iteration.

    def test_pairwise_10_and_literal_seeds_per_parent(self):
        x = np.array([[0.], [.1], [10.], [10.1], [20.], [20.1]])
        actual = km.kmeans
        with patch.object(km, "kmeans", wraps=actual) as called:
            result = km.parent_candidate(x, 2, lambda: None)
        self.assertEqual([call.args[2] for call in called.call_args_list], list(range(5)))
        self.assertEqual(len(result["pairwise_ARI"]), 10)

    def test_parent_means_are_equal_weighted_and_zero_A_cells_remain(self):
        d0 = np.arange(104).reshape(-1, 1)
        dp = np.array(["small"] * 4 + ["large"] * 100)
        a = np.arange(60).reshape(-1, 1); ap = np.array(["small"] * 60)
        def fit(values, k, check):
            return {"valid": True, "runs": [], "pairwise_ARI": [], "mean_ARI": 0.0 if len(values) == 4 else 1.0,
                    "seed0": {"centers": np.array([[0.], [30.]]), "labels": np.arange(len(values)) % 2}}
        with patch.object(km, "parent_candidate", side_effect=fit):
            report, *_ = km.level_candidate(d0, a, dp, ap, ["small", "large"], 2, lambda: None)
        self.assertEqual(report["parent_equal_mean_ARI"], .5)
        self.assertEqual(report["planned_cells"], 4)
        self.assertEqual(report["seed0_A_occupancy"]["large/0"], 0)
        self.assertFalse(report["passes_stability_and_occupancy"])

    def test_occupancy_exact_90_percent_and_n_min_30(self):
        def fit(values, k, check):
            return {"valid": True, "runs": [], "pairwise_ARI": [], "mean_ARI": .8,
                    "seed0": {"centers": np.arange(k).reshape(-1, 1), "labels": np.arange(len(values)) % k}}
        with patch.object(km, "parent_candidate", side_effect=fit):
            for count, passed in ((30, True), (29, False)):
                a = np.repeat(np.arange(9), count).reshape(-1, 1)
                report, *_ = km.level_candidate(np.arange(20).reshape(-1, 1), a,
                    np.array(["root"] * 20), np.array(["root"] * len(a)), ["root"], 10, lambda: None)
                self.assertEqual(report["passes_stability_and_occupancy"], passed)
                self.assertEqual(report["seed0_A_occupancy"]["root/9"], 0)

    def test_largest_pass_fallback_and_invalid_minimum_stop(self):
        for passing, minimum_valid, chosen, valid in (([2, 4], True, 4, True), ([], True, 2, True), ([], False, 2, False)):
            def candidate(*args):
                k = args[-2]
                return {"K": k, "valid": minimum_valid if k == 2 else True,
                        "passes_stability_and_occupancy": k in passing}, {}, {}, {}
            with patch.object(km, "level_candidate", side_effect=candidate):
                result, _ = km.select_level(None, None, None, None, ["root"], [2, 3, 4], lambda: None)
            self.assertEqual((result["chosen_K"], result["valid"]), (chosen, valid))
            if not valid: self.assertEqual(result["reason"], "MINIMUM_CANDIDATE_INVALID_STOP")


if __name__ == "__main__":
    unittest.main()
