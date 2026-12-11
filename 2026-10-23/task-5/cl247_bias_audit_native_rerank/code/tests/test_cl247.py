"""CL247 unit tests on synthetic data (no truth, no ledger).  Run from the code directory: python -m unittest tests.test_cl247"""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402
import cl247_core as Z  # noqa: E402


def rng(s):
    return np.random.default_rng(s)


def synth_window(r):
    M = np.cumsum(r.normal(0, 0.3, size=(6, 30, 2)), axis=1)
    p = r.dirichlet(np.ones(6))
    y = np.cumsum(r.normal(0, 0.3, size=(30, 2)), axis=0)
    return M, p, y


class TestNative(unittest.TestCase):
    def test_true_prior_always_act_equals_native_hindsight(self):
        r = rng(1)
        for _ in range(200):
            M, p, y = synth_window(r)
            k0 = int(np.argmax(p))
            D = Z.native_gains(M, k0, y)
            self.assertEqual(D[k0], 0.0)
            e = M[k0] - y
            Dh = Z.native_dhat(M, k0, e)
            np.testing.assert_allclose(Dh, D, rtol=0, atol=1e-9)
            k, v = Z.native_best(Dh, k0)
            idx = [j for j in range(6) if j != k0]
            # always-act version realizes max_{k != k0} D(k)
            self.assertAlmostEqual(D[k], max(D[idx]), places=9)
            # act iff score > 0 realizes the native hindsight max(0, max_k D(k))
            real = D[k] if v > 0 else 0.0
            self.assertAlmostEqual(real, float(C.pos_max(D)), places=9)

    def test_native_best_skips_k0_and_ties_first(self):
        k, v = Z.native_best(np.array([5.0, 1.0, 3.0, 3.0, 9.0, 0.0]), 4)
        self.assertEqual((k, v), (0, 5.0))
        k, v = Z.native_best(np.array([0.0, 3.0, 3.0, 1.0, 1.0, 1.0]), 0)
        self.assertEqual(k, 1)

    def test_stacked_dhat(self):
        r = rng(2)
        M, p, y = synth_window(r)
        k0 = int(np.argmax(p))
        pri = r.normal(0, 1, size=(4, 30, 2))
        st = Z.native_dhat(M, k0, pri)
        for j in range(4):
            np.testing.assert_array_equal(st[j], Z.native_dhat(M, k0, pri[j]))

    def test_mix_onehot_is_top1(self):
        r = rng(3)
        for k0 in range(6):
            M, _, _ = synth_window(r)
            p = np.zeros(6); p[k0] = 0.7          # one-hot (unnormalized) -> normalized to 1
            np.testing.assert_array_equal(Z.y_mix(M, p), M[k0])

    def test_mix_is_weighted_mean(self):
        r = rng(4)
        M, p, _ = synth_window(r)
        np.testing.assert_allclose(Z.y_mix(M, 2 * p), np.einsum('k,ktc->tc', p / p.sum(), M), atol=1e-12)


class TestDecomposition(unittest.TestCase):
    def test_sum_identity(self):
        r = rng(5)
        for _ in range(300):
            M, p, y = synth_window(r)
            k0 = int(np.argmax(p))
            Ya = M[r.integers(6)] + r.normal(0, 0.2, size=(30, 2))
            J0 = float(C.ade_mm(M[k0], y))
            m, dsw, din, dist = Z.decompose(Ya, M, y, J0)
            Da = J0 - float(C.ade_mm(Ya, y))
            self.assertLess(abs(dsw + din - Da), 1e-9)
            self.assertEqual(m, int(np.argmin([C.ade_mm(M[k], Ya) for k in range(6)])))
            self.assertAlmostEqual(dsw, float(Z.native_gains(M, k0, y)[m]), places=9)

    def test_tie_takes_smallest_index(self):
        M = np.zeros((6, 30, 2)); M[1] = 1.0
        m, *_ = Z.decompose(np.full((30, 2), 0.5), M, np.zeros((30, 2)), 0.0)
        self.assertEqual(m, 0)


