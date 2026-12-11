"""CL254 unit tests on synthetic data (brief step 2; exactly the listed items).  Run from the code directory:
python -m unittest tests.test_cl254"""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl247_core as Z  # noqa: E402
import cl254_core as K  # noqa: E402


class TestHSM(unittest.TestCase):
    def test_odd(self):
        # n = 5, h = 3: ranges 1.5, 5, 6.5 -> [1, 2, 2.5]; n = 3, h = 2: ranges 1, 0.5 -> [2, 2.5] -> 2.25
        self.assertEqual(K.hsm([9.0, 1.0, 2.5, 7.0, 2.0]), 2.25)

    def test_even(self):
        # n = 6, h = 3: ranges 4, 3.5, 1, 5.5 -> [4, 4.5, 5]; h = 2: ranges 0.5, 0.5 (tie, leftmost) -> [4, 4.5] -> 4.25
        self.assertEqual(K.hsm([0.0, 1.0, 4.0, 4.5, 5.0, 10.0]), 4.25)

    def test_tied_ranges_take_leftmost(self):
        self.assertEqual(K.hsm([0.0, 1.0, 2.0, 3.0]), 0.5)            # h = 2, all ranges 1 -> [0, 1]
        self.assertEqual(K.hsm([5.0, 1.0, 3.0, 7.0, 9.0]), 2.0)       # h = 3, all ranges 4 -> [1, 3, 5]; then [1, 3]

    def test_n_le_2(self):
        self.assertEqual(K.hsm([3.0]), 3.0)
        self.assertEqual(K.hsm([4.0, 1.0]), 2.5)
        self.assertTrue(np.isnan(K.hsm([])))


class TestWeighted(unittest.TestCase):
    def test_wmedian_equal_weights(self):                             # copied from test_cl247.TestWeights
        r = np.random.default_rng(8)
        for n in (1, 2, 5, 6, 101, 200):
            x = r.normal(size=n)
            self.assertAlmostEqual(Z.wmedian(x, np.ones(n)), float(np.median(x)), places=12)
            self.assertAlmostEqual(K.wquantile(x, np.ones(n), 0.5), float(np.median(x)), places=12)

    def test_quantiles_by_hand(self):
        x = [1.0, 2.0, 3.0, 4.0]
        self.assertEqual(K.wquantile(x, [1, 1, 1, 1], 0.25), 1.5)     # cumulative 0.25 reached exactly -> (1 + 2) / 2
        self.assertEqual(K.wquantile(x, [1, 1, 1, 1], 0.75), 3.5)
        y = [30.0, 10.0, 20.0]                                        # sorted 10, 20, 30 with weights 1, 2, 1
        self.assertEqual(K.wquantile(y, [1, 1, 2], 0.25), 15.0)
        self.assertEqual(K.wquantile(y, [1, 1, 2], 0.75), 25.0)
        self.assertEqual(K.wquantile(y, [1, 1, 2], 0.5), 20.0)
        self.assertEqual(K.wquantile(x, [3, 1, 1, 3], 0.25), 1.0)     # cumulative 0.375, 0.5, 0.625, 1
        self.assertEqual(K.wquantile(x, [3, 1, 1, 3], 0.5), 2.5)
        self.assertEqual(K.wquantile(x, [3, 1, 1, 3], 0.75), 4.0)
        self.assertEqual(K.wquantile(x, [3, 1, 1, 3], 0.5), Z.wmedian(x, [3, 1, 1, 3]))

    def test_recording_equal_mean_by_hand(self):
        rec = np.array(['a', 'a', 'a', 'b', 'c'])
        x = np.array([1.0, 2.0, 3.0, 10.0, 100.0])
        keep = np.array([True, True, True, True, False])
        w = K.rec_weights(rec, keep)
        np.testing.assert_allclose(w, [1 / 6, 1 / 6, 1 / 6, 1 / 2, 0.0], atol=1e-15)
        self.assertAlmostEqual(K.wmean(x, w), 6.0, places=12)         # (mean of a = 2, b = 10) / 2
        w = K.rec_weights(rec, np.ones(5, dtype=bool))
        self.assertAlmostEqual(K.wmean(x, w), (2.0 + 10.0 + 100.0) / 3.0, places=12)


class TestTables(unittest.TestCase):
    def test_zero_table_gives_zero_gain(self):
        r = np.random.default_rng(3)
        E = r.normal(size=(50, 30, 2))
        st = r.integers(0, 10, size=50)
        g, miss = K.apply_table(E, st, {s: np.zeros((30, 2)) for s in range(10)})
        self.assertTrue(np.array_equal(g, np.zeros(50)))
        self.assertEqual(miss, 0)
        self.assertTrue(np.array_equal(Q.corr_gain(E, np.zeros_like(E)), np.zeros(50)))

    def test_t10_cuts_and_medians_by_hand(self):
        v0 = np.arange(20, dtype=np.float64)[::-1].copy()             # 19 .. 0
        E = np.empty((20, 30, 2))
        for k in range(20):
            E[k] = v0[k] * np.array([1.0, -2.0])                      # window with speed v: e = (v, -2 v) at every frame
        t = K.fit_t10(E, v0)
        # numpy linear quantile on 0..19: position q (n - 1) = 1.9, 3.8, ...
        np.testing.assert_allclose(t['cuts'], [1.9, 3.8, 5.7, 7.6, 9.5, 11.4, 13.3, 15.2, 17.1], atol=1e-12)
        st = P.stratum_p10(v0, t['cuts'])
        self.assertEqual(sorted(st.tolist()), sorted(list(range(10)) * 2))
        for s in range(10):                                           # layer s holds speeds 2 s and 2 s + 1
            np.testing.assert_allclose(t['table'][s], np.tile([2 * s + 0.5, -(4 * s + 1.0)], (30, 1)), atol=1e-12)
            self.assertEqual(t['count'][s], 2)
        g, miss = K.apply_table(E, K.strata_for(v0, t['cuts']), t['table'])
        # |e| = sqrt(5) v, |e - c| = sqrt(5) / 2 -> gain 1000 sqrt(5) (v - 0.5) mm
        np.testing.assert_allclose(g, 1000.0 * np.sqrt(5.0) * (v0 - 0.5), atol=1e-9)
        self.assertEqual(miss, 0)
        back = K.table_from_json(K.table_to_json(t))
        self.assertTrue(np.array_equal(back['cuts'], t['cuts']))
        self.assertTrue(all(np.array_equal(back['table'][s], t['table'][s]) for s in range(10)))


class TestSixCells(unittest.TestCase):
    def test_cells_add_up(self):
        r = np.random.default_rng(11)
        n = 600
        day = r.integers(0, 9, size=n); rec = day * 10 + r.integers(0, 5, size=n)
        G = r.normal(0, 30, size=n)
        st3 = r.integers(0, 3, size=n); exempt = r.random(n) < 0.27
        w = Z.weights3(day, rec, np.ones(n, dtype=bool))
        for fn in (lambda v: float(np.dot(w, v)), lambda v: float(np.mean(v))):
            c = K.six_cells(fn, G, st3, exempt)
            self.assertEqual(len(c), 6)
            self.assertLess(abs(sum(c.values()) - fn(G)), 1e-9)


if __name__ == '__main__':
    unittest.main()
