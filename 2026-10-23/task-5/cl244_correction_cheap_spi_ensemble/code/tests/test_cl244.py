"""CL244 synthetic tests (brief step 1; the CL243 replay test runs on 241 as `cl244_run.py replay`)."""
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402


class T(unittest.TestCase):
    # brief 1a: C-shrink with lambda = 0 -> gain exactly 0
    def test_shrink_lambda0_zero(self):
        rng = np.random.default_rng(0)
        E = rng.normal(0, 2, size=(50, 30, 2)); eb = rng.normal(0, 1, size=(50, 30, 2))
        g = Q.corr_gain(E, 0.0 * eb)
        self.assertTrue(np.all(g == 0.0))

    # brief 1b: C-learn with e^ = e and lambda = 1 -> gain = J(S0)
    def test_learn_exact_gives_J0(self):
        rng = np.random.default_rng(1)
        for _ in range(20):
            y0 = np.cumsum(rng.normal(1, 0.3, size=(30, 2)), axis=0); y = y0 + rng.normal(0, 1.5, size=(30, 2))
            e = y0 - y
            J0 = float(C.ade_mm(y0, y))
            self.assertAlmostEqual(float(Q.corr_gain(e, 1.0 * e)), J0, delta=1e-9)
        # and through the ridge: a target that is exactly linear in x is recovered (alpha -> 0), so e^ = e
        X = rng.normal(size=(400, 5)); B = rng.normal(size=(5, 60)); Y = X @ B + 0.3
        r = Q.Ridge(X, Y, 1e-10)
        self.assertLess(np.max(np.abs(r.predict(X) - Y)), 1e-6)

    # brief 1c: S-PI-cheap equals full S-PI on strictly additive offsets (exactly representable values)
    def test_cheap_additive_same_action(self):
        rng = np.random.default_rng(2)
        for t in range(30):
            L = int(rng.integers(2, 9))
            n_occ = C.K
            a_o = rng.integers(-40, 40, size=(n_occ, 30, 2)) / 8.0
            b_i = rng.integers(-40, 40, size=(L, 30, 2)) / 8.0
            y0 = rng.integers(-80, 80, size=(30, 2)) / 4.0
            d = (a_o[:, None] + b_i[None]).reshape(-1, 30, 2)
            kind = np.array([C.A_S0] + [C.A_DEL] * n_occ + [C.A_REP] * (n_occ * L))
            Y = np.concatenate([y0[None], y0[None] + rng.normal(0, 1, size=(n_occ, 30, 2)), y0[None] + d])
            sw = kind == C.A_REP
            i0 = int(rng.integers(0, L))
            Yc = Q.cheap_Y(Y, sw, 0, L, C.K - 1, i0)
            self.assertTrue(np.array_equal(Yc, Y))
            eb = rng.normal(0, 2, size=(30, 2))
            jf, _ = P.best_first(P.dhat(Y, 0, eb)[sw])
            jc, _ = P.best_first(P.dhat(Yc, 0, eb)[sw])
            self.assertEqual(jf, jc)
            self.assertEqual(Q.r2_flat(Yc[sw] - Yc[0], Y[sw] - Y[0]), 1.0)
        # the approximation reads only row o0 and column i0
        L = 5
        d = rng.normal(size=(C.K * L, 30, 2))
        dd = d.copy().reshape(C.K, L, 30, 2); dd[:C.K - 1, [i for i in range(L) if i != 2]] = 99.0
        self.assertTrue(np.array_equal(Q.cheap_delta(d, L, C.K - 1, 2), Q.cheap_delta(dd.reshape(-1, 30, 2), L, C.K - 1, 2)))

    # brief 1d: three identical outputs -> ensemble gain exactly 0
    def test_ensemble_identical_zero(self):
        rng = np.random.default_rng(3)
        Y0 = rng.normal(0, 10, size=(40, 30, 2)); y = rng.normal(0, 10, size=(40, 30, 2))
        ens = Q.ensemble(np.stack([Y0, Y0, Y0]))
        self.assertTrue(np.array_equal(ens, Y0))
        self.assertTrue(np.all(Q.ens_gain(Y0, ens, y) == 0.0))
        a, b, c = (rng.normal(size=(30, 2)) for _ in range(3))
        self.assertLess(np.max(np.abs(Q.ensemble(np.stack([a, b, c])) - (a + b + c) / 3)), 1e-12)

    def test_select_tie_rule(self):
        c = [{'lam': 0.0, 'alpha': 0.1, 'U': 0.0}, {'lam': 0.0, 'alpha': 1000.0, 'U': 0.0},
             {'lam': 0.3, 'alpha': 10.0, 'U': 0.0}]
        self.assertEqual(Q.select_lam_alpha(c), {'lam': 0.0, 'alpha': 1000.0, 'U': 0.0})
        c.append({'lam': 0.9, 'alpha': 1.0, 'U': 1.5})
        self.assertEqual(Q.select_lam_alpha(c)['lam'], 0.9)
        self.assertEqual(Q.select_lam_alpha([{'lam': 0.2, 'alpha': None, 'U': 1.0}, {'lam': 0.1, 'alpha': None, 'U': 1.0}])['lam'], 0.1)

    def test_ridge_standardization_training_only(self):
        rng = np.random.default_rng(4)
        X = rng.normal(5, 3, size=(100, 4)); X[:, 2] = 7.0                     # constant column on training
        Y = rng.normal(size=(100, 60))
        r = Q.Ridge(X, Y, 10.0)
        Xt = rng.normal(size=(10, 4))
        Z = r._std(Xt)
        self.assertTrue(np.all(Z[:, 2] == 0))
        np.testing.assert_allclose(r.mu, X.mean(axis=0))
        self.assertTrue(np.allclose(Q.Ridge(X, Y, 1e12).predict(Xt), Y.mean(axis=0), atol=1e-6))

    def test_s0_summary(self):
        rng = np.random.default_rng(5)
        traj = rng.normal(size=(6, 60, 5)); p = np.array([0.1, 0.4, 0.2, 0.05, 0.15, 0.1])
        s = Q.s0_summary(traj, p)
        self.assertEqual(len(s), 15)
        self.assertAlmostEqual(s[6], 0.2)
        self.assertTrue(np.allclose(s[7:9], traj[1, 9, :2]) and np.allclose(s[11:13], traj[1, 29, :2]))
        self.assertTrue(np.allclose(s[13:15], traj[:, 29, :2].std(axis=0)))

    def test_corr_gain_matches_cl243(self):
        rng = np.random.default_rng(6)
        e = rng.normal(size=(30, 2)); c = rng.normal(size=(30, 2))
        y0 = rng.normal(size=(30, 2)); y = y0 - e
        J0 = float(C.ade_mm(y0, y))
        self.assertAlmostEqual(float(Q.corr_gain(e, c)), P.cpi_gain(e, c, J0), delta=1e-9)


if __name__ == '__main__':
    unittest.main()
