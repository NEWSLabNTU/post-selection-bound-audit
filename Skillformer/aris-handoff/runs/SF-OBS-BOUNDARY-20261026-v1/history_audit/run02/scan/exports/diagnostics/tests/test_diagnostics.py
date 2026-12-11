import tempfile
import unittest
from itertools import combinations
from pathlib import Path
import numpy as np

from diagnostics.search import (Evaluator, exact_one, multi_search, matched_random,
                                conditional_stats, unrank_combination)
from diagnostics.analysis import column_permutation, fixed_effect_regression, summarize
from diagnostics.common import write_json, sha256, SCHEMA, load_pool, read_json
from diagnostics.run import run_scene, ordering_check
from diagnostics.model import validate_budget


class BudgetCompatibilityTests(unittest.TestCase):
    def test_local_19_total_means_18_neighbors(self):
        validate_budget(19, dict(pipeline_variant='local_token_aware_ego_in_NUM_AGENTS',
                                pipeline_config_NUM_AGENTS=19, ego_slots=1, K=18))

    def test_local_mismatch_rejected(self):
        for k, config_value in [(19, 19), (18, 18)]:
            with self.assertRaises(ValueError):
                validate_budget(config_value, dict(pipeline_variant='local_token_aware_ego_in_NUM_AGENTS',
                                pipeline_config_NUM_AGENTS=19, ego_slots=1, K=k))

    def test_upstream_budget_still_checked(self):
        validate_budget(19, dict(K=19))
        with self.assertRaises(ValueError):
            validate_budget(18, dict(K=19))


class SearchTests(unittest.TestCase):
    def evaluator(self, n=7, k=3):
        weights = np.arange(n, dtype=float)
        return Evaluator(n, k, lambda s: {'J': 100-float(weights[list(s)].sum())})

    def test_full_one_includes_far_outside_and_baseline(self):
        e = self.evaluator(65, 3)
        d, best = exact_one(e)
        self.assertEqual(d.shape, (3, 62))
        self.assertEqual(len(e.cache), 1+3*62)
        self.assertIn(64, best)
        self.assertEqual(d[0, -1], 64)

    def test_no_outside_and_worse_swaps(self):
        e = self.evaluator(3, 3)
        d, best = exact_one(e)
        s, columns = conditional_stats(d, e(best)['J'], 1e-6)
        self.assertEqual(s['G1'], 0)
        self.assertIsNone(s['P_beneficial_0'])
        self.assertFalse(columns)
        e = Evaluator(5, 2, lambda s: {'J': float(sum(s))})
        d, best = exact_one(e)
        self.assertEqual(best, (0, 1))

    def test_exact_two_matches_brute_force_radius(self):
        e = self.evaluator()
        rows = multi_search(e, None, 2)
        brute = min(e(s)['J'] for s in combinations(range(7), 3) if len(set(s)-{0, 1, 2}) <= 2)
        self.assertEqual(rows[-1]['J'], brute)
        self.assertEqual(rows[-1]['B'], 18)
        self.assertEqual(rows[-1]['method'], 'exact')

    def test_beam_radius_and_matched_budget(self):
        e = self.evaluator(9, 3)
        rows = multi_search(e, 8, 3, exact_limit=0, beam_width=2)
        random_rows = matched_random(e, rows, repeats=3, seed=4)
        self.assertEqual(rows[-1]['method'], 'beam_approximate')
        for row in random_rows:
            self.assertEqual(row['B'], rows[row['r']-1]['B'])
            self.assertLessEqual(len(set(row['best_subset'])-set(e.baseline)), row['r'])
            self.assertTrue(all(i < 8 for i in row['best_subset']))
        self.assertTrue(all(rows[i]['G'] <= rows[i+1]['G'] for i in range(len(rows)-1)))

    def test_exact_random_exhaustive_identical(self):
        e = self.evaluator()
        rows = multi_search(e, None, 2)
        random_rows = matched_random(e, rows, repeats=2)
        self.assertTrue(all(row['G'] == rows[-1]['G'] for row in random_rows))

    def test_joint_gain_without_single_gain(self):
        e = Evaluator(4, 2, lambda s: {'J': 0. if s == (2, 3) else 2. if s == (0, 1) else 3.})
        d, best = exact_one(e)
        self.assertEqual(best, e.baseline)
        self.assertTrue((d < 0).all())
        rows = multi_search(e, None, 2, exact_limit=0, beam_width=4)
        self.assertEqual(rows[-1]['G'], 2.)

    def test_thresholds_and_invalid_subset(self):
        d = np.array([[.0, .5], [.02, 2.]])
        scene, cols = conditional_stats(d, 100., .03)
        self.assertEqual(scene['P_beneficial_0'], .5)
        self.assertEqual(scene['P_beneficial_0.01'], .25)
        self.assertEqual(cols[1]['mean_gain'], 1.25)
        with self.assertRaises(ValueError):
            self.evaluator()((0, 0, 2))

    def test_combinatorial_sampling_bijection(self):
        for r in range(1, 5):
            expected = list(combinations(range(6), r))
            actual = [tuple(unrank_combination(list(range(6)), r, i)) for i in range(len(expected))]
            self.assertEqual(actual, expected)

    def test_ordering_bypasses_canonicalization(self):
        score = lambda s: {'J': float(sum((i+1)*v for i, v in enumerate(s)))}
        result = ordering_check(score, (0, 1, 2), 20, np.random.default_rng(1))
        self.assertGreater(result['variance'], 0)
        self.assertTrue(all(set(p) == {0, 1, 2} for p in result['permutations']))


