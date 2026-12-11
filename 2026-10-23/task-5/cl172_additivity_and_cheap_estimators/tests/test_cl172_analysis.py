"""CL172 fit/metric tests on synthetic tables (dispatch step 2).

Required: a purely additive table gives R2 = 1 and interaction share 0; a table with a planted interaction gives the
hand-computed values; E-rand expected hit agrees with the 1,000-draw frequency within sampling error (rule fixed here in
advance: |freq - p| <= 4 sqrt(p (1 - p) / 1000), exact equality when p is 0 or 1).
Also: F-table identities, E-add cross interpolation and solver agreement, verification order/cost on a hand example,
average-rank Spearman, three-level aggregation, and an end-to-end run on a synthetic store + window table (layout
mapping and reconciliation).
"""
import csv
import json
import math
import os
import shutil
import sys
import tempfile
import unittest
from itertools import combinations

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..')))

import cl172_analysis as A                                 # noqa: E402
import cl172_run as RUN                                    # noqa: E402
import cl172_sampler as SM                                 # noqa: E402

K = 14


def additive(L, seed=0):
    rng = np.random.default_rng(seed)
    a = rng.integers(-64, 64, size=K) / 8.0
    b = rng.integers(-64, 64, size=L) / 8.0
    return a[:, None] + b[None, :] + 3.0


class Additivity(unittest.TestCase):
    def test_pure_additive(self):
        for L in (2, 3, 7, 30):
            f = A.full_fit(additive(L, L))
            self.assertAlmostEqual(f['R2'], 1.0, places=12)
            self.assertLess(f['int_share'], 1e-12)
            self.assertLess(f['df_int_share'], 1e-12)
            self.assertLess(f['ss_identity_resid'], 1e-9)

    def test_planted_interaction(self):
        # D = 2 + a_r + b_c + delta * s_r * t_c with sum(s) = sum(t) = 0 (orthogonal to the main effects)
        L = 2
        a = np.array([1.0, -1.0] * 7)                     # sum 0; sum a^2 = 14
        b = np.array([0.5, -0.5])                         # sum 0; sum b^2 = 0.5
        s = np.array([1.0, 1.0, -1.0, -1.0, 1.0, 1.0, -1.0, -1.0, 1.0, 1.0, -1.0, -1.0, 0.0, 0.0])   # sum 0; s.a = 0; sum s^2 = 12
        self.assertEqual(s.sum(), 0.0)
        self.assertEqual(float(np.dot(s, a)), 0.0)
        t = np.array([1.0, -1.0])
        delta = 0.25
        D = 2.0 + a[:, None] + b[None, :] + delta * s[:, None] * t[None, :]
        f = A.full_fit(D)
        ss_o, ss_i, sse = L * 14.0, K * 0.5, delta ** 2 * 12 * 2   # 28, 7, 1.5
        sst = ss_o + ss_i + sse                                     # 36.5
        self.assertAlmostEqual(f['SS_o'], ss_o, places=12)
        self.assertAlmostEqual(f['SS_i'], ss_i, places=12)
        self.assertAlmostEqual(f['SSE'], sse, places=12)
        self.assertAlmostEqual(f['SST'], sst, places=12)
        self.assertAlmostEqual(f['R2'], 1 - 1.5 / 36.5, places=12)
        self.assertAlmostEqual(f['int_share'], 1.5 / 36.5, places=12)
        self.assertAlmostEqual(f['df_int_share'], (1.5 / 13) / (36.5 / 27), places=12)
        # F table: G_del varies by row; beta_F = beta, SSE_F = SSE
        G = np.arange(K, dtype=np.float64) / 4.0
        r7, _ = A.b7_window({'top1': D}, {'top1': G}, 'top1')
        self.assertLess(r7['F_identity_beta'], 1e-12)
        self.assertLess(r7['F_identity_SSE'], 1e-12)
        # additive argmax: row argmax of a (first row with a = 1 and s pattern), column 0
        self.assertIn(r7['hit_cell'], (0, 1))

    def test_sst_zero(self):
        f = A.full_fit(np.full((K, 3), 1.5))
        self.assertIsNone(f['R2'])
        self.assertIsNone(f['df_int_share'])

    def test_spearman_and_pearson(self):
        self.assertEqual(A.rankdata_avg([10, 20, 20, 5]).tolist(), [2.0, 3.5, 3.5, 1.0])
        self.assertAlmostEqual(A.spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)
        self.assertAlmostEqual(A.spearman([1, 2, 3, 4], [4, 3, 2, 1]), -1.0)
        self.assertIsNone(A.spearman([1, 1, 1], [1, 2, 3]))
        self.assertIsNone(A.pearson([2, 2], [1, 3]))
        rng = np.random.default_rng(7)
        for n in (2, 14, 28, 140):                                   # perfect agreement never exceeds 1 after clipping
            x = rng.normal(size=n)
            self.assertLessEqual(abs(A.pearson(x, 3 * x + 1)), 1.0)
            self.assertLessEqual(abs(A.spearman(x, -x)), 1.0)

    def test_bins(self):
        self.assertEqual(A.bin_of(1.0, A.BINS_CORR), '[0.8,1.0]')
        self.assertEqual(A.bin_of(-1.0, A.BINS_CORR), '[-1.0,-0.8)')
        self.assertEqual(A.bin_of(0.2, A.BINS_CORR), '[0.2,0.4)')
        self.assertEqual(A.bin_of(0.19999999999999998, A.BINS_CORR), '[0.0,0.2)')
        self.assertEqual(A.bin_of(1.0, A.BINS_UNIT), '[0.9,1.0]')
        self.assertEqual(A.bin_of(1.0000001, A.BINS_UNIT), '>1')
        self.assertEqual(A.bin_of(-0.5, A.BINS_UNIT), '<0')
        with self.assertRaises(ValueError):
            A.bin_of(1.5, A.BINS_CORR)

    def test_agg3(self):
        items = [('d1', 'r1', 1.0), ('d1', 'r1', 3.0), ('d1', 'r2', 5.0), ('d2', 'r3', 10.0), ('d2', 'r3', None)]
        v, nw, nr, nd = A.agg3(items)
        self.assertAlmostEqual(v, ((2.0 + 5.0) / 2 + 10.0) / 2)
        self.assertEqual((nw, nr, nd), (4, 3, 2))


