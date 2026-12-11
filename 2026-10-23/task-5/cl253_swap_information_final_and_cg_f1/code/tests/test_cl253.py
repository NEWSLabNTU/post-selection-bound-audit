"""CL253 synthetic tests (brief step 1; no truth).  Only the tests the brief lists.  The section-1 regression (dry
version) runs in the dry run on 241 against CL248 v1.1's dry output."""
import inspect
import math
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cl240_core as C  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl248_core as W  # noqa: E402
import cl253_core as K5  # noqa: E402


def modes(rng):
    """Six pairwise different native modes (6, 30, 2), float32-valued as the stored ledger trajectories."""
    t = np.arange(1, 31)[:, None] / 10.0
    M = np.stack([t * np.array([1.0 + 0.7 * k, 0.3 * k - 0.5]) + 0.01 * rng.normal(size=(30, 2)) for k in range(6)])
    M = M.astype(np.float32).astype(np.float64)
    for a in range(6):
        for b in range(a + 1, 6):
            assert not np.array_equal(M[a], M[b])
    return M


class T(unittest.TestCase):
    # B: alpha and lambda grids with one value each and tau = -inf -> CG equals C window by window
    def test_B_single_grid_tau_minus_inf_cg_equals_c(self):
        rng = np.random.default_rng(0)
        r = rng.normal(size=(400, 30, 2)); base = 0.4 * rng.normal(size=(400, 30, 2))
        for lam in K5.LAM_GATED_B:
            c_inc = K5.c_outer(r, base, lam)
            cg_inc, act, sc = K5.cg_outer(r, base, lam, -math.inf)
            self.assertTrue(np.array_equal(cg_inc, c_inc) and act.all())
            # the joint rule with a single (alpha, lambda) and the single threshold -inf returns that candidate
            cand = [{'lam': lam, 'alpha': 10.0, 'tau': -math.inf, 'U': float(c_inc.mean()), 'rate': 1.0, 'grid': 11}]
            ch = K5.select_joint3(cand, 1e-6)
            self.assertTrue(np.array_equal(K5.cg_outer(r, base, ch['lam'], ch['tau'])[0], c_inc))

    # A3: beta = 0 -> increment identically 0; one-hot probabilities -> d_w = 0 and increment 0
    def test_A3_beta_zero_and_one_hot(self):
        rng = np.random.default_rng(1)
        r = rng.normal(size=(200, 30, 2)); d = rng.normal(size=(200, 30, 2))
        self.assertTrue(np.all(K5.a3_inc(r, d, 0.0) == 0.0))
        traj = rng.normal(size=(6, 60, 5)).astype(np.float32)
        for k in range(6):
            p = np.zeros(6, np.float32); p[k] = 1.0
            dw = K5.nat_direction(W.f1_extra(traj, p))
            self.assertEqual(dw.shape, (30, 2))
            self.assertTrue(np.all(dw == 0.0))
            self.assertEqual(float(K5.g_nat(dw)), 0.0)
            for beta in K5.A3_BETA:
                self.assertEqual(float(K5.a3_inc(r[0], dw, beta)), 0.0)

    # C: all swaps equal Top-1 -> f = 0, never acted; all swaps equal native mode j != k0 -> m_vote = j, f = 1
    def test_C_votes(self):
        rng = np.random.default_rng(2)
        M = modes(rng)
        for k0 in range(6):
            for L in (1, 3, 7):
                m = 14 * L
                v, f, mv, gsw = K5.votes(np.repeat(M[k0][None], m, axis=0), M[k0], M, k0)
                self.assertEqual(f, 0.0); self.assertEqual(mv, -1); self.assertEqual(int(v[k0]), m); self.assertEqual(gsw, 0.0)
                # f = 0 windows are not eligible for the vote arm, whatever the quota
                Fw = np.array([f, f, f]); repl = np.ones(3, bool)
                self.assertEqual(len(K5.top_q(np.where(repl, Fw, 0.0), repl & (Fw > 0), 3)), 0)
                for j in range(6):
                    if j == k0:
                        continue
                    v, f, mv, gsw = K5.votes(np.repeat(M[j][None], m, axis=0), M[k0], M, k0)
                    self.assertEqual(mv, j); self.assertEqual(f, 1.0); self.assertEqual(int(v[j]), m)

    # A2: the donor replaced by the window itself (r' = r) -> placebo increment equals the real increment bit for bit
    def test_A2_self_donor(self):
        rng = np.random.default_rng(3)
        R = rng.normal(size=(50, 30, 2)); p = 0.3 * rng.normal(size=(50, 30, 2))
        Jr = W.gate_score(R)
        for lam in (1.0, 0.3, 2.0):
            for k in range(50):
                real = float(Q.corr_gain(R[k], lam * p[k]))
                self.assertEqual(K5.placebo_gain(R[[k]], Jr[k], lam * p[k]), real)

    # D: e' = e through the placebo path equals H_nat bit for bit (float32-valued trajectories and truth, as stored)
    def test_D_identity(self):
        rng = np.random.default_rng(4)
        for _ in range(200):
            M = modes(rng)
            k0 = int(rng.integers(0, 6))
            y = (M[int(rng.integers(0, 6))] + 0.5 * rng.normal(size=(30, 2))).astype(np.float32).astype(np.float64)
            e = M[k0] - y
            self.assertEqual(K5.hnat_placebo(M, k0, e), K5.hnat_true(M, k0, y))
            self.assertTrue(np.array_equal(K5.hnat_placebo(M, k0, np.stack([e, e])), np.full(2, K5.hnat_true(M, k0, y))))

    # code review (mechanical part): feature, gate-score and vote functions take no truth, e, r or label
    def test_label_free_signatures(self):
        banned = {'y', 'gt', 'truth', 'e', 'E', 'r', 'R', 'r_w', 'e_prime', 'y_ref', 'mask', 'label', 'labels', 'lab'}
        for fn in (W.f1_extra, W.delta_stats, W.gate_score, Q.s0_summary, K5.nat_direction, K5.g_nat, K5.votes, K5.gap_second,
                   K5.quota, K5.top_q, K5.rank_sum, K5.score_bin, C.avg_ranks):
            self.assertFalse(set(inspect.signature(fn).parameters) & banned, fn.__name__)


if __name__ == '__main__':
    unittest.main()