class AnalysisTests(unittest.TestCase):
    def test_fixed_effects_recover_coefficients(self):
        rng = np.random.default_rng(2)
        blocks = []
        beta = np.array([.2, -.05, 1.5, -2.])
        for s in range(8):
            rank = np.arange(4, 16)
            physical = rng.normal(size=(12, 2))
            design = np.column_stack([np.log1p(rank), np.log1p(rank)**2, physical])
            gains = design@beta + np.arange(3)[:, None]+s*100
            blocks.append((gains, rank, physical))
        fit = fixed_effect_regression(blocks, [0, 1])
        self.assertEqual(fit['status'], 'ok')
        np.testing.assert_allclose(fit['beta'], beta, atol=1e-9)

    def test_permutation_preserves_column_dependency(self):
        rng = np.random.default_rng(4)
        blocks = []
        for _ in range(8):
            f = rng.normal(size=(20, 2))
            d = np.tile(f[:, 0], (4, 1))+np.arange(4)[:, None]
            blocks.append((d, f))
        result = column_permutation(blocks, 199, 4)
        self.assertLess(result['p_two_sided'][0], .02)
        # Replicating the dependent out-agent rows must not create significance.
        duplicated = [(np.repeat(d, 3, axis=0), f) for d, f in blocks]
        other = column_permutation(duplicated, 199, 4)
        np.testing.assert_allclose(result['observed'], other['observed'])
        np.testing.assert_allclose(result['p_two_sided'], other['p_two_sided'])

    def test_degenerate_analysis_explicit(self):
        self.assertEqual(column_permutation([], 10)['status'], 'insufficient_complete_columns')
        block = (np.ones((3, 4)), np.arange(4), np.ones((4, 2)))
        self.assertEqual(fixed_effect_regression([block], [0, 1])['status'], 'rank_deficient')


class ToyModel:
    def bind(self, arrays, meta):
        self.arrays, self.meta = arrays, meta
        return self

    def mapping(self, order):
        return dict(agents=np.concatenate([self.arrays['ego'][None], self.arrays['pool'][list(order)]]),
                    labels=self.arrays['labels'], matrix=self.arrays['matrix'])

    def score_mapping(self, mapping):
        value = 20-float(mapping['agents'][1:, 0, 0].sum())
        return dict(J=value, minADE=value, minFDE=value, miss=float(value > 2),
                    z_pred=[value]*8, z_gt=[0.]*8)

    def __call__(self, order):
        return self.score_mapping(self.mapping(order))


class IntegrationTests(unittest.TestCase):
    def test_pipeline_resume_export_and_short_pool(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pools, results, tables = root/'pools', root/'results', root/'tables'
            pools.mkdir()
            options = dict(baseline_repeats=2, epsilon_num=1e-7, level2=True,
                           cutoffs=[4, None], max_r=3, exact_limit=100, beam_width=2,
                           random_repeats=2, ordering_repeats=3, seed=42)
            for n in (1, 5):
                pool = np.zeros((n, 2, 9), dtype=np.float32)
                pool[:, :, 0] = np.arange(n)[:, None]+1
                ego = np.zeros((2, 9), dtype=np.float32)
                path = pools/f's{n}__0.npz'
                np.savez(path, pool=pool, ego=ego, labels=np.zeros((3, 3)), matrix=np.zeros((1, 2, 32)),
                         baseline_agents=np.concatenate([ego[None], pool[:2]]), dist2=np.arange(n)**2)
                write_json(path.with_suffix('.json'), dict(schema=SCHEMA, scene_id=path.stem, scenario_token=f's{n}',
                           iteration=0, K=2, N=n, agent_tokens=[f't{i}' for i in range(n)], npz_sha256=sha256(path)))
                run_scene(path, ToyModel(), results, options, 'toy')
                self.assertEqual(run_scene(path, ToyModel(), results, options, 'toy'), 'resumed')
                with self.assertRaises(ValueError):
                    run_scene(path, ToyModel(), results, options, 'different')
            summarize(results, pools, tables, permutations=9)
            self.assertTrue((tables/'swaps.csv').exists())
            self.assertTrue((tables/'skill_metrics.csv').exists())
            self.assertEqual(read_json(results/'s1__0'/'result.json')['status'], 'ineligible_N_less_than_K')
            self.assertEqual(read_json(tables/'structural_analysis.json')['missing_physics_columns'], 3)
            # Persistence corruption must fail before inference.
            with (pools/'s5__0.npz').open('ab') as handle:
                handle.write(b'changed')
            with self.assertRaises(ValueError):
                load_pool(pools/'s5__0.npz')


if __name__ == '__main__':
    unittest.main()