class Erand(unittest.TestCase):
    def test_exp_hit_formula(self):
        for M, t, m in ((14, 1, 5), (28, 3, 4), (20, 2, 10), (15, 15, 1), (14, 2, 13)):
            brute = sum(1 for c in combinations(range(M), m) if any(x < t for x in c)) / math.comb(M, m)
            self.assertAlmostEqual(A.exp_hit(M, t, m), brute, places=12)
        self.assertEqual(A.exp_hit(28, 1, 1), 1 / 28)

    def test_expected_hit_vs_1000_draws(self):
        """Rule fixed in advance: |freq - p| <= 4 sqrt(p(1-p)/1000) for every (window, M, t, m); p in {0, 1} exact."""
        checked = 0
        for wid in ('synthetic|erand-a|ego', 'synthetic|erand-b|ego', 'synthetic|erand-c|ego'):
            for L in (1, 2, 5, 26, 53, 120):
                M = K * L
                for t in (1, 2, 5):
                    is_max = np.zeros(M, dtype=bool)
                    is_max[(np.arange(t) * 7919) % M] = True        # fixed positions, chosen without the draws
                    t_eff = int(is_max.sum())
                    for m in SM.budget_grid(M)[1]:
                        dr = SM.erand_draws(wid, M, m)[0]
                        freq = float(np.mean(is_max[dr].any(axis=1)))
                        p = A.exp_hit(M, t_eff, m)
                        if p in (0.0, 1.0):
                            self.assertEqual(freq, p)
                        else:
                            self.assertLessEqual(abs(freq - p), 4 * math.sqrt(p * (1 - p) / 1000), (wid, L, t, m, freq, p))
                        checked += 1
        self.assertGreater(checked, 200)

    def test_cost_formula(self):
        # expected position of the first of t maxima in a uniform random order of M = (M + 1) / (t + 1)
        M, t = 6, 2
        tot = 0
        n = 0
        for c in combinations(range(M), t):
            tot += min(c) + 1
            n += 1
        self.assertAlmostEqual(tot / n, (M + 1) / (t + 1))


