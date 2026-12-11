"""CL259 synthetic tests (brief step 1; no truth).  Only the tests the brief lists.  The section-1 regression (dry
version) runs in the dry run on 241 against CL253's dry output."""
import inspect
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl247_core as N7  # noqa: E402
import cl248_core as W  # noqa: E402
import cl253_core as K5  # noqa: E402
import cl259_core as K9  # noqa: E402

TOL = 1e-9


def modes(rng, same=False):
    t = np.arange(1, 31)[:, None] / 10.0
    M = np.stack([t * np.array([1.0 + 0.7 * k, 0.3 * k - 0.5]) + 0.01 * rng.normal(size=(30, 2)) for k in range(6)])
    M = M.astype(np.float32).astype(np.float64)
    if same:
        M[:] = M[0]
    return M


def window(rng, L):
    """Synthetic replaceable window: Top-1 trajectories of S0, 14 deletions and 14 L swaps (float32-valued)."""
    n_act = 1 + 14 + 14 * L
    t = np.arange(1, 31)[:, None] / 10.0
    Y = (t * np.array([2.0, 0.1]) + 0.3 * rng.normal(size=(n_act, 30, 2))).astype(np.float32).astype(np.float64)
    kind = np.array([C.A_S0] + [C.A_DEL] * 14 + [C.A_REP] * (14 * L))
    return Y, 0, kind == C.A_REP


