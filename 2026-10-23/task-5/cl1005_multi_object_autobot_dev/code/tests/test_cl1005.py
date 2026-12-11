"""Synthetic tests of cl1005_core (no truth, no ledger, no model).  Run from code/: python -m unittest tests.test_cl1005
CL131_TOOLS (env) points at the directory that holds the cl131 package (for semantics.build_actions)."""
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.environ.get('CL131_TOOLS', os.path.join(HERE, '..', '..', 'cl131_post_seed2_tools', 'tools')))
import cl240_core as C  # noqa: E402
import cl259_core as K9  # noqa: E402
import cl1005_core as M  # noqa: E402
from cl131 import semantics as S  # noqa: E402
from cl131.common import A_S0, A_DEL, A_REP, AGENT_FIELDS  # noqa: E402

FIELDS = AGENT_FIELDS


def window_tensors(rng, A=15, L=4, nv=15):
    shapes = {'obj_trajs': (21, 39), 'obj_trajs_mask': (21,), 'obj_trajs_pos': (21, 3), 'obj_trajs_last_pos': (3,)}
    s0, cand = {}, {}
    for f, sh in shapes.items():
        if f == 'obj_trajs_mask':
            s0[f] = rng.random((A,) + sh) > 0.3
            cand[f] = rng.random((L,) + sh) > 0.3
        else:
            s0[f] = rng.normal(size=(A,) + sh).astype(np.float32)
            cand[f] = rng.normal(size=(L,) + sh).astype(np.float32)
        s0[f][nv:] = 0
    return s0, cand


def synth_window(rng, L):
    n = 1 + C.K + C.K * L
    kind = np.array([A_S0] + [A_DEL] * C.K + [A_REP] * (C.K * L))
    Y = np.cumsum(rng.normal(scale=0.3, size=(n, 30, 2)), axis=1)
    return Y, kind


class TestCombo(unittest.TestCase):
    def test_single_actions_equal_semantics(self):
        rng = np.random.default_rng(1)
        for nv, L in ((15, 4), (9, 0)):
            s0, cand = window_tensors(rng, L=max(L, 1), nv=nv)
            if L == 0:
                cand = {f: v[:0] for f, v in cand.items()}
            acts = [(A_S0, -1, -1)] + [(A_DEL, o, -1) for o in range(1, nv)]
            if L:
                acts += [(A_REP, o, i) for o in range(1, nv) for i in range(L)]
            ref = S.build_actions(s0, cand, acts)
            for j, (kind, o, i) in enumerate(acts):
                key = M.combo_key((o,), ()) if kind == A_DEL else (M.combo_key((), ((o, i),)) if kind == A_REP else M.combo_key())
                b = M.build_combo(s0, cand, key, FIELDS)
                for f in FIELDS:
                    self.assertTrue(S.arrays_equal(b[f], ref[f][j]), (kind, o, i, f))

    def test_multi_layout_and_ids(self):
        rng = np.random.default_rng(2)
        s0, cand = window_tensors(rng, L=6)
        key = M.combo_key((), ((9, 2), (3, 5), (12, 0)))
        self.assertEqual(key[1], ((3, 5), (9, 2), (12, 0)))
        b = M.build_combo(s0, cand, key, FIELDS)
        kept = [s for s in range(15) if s not in (3, 9, 12)]
        np.testing.assert_array_equal(b['obj_trajs'][:12], s0['obj_trajs'][kept])
        np.testing.assert_array_equal(b['obj_trajs'][12:], cand['obj_trajs'][[5, 2, 0]])
        ids = M.combo_ids(list(range(100, 115)), list(range(200, 206)), key)
        self.assertEqual(ids, [100 + s for s in kept] + [205, 202, 200])
        kd = M.combo_key((4, 2), ())
        bd = M.build_combo(s0, cand, kd, FIELDS)
        kept = [s for s in range(15) if s not in (2, 4)]
        np.testing.assert_array_equal(bd['obj_trajs'][:13], s0['obj_trajs'][kept])
        self.assertFalse(bd['obj_trajs'][13:].any() or bd['obj_trajs_mask'][13:].any())
        for bad in (M.combo_key((), ((3, 1), (3, 2))), M.combo_key((), ((3, 1), (4, 1))), M.combo_key((0,), ())):
            with self.assertRaises(ValueError):
                M.combo_ids(list(range(100, 115)), list(range(200, 206)), bad)
        with self.assertRaises(ValueError):
            M.combo_ids(list(range(100, 115)), [101, 200], M.combo_key((), ((3, 0),)))


