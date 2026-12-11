"""CL176 synthetic tests (dispatch step 1).  Run before CODE_BINDING.md and before any store is opened.

1. Two "seeds" with the same purely additive table: r_out = r_in = 1 in every window; the split of the transfer equals
   the hand values (mu, alpha(o*), beta(i*)); the interaction residual is 0.
2. Independently generated effects for the two seeds: the mean of r_out and of r_in over windows is 0 within sampling
   error.  Rule fixed here, before running: N = 400 windows (L_w = 20); |window-equal mean of r| <= 4 * SD(r) / sqrt(N),
   SD = sample SD (ddof = 1) of the per-window r.
3. A window with a constant vector is excluded and counted; its r_out / r_in / d are NA (not 0) and it does not enter
   the means.
4. The split identity mu + out + in + resid = D_dst(a*_src) holds per window within 1e-9 mm.
5. End to end on synthetic stores, window tables, CL172-format B7 file and CL168-format table 3: reconciliation passes,
   two runs are byte-identical, a wrong target fails (rc 3), bands are computed when stat_inference is available
   (env CL176_STAT_INFERENCE, Python >= 3.10 on 241).
"""
import csv
import json
import math
import os
import shutil
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
T5 = os.path.abspath(os.path.join(ROOT, '..'))
sys.path.insert(0, os.environ.get('CL176_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools')))
sys.path.insert(0, ROOT)
import cl176_cross as X                                    # noqa: E402

CL172 = os.environ.get('CL176_CL172', os.path.join(T5, 'cl172_additivity_and_cheap_estimators', 'cl172_analysis.py'))
CL152 = os.environ.get('CL176_CL152', os.path.join(T5, 'cl152_seed2_oracle_descriptives', 'cl152_desc.py'))
SCORER = os.environ.get('CL176_SCORER', os.path.join(T5, 'cl100_f3_scorer'))
SI = os.environ.get('CL176_STAT_INFERENCE')
A = X.load_module(CL172, 'cl172_analysis', X.REGISTERED['cl172_analysis'], 'cl172_analysis.py')
K = 14


def wrow(wid, day, rec, L, Dt):
    """A window-table row consistent with a top1 table (H/W/S0 columns needed by window_tables / the H check)."""
    H = max(0.0, float(Dt.max())) if L else 0.0
    return {'window_id': wid, 'vehicle_day': day, 'recording_id': rec, 'L_w': str(L), 'n_occ': '14' if L else '5',
            'S0_top1': '500.0', 'S0_pw': '500.0', 'S0_min': '500.0', 'H_top1': repr(H)}


def store_from(tables, noccs):
    """tables: list of K x L top1 gain tables (S0 J = 500); deletions get J = 500 (gain 0)."""
    offs, t1 = [0], []
    for D, nocc in zip(tables, noccs):
        L = D.shape[1]
        j = np.concatenate([[500.0], np.full(nocc, 500.0), 500.0 - D.ravel()])
        t1.append(j)
        offs.append(offs[-1] + len(j))
    j = np.concatenate(t1)
    return {'offsets': np.array(offs), 'top1_ade': j, 'pw_ade': j.copy(), 'min_ade': j.copy(),
            'top1_mode': np.zeros(len(j), dtype=np.int64)}


def pair_rows(D2s, D3s, noccs=None):
    noccs = noccs or [14 if D.shape[1] else 5 for D in D2s]
    st2, st3 = store_from(D2s, noccs), store_from(D3s, noccs)
    rows, b7 = [], {'2': {}, '3': {}}
    w2s, w3s = [], []
    for k, (D2, D3) in enumerate(zip(D2s, D3s)):
        wid = 'syn|%04d|ego' % k
        L = D2.shape[1]
        w2s.append(wrow(wid, 'd%d' % (k % 7), 'r%d' % (k % 13), L, D2))
        w3s.append(wrow(wid, 'd%d' % (k % 7), 'r%d' % (k % 13), L, D3))
        for s, D in (('2', D2), ('3', D3)):
            if L >= 2:
                f = A.full_fit(D)
                b7[s][wid] = 'NA' if f['R2'] is None else repr(f['R2'])
    return X.process(A, st2, st3, w2s, w3s, b7), (st2, st3, w2s, w3s, b7)


def additive(L, rng):
    a = rng.integers(-40, 40, size=K) / 4.0
    b = rng.integers(-40, 40, size=L) / 4.0
    return 7.0 + a[:, None] + b[None, :], a, b