class T(unittest.TestCase):
    # N1, N3, N4: gate_score(c) = s (<= 1e-9 mm); windows with u = 0 do not act
    def test_N134_step(self):
        rng = np.random.default_rng(0)
        rh = 0.4 * rng.normal(size=(60, 30, 2))
        M = [modes(rng) for _ in range(60)]
        k0 = rng.integers(0, 6, size=60)
        us = {'N1': rh, 'N3': K9.n3_field(rh), 'N4': np.stack([K9.n4_field(rh[j], M[j], k0[j]) for j in range(60)])}
        for u in us.values():
            u = u.copy(); u[7] = 0.0
            for s in K9.STEPS:
                c, ok = K9.step_corr(u, s)
                self.assertTrue(ok.sum() == 59 and not ok[7] and np.all(c[7] == 0.0))
                self.assertLessEqual(float(np.max(np.abs(W.gate_score(c[ok]) - s))), TOL)
                sc = K9.gate_nan(W.gate_score(rh), ok)
                self.assertTrue(np.isnan(sc[7]) and np.isfinite(sc[ok]).all())
                self.assertFalse(W.gated(np.ones(60), sc, -np.inf)[1][7])        # NaN score: never acts

    # N2: g <= s -> c = rhat; g > s -> gate_score(c) = s
    def test_N2(self):
        rng = np.random.default_rng(1)
        rh = rng.normal(size=(200, 30, 2)) * rng.uniform(0.001, 0.2, size=(200, 1, 1))
        rh[3] = 0.0
        g = W.gate_score(rh)
        for s in K9.STEPS:
            c, ok = K9.n2_corr(rh, s)
            self.assertFalse(ok[3])
            lo, hi = ok & (g <= s), ok & (g > s)
            self.assertTrue(lo.any() and hi.any())
            self.assertTrue(np.array_equal(c[lo], rh[lo]))
            self.assertLessEqual(float(np.max(np.abs(W.gate_score(c[hi]) - s))), TOL)

    # N3: rhat itself is b t + a t^2 -> u = rhat (<= 1e-9)
    def test_N3_exact(self):
        rng = np.random.default_rng(2)
        t = N7.T_SEC[None, :, None]
        rh = rng.normal(size=(50, 1, 2)) * t + rng.normal(size=(50, 1, 2)) * t ** 2
        self.assertLessEqual(float(np.max(np.abs(K9.n3_field(rh) - rh))), TOL)
        self.assertLessEqual(float(np.max(np.abs(K9.n3_field(rh[0]) - rh[0]))), TOL)

    # N4: rhat = M[k] - M[k0] -> u = rhat (<= 1e-9); six identical modes -> u = 0, no action
    def test_N4_exact_and_degenerate(self):
        rng = np.random.default_rng(3)
        for _ in range(20):
            M = modes(rng)
            k0 = int(rng.integers(0, 6))
            for k in range(6):
                if k != k0:
                    self.assertLessEqual(float(np.max(np.abs(K9.n4_field(M[k] - M[k0], M, k0) - (M[k] - M[k0])))), TOL)
            Ms = modes(rng, same=True)
            u = K9.n4_field(0.3 * rng.normal(size=(30, 2)), Ms, k0)
            self.assertTrue(np.all(u == 0.0))
            c, ok = K9.step_corr(u[None], 50.0)
            self.assertTrue(not ok[0] and np.all(c == 0.0))

    # N5: y component of c is 0; lam * s_d <= b -> c = lam d, else gate_score(c) = b
    def test_N5(self):
        rng = np.random.default_rng(4)
        rh = rng.normal(size=(200, 30, 2)) * rng.uniform(0.001, 0.2, size=(200, 1, 1))
        rh[5, :, 0] = 0.0
        d = P.x_only(rh)
        nlo = nhi = 0
        for lam in K9.LAM8:
            for b in K9.STEPS:
                c, sd, ok = K9.n5_corr(rh, lam, b)
                self.assertTrue(np.all(c[..., 1] == 0.0) and not ok[5] and np.all(c[5] == 0.0))
                lo, hi = ok & (lam * sd <= b), ok & (lam * sd > b)
                nlo += int(lo.sum()); nhi += int(hi.sum())
                self.assertLessEqual(float(np.max(np.abs(c[lo] - lam * d[lo]), initial=0.0)), 1e-12)
                self.assertLessEqual(float(np.max(np.abs(W.gate_score(c[hi]) - b), initial=0.0)), TOL)
        self.assertTrue(nlo > 0 and nhi > 0)

    # N6: residuals all multiples of one shape -> v_k proportional to it with mean_t |v_k,t| = 1; gate_score(c) =
    # kappa m_k where the inner product is non-zero; inner product 0 -> no action
    def test_N6(self):
        rng = np.random.default_rng(5)
        t = N7.T_SEC[:, None]
        shape = t * np.array([1.0, 0.2]) + 0.1 * t ** 2 * np.array([0.5, -1.0])
        coef = rng.normal(size=40)
        res = coef[:, None, None] * shape[None]
        strata = np.repeat([2, 7], 20)
        fit = K9.n6_fit(res, strata)
        self.assertEqual(sorted(fit), [2, 7])
        for k, (v, mk) in fit.items():
            self.assertAlmostEqual(float(np.linalg.norm(v, axis=-1).mean()), 1.0, places=12)
            a_, b_ = v.reshape(-1), shape.reshape(-1)
            self.assertLessEqual(float(np.max(np.abs(a_ - b_ * (a_ @ b_) / (b_ @ b_)))), TOL)
            self.assertGreaterEqual(float(v[:, 0].sum()), 0.0)
            self.assertAlmostEqual(mk, float(np.median(W.gate_score(res[strata == k]))), places=9)
        rh = 0.3 * rng.normal(size=(30, 30, 2))
        rh[4] = 0.0                                                    # inner product exactly 0
        lay = np.array([2, 7, 5] * 10)                                 # layer 5 has no training window
        V, mk, has = K9.n6_lookup(fit, lay)
        ip = K9.n6_inner(rh, V)
        for kappa in K9.KAPPAS:
            c, aip, ok = K9.n6_corr(ip, V, mk, has, kappa)
            self.assertTrue(not ok[4] and not ok[lay == 5].any() and np.all(c[~ok] == 0.0))
            self.assertTrue(ok[(lay != 5) & (np.arange(30) != 4)].all())
            self.assertLessEqual(float(np.max(np.abs(W.gate_score(c[ok]) - kappa * mk[ok]))), TOL)
            sc = K9.gate_nan(aip, ok)
            self.assertFalse(W.gated(np.ones(30), sc, -np.inf)[1][~ok].any())

    # S_donor with the donor forced to the window itself, S_perm with the identity pairing, S_rand58 with all swaps,
    # S+ restricted to the 8 CL253 lambda values: identical to S(F0) window by window (score, chosen swap, realized)
    def test_S_identities(self):
        rng = np.random.default_rng(6)
        for L in (1, 3, 5, 9):
            Y, s0, sw = window(rng, L)
            m = int(sw.sum())
            base = 0.3 * rng.normal(size=(25, 30, 2))
            res5 = 0.5 * rng.normal(size=(5, 30, 2))
            a_of = np.repeat(np.arange(5), 5)
            # S(F0) as cl253_run.py computes it: dhat on lam * base, first maximum over the swaps, realized Dc[a, j]
            Dc = C.gains(Y, s0, np.stack([Y[s0] - res5[a] for a in range(5)]))[:, sw]
            ref_s = np.empty((25, 8)); ref_j = np.empty((25, 8), dtype=np.int64); ref_u = np.empty((25, 8))
            for p_ in range(25):
                for li, lam in enumerate(K5.LAM_GATED_B):
                    j, val = P.best_first(P.dhat(Y, s0, (lam * base[p_])[None])[0][sw])
                    ref_s[p_, li], ref_j[p_, li], ref_u[p_, li] = val, j, Dc[a_of[p_], j]
            sub = K9.rand_subset(17, m)
            full = np.arange(m, dtype=np.int64)
            for subset in (full, sub):
                o = K9.window_scores(Y, s0, sw, base, subset, cheap=None, donor=(Y, s0, sw), perm_base=base)
                real = K9.window_realized(Y, s0, sw, res5)
                self.assertTrue(np.array_equal(real, Dc))
                names = ['donor', 'perm'] + (['rand'] if subset is full else [])
                for nm in names:
                    self.assertTrue(np.array_equal(o[nm][0], ref_s), nm)
                    self.assertTrue(np.array_equal(o[nm][1], ref_j), nm)
                    self.assertTrue(np.array_equal(real[a_of[:, None], o[nm][1]], ref_u), nm)
                # S+ restricted to the 8 lambda values
                self.assertTrue(np.array_equal(o['S'][0][:, :8], ref_s) and np.array_equal(o['S'][1][:, :8], ref_j))
                o8 = K9.window_scores(Y, s0, sw, base, subset, lams=K9.LAM8)
                self.assertTrue(np.array_equal(o8['S'][0], ref_s) and np.array_equal(o8['S'][1], ref_j))
            # 14 L <= 58: the subset is all swaps
            if m <= K9.RAND_M:
                self.assertTrue(np.array_equal(sub, full))
            else:
                self.assertEqual(len(sub), K9.RAND_M)
                self.assertTrue(np.all(np.diff(sub) > 0) and sub.min() >= 0 and sub.max() < m)
            # the same window drawn twice gives the same indices
            self.assertTrue(np.array_equal(K9.rand_subset(17, m), sub))
        # the same rule through the selection: identical candidates -> identical choice
        cands = [{'lam': lam, 'alpha': al, 'U': float(rng.normal()), 'rate': float(rng.random()), 'grid': g}
                 for lam in K9.LAM8 for al in K9.ALPHAS for g in range(1, 13)]
        self.assertIs(K9.select_s(cands, 1e-6), K5.select_joint3(cands, 1e-6))
        # the pure-direction level sorts after lam = 10 among ties
        tie = [{'lam': K9.DIR, 'alpha': 10.0, 'U': 1.0, 'rate': 0.1, 'grid': 2}, {'lam': 10.0, 'alpha': 10.0, 'U': 1.0, 'rate': 0.1, 'grid': 2}]
        self.assertEqual(K9.select_s(tie, 1e-6)['lam'], 10.0)

    # pure direction: rhat = (1, 0) in every frame, two swaps with offsets (-1, 0) and (1, 0) -> the same action as
    # cl243_core.dhat with best_first on the swap rows; a frame with rhat = 0 contributes -1000 |delta| / 30
    def test_pure_direction(self):
        y0 = np.zeros((30, 2))
        Y = np.stack([y0, y0 + np.array([-1.0, 0.0]), y0 + np.array([1.0, 0.0])])
        sw = np.array([False, True, True])
        rh = np.tile(np.array([1.0, 0.0]), (30, 1))
        j_d, _ = P.best_first(P.dhat(Y, 0, rh)[sw])
        sc, j = K9.pick_dir(Y, 0, sw, rh[None])
        self.assertEqual(int(j[0]), j_d)
        self.assertTrue(np.array_equal(K9.dir_scores(Y[sw] - Y[0][None], rh), np.array([1000.0, -1000.0])))
        # hand check of a zero frame: delta = (3, 4) in every frame (|delta| = 5), rhat = (1, 0) except frame 11 = 0
        delta = np.tile(np.array([3.0, 4.0]), (1, 30, 1))
        rh0 = rh.copy(); rh0[11] = 0.0
        full = float(K9.dir_scores(delta, rh)[0])                      # -1000 * 3
        withz = float(K9.dir_scores(delta, rh0)[0])                    # 29 frames -1000 * 3 / 30, one frame -1000 * 5 / 30
        self.assertAlmostEqual(full, -3000.0, places=9)
        self.assertAlmostEqual(withz - full * 29.0 / 30.0, -1000.0 * 5.0 / 30.0, places=9)
        zero = np.zeros((30, 2))
        self.assertAlmostEqual(float(K9.dir_scores(delta, zero)[0]), -5000.0, places=9)

    # code review (mechanical part): per-window direction-field, gate-score and swap-score functions take no truth,
    # e, r or label; the fit function n6_fit takes the training residuals only
    def test_label_free_signatures(self):
        banned = {'y', 'gt', 'truth', 'e', 'E', 'r', 'R', 'r_w', 'res', 'res5', 'res_train', 'e_prime', 'y_ref', 'mask',
                  'label', 'labels', 'lab'}
        for fn in (K9.n3_field, K9.n4_field, K9.step_corr, K9.n2_corr, K9.n5_corr, K9.n6_lookup, K9.n6_inner, K9.n6_corr,
                   K9.gate_nan, K9.dir_scores, K9.prior_stack, K9.pick_dhat, K9.pick_dir, K9.window_scores, K9.rand_subset,
                   K9.perm_partner, K9.first_donor, K9.in_cheap_set, W.gate_score, P.x_only, Q.cheap_Y):
            self.assertFalse(set(inspect.signature(fn).parameters) & banned, fn.__name__)
        self.assertEqual(list(inspect.signature(K9.n6_fit).parameters), ['res_train', 'strata_train'])
        self.assertEqual(list(inspect.signature(K9.window_realized).parameters), ['Y', 's0', 'sw', 'res5'])


if __name__ == '__main__':
    unittest.main()
