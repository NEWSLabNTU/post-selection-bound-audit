"""CL248 synthetic tests (brief step 1; SPEC v1.1 + AMENDMENT_01).  The coupled-mode F0 identity with CL245 runs on 241 in the dry run (same stand-in truth as
CL245's dry run, compared with CL245's dry SUMMARY.json) and again in the real run against CL245's real output."""
import inspect
import math
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cl244_core as Q  # noqa: E402
import cl248_core as W  # noqa: E402


class T(unittest.TestCase):
    # brief: tau = -inf -> CG equals C window by window
    def test_cg_tau_minus_inf_equals_c(self):
        rng = np.random.default_rng(0)
        r = rng.normal(size=(300, 30, 2)); p = 0.3 * rng.normal(size=(300, 30, 2))
        inc = Q.corr_gain(r, p)
        g, act = W.gated(inc, W.gate_score(p), -math.inf)
        self.assertTrue(np.array_equal(g, inc) and act.all())
        g2, act2 = W.gated(inc, W.gate_score(p), np.median(W.gate_score(p)))
        self.assertTrue(np.array_equal(g2[act2], inc[act2]) and np.all(g2[~act2] == 0))

    # brief: F2 / F3 statistics equal a hand computation; F2 reads only the cheap set (size L + 13)
    def test_delta_stats_and_cheap_set(self):
        rng = np.random.default_rng(1)
        for L in (1, 2, 5, 9):
            for i0 in range(L):
                cs = W.cheap_set(L, 14, 13, i0)
                self.assertEqual(len(cs), L + 13)
                want = sorted(set([13 * L + i for i in range(L)]) | set([o * L + i0 for o in range(14)]))
                self.assertEqual(cs.tolist(), want)
            d = rng.normal(size=(14 * L, 30, 2))
            st = W.delta_stats(d[cs])
            m = np.array([[np.mean([d[j, t, c] for j in cs]) for c in range(2)] for t in range(30)])
            s = np.array([[math.sqrt(np.mean([(d[j, t, c] - m[t, c]) ** 2 for j in cs])) for c in range(2)] for t in range(30)])
            self.assertLess(np.max(np.abs(st[:60] - m.reshape(-1))), 1e-12)
            self.assertLess(np.max(np.abs(st[60:] - s.reshape(-1))), 1e-12)
            # F2 ignores every swap outside the cheap set
            d2 = d.copy(); mask = np.ones(14 * L, bool); mask[cs] = False; d2[mask] = 1e6
            self.assertTrue(np.array_equal(W.delta_stats(d2[cs]), st))

    # brief: one-hot probabilities -> y_mix - y0 = 0, dispersion 0, entropy 0
    def test_f1_one_hot(self):
        rng = np.random.default_rng(2)
        traj = rng.normal(size=(6, 60, 5)).astype(np.float32)
        for k in range(6):
            p = np.zeros(6, np.float32); p[k] = 1.0
            x = W.f1_extra(traj, p)
            self.assertEqual(len(x), 122)
            self.assertTrue(np.all(x[:120] == 0.0))
            self.assertEqual(x[120], 1.0); self.assertEqual(x[121], 0.0)
        p = np.full(6, 1 / 6, np.float32)
        x = W.f1_extra(traj, p)
        self.assertAlmostEqual(x[121], math.log(6), places=6)

    # brief: the feature functions take no truth (signature check; the code review is in the report)
    def test_feature_signatures_have_no_truth(self):
        for fn in (W.f1_extra, W.cheap_set, W.delta_stats, Q.s0_summary):
            names = set(inspect.signature(fn).parameters)
            self.assertFalse(names & {'y', 'gt', 'truth', 'e', 'E', 'r', 'mask', 'label', 'labels'}, fn.__name__)

    def test_alpha_grid(self):
        self.assertEqual(W.ALPHAS, (0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0))
        self.assertEqual(Q.LAMBDAS, tuple(round(0.1 * k, 1) for k in range(11)))

    # amendment 01: decoupled mode, lambda grid with one value, tau = -inf -> CG equals C window by window
    def test_decoupled_single_lambda_cg_equals_c(self):
        rng = np.random.default_rng(5)
        r = rng.normal(size=(400, 30, 2)); base = 0.4 * rng.normal(size=(400, 30, 2))
        for lam in (0.0, 0.3, 1.0, 2.0):
            c_inc = Q.corr_gain(r, lam * base)
            p = lam * base
            cg_inc, act = W.gated(Q.corr_gain(r, p), W.gate_score(p), -math.inf)
            self.assertTrue(np.array_equal(cg_inc, c_inc) and act.all())

    def test_alpha_and_joint_tie_rules(self):
        self.assertEqual(W.alpha_by_error([(0.1, 2.0), (10.0, 1.5), (1000.0, 1.5)]), 1000.0)
        self.assertEqual(W.alpha_by_error([(0.01, 1.0), (1.0, 1.2)]), 0.01)
        r = np.ones((3, 30, 2))
        self.assertEqual(W.pred_error(r, r), 0.0)
        c = [{'lam': 0.5, 'U': 2.0, 'rate': 0.3, 'grid': 4}, {'lam': 0.2, 'U': 2.0 - 1e-7, 'rate': 0.9, 'grid': 9},
             {'lam': 0.2, 'U': 2.0 - 5e-7, 'rate': 0.1, 'grid': 2}, {'lam': 0.1, 'U': 1.9, 'rate': 0.0, 'grid': 1}]
        self.assertEqual(W.select_joint(c, 1e-6), c[2])
        self.assertEqual(W.LAM_GATED, (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.5, 2.0))


if __name__ == '__main__':
    unittest.main()
