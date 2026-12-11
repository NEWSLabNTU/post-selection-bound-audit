"""Artificial-data-only tests; reads no real Q1/H input or result."""
import itertools
import json
import math
import unittest
from fractions import Fraction

import numpy as np

from subset_stats import em, evaluate_cell


class ExpectedMaximumTests(unittest.TestCase):
    def test_exhaustive_without_replacement_and_noop(self):
        for values in [[-.3], [.2], [0, 0], [-.5, -.2, -1],
                       [-1, 2, 2, 0], [-2, 0, 1, 3, 4]]:
            for M in range(1, len(values)+1):
                v = [Fraction(float(x)) for x in values]
                samples = list(itertools.combinations(v, M))
                exact = sum(max(Fraction(0), max(s)) for s in samples) / len(samples)
                self.assertAlmostEqual(em(values, M), float(exact), places=14)
        self.assertEqual(em([-1, 2], 1), 1.)
        self.assertEqual(em([-1, 2], 2), 2.)
        self.assertEqual(em([-5, -3], 2), 0.)

    def test_three_nested_sets_fixed_budget(self):
        paired = [-1, 2]
        natural = paired + [-2, 1]
        full = natural + [-3, 4]
        hp, hn, hh = [em(v, 2) for v in [paired, natural, full]]
        self.assertAlmostEqual(hp, 2.)
        self.assertAlmostEqual(hn, 4/3)
        self.assertAlmostEqual(hh, 31/15)
        self.assertAlmostEqual(hp-hh, -1/15)
        self.assertAlmostEqual(hp-hn, 2/3)
        self.assertAlmostEqual(hp/hh, 30/31)
        self.assertGreater(hp, hn)  # Fixed-M headroom is not monotone in set size.

    def test_H_original_budget_not_subset_budget(self):
        full = [-1, 1, 2, 4]
        self.assertEqual(em(full, min(64, len(full))), 4.)
        self.assertAlmostEqual(em(full, 2), 17/6)

    def test_large_array_against_rational_weights(self):
        n, M = 1404, 64
        values = [Fraction(i-700, 10000) for i in range(n)]
        exact = sum(max(Fraction(0), x) *
                    Fraction(math.comb(n-j-1, M-1), math.comb(n, M))
                    for j, x in enumerate(reversed(values)))
        self.assertAlmostEqual(em([float(v) for v in values], M), float(exact), places=14)

    def test_bad_em_arguments(self):
        for values, M in [([], 1), ([1], 0), ([1], 2), ([1], 1.),
                          ([1], True), ([np.nan], 1), ([np.inf], 1), ([[1]], 1)]:
            with self.assertRaises(ValueError):
                em(values, M)


