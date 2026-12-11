"""CL240 synthetic tests (no truth, no ledger).  Env CL240_SCORER: directory holding the SHA-bound cl100 ego_scorer.py."""
import importlib.util
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cl240_core as C  # noqa: E402

EGO_SCORER_SHA256 = '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'


def load_es():
    d = os.environ['CL240_SCORER']
    import hashlib
    p = os.path.join(d, 'ego_scorer.py')
    with open(p, 'rb') as f:
        if hashlib.sha256(f.read()).hexdigest() != EGO_SCORER_SHA256:
            raise RuntimeError('ego_scorer SHA')
    if d not in sys.path:
        sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location('es_cl240_test', p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def synth_window(rng, n_occ=14, L=7, n_modes=6, T=60):
    """Ledger-like window: S0, n_occ deletions, n_occ*L swaps (o ascending, i ascending); traj (n, 6, T, 5) float32."""
    kind = [C.A_S0] + [C.A_DEL] * n_occ + [C.A_REP] * (n_occ * L)
    o = [-1] + list(range(1, n_occ + 1)) + [oo for oo in range(1, n_occ + 1) for _ in range(L)]
    i = [-1] * (1 + n_occ) + [ii for _ in range(n_occ) for ii in range(L)]
    n = len(kind)
    base = np.cumsum(rng.normal(1.0, 0.3, size=(n_modes, T, 2)), axis=1)
    traj = (base[None] + rng.normal(0, 0.4, size=(n, n_modes, T, 2))).astype(np.float32)
    traj = np.concatenate([traj, np.zeros((n, n_modes, T, 3), np.float32)], axis=-1)
    probs = rng.dirichlet(np.ones(n_modes), size=n).astype(np.float32)
    y = base[0, :30] + rng.normal(0, 1.5, size=(30, 2))
    return np.array(kind), np.array(o), np.array(i), traj, probs, y


def reference_D(ES, traj, probs, y):
    m30 = np.ones(30, dtype=bool)
    J = np.array([ES.multimodal_metrics(traj[j][..., :2], probs[j], y, m30)['top1_ade'] for j in range(len(probs))])
    return J


class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ES = load_es()

    def _analyze(self, seed=1, L=7, pool_e=None):
        rng = np.random.default_rng(seed)
        kind, o, i, traj, probs, y = synth_window(rng, L=L)
        Y, _ = C.top1_xy(traj, probs)
        s0 = 0
        pe = pool_e if pool_e is not None else rng.normal(0, 2.0, size=(5, 30, 2))
        out, D, per, e = C.analyze_window(kind, o, i, Y, s0, y, L, 2, 17, lambda idx: pe[idx], None, np.arange(len(pe)))
        return out, D, per, e, (kind, o, i, traj, probs, y, Y)

    # --- required test 1: e' = e gives the ledger H window by window
    def test_identity_eprime_equals_e(self):
        for seed in range(6):
            out, D, per, e, (kind, o, i, traj, probs, y, Y) = self._analyze(seed)
            J = reference_D(self.ES, traj, probs, y)
            Dref = J[0] - J
            Href = max(0.0, Dref[kind == C.A_REP].max())
            self.assertLess(np.max(np.abs(D - Dref)), 1e-9)
            self.assertLess(abs(out['H'] - Href), 1e-9)
            Did = C.gains(Y, 0, Y[0] - e)                                    # placebo path with e' = e
            Hid = C.window_hw(Did, kind, 7)[0]
            self.assertLess(abs(Hid - Href), 1e-9)
            self.assertLess(out['id_maxabs_D'], 1e-9)
            self.assertAlmostEqual(out['J0'], J[0], delta=1e-9)

    # --- required test 2: sign flip twice returns the original
    def test_sign_flip_twice(self):
        out, D, per, e, (kind, o, i, traj, probs, y, Y) = self._analyze(3)
        e2 = -(-e)
        self.assertTrue(np.array_equal(e2, e))
        D2 = C.gains(Y, 0, Y[0] - e2)
        self.assertTrue(np.array_equal(D2, C.gains(Y, 0, Y[0] - e)))
        # the sign placebo applied to -e is the identity again
        Ds = C.gains(Y, 0, Y[0] + (-e))
        self.assertLess(np.max(np.abs(Ds - D)), 1e-9)
        # four quarter turns = identity; 90 then 270 = identity
        self.assertTrue(np.allclose(C.rot(C.rot(e, 1), 3), e, atol=0, rtol=0))
        self.assertTrue(np.array_equal(C.rot(C.rot(C.rot(C.rot(e, 1), 1), 1), 1), e))

    # --- required test 3: donor scaling gives mean|e'| = J(S0)
    def test_donor_scaling(self):
        rng = np.random.default_rng(5)
        ed = rng.normal(0, 3, size=(20, 30, 2))
        for J0 in (0.5, 123.456, 9876.5):
            ep = C.scaled_donor_fields(ed, J0)
            got = 1000.0 * np.linalg.norm(ep, axis=-1).mean(axis=-1)
            self.assertLess(np.max(np.abs(got - J0)) / J0, 1e-12)
        out, *_ = self._analyze(4)
        self.assertLess(out['donor_scale_max_rel_dev'], 1e-12)

    def test_stream_reproducible_and_order(self):
        a = C.stream(1, 5).integers(0, 20, size=20)
        b = C.stream(1, 5).integers(0, 20, size=20)
        c = C.stream(2, 5).integers(0, 20, size=20)
        self.assertTrue(np.array_equal(a, b))
        self.assertFalse(np.array_equal(a, c))
        o1, *_ = self._analyze(7)
        o2, *_ = self._analyze(7)
        self.assertEqual(o1, o2)

    def test_donor_pools(self):
        rng = np.random.default_rng(0)
        n = 300
        tiers = list(rng.integers(0, 3, size=n)); days = ['d%d' % x for x in rng.integers(0, 8, size=n)]
        J0 = list(rng.uniform(1, 500, size=n)); ids = ['w%04d' % k for k in range(n)]
        pools = C.donor_pools(tiers, days, J0, ids)
        for w in range(n):
            p = pools[w]
            self.assertEqual(len(p), min(20, sum(1 for c in range(n) if tiers[c] == tiers[w] and days[c] != days[w])))
            for c in p:
                self.assertEqual(tiers[c], tiers[w]); self.assertNotEqual(days[c], days[w]); self.assertNotEqual(c, w)
            # nearest in rank: every eligible donor outside the pool is at least as far in rank as the farthest inside
            elig = sorted([c for c in range(n) if tiers[c] == tiers[w] and days[c] != days[w]] + [w], key=lambda c: (J0[c], ids[c]))
            rw = elig.index(w)
            dist = {c: abs(elig.index(c) - rw) for c in elig if c != w}
            far_in = max(dist[c] for c in p)
            self.assertTrue(all(dist[c] >= far_in for c in dist if c not in set(p.tolist())))

    def test_pt3(self):
        out, D, *_ = self._analyze(8, L=40)
        self.assertEqual(out['pt3_true_mall'], out['H'])
        # m >= L_w uses all candidates: equals H
        out2, *_ = self._analyze(9, L=3)
        for m in (4, 8, 16, 32):
            self.assertAlmostEqual(out2['pt3_true_m%d' % m], out2['H'], delta=1e-12)
            self.assertAlmostEqual(out2['pt3_donor_m%d' % m], out2['Hp_donor'], delta=1e-9)
        # monotone in expectation (loose check)
        self.assertLessEqual(out['pt3_true_m1'], out['pt3_true_m32'] + 1e-12)

    def test_transfer_and_tertiles(self):
        Ds = np.array([-1.0, 2.0, 2.0, 0.5]); Dd = np.array([9.0, -3.0, 7.0, 1.0])
        self.assertEqual(C.transfer_value(Ds, Dd, np.full(4, C.A_REP)), -3.0)   # first argmax
        self.assertEqual(C.transfer_value(-np.abs(Ds), Dd, np.full(4, C.A_REP)), 0.0)   # abstain
        parts = C.tertiles([0.3, 0.1, 0.2, 0.9, 0.5, 0.4, 0.7], ['a', 'b', 'c', 'd', 'e', 'f', 'g'])
        self.assertEqual([len(p) for p in parts], [3, 2, 2])
        self.assertEqual(parts[0], [1, 2, 0])

    def test_linear_projection_small_delta(self):
        # for small delta, D ~ g_lin: pooled R^2 near 1
        rng = np.random.default_rng(11)
        e = rng.normal(0, 2.0, size=(30, 2)) + 3.0
        y0 = rng.normal(0, 1, size=(30, 2)); y = y0 - e
        dl = rng.normal(0, 1e-3, size=(200, 30, 2))
        Y = np.concatenate([y0[None], y0[None] + dl])
        D = C.gains(Y, 0, y)[1:]
        ne = np.linalg.norm(e, axis=-1)
        g = -1000.0 * np.einsum('mtk,tk->m', dl, e / ne[:, None]) / 30
        self.assertGreater(C.pearson(D, g) ** 2, 0.999)

    def test_stats(self):
        self.assertIsNone(C.spearman([1, 1, 1], [1, 2, 3]))
        self.assertAlmostEqual(C.spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)
        self.assertTrue(np.array_equal(C.avg_ranks([3, 1, 3, 2]), [3.5, 1, 3.5, 2]))


if __name__ == '__main__':
    unittest.main()