class Part1(unittest.TestCase):
    def test_same_additive_table(self):
        rng = np.random.default_rng(1)
        Ds = [additive(L, rng)[0] for L in (2, 3, 9, 30)]
        (rows, chk), _ = pair_rows(Ds, Ds)
        for r in rows:
            self.assertEqual(r['common_support'], 1)
            self.assertAlmostEqual(r['r_out'], 1.0, places=12)
            self.assertAlmostEqual(r['r_in'], 1.0, places=12)
            self.assertAlmostEqual(r['d'], 0.0, places=12)

    def test_independent_effects_mean_zero(self):
        rng = np.random.default_rng(2)
        N, L = 400, 20
        D2s, D3s = [], []
        for _ in range(N):
            for lst in (D2s, D3s):
                a, b = rng.normal(size=K), rng.normal(size=L)
                lst.append(5.0 + a[:, None] + b[None, :] + 0.01 * rng.normal(size=(K, L)))
        (rows, _), _ = pair_rows(D2s, D3s)
        for f in ('r_out', 'r_in'):
            v = np.array([r[f] for r in rows if r[f] is not None])
            self.assertEqual(len(v), N)
            self.assertLessEqual(abs(v.mean()), 4 * v.std(ddof=1) / math.sqrt(N), (f, v.mean()))

    def test_constant_vector_excluded(self):
        rng = np.random.default_rng(3)
        D, _, _ = additive(5, rng)
        Dconst_rows = np.tile(rng.normal(size=5), (K, 1))           # every row identical -> alpha constant
        (rows, _), _ = pair_rows([D, D], [D, Dconst_rows])
        self.assertEqual(rows[0]['common_support'], 1)
        self.assertEqual(rows[1]['common_support'], 0)
        self.assertEqual(rows[1]['const_alpha_3'], 1)
        self.assertIsNone(rows[1]['r_out'])
        self.assertIsNone(rows[1]['r_in'])
        self.assertIsNone(rows[1]['d'])


class Part2(unittest.TestCase):
    def test_split_hand_values_same_table(self):
        rng = np.random.default_rng(4)
        D, a, b = additive(6, rng)
        a = a - a.mean()
        b = b - b.mean()
        (rows, _), _ = pair_rows([D], [D])
        r = rows[0]
        o, i = int(np.argmax(a)), int(np.argmax(b))                  # the additive table's maximum (unique here)
        self.assertEqual(r['a_2'], o * 6 + i)
        for dn in ('23', '32', '22', '33'):
            self.assertAlmostEqual(r['mu_' + dn], float(D.mean()), places=12)
            self.assertAlmostEqual(r['out_' + dn], float(a[o]), places=12)
            self.assertAlmostEqual(r['in_' + dn], float(b[i]), places=12)
            self.assertAlmostEqual(r['resid_' + dn], 0.0, places=12)
            self.assertEqual(r['l1_' + dn], 0.0)
            self.assertAlmostEqual(r['total_' + dn], float(D.max()), places=12)

    def test_identity_and_special_windows(self):
        rng = np.random.default_rng(5)
        D2s = [rng.normal(size=(K, L)) * 30 for L in (2, 4, 11, 40)] + [rng.normal(size=(K, 1)) * 30, np.zeros((K, 0)),
                                                                          -np.abs(rng.normal(size=(K, 3)))]
        D3s = [rng.normal(size=d.shape) * 30 for d in D2s]
        (rows, chk), _ = pair_rows(D2s, D3s)
        self.assertLessEqual(chk['max_abs_split_identity_mm'], 1e-9)
        for r in rows:
            for dn, src, dst in X.DIRS:
                parts = sum(r['%s_%s' % (t, dn)] for t, _ in X.TERMS)
                self.assertLessEqual(abs(parts - r['total_' + dn]), 1e-9)
        l1 = rows[4]
        self.assertEqual([l1['mu_23'], l1['out_23'], l1['in_23'], l1['resid_23']], [0.0, 0.0, 0.0, 0.0])
        self.assertEqual(l1['l1_23'], l1['total_23'])
        self.assertEqual(rows[5]['total_23'], 0.0)                    # L_w = 0
        self.assertIsNone(rows[6]['a_2'])                             # all gains < 0 -> abstain
        self.assertEqual(rows[6]['total_23'], 0.0)
        self.assertEqual(rows[6]['mu_23'], 0.0)


