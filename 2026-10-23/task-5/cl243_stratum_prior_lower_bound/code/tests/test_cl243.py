"""CL243 synthetic tests (spec section 4) - no truth, no ledger."""
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402


def synth(rng, L=6, n_occ=14):
    kind = np.array([C.A_S0] + [C.A_DEL] * n_occ + [C.A_REP] * (n_occ * L))
    n = len(kind)
    base = np.cumsum(rng.normal(1.0, 0.3, size=(30, 2)), axis=0)
    Y = base[None] + rng.normal(0, 0.3, size=(n, 30, 2))
    y = base + rng.normal(0, 1.0, size=(30, 2))
    return kind, Y, y


class T(unittest.TestCase):
    # spec 4 test 1: ebar = e -> D^ = D, so the always-act S-PI realizes max D (= H_w when max D > 0) and the
    # "D^ > 0" rule realizes H_w exactly; ties resolved identically (first maximum in ledger order).
    def test_ebar_equals_e_gives_H(self):
        for seed in range(20):
            kind, Y, y = synth(np.random.default_rng(seed))
            e = Y[0] - y
            D = C.gains(Y, 0, y)
            Dh = P.dhat(Y, 0, e)
            self.assertLess(np.max(np.abs(Dh - D)), 1e-9)
            sw = kind == C.A_REP
            j, v = P.best_first(Dh[sw])
            jo, vo = P.best_first(D[sw])
            self.assertEqual(j, jo)
            H = C.pos_max(D[sw])
            realized_always = D[sw][j]
            realized_pos = realized_always if v > 0 else 0.0
            self.assertAlmostEqual(realized_pos, H, delta=1e-12)
            if vo > 0:
                self.assertAlmostEqual(realized_always, H, delta=1e-12)
        # ties: two equal maxima -> the first in ledger order for both
        s = np.array([1.0, 3.0, 3.0, 2.0])
        self.assertEqual(P.best_first(s), (1, 3.0))

    # spec 4 test 2: C-PI with ebar = e -> gain = J(S0)
    def test_cpi_ebar_equals_e(self):
        for seed in range(10):
            kind, Y, y = synth(np.random.default_rng(100 + seed))
            e = Y[0] - y
            J0 = float(C.ade_mm(Y[0], y))
            self.assertAlmostEqual(P.cpi_gain(e, e, J0), J0, delta=1e-12)
            # the corrected prediction y0 - e equals y
            self.assertLess(np.max(np.abs((Y[0] - e) - y)), 1e-12)
            self.assertAlmostEqual(P.cpi_pred(e, e), 1000.0 * np.linalg.norm(e, axis=-1).mean(), delta=1e-9)

    # spec 4 test 3: ebar = 0 -> D^ <= 0 for every action
    def test_ebar_zero_nonpositive(self):
        for seed in range(10):
            kind, Y, y = synth(np.random.default_rng(200 + seed))
            Dh = P.dhat(Y, 0, np.zeros((30, 2)))
            self.assertTrue(np.all(Dh <= 0.0))
            self.assertEqual(Dh[0], 0.0)

    def test_three_level_mean(self):
        rng = np.random.default_rng(3)
        E = rng.normal(size=(7, 30, 2))
        day = np.array([0, 0, 0, 1, 1, 2, 2]); rec = np.array([0, 0, 1, 2, 2, 3, 4])
        got = P.three_level_mean(E, np.arange(7), day, rec)
        d0 = ((E[0] + E[1]) / 2 + E[2]) / 2
        d1 = (E[3] + E[4]) / 2
        d2 = (E[5] + E[6]) / 2
        self.assertLess(np.max(np.abs(got - (d0 + d1 + d2) / 3)), 1e-12)
        self.assertIsNone(P.three_level_mean(E, [], day, rec))

    def test_strata_and_prior(self):
        v0 = np.array([0.0, 0.2, 0.5, 3.0, 4.99, 5.0, 12.0])
        self.assertEqual(P.stratum_p3(v0).tolist(), [0, 0, 1, 1, 1, 2, 2])
        rng = np.random.default_rng(1)
        v = rng.uniform(0, 20, size=1000)
        cuts = P.decile_cuts(v)
        st = P.stratum_p10(v, cuts)
        self.assertEqual(sorted(set(st.tolist())), list(range(10)))
        self.assertTrue(all(abs(np.mean(st == k) - 0.1) < 0.01 for k in range(10)))
        # build_prior uses only eligible windows; strata assigned to all windows
        E = rng.normal(size=(1000, 30, 2)); day = np.arange(1000) // 50; rec = np.arange(1000) // 10
        elig = np.arange(1000) < 600
        pr = P.build_prior(E, v, day, rec, elig, 'P10')
        self.assertEqual(len(pr['strata']), 1000)
        self.assertEqual(sum(pr['count'].values()), 600)
        np.testing.assert_allclose(pr['cuts'], P.decile_cuts(v[:600]))
        k0 = np.flatnonzero(elig & (pr['strata'] == 0))
        self.assertLess(np.max(np.abs(pr['prior'][0] - P.three_level_mean(E, k0, day, rec))), 1e-15)

    def test_x_only(self):
        e = np.arange(60, dtype=float).reshape(30, 2)
        x = P.x_only(e)
        self.assertTrue(np.array_equal(x[:, 0], e[:, 0])); self.assertTrue(np.all(x[:, 1] == 0))


if __name__ == '__main__':
    unittest.main()