class CellTests(unittest.TestCase):
    def setUp(self):
        self.groups = ['A', 'B', 'C']
        self.rows = [dict(rec='rA', group='A', full=2., subset=1., one=1.),
                     dict(rec='rA', group='A', full=4., subset=1., one=1.),
                     dict(rec='rB', group='B', full=10., subset=5., one=1.)]
        for row in self.rows:
            row['difference'] = row['subset']-row['full']
        self.draws = np.array([[0, 1, 2], [0, 0, 1], [1, 1, 1], [0, 0, 0]])

    def test_recording_equal_and_ratio_of_sums(self):
        a = evaluate_cell(self.rows, 'full', 'one', 'recording', self.groups, self.draws)
        b = evaluate_cell(self.rows, 'subset', 'one', 'recording', self.groups, self.draws)
        delta = evaluate_cell(self.rows, 'difference', 'one', 'recording', self.groups, self.draws)
        ratio = evaluate_cell(self.rows, 'subset', 'full', 'recording', self.groups, self.draws)
        self.assertEqual(a['point'], 6.5)
        self.assertEqual(b['point'], 3.)
        self.assertEqual(delta['point'], -3.5)
        self.assertAlmostEqual(ratio['point'], 6/13)
        self.assertNotAlmostEqual(ratio['point'], ((1/3)+(5/10))/2)
        self.assertEqual(ratio['sum_num'], 6.)
        self.assertEqual(ratio['sum_den'], 13.)

    def test_window_equal(self):
        a = evaluate_cell(self.rows, 'full', 'one', 'window', self.groups, self.draws)
        b = evaluate_cell(self.rows, 'subset', 'one', 'window', self.groups, self.draws)
        delta = evaluate_cell(self.rows, 'difference', 'one', 'window', self.groups, self.draws)
        ratio = evaluate_cell(self.rows, 'subset', 'full', 'window', self.groups, self.draws)
        self.assertAlmostEqual(a['point'], 16/3)
        self.assertAlmostEqual(b['point'], 7/3)
        self.assertEqual(delta['point'], -3.)
        self.assertAlmostEqual(ratio['point'], 7/16)

    def test_paired_draws_and_duplicate_multiplicity(self):
        draw = np.array([[0, 0, 1]])
        delta = evaluate_cell(self.rows, 'difference', 'one', 'recording', self.groups, draw)
        ratio = evaluate_cell(self.rows, 'subset', 'full', 'recording', self.groups, draw)
        dw = evaluate_cell(self.rows, 'difference', 'one', 'window', self.groups, draw)
        rw = evaluate_cell(self.rows, 'subset', 'full', 'window', self.groups, draw)
        self.assertEqual(delta['ci_low'], -3.)
        self.assertEqual(delta['ci_high'], -3.)
        self.assertAlmostEqual(ratio['ci_low'], 7/16)
        self.assertAlmostEqual(dw['ci_low'], -13/5)
        self.assertAlmostEqual(rw['ci_low'], 9/22)

    def test_percentile_against_explicit_repeated_rows(self):
        for weighting in ['recording', 'window']:
            expected = []
            for draw in self.draws:
                nums, dens = [], []
                for index in draw:
                    selected = [r for r in self.rows if r['group'] == self.groups[index]]
                    if weighting == 'window':
                        nums += [r['subset'] for r in selected]
                        dens += [r['full'] for r in selected]
                    else:
                        for rec in sorted({r['rec'] for r in selected}):
                            rr = [r for r in selected if r['rec'] == rec]
                            nums.append(sum(r['subset'] for r in rr)/len(rr))
                            dens.append(sum(r['full'] for r in rr)/len(rr))
                expected.append(sum(nums)/sum(dens))
            result = evaluate_cell(self.rows, 'subset', 'full', weighting, self.groups, self.draws)
            lo, hi = np.quantile(expected, [.025, .975], method='linear')
            self.assertEqual(result['ci_low'], float(lo))
            self.assertEqual(result['ci_high'], float(hi))

    def test_empty_replicate_suppresses_whole_CI(self):
        draws = np.vstack([self.draws, [2, 2, 2]])
        result = evaluate_cell(self.rows, 'subset', 'full', 'recording', self.groups, draws)
        self.assertEqual(result['boot_no_windows'], 1)
        self.assertEqual(result['boot_zero_denominator'], 0)
        self.assertEqual(result['boot_replicates'], 5)
        self.assertIsNone(result['ci_low'])
        self.assertIsNone(result['ci_high'])

    def test_zero_full_denominator_and_zero_replicate_denominator(self):
        zero_rows = [dict(rec='rA', group='A', numerator=2., denominator=0.)]
        zero = evaluate_cell(zero_rows, 'numerator', 'denominator', 'recording', self.groups, self.draws)
        self.assertEqual(zero['status'], 'undefined')
        self.assertEqual(zero['sum_num'], 2.)
        self.assertEqual(zero['sum_den'], 0.)
        self.assertIsNone(zero['point'])
        self.assertIsNone(zero['ci_low'])
        rr = [dict(rec='rA', group='A', numerator=2., denominator=0.),
              dict(rec='rB', group='B', numerator=1., denominator=1.)]
        result = evaluate_cell(rr, 'numerator', 'denominator', 'window', self.groups,
                               np.array([[0,1,2], [0,0,0]]))
        self.assertEqual(result['point'], 3.)
        self.assertEqual(result['boot_zero_denominator'], 1)
        self.assertEqual(result['boot_no_windows'], 0)
        self.assertIsNone(result['ci_low'])

    def test_empty_cell_counts_and_JSON(self):
        result = evaluate_cell([], 'x', 'one', 'recording', self.groups, self.draws)
        self.assertEqual(result['status'], 'no_windows')
        self.assertEqual(result['n_windows'], 0)
        self.assertEqual(result['n_recordings'], 0)
        self.assertEqual(result['G_c'], 0)
        self.assertEqual(result['boot_no_windows'], len(self.draws))
        self.assertIsNone(result['point'])
        self.assertIsNone(result['ci_low'])
        json.dumps(result, allow_nan=False)

    def test_multiple_recordings_in_one_group(self):
        rr = self.rows + [dict(rec='rA2', group='A', full=100., subset=10., one=1., difference=-90.)]
        r = evaluate_cell(rr, 'subset', 'full', 'recording', self.groups, self.draws)
        self.assertAlmostEqual(r['point'], 16/113)
        self.assertEqual(r['n_recordings'], 3)
        self.assertEqual(r['G_c'], 2)

    def test_support_weights_use_denominator_not_signed_numerator(self):
        ratio = evaluate_cell(self.rows, 'subset', 'full', 'recording', self.groups, self.draws)
        self.assertAlmostEqual(ratio['G_eff'], 169/109)
        self.assertAlmostEqual(ratio['max_group_share'], 10/13)
        self.assertEqual(set(ratio['group_weight_shares']), {'A','B'})
        self.assertAlmostEqual(ratio['group_weight_shares']['A'], 3/13)
        self.assertFalse(ratio['support_reference_pass'])
        signed = evaluate_cell(self.rows, 'difference', 'one', 'recording', self.groups, self.draws)
        self.assertEqual(signed['G_eff'], 2.)
        self.assertEqual(signed['max_group_share'], .5)
        self.assertEqual(signed['group_weight_shares'], {'A':.5,'B':.5})

    def test_support_zero_or_signed_denominator_and_reference_pass(self):
        rr = [dict(rec='rA',group='A',num=-2.,den=0.)]
        z = evaluate_cell(rr, 'num', 'den', 'recording', self.groups, self.draws)
        self.assertIsNone(z['G_eff']);self.assertIsNone(z['max_group_share'])
        self.assertEqual(z['group_weight_shares'], {})
        rr = [dict(rec='rA',group='A',num=1.,den=-1.),dict(rec='rB',group='B',num=1.,den=2.)]
        z = evaluate_cell(rr, 'num', 'den', 'recording', self.groups, self.draws)
        self.assertEqual(z['point'],2.);self.assertIsNone(z['G_eff'])
        self.assertEqual(z['group_weight_shares'], {})
        groups=['g%02d'%i for i in range(30)]
        rr=[dict(rec='r%02d'%i,group=g,num=-i,den=1.) for i,g in enumerate(groups)]
        z=evaluate_cell(rr,'num','den','recording',groups,np.arange(30,dtype=int)[None,:])
        self.assertEqual(z['G_c'],30);self.assertAlmostEqual(z['G_eff'],30.)
        self.assertAlmostEqual(z['max_group_share'],1/30)
        self.assertTrue(z['support_reference_pass'])
        json.dumps(z,allow_nan=False)

    def test_invalid_structure_or_values(self):
        for draws in [np.array([[0,1]]), np.array([[0,1,3]]),
                      np.array([[0,-1,2]]), np.array([[0.,1.,2.]]), np.empty((0,3),dtype=int)]:
            with self.assertRaises(ValueError):
                evaluate_cell(self.rows, 'subset', 'full', 'recording', self.groups, draws)
        for rr in [[dict(rec='r', group='UNKNOWN', subset=1, full=1)],
                   [dict(rec='r', group='A', subset=np.nan, full=1)],
                   [dict(rec='r', group='A', subset=1, full=np.inf)],
                   [dict(rec='r', group='A', subset=1)],
                   [dict(rec='r', group='A', subset=1, full=1),
                    dict(rec='r', group='B', subset=1, full=1)]]:
            with self.assertRaises(ValueError):
                evaluate_cell(rr, 'subset', 'full', 'recording', self.groups, self.draws)
        with self.assertRaises(ValueError):
            evaluate_cell(self.rows, 'subset', 'full', 'bad', self.groups, self.draws)
        with self.assertRaises(ValueError):
            evaluate_cell(self.rows, 'subset', 'full', 'recording', ['A','A','C'], self.draws)


if __name__ == '__main__':
    unittest.main(verbosity=2)