class Eadd(unittest.TestCase):
    def test_cross_interpolation_and_solvers(self):
        L = 9
        rng = np.random.default_rng(3)
        D = rng.normal(size=(K, L))
        flat = D.ravel()
        d = SM.cross_design('synthetic|cross|ego', K, L)
        r0, c0 = d['r'], d['c']
        closed = D[r0][None, :] + D[:, c0][:, None] - D[r0, c0]
        for solver in ('sum_to_zero', 'min_norm'):
            hat = A.sample_fit(flat, K, L, d['cells'], solver)
            self.assertLess(float(np.max(np.abs(hat - closed.ravel()))), 1e-9)
            self.assertLess(float(np.max(np.abs(hat[d['cells']] - flat[d['cells']]))), 1e-9)
        for m in SM.randconn_m_values(K, L):
            rc = SM.randconn_design('synthetic|rc|ego', K, L, m)
            h1 = A.sample_fit(flat, K, L, rc['cells'], 'sum_to_zero')
            h2 = A.sample_fit(flat, K, L, rc['cells'], 'min_norm')
            self.assertLess(float(np.max(np.abs(h1 - h2))), 1e-9)
        # an additive table is reproduced exactly from any connected design
        Dadd = additive(L, 11).ravel()
        rc = SM.randconn_design('synthetic|rc|ego', K, L, K + L - 1)
        self.assertLess(float(np.max(np.abs(A.sample_fit(Dadd, K, L, rc['cells']) - Dadd))), 1e-9)

    def test_verification_rule_hand_example(self):
        M = 6
        flat = np.array([1.0, 5.0, 3.0, 5.0, -2.0, 0.0])          # maxima at 1 and 3, minimum at 4
        hat = np.array([9.0, 2.0, 4.0, 2.0, 1.0, 4.0])
        cells = [0]                                                # sampled: cell 0 (D = 1)
        ev = A.eadd_eval(flat, hat, cells, M)
        # unsampled best order: D-hat desc, ties lin asc -> 2 (4), 5 (4), 1 (2), 3 (2), 4 (1)
        self.assertEqual(ev['best']['cost'], 1 + 3)                # first maximum (cell 1) at position 3
        self.assertEqual(ev['best']['cost_verify_only'], 3)
        p1 = ev['best']['per_n'][1]
        self.assertEqual((p1['n_eff'], p1['forwards'], p1['hit'], p1['best']), (1, 2, 0, 3.0))
        p5 = ev['best']['per_n'][5]
        self.assertEqual((p5['n_eff'], p5['hit'], p5['best'], p5['hit_verified_only']), (5, 1, 5.0, 1))
        # worst order: D-hat asc, ties lin asc -> 4 (1), 1 (2), 3 (2), 2 (4), 5 (4)
        self.assertEqual(ev['worst']['cost'], 1 + 1)
        self.assertEqual(ev['worst']['per_n'][1]['best'], -2.0)
        self.assertEqual(ev['companion_max_S'], 1.0)
        # descending tie order on the worst side: 4, 3, 1, ... (same first element here)
        ev2 = A.eadd_eval(flat, hat, cells, M, 'desc')
        self.assertEqual(ev2['worst']['per_n'][1]['best'], -2.0)