class EndToEnd(unittest.TestCase):
    def test_end_to_end(self):
        rng = np.random.default_rng(6)
        Ls = [0, 1, 2, 5, 12, 30, 60, 3, 2, 27]
        D2s = [rng.normal(size=(K, L)) * 20 for L in Ls]
        D3s = [d * 0.5 + rng.normal(size=d.shape) * 10 for d in D2s]
        (rows, chk), (st2, st3, w2s, w3s, b7) = pair_rows(D2s, D3s)
        tmp = tempfile.mkdtemp(prefix='cl176_')
        try:
            paths = {}
            for s, st, ws in (('2', st2, w2s), ('3', st3, w3s)):
                p = os.path.join(tmp, 'store_%s.npz' % s)
                np.savez(p, header_json=np.frombuffer(b'{}', dtype=np.uint8),
                         window_ids_json=np.frombuffer(json.dumps([w['window_id'] for w in ws]).encode(), dtype=np.uint8), **st)
                paths['store_' + s] = p
                p = os.path.join(tmp, 'wt_%s.csv' % s)
                with open(p, 'w', newline='', encoding='utf-8') as f:
                    w = csv.DictWriter(f, fieldnames=list(ws[0].keys()))
                    w.writeheader()
                    w.writerows(ws)
                paths['windows_' + s] = p
                p = os.path.join(tmp, 'b7_%s.csv' % s)
                with open(p, 'w', newline='', encoding='utf-8') as f:
                    f.write('window_id,metric,R2\n')
                    for wid, r2 in b7[s].items():
                        f.write('%s,top1,%s\n' % (wid, r2))
                paths['b7_' + s] = p
            # targets = day-equal means of the per-window totals, computed independently with plain three-level code
            def agg3(field):
                days = {}
                for r in rows:
                    days.setdefault(r['vehicle_day'], {}).setdefault(r['recording_id'], []).append(r[field])
                return math.fsum(math.fsum(math.fsum(v) / len(v) for v in d.values()) / len(d) for d in days.values()) / len(days)
            tg = {dn: agg3('total_' + dn) for dn, _, _ in X.DIRS}
            p = os.path.join(tmp, 't3.csv')
            with open(p, 'w', newline='', encoding='utf-8') as f:
                w = csv.writer(f, lineterminator='\n')
                w.writerow(['table', 'item', 'direction', 'stat', 'value'])
                w.writerow([3, 'oracle-action transfer: x', '20261007 -> 20261008', 'day-equal mean', repr(tg['23'])])
                w.writerow([3, 'H-bar of the destination seed', '20261007 -> 20261008', 'day-equal mean', repr(tg['33'])])
                w.writerow([3, 'oracle-action transfer: x', '20261008 -> 20261007', 'day-equal mean', repr(tg['32'])])
                w.writerow([3, 'H-bar of the destination seed', '20261008 -> 20261007', 'day-equal mean', repr(tg['22'])])
            paths['cl168_t3'] = p
            same = sum(r['same_a'] for r in rows if r['L_w'] >= 1)
            reg = {k: None for k in X.REGISTERED}
            reg.update(cl172_analysis=X.REGISTERED['cl172_analysis'], cl172_sampler=X.REGISTERED['cl172_sampler'],
                       cl152_desc=X.REGISTERED['cl152_desc'], stat_inference=X.REGISTERED['stat_inference'])
            city = os.path.join(tmp, 'city.json')
            cities = ('boston', 'las_vegas', 'pittsburgh', 'singapore', '未认证')
            json.dump({'d%d' % k: cities[k % 5] for k in range(7)}, open(city, 'w', encoding='utf-8'), ensure_ascii=False)
            argv = ['--cl172-analysis', CL172, '--cl152', CL152, '--scorer-dir', SCORER] + \
                sum([['--' + k.replace('_', '-'), v] for k, v in paths.items()], [])
            if SI:
                argv += ['--stat-inference', SI, '--city-json', city]
            for o in ('o1', 'o2'):
                rc = X.main(argv + ['--out', os.path.join(tmp, o)], registered=reg, targets=tg, same_target=same)
                self.assertEqual(rc, 0)
            for fn in sorted(os.listdir(os.path.join(tmp, 'o1'))):
                self.assertEqual(open(os.path.join(tmp, 'o1', fn), 'rb').read(), open(os.path.join(tmp, 'o2', fn), 'rb').read(), fn)
            if SI:
                bands = json.load(open(os.path.join(tmp, 'o1', 'BANDS.json'), encoding='utf-8'))
                self.assertGreater(len(bands), 0)
            bad = dict(tg)
            bad['23'] += 1e-6
            self.assertEqual(X.main(argv + ['--out', os.path.join(tmp, 'o3')], registered=reg, targets=bad, same_target=same), 3)
            self.assertEqual(sorted(os.listdir(os.path.join(tmp, 'o3'))), ['RUN_CHECKS.json'])
            self.assertEqual(X.main(argv + ['--out', os.path.join(tmp, 'o4')], registered=reg, targets=tg, same_target=same + 1), 3)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    unittest.main()
