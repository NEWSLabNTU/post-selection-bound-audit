"""CL245 synthetic tests (brief step 1; the CL244 replay test runs on 241 as `cl245_run.py replay`)."""
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl245_core as Z  # noqa: E402


def synth(rng, L=6):
    kind = np.array([C.A_S0] + [C.A_DEL] * C.K + [C.A_REP] * (C.K * L))
    o = np.array([-1] + list(range(1, C.K + 1)) + [oo for oo in range(1, C.K + 1) for _ in range(L)])
    i = np.array([-1] * (1 + C.K) + [ii for _ in range(C.K) for ii in range(L)])
    base = np.cumsum(rng.normal(1.0, 0.3, size=(30, 2)), axis=0)
    Y = base[None] + rng.normal(0, 0.4, size=(len(kind), 30, 2))
    y = base + rng.normal(0, 1.5, size=(30, 2))
    return kind, o, i, Y, y


class T(unittest.TestCase):
    # brief 1a: etilde = 0 -> section A quantities identical to CL240's (same analyze_window inputs bit for bit)
    def test_etilde_zero_reproduces_cl240(self):
        rng = np.random.default_rng(0)
        for w in range(5):
            kind, o, i, Y, y = synth(rng)
            E = rng.normal(0, 2, size=(8, 30, 2)); E[0] = Y[0] - y
            pool = np.arange(1, 8)
            ref = C.analyze_window(kind, o, i, Y, 0, y, 6, 2, w, lambda idx: E[idx], None, pool)
            Et0 = np.zeros((8, 30, 2))
            got = C.analyze_window(kind, o, i, Y, 0, y + Et0[0], 6, 2, w, lambda idx: (E - Et0)[idx], None, pool)
            self.assertEqual(ref[0], got[0])
            self.assertTrue(np.array_equal(ref[1], got[1]))

    # brief 1b: rhat = r, lambda = 1 -> C-c total = J(S0)
    def test_cc_exact_prior_gives_J0(self):
        rng = np.random.default_rng(1)
        for _ in range(20):
            y0 = rng.normal(0, 5, size=(30, 2)); y = y0 + rng.normal(0, 2, size=(30, 2))
            e = y0 - y; et = rng.normal(0, 1, size=(30, 2)); r = e - et
            J0 = float(C.ade_mm(y0, y))
            Gc = float(Q.corr_gain(e, et))
            total = Gc + float(Q.corr_gain(r, 1.0 * r))
            self.assertAlmostEqual(total, J0, delta=1e-9)

    # brief 1c: an S-PI-c that never acts has total = G_c bit for bit (the CL244 replay runs on 241)
    def test_never_act_equals_baseline(self):
        rng = np.random.default_rng(2)
        G = rng.normal(0, 30, size=2915)
        self.assertTrue(np.array_equal(Z.never_act_total(G), G))
        self.assertTrue(np.array_equal(Z.total_with_action(G, np.zeros(2915, dtype=bool), rng.normal(size=2915)), G))
        act = rng.random(2915) < 0.3; inc = rng.normal(size=2915)
        t = Z.total_with_action(G, act, inc)
        self.assertTrue(np.array_equal(t[~act], G[~act]) and np.allclose(t[act], G[act] + inc[act]))

    # brief 1d: S-PI-cheap-c = full on strictly additive offsets (residual prior)
    def test_cheap_c_additive(self):
        rng = np.random.default_rng(3)
        for _ in range(30):
            L = int(rng.integers(2, 9))
            a_o = rng.integers(-40, 40, size=(C.K, 30, 2)) / 8.0; b_i = rng.integers(-40, 40, size=(L, 30, 2)) / 8.0
            y0 = rng.integers(-80, 80, size=(30, 2)) / 4.0
            d = (a_o[:, None] + b_i[None]).reshape(-1, 30, 2)
            kind = np.array([C.A_S0] + [C.A_DEL] * C.K + [C.A_REP] * (C.K * L))
            Y = np.concatenate([y0[None], y0[None] + rng.normal(0, 1, size=(C.K, 30, 2)), y0[None] + d])
            sw = kind == C.A_REP
            Yc = Q.cheap_Y(Y, sw, 0, L, C.K - 1, int(rng.integers(0, L)))
            rhat = rng.normal(0, 1, size=(30, 2))
            self.assertEqual(P.best_first(P.dhat(Y, 0, rhat)[sw])[0], P.best_first(P.dhat(Yc, 0, rhat)[sw])[0])

    def test_dc_definition(self):
        # realized D_c(a) = mean|r| - mean|r + delta_a| equals gains with the stand-in truth y0 - r
        rng = np.random.default_rng(4)
        kind, o, i, Y, y = synth(rng)
        r = rng.normal(0, 1, size=(30, 2))
        Dc = C.gains(Y, 0, Y[0] - r)
        dl = Y - Y[0]
        want = 1000 * (np.linalg.norm(r, axis=-1).mean() - np.linalg.norm(r + dl, axis=-1).mean(axis=-1))
        self.assertLess(np.max(np.abs(Dc - want)), 1e-9)

    def test_keys(self):
        self.assertEqual(len(Z.all_keys(3)), 5 + 10 + 10)
        self.assertEqual(Z.resid_key(frozenset({0}), 0), frozenset({0}))
        self.assertEqual(Z.resid_key(frozenset({0, 3}), 1), frozenset({0, 1, 3}))
        self.assertEqual(Z.model_key(2, 2), frozenset({2}))
        self.assertEqual(Z.model_key(2, 4), frozenset({2, 4}))


if __name__ == '__main__':
    unittest.main()