class EndToEnd(unittest.TestCase):
    def test_synthetic_store(self):
        tmp = tempfile.mkdtemp(prefix='cl172_')
        try:
            rng = np.random.default_rng(5)
            windows = [('dA|r1|1|ego', 'dA', 'dA_r1', 0, 6), ('dA|r1|2|ego', 'dA', 'dA_r1', 1, 14),
                       ('dA|r2|3|ego', 'dA', 'dA_r2', 4, 14), ('dB|r3|4|ego', 'dB', 'dB_r3', 30, 14),
                       ('dB|r3|5|ego', 'dB', 'dB_r3', 2, 14)]
            offs, t1, pw, mn, mode = [0], [], [], [], []
            wrows = []
            for wid, day, rec, L, nocc in windows:
                n = 1 + nocc + K * L
                j = rng.integers(100, 900, size=n).astype(np.float64)
                j[0] = 500.0
                p = j + rng.integers(-50, 50, size=n)
                q = j - rng.integers(0, 80, size=n)
                md = rng.integers(0, 6, size=n)
                t1.append(j); pw.append(p); mn.append(q); mode.append(md)
                offs.append(offs[-1] + n)
                Dt = j[0] - j[1 + nocc:]
                Dp = p[0] - p[1 + nocc:]
                Dm = q[0] - q[1 + nocc:]
                G = {k: (arr[0] - arr[1:1 + nocc]) for k, arr in (('top1', j), ('pw', p), ('min', q))}
                row = {'window_id': wid, 'vehicle_day': day, 'recording_id': rec, 'L_w': str(L), 'n_occ': str(nocc),
                       'S0_top1': repr(float(j[0])), 'S0_pw': repr(float(p[0])), 'S0_min': repr(float(q[0]))}
                for k, Dk in (('top1', Dt), ('pw', Dp), ('min', Dm)):
                    row[A.WT_H[k]] = repr(max(0.0, float(Dk.max())) if L else 0.0)
                    row[A.WT_W[k]] = repr(max(0.0, float(-Dk.min())) if L else 0.0)
                    hda = max(0.0, float(G[k].max())) if nocc else 0.0
                    row[A.WT_HDELALL[k]] = repr(hda)
                    row[A.WT_HDEL[k]] = repr(hda if L else 0.0)
                row['b_D'] = repr(float(Dt.reshape(K, L)[K - 1, 0])) if L else ''
                row['E_rand'] = repr(math.fsum(Dt.tolist()) / len(Dt)) if L else ''
                row['SD_rand'] = ''
                row['H_same'] = ''
                wrows.append(row)
            store = os.path.join(tmp, 'store.npz')
            np.savez(store, header_json=np.frombuffer(json.dumps({'n_actions': offs[-1]}).encode(), dtype=np.uint8),
                     window_ids_json=np.frombuffer(json.dumps([w[0] for w in windows]).encode(), dtype=np.uint8),
                     offsets=np.array(offs), top1_ade=np.concatenate(t1), pw_ade=np.concatenate(pw), min_ade=np.concatenate(mn),
                     top1_mode=np.concatenate(mode))
            wt = os.path.join(tmp, 'wt.csv')
            cols = sorted({k for r in wrows for k in r})
            with open(wt, 'w', newline='', encoding='utf-8') as f:
                w = csv.DictWriter(f, fieldnames=cols)
                w.writeheader()
                w.writerows(wrows)
            rc = RUN.main(['--store', store, '--windows', wt, '--seed', 'synth', '--out', os.path.join(tmp, 'o1')])
            self.assertEqual(rc, 0)
            RUN.main(['--store', store, '--windows', wt, '--seed', 'synth', '--out', os.path.join(tmp, 'o2')])
            for fn in ('SUMMARY_synth.csv', 'PER_WINDOW_B7_synth.csv', 'PER_WINDOW_B8_synth.csv', 'RUN_CHECKS_synth.json'):
                self.assertEqual(open(os.path.join(tmp, 'o1', fn), 'rb').read(), open(os.path.join(tmp, 'o2', fn), 'rb').read(), fn)
            chk = json.load(open(os.path.join(tmp, 'o1', 'RUN_CHECKS_synth.json')))
            self.assertTrue(chk['reconcile_ok'])
            # a wrong H in the window table must fail the reconciliation
            wrows[3]['H_top1'] = repr(float(wrows[3]['H_top1']) + 1e-6)
            with open(wt, 'w', newline='', encoding='utf-8') as f:
                w = csv.DictWriter(f, fieldnames=cols)
                w.writeheader()
                w.writerows(wrows)
            self.assertEqual(RUN.main(['--store', store, '--windows', wt, '--seed', 'synth', '--out', os.path.join(tmp, 'o3')]), 6)
            # B7 rows exist only for L >= 2 windows (3 windows x 3 metrics)
            with open(os.path.join(tmp, 'o1', 'PER_WINDOW_B7_synth.csv'), encoding='utf-8') as f:
                self.assertEqual(sum(1 for _ in csv.DictReader(f)), 2 * 3 + 3)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    unittest.main()
