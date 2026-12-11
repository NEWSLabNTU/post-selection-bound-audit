"""Statistical contract tests using analytical examples, without inference."""
import unittest

import numpy as np

from controlled_seed_diagnostics_v1.statistics import (
    cluster_mean,
    midranks,
    paired_contrast,
    scene_metrics,
    spearman,
    top_actions,
)


class SpearmanTests(unittest.TestCase):
    def test_exact_ties_get_average_ranks_and_known_correlation(self):
        np.testing.assert_array_equal(midranks([4, 1, 1, 3]), [4, 1.5, 1.5, 3])
        # Centered ranks have dot product 3.75 and both squared norms 4.5.
        self.assertAlmostEqual(spearman([1, 1, 2, 3], [1, 2, 2, 3]), 5 / 6)

    def test_reversed_order_and_positive_scale_invariance(self):
        source = np.array([1, 1, 2, 3], dtype=float)
        self.assertAlmostEqual(spearman(source, -source), -1)
        self.assertAlmostEqual(spearman(source / 20, -source / 3), -1)
        self.assertAlmostEqual(spearman(source, source + 100), 1)

    def test_constant_domain_is_undefined_not_zero(self):
        self.assertIsNone(spearman([1, 1, 1], [1, 2, 3]))
        self.assertIsNone(spearman([1, 2, 3], [4, 4, 4]))
        self.assertIsNone(spearman([2], [7]))

    def test_invalid_domains_do_not_silently_drop_actions(self):
        for source, target in (([], []), ([1, 2], [1]), ([1, np.nan], [1, 2])):
            with self.subTest(source=source, target=target):
                with self.assertRaises(ValueError):
                    spearman(source, target)


class TopSetTests(unittest.TestCase):
    def test_existing_top_one_context_uses_original_noop_gate(self):
        source = np.linspace(-.2, -1e-6, 40)
        target = np.linspace(-.3, .1, 40)
        selected, _ = top_actions(source)
        result = scene_metrics(source, target, .5, .5, selected, 1e-5)
        self.assertFalse(result['top1_source_active'])
        self.assertEqual(result['top1_gain_m'], 0.)
        self.assertEqual(result['top1_minus_uniform_m'], 0.)
        self.assertNotEqual(result['top5_gain_m'], 0.)

    def test_five_percent_uses_ceiling_not_rounding(self):
        for size, expected_count in ((18, 1), (20, 1), (21, 2), (60, 3), (61, 4)):
            with self.subTest(size=size):
                selected, details = top_actions(np.arange(size, dtype=float))
                np.testing.assert_array_equal(selected, np.arange(size - 1, size - expected_count - 1, -1))
                self.assertEqual(details['top_count'], expected_count)
                self.assertEqual(details['top_set_is_single_action'], expected_count == 1)
                self.assertAlmostEqual(details['actual_top_fraction'], expected_count / size)

    def test_all_negative_source_still_selects_fixed_fraction(self):
        source = np.arange(-21, 0, dtype=float)
        selected, details = top_actions(source)
        np.testing.assert_array_equal(selected, [20, 19])
        self.assertEqual(details['top_count'], 2)
        self.assertEqual(details['cutoff_source_gain_m'], -2)

    def test_canonical_row_major_ties_are_target_blind(self):
        source = np.full((2, 20), -10.0)
        source[0, 0] = 2
        source[0, 3] = 1
        source[1, 0] = 1
        selected, details = top_actions(source)
        np.testing.assert_array_equal(selected, [0, 3])
        self.assertEqual(details['cutoff_exact_tie_total'], 2)
        self.assertEqual(details['cutoff_exact_tie_selected'], 1)
        self.assertTrue(details['cutoff_splits_exact_tie'])

        first = np.full(40, -4.0)
        first[[0, 3]] = [0.1, 0.2]
        second = -first
        left = scene_metrics(source, first, 3, 5, selected, 1e-5)
        right = scene_metrics(source, second, 3, 5, selected, 1e-5)
        self.assertAlmostEqual(left['top5_gain_m'], 0.15)
        self.assertAlmostEqual(right['top5_gain_m'], -0.15)
        np.testing.assert_array_equal(top_actions(source)[0], [0, 3])

    def test_harmful_top_set_can_outperform_harmful_random(self):
        source = np.arange(40, 0, -1, dtype=float)
        target = np.full(40, -4.0)
        target[:2] = [-2, -1]
        selected, _ = top_actions(source)
        result = scene_metrics(source, target, 40, 4, selected, 1e-5)
        self.assertAlmostEqual(result['top5_gain_m'], -1.5)
        self.assertAlmostEqual(result['uniform_gain_m'], -3.875)
        self.assertAlmostEqual(result['top5_excess_over_uniform_m'], 2.375)
        self.assertEqual(result['top5_category'], 'harmful')
        self.assertEqual(result['top5_target_beneficial_action_fraction'], 0)
        self.assertGreater(result['top5_mean_target_ADE_m'], result['target_baseline_ADE_m'])

    def test_baseline_at_epsilon_only_nulls_normalized_metrics(self):
        source, target = [1, 2], [-0.02, -0.01]
        selected, _ = top_actions(source)
        for base in (0, 1e-5):
            with self.subTest(base=base):
                result = scene_metrics(source, target, 3, base, selected, 1e-5)
                self.assertFalse(result['normalized_metric_valid'])
                for name in ('top5_gain_over_J0', 'top5_excess_over_uniform_over_J0', 'top1_gain_over_J0'):
                    self.assertIsNone(result[name])
                self.assertAlmostEqual(result['top5_gain_m'], -0.01)
                self.assertAlmostEqual(result['top5_excess_over_uniform_m'], 0.005)
                self.assertAlmostEqual(result['spearman'], 1)
        valid = scene_metrics(source, target, 3, 2e-5, selected, 1e-5)
        self.assertTrue(valid['normalized_metric_valid'])
        self.assertAlmostEqual(valid['top5_gain_over_J0'], -500)

    def test_tiny_shell_top_five_is_the_same_action_as_top_one(self):
        source = np.arange(18, dtype=float)
        target = -np.arange(18, dtype=float) / 10
        selected, details = top_actions(source)
        result = scene_metrics(source, target, 20, 2, selected, 1e-5)
        self.assertTrue(details['top_set_is_single_action'])
        np.testing.assert_array_equal(selected, [17])
        self.assertEqual(result['top5_gain_m'], result['top1_gain_m'])
        self.assertEqual(result['top5_excess_over_uniform_m'], result['top1_minus_uniform_m'])
        self.assertEqual(result['top5_gain_over_J0'], result['top1_gain_over_J0'])


