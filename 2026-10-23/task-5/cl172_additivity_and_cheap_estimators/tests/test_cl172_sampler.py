"""CL172 sampler tests on synthetic tables (window ids and L_w only; no gains exist here).

Dispatch step 1: same input twice -> same cells; sampled cells connect rows and columns; m capped; grid deduplicated.
Plus: the substream seed matches an independent computation; the cross design is exactly one row plus one column;
cells are distinct and in range; the spanning tree has K + L - 1 edges; E-rand draws are deterministic and distinct.
"""
import hashlib
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..')))

import cl172_sampler as SM                                # noqa: E402

K = 14
LS = [1, 2, 3, 4, 5, 7, 13, 14, 19, 20, 26, 27, 31, 52, 53, 92, 150, 292]
WIDS = ['2021.05.13.17.53.42_veh-35|1620928605001142|ego', 'synthetic|0001|ego', 'synthetic|ü-utf8|ego']


def all_designs(wid, L):
    out = [SM.cross_design(wid, K, L)]
    for m in SM.randconn_m_values(K, L):
        out.append(SM.randconn_design(wid, K, L, m))
    return out


class Sampler(unittest.TestCase):
    def test_same_input_same_cells(self):
        for wid in WIDS:
            for L in LS:
                a, b = all_designs(wid, L), all_designs(wid, L)
                self.assertEqual([d['cells'] for d in a], [d['cells'] for d in b])
                for m in SM.budget_grid(K * L)[1]:
                    x, _, _ = SM.erand_draws(wid, K * L, m, n=50)
                    y, _, _ = SM.erand_draws(wid, K * L, m, n=50)
                    self.assertTrue((x == y).all())
        # different window ids give (in general) different draws
        self.assertNotEqual(SM.cross_design(WIDS[0], K, 52)['cells'], SM.cross_design(WIDS[1], K, 52)['cells'])

    def test_connected_and_counts(self):
        for wid in WIDS:
            for L in LS:
                M = K * L
                for d in all_designs(wid, L):
                    cells = d['cells']
                    self.assertEqual(len(cells), len(set(cells)))
                    self.assertTrue(all(0 <= x < M for x in cells))
                    self.assertEqual(len(cells), d['m'])
                    self.assertTrue(SM.connected(cells, K, L), (wid, L, d['design'], d['m']))
                    if d['design'] == 'randconn':
                        self.assertEqual(len(d['tree']), K + L - 1)
                        self.assertTrue(SM.connected(d['tree'], K, L))
                c = SM.cross_design(wid, K, L)
                want = sorted({c['r'] * L + j for j in range(L)} | {i * L + c['c'] for i in range(K)})
                self.assertEqual(c['cells'], want)
                self.assertEqual(c['m'], K + L - 1)

    def test_m_cap(self):
        for L in LS:
            M = K * L
            m1, m2 = SM.randconn_m_values(K, L)
            self.assertEqual(m1, min(K + L - 1, M))
            self.assertEqual(m2, min(2 * (K + L), M))
            self.assertLessEqual(m2, M)
        self.assertEqual(SM.randconn_m_values(K, 1), [14, 14])
        self.assertEqual(SM.randconn_m_values(K, 2), [15, 28])
        self.assertEqual(SM.randconn_m_values(K, 3), [16, 34])
        # a capped m = M_w selects the whole table; the key uses the capped m
        d = SM.randconn_design(WIDS[0], K, 2, 28)
        self.assertEqual(d['cells'], list(range(28)))
        self.assertTrue(d['key'].endswith('|randconn|28'))
        x, _, _ = SM.erand_draws(WIDS[0], 14, 20, n=3)
        self.assertEqual(x.shape, (3, 14))

    def test_grid_dedup(self):
        for M in (14, 28, 100, 101, 140, 200, 280, 4088):
            lab, uniq = SM.budget_grid(M)
            self.assertEqual([k for k, _ in lab], ['1', '5', '10', '5%', '10%', '25%'])
            self.assertEqual(uniq, sorted(set(v for _, v in lab)))
            self.assertEqual(len(uniq), len(set(uniq)))
            for pct, k in ((5, 3), (10, 4), (25, 5)):
                self.assertEqual(lab[k][1], -(-pct * M // 100))
        self.assertEqual(SM.budget_grid(100)[1], [1, 5, 10, 25])          # 5% of 100 = 5 and 10% = 10 collapse
        self.assertEqual(SM.budget_grid(14)[1], [1, 2, 4, 5, 10])

    def test_substream_seed_independent(self):
        wid = WIDS[0]
        d = SM.cross_design(wid, K, 31)
        key = '20261113|autobot|%s|cross|44' % wid
        self.assertEqual(d['key'], key)
        self.assertEqual(d['seed'], int(hashlib.sha256(key.encode('utf-8')).hexdigest()[:16], 16))

    def test_erand_draws_distinct(self):
        for fn in (SM.erand_draws, SM.erand_draws_perm):
            x, key, _ = fn(WIDS[1], 14 * 7, 10, n=200)
            y, _, _ = fn(WIDS[1], 14 * 7, 10, n=200)
            self.assertTrue((x == y).all())
            self.assertTrue(key.endswith('|erand|10'))
            for row in x:
                self.assertEqual(len(set(row.tolist())), 10)
                self.assertTrue(((row >= 0) & (row < 98)).all())
        self.assertEqual(SM.golden_fixture(), SM.golden_fixture())


if __name__ == '__main__':
    unittest.main()