class TestHistory(unittest.TestCase):
    def hist(self, v, a, theta=0.3):
        tau = 0.1 * (np.arange(21) - 20)
        s = v * tau + 0.5 * a * tau ** 2
        return np.stack([s * np.cos(theta), s * np.sin(theta)], axis=-1)

    def test_cv_exact_on_constant_velocity(self):
        for v in (0.0, 3.0, 14.2):
            h = self.hist(v, 0.0)
            pred = Z.cv_pred(h, np.ones(21))
            t = 0.1 * np.arange(1, 31)
            truth = np.stack([v * t * np.cos(0.3), v * t * np.sin(0.3)], axis=-1)
            np.testing.assert_allclose(pred, truth, atol=1e-12)

    def test_cv_uses_last_two_valid(self):
        h = self.hist(5.0, 0.0)
        m = np.ones(21); m[20] = 0
        pred = Z.cv_pred(h, m)
        t = 0.1 * np.arange(1, 31)
        np.testing.assert_allclose(pred[:, 0], 5.0 * t * np.cos(0.3), atol=1e-12)
        self.assertIsNone(Z.cv_pred(h, np.eye(21)[3]))

    def test_cv_matches_features_v1_velocity(self):
        try:
            from cl162 import features_v1 as FV
        except ImportError:
            self.skipTest('features_v1 not importable here')
        r = rng(6)
        for _ in range(50):
            h = np.cumsum(r.normal(0, 0.5, size=(21, 2)), axis=0)
            m = (r.random(21) > 0.3).astype(int); m[20] = 1; m[5] = 1
            V = FV.valid_frames(m)
            v = FV.last2_velocity(h, V)
            pred = Z.cv_pred(h, m)
            np.testing.assert_allclose(pred[0], h[V[-1]] + v * 0.1 * (20 - V[-1] + 1), atol=1e-12)

    def test_a0_uniform_acceleration(self):
        for a in (-3.0, -0.4, 0.0, 0.6, 2.5):
            h = self.hist(7.0, a, theta=0.0)
            self.assertAlmostEqual(Z.a0_est(h[:, 0], np.ones(21)), a, places=9)
        m = np.ones(21); m[12] = 0
        self.assertIsNone(Z.a0_est(self.hist(7.0, 1.0)[:, 0], m))
        self.assertEqual([Z.a0_tier(x) for x in (-0.51, -0.5, 0.5, 0.51, None)], [0, 1, 1, 2, -1])


class TestPriors(unittest.TestCase):
    def test_wrong_layer(self):
        self.assertEqual([Z.wrong_layer(d) for d in range(10)], list(range(9, -1, -1)))

    def test_wrong_layer_lookup_and_sign(self):
        r = rng(7)
        E = r.normal(0, 1, size=(500, 30, 2))
        v0 = r.uniform(0, 20, size=500)
        cuts = P.decile_cuts(v0)
        st = P.stratum_p10(v0, cuts)
        med = {s: np.median(E[st == s], axis=0) for s in range(10)}
        for k in range(0, 500, 37):
            nc1 = med[Z.wrong_layer(st[k])]
            np.testing.assert_array_equal(nc1, med[9 - st[k]])
        # sign-flipped prior: D^ under -e equals D^ under e with the offsets negated
        M, p, y = synth_window(r)
        k0 = int(np.argmax(p))
        e = M[k0] - y
        a = Z.native_dhat(M, k0, -e)
        b = C.gains(2 * M[k0][None] - M, k0, M[k0] - e)
        np.testing.assert_allclose(a, b, atol=1e-9)


class TestWeights(unittest.TestCase):
    def test_wmedian_equal_weights(self):
        r = rng(8)
        for n in (1, 2, 5, 6, 101, 200):
            x = r.normal(size=n)
            self.assertAlmostEqual(Z.wmedian(x, np.ones(n)), float(np.median(x)), places=12)

    def test_weights3_mean_equals_nested_mean(self):
        r = rng(9)
        n = 400
        day = r.integers(0, 7, size=n); rec = day * 10 + r.integers(0, 4, size=n)
        keep = r.random(n) > 0.3
        x = r.normal(size=(n, 30, 2))
        w = Z.weights3(day, rec, keep)
        self.assertAlmostEqual(w.sum(), 1.0, places=12)
        ref = P.three_level_mean(x, np.flatnonzero(keep), day, rec)
        np.testing.assert_allclose(Z.profile(x, w)['mean'], ref, atol=1e-12)


class TestShape(unittest.TestCase):
    def test_recover(self):
        t = Z.T_SEC
        f = Z.shape_fit(np.full(30, 0.7))
        self.assertAlmostEqual(f['M1_c']['coef']['c'], 0.7, places=12)
        f = Z.shape_fit(-0.4 * t)
        self.assertAlmostEqual(f['M2_bt']['coef']['b'], -0.4, places=12)
        self.assertAlmostEqual(f['M2_bt']['R2'], 1.0, places=12)
        f = Z.shape_fit(0.25 * t ** 2)
        self.assertAlmostEqual(f['M3_at2']['coef']['a'], 0.25, places=12)
        self.assertAlmostEqual(f['M3_at2']['R2'], 1.0, places=12)
        f = Z.shape_fit(0.1 - 0.3 * t + 0.05 * t ** 2)
        c = f['M4_c_bt_at2']['coef']
        self.assertAlmostEqual(c['c'], 0.1, places=10); self.assertAlmostEqual(c['b'], -0.3, places=10)
        self.assertAlmostEqual(c['a'], 0.05, places=10); self.assertAlmostEqual(f['M4_c_bt_at2']['R2'], 1.0, places=10)


if __name__ == '__main__':
    unittest.main()