class RecordingSummaryTests(unittest.TestCase):
    def test_scene_weighting_and_resampled_recording_multiplicity(self):
        rows = [
            {'group': 'A', 'x': 0, 'swaps': 100000},
            {'group': 'A', 'x': 2, 'swaps': 18},
            {'group': 'B', 'x': 10, 'swaps': 18},
            {'group': 'C', 'x': 0, 'swaps': 18},
        ]
        draws = np.array([[0, 0, 1], [0, 1, 1], [2, 2, 2]])
        result = cluster_mean(rows, 'x', ['A', 'B', 'C'], draws)
        # Original mean is across four scenes, not the three group means
        # (1, 10, 0), and is unaffected by unequal swap counts.
        self.assertEqual(result['mean'], 3)
        self.assertEqual(result['valid_scenes'], 4)
        self.assertEqual(result['valid_recording_groups'], 3)
        # Whole-group repetitions produce 14/5, 22/4, and 0, respectively.
        expected = np.percentile([2.8, 5.5, 0], [2.5, 97.5])
        np.testing.assert_allclose(result['descriptive_recording_bootstrap_ci95'], expected)
        self.assertEqual(result['valid_bootstrap_draws'], 3)

    def test_empty_valid_cluster_draws_are_counted_and_excluded(self):
        rows = [{'group': 'A', 'x': None}, {'group': 'B', 'x': 2}, {'group': 'C', 'x': 4}]
        draws = np.array([[0, 0], [0, 1], [1, 2], [2, 2]])
        result = cluster_mean(rows, 'x', ['A', 'B', 'C'], draws)
        self.assertEqual(result['mean'], 3)
        self.assertEqual(result['valid_scenes'], 2)
        self.assertEqual(result['excluded_scenes'], 1)
        self.assertEqual(result['valid_bootstrap_draws'], 3)
        np.testing.assert_allclose(result['descriptive_recording_bootstrap_ci95'], [2.05, 3.95])

    def test_fewer_than_two_groups_does_not_manufacture_interval(self):
        result = cluster_mean([{'group': 'A', 'x': 2}], 'x', ['A'], np.array([[0], [0]]))
        self.assertEqual(result['mean'], 2)
        self.assertIsNone(result['descriptive_recording_bootstrap_ci95'])
        self.assertEqual(result['valid_bootstrap_draws'], 0)


class PairedContrastTests(unittest.TestCase):
    @staticmethod
    def row(sid, group, rho, normalized):
        return dict(scene_id=sid, group=group, spearman=rho,
                    top5_gain_over_J0=normalized,
                    top5_excess_over_uniform_over_J0=normalized)

    def test_pairwise_valid_intersection_not_difference_of_separate_means(self):
        left = [self.row('s1', 'A', 0, 0.1), self.row('s2', 'B', 0.5, None), self.row('s3', 'C', 0.8, 0.9)]
        right = [self.row('s3', 'C', 0.2, None), self.row('s1', 'A', 0.2, 0.05), self.row('s2', 'B', None, 0.4)]
        result = paired_contrast(left, right, ['A', 'B', 'C'], np.array([[0, 1, 2], [0, 0, 2], [2, 2, 0]]))
        normalized = result['top5_gain_over_J0']
        self.assertAlmostEqual(normalized['mean'], 0.05)
        self.assertEqual(normalized['valid_scenes'], 1)
        self.assertEqual(normalized['excluded_scenes'], 2)
        self.assertIsNone(normalized['descriptive_recording_bootstrap_ci95'])
        # Rho has a different mathematically valid intersection: s1 and s3.
        self.assertAlmostEqual(result['spearman']['mean'], 0.2)
        self.assertEqual(result['spearman']['valid_scenes'], 2)

    def test_missing_duplicate_or_mismatched_recordings_fail(self):
        a = self.row('s1', 'A', 0.3, 0.1)
        b = self.row('s2', 'B', 0.4, 0.2)
        groups, draws = ['A', 'B'], np.array([[0, 1]])
        for left, right in (([a, b], [a]), ([a, a], [a]), ([a], [self.row('s1', 'B', 0.3, 0.1)])):
            with self.subTest(left=left, right=right):
                with self.assertRaises(ValueError):
                    paired_contrast(left, right, groups, draws)


if __name__ == '__main__':
    unittest.main()