class TestGreedy(unittest.TestCase):
    def test_step1_equals_pick_dhat(self):
        rng = np.random.default_rng(3)
        for L in (1, 3, 7):
            Y, kind = synth_window(rng, L)
            sw = kind == A_REP
            pri = rng.normal(scale=0.5, size=(70, 30, 2))
            picks, gains = M.greedy(Y, 0, sw, L, pri)
            (ps, pj), = K9.pick_dhat(Y, 0, sw, pri)
            self.assertTrue(np.array_equal(ps, gains[:, 0]))
            self.assertTrue(np.array_equal(pj, picks[:, 0]))

    def test_against_naive_greedy(self):
        rng = np.random.default_rng(4)
        L = 3
        Y, kind = synth_window(rng, L)
        sw = kind == A_REP
        swr = np.flatnonzero(sw)
        pri = rng.normal(scale=0.8, size=(9, 30, 2))
        picks, gains = M.greedy(Y, 0, sw, L, pri)
        for p_ in range(len(pri)):
            yt = Y[0] - pri[p_]
            chosen, g_cur = [], None
            for step in range(M.K_MAX):
                best, bq = None, None
                for q in range(len(swr)):
                    o, i = M.swap_oi(q, L)
                    if any(M.swap_oi(c, L)[0] == o or M.swap_oi(c, L)[1] == i for c in chosen):
                        continue
                    g = M.realized(Y[0], M.additive(Y, 0, [swr[c] for c in chosen + [q]]), yt)
                    if best is None or g > best:
                        best, bq = g, q
                if bq is None or (step > 0 and not best > g_cur):
                    break
                chosen.append(bq); g_cur = best
            self.assertEqual([int(q) for q in picks[p_] if q >= 0], chosen)
            np.testing.assert_allclose(gains[p_, len(chosen) - 1], g_cur, atol=1e-9)
            for k in range(len(chosen), M.K_MAX):
                self.assertEqual(gains[p_, k], gains[p_, len(chosen) - 1])

    def test_additive_and_realized_identities(self):
        rng = np.random.default_rng(5)
        L = 4
        Y, kind = synth_window(rng, L)
        sw = kind == A_REP
        r = rng.normal(scale=0.4, size=(5, 30, 2))
        Dc = K9.window_realized(Y, 0, sw, r)
        swr = np.flatnonzero(sw)
        for q in (0, 7, len(swr) - 1):
            self.assertTrue(np.array_equal(M.additive(Y, 0, [swr[q]]), Y[swr[q]]))
            for a in range(5):
                self.assertEqual(M.realized(Y[0], Y[swr[q]], Y[0] - r[a]), Dc[a, q])
        self.assertEqual(M.prefix(np.array([4, 9, -1, -1, -1]), 5), [4, 9])
        self.assertEqual(M.prefix(np.array([4, 9, 2, 1, 0]), 3), [4, 9, 2])


class TestDeletion(unittest.TestCase):
    def test_order_and_random(self):
        d = np.array([0.5, 2.0, 2.0, -1.0, 3.0])
        self.assertEqual(M.delete_order(d).tolist(), [5, 2, 3, 1, 4])
        a = M.random_deletions(1, 17, 14)
        b = M.random_deletions(1, 17, 14)
        c = M.random_deletions(2, 17, 14)
        for k in M.KS:
            self.assertEqual(a[k].tolist(), b[k].tolist())
            self.assertEqual(len(set(a[k].tolist())), k)
            self.assertTrue(a[k].min() >= 1 and a[k].max() <= 14 and list(a[k]) == sorted(a[k]))
        self.assertNotEqual([a[k].tolist() for k in M.KS], [c[k].tolist() for k in M.KS])

    def test_design_reading(self):
        self.assertEqual(M.design_reading({2: 'ding', 3: 'jia', 5: 'wu'}), 'positive')
        self.assertEqual(M.design_reading({2: 'ding', 3: 'bing', 5: 'ding'}), 'negative')
        self.assertEqual(M.design_reading({2: 'ding', 3: 'wu', 5: 'ding'}), 'undetermined')
        self.assertEqual(M.design_reading({2: 'ding', 3: None, 5: 'ding'}), 'undetermined')


class TestAvgTree(unittest.TestCase):
    def test_missing_values(self):
        import importlib
        R = importlib.import_module('cl1005_run')

        class Rep:
            def average(self, items):
                return {'x': {'value': float(np.mean([it['x']['value'] for it in items]))}}
        per = [{'a': {'value': 1.0}, 'b': 2, 'c': None, 'd': {'e': 0.5, 'f': 'x'}, 'g': {'value': 1.0}},
               {'a': {'value': 3.0}, 'b': 4, 'c': 1.0, 'd': {'e': None, 'f': 'y'}, 'g': None},
               {'a': {'value': 5.0}, 'b': 6, 'c': 2.0, 'd': {'e': 1.5, 'f': 'z'}, 'g': {'value': 2.0}}]
        out = R.avg_tree(Rep(), per)
        self.assertEqual(out['a'], {'value': 3.0})
        self.assertEqual(out['b'], 4.0)
        self.assertIsNone(out['c'])
        self.assertIsNone(out['d']['e'])
        self.assertIsNone(out['d']['f'])
        self.assertIsNone(out['g'])


if __name__ == '__main__':
    unittest.main()
