"""CL168 tests on synthetic data: one hand-computed example per table (1-4), the three reconciliations, the tie rule,
the Spearman helper and the stop paths.

Synthetic pair (seed s = 20261007, seed t = 20261008), K = 14, J(S0) = 1000 mm unless stated, J(a) = J(S0) - D(a):
 W1 (day dA, rec rA1)  L_w=1 [c1]      Ds: D(o)=o                          Dt: as Ds but D(1)=2, D(2)=1
                                       Dd_s: -1, o3 -> 5                   Dd_t: 0, o3 -> 2, o9 -> 6        J0_t = 1004
 W2 (dA, rA1)          L_w=2 [c1,c2]   Ds: -1, (3,c2)=(5,c1)=8 (tie)       Dt: -2, (5,c1)=4, (3,c2)=-4
                                       Dd_s: all -1 (abstain)              Dd_t: -2, o4=o6=3 (tie)          J0_t = 998
 W3 (dA, rA2)          L_w=1           Ds: D(o)=-o (abstain)               Dt: -o, but D(7)=2
                                       Dd_s: 0, o1 -> 2                    Dd_t: all 1 (tie -> o1)
 W4 (dB, rB1)          L_w=1           Ds: all 0 (abstain, constant)       Dt: -1, D(2)=-0.5 (abstain)
                                       Dd_s: all 0                         Dd_t: all 0                      J0_t = 1001
 W5 (dB, rB2)          L_w=1           Ds: D(o)=o                          Dt: D(o)=15-o
                                       Dd_s: -3, o14 -> 4                  Dd_t: -3, o14 -> -2, o13 -> 1
 W6 (dB, rB2)          L_w=0, n_occ=5  no swaps; Dd_s: 7, Dd_t: 9 (not policy-legal)                       J0_t = 1008
Three-level mean of v: dA = ((v1+v2)/2 + v3)/2, dB = (v4 + (v5+v6)/2)/2, total = (dA + dB)/2.
"""
import csv
import hashlib
import json
import math
import os
import shutil
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.abspath(os.path.join(HERE, '..'))
T5 = os.path.abspath(os.path.join(TASK, '..'))
sys.path.insert(0, os.environ.get('CL168_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools')))
sys.path.insert(0, TASK)

import cl168_cross as X                                  # noqa: E402

CL152 = os.environ.get('CL168_CL152', os.path.join(T5, 'cl152_seed2_oracle_descriptives', 'cl152_desc.py'))
SCORER = os.environ.get('CL168_SCORER', os.path.join(T5, 'cl100_f3_scorer'))
STAT_INFERENCE = os.environ.get('CL168_STAT_INFERENCE',
                                r'D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py')
O = range(1, 15)


def win(wid, day, rec, cands, n_occ, ds, dt, dds, ddt, j0t=1000.0):
    return dict(wid=wid, day=day, rec=rec, cands=cands, n_occ=n_occ, ds=ds, dt=dt, dds=dds, ddt=ddt, j0s=1000.0, j0t=j0t)


def f(default, **over):
    """D as a function of (o, i): default value or callable, with overrides keyed 'o_i' or 'o'."""
    def g(o, i=None):
        for k in ('%d_%s' % (o, i), '%d' % o):
            if k in over:
                return over[k]
        return default(o) if callable(default) else default
    return g


WINS = [
    win('W1', 'dA', 'rA1', ['c1'], 14, f(lambda o: float(o)), f(lambda o: float(o), **{'1': 2.0, '2': 1.0}),
        f(-1.0, **{'3': 5.0}), f(0.0, **{'3': 2.0, '9': 6.0}), 1004.0),
    win('W2', 'dA', 'rA1', ['c1', 'c2'], 14, f(-1.0, **{'3_c2': 8.0, '5_c1': 8.0}), f(-2.0, **{'5_c1': 4.0, '3_c2': -4.0}),
        f(-1.0), f(-2.0, **{'4': 3.0, '6': 3.0}), 998.0),
    win('W3', 'dA', 'rA2', ['c1'], 14, f(lambda o: -float(o)), f(lambda o: -float(o), **{'7': 2.0}),
        f(0.0, **{'1': 2.0}), f(1.0)),
    win('W4', 'dB', 'rB1', ['c1'], 14, f(0.0), f(-1.0, **{'2': -0.5}), f(0.0), f(0.0), 1001.0),
    win('W5', 'dB', 'rB2', ['c1'], 14, f(lambda o: float(o)), f(lambda o: 15.0 - o), f(-3.0, **{'14': 4.0}),
        f(-3.0, **{'14': -2.0, '13': 1.0})),
    win('W6', 'dB', 'rB2', [], 5, None, None, f(7.0), f(9.0), 1008.0),
]
ACOLS = ['D_mm', 'J_top1_mm', 'a_type', 'i_id', 'o_id', 'o_slot', 'recording_id', 'vehicle_day', 'window_id']
WCOLS = ['H_w_mm', 'J_S0_mm', 'L_w', 'N_w', 'best_swap', 'max_G_del_mm', 'n_occ', 'recording_id', 'vehicle_day',
         'window_id']


def write_seed(d, seed, wins, mutate=None):
    acts, wrows = [], []
    for w in wins:
        j0 = w['j0s'] if seed == 's' else w['j0t']
        dsw, ddw = (w['ds'], w['dds']) if seed == 's' else (w['dt'], w['ddt'])
        rows = [(0, -1, '', 0.0)]
        for o in range(1, w['n_occ'] + 1):
            rows.append((1, o, '', ddw(o)))
            for i in w['cands']:
                rows.append((2, o, i, dsw(o, i)))
        swaps = [(j, r[3]) for j, r in enumerate(rows) if r[0] == 2]
        dels = [r[3] for r in rows if r[0] == 1]
        for k, o, i, D in rows:
            acts.append({'window_id': w['wid'], 'a_type': k, 'o_slot': o, 'o_id': ('obj%d' % o) if o >= 0 else '',
                         'i_id': i, 'J_top1_mm': j0 - D, 'D_mm': D, 'vehicle_day': w['day'], 'recording_id': w['rec']})
        best = max(swaps, key=lambda t: t[1])[0] if swaps else -1        # np.argmax: first maximum in file order
        if swaps:
            best = [j for j, v in swaps if v == max(v2 for _, v2 in swaps)][0]
        wrows.append({'window_id': w['wid'], 'vehicle_day': w['day'], 'recording_id': w['rec'], 'L_w': len(w['cands']),
                      'n_occ': w['n_occ'], 'N_w': w['n_occ'] + len(w['cands']), 'J_S0_mm': j0,
                      'H_w_mm': max(0.0, max(v for _, v in swaps)) if swaps else 0.0, 'best_swap': best,
                      'max_G_del_mm': max(dels) if dels else 0.0})
    if mutate:
        mutate(acts)
    pa, pw = os.path.join(d, 'actions_%s.csv' % seed), os.path.join(d, 'windows_%s.csv' % seed)
    for path, cols, rows in ((pa, ACOLS, acts), (pw, WCOLS, wrows)):
        with open(path, 'w', newline='', encoding='utf-8') as fh:
            wr = csv.DictWriter(fh, fieldnames=cols)
            wr.writeheader()
            wr.writerows(rows)
    return pa, pw


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def setup_dir(mutate_t=None):
    d = tempfile.mkdtemp(prefix='cl168_')
    pas, pws = write_seed(d, 's', WINS)
    pat, pwt = write_seed(d, 't', WINS, mutate_t)
    city = os.path.join(d, 'city.csv')
    with open(city, 'w', newline='', encoding='utf-8') as fh:
        fh.write('vehicle_day,city\ndA,boston\ndB,las_vegas\n')
    reg = dict(X.REGISTERED, actions_s=sha(pas), windows_s=sha(pws), actions_t=sha(pat), windows_t=sha(pwt),
               city_csv=sha(city))
    argv = ['--actions-s', pas, '--windows-s', pws, '--actions-t', pat, '--windows-t', pwt, '--cl152', CL152,
            '--stat-inference', STAT_INFERENCE, '--city-csv', city, '--scorer-dir', SCORER, '--out', os.path.join(d, 'out')]
    return d, reg, argv


RECON_SYN = {X.SEED_S: {'H': 4.5, 'Hdel': 1.625}, X.SEED_T: {'H': 4.5, 'Hdel': 1.5}}


def lvl3(v1, v2, v3, v4, v5, v6):
    return (((v1 + v2) / 2 + v3) / 2 + (v4 + (v5 + v6) / 2) / 2) / 2


class TestHelpers(unittest.TestCase):
    def test_spearman_hand_ties(self):
        self.assertAlmostEqual(X.spearman([1, 2, 2, 3], [1, 2, 3, 4]), 4.5 / math.sqrt(22.5), places=14)
        self.assertIsNone(X.spearman([1, 1, 1], [1, 2, 3]))
        self.assertIsNone(X.spearman([1, 2, 3], [5, 5, 5]))
        self.assertEqual(X.spearman([3, 1, 2], [3, 1, 2]), 1.0)

    def test_spearman_vs_scipy(self):
        try:
            from scipy.stats import spearmanr
        except ImportError:
            self.skipTest('scipy not available')
        rng = np.random.default_rng(1)
        for _ in range(20):
            x, y = rng.integers(0, 6, 40).astype(float), rng.normal(size=40).round(1)
            self.assertAlmostEqual(X.spearman(x, y), float(spearmanr(x, y).correlation), places=12)

    def test_classify_boundaries(self):
        m = X.M_MM
        self.assertEqual([X.classify(v) for v in (m, -m, m + 1e-9, -m - 1e-9, 0.0)],
                         ['within', 'within', '>m', '<-m', 'within'])

    def test_tie_rule_ledger_order_not_file_order(self):
        # swaps written in a shuffled file order; tie at the maximum between (2,'a9') and (2,'a10') and (3,'B'):
        # byte order of i is 'B' < 'a10' < 'a9', so the rule picks (2, 'a10').
        cands = ['B', 'a10', 'a9']
        rows = [('W', '0', '-1', '', '', '1000.0', '0.0')]
        vals = {(2, 'a9'): 5.0, (2, 'a10'): 5.0, (3, 'B'): 5.0}
        sw = [(o, i) for o in range(1, 15) for i in cands][::-1]
        for o in range(1, 15):
            rows.append(('W', '1', str(o), 'x', '', repr(1000.0 - (2.0 if o in (4, 7) else 0.0)),
                         repr(2.0 if o in (4, 7) else 0.0)))
        for o, i in sw:
            v = vals.get((o, i), -1.0)
            rows.append(('W', '2', str(o), 'x', i, repr(1000.0 - v), repr(v)))
        w = {'L_w': '3', 'n_occ': '14', 'H_w_mm': '5.0', 'J_S0_mm': '1000.0', 'max_G_del_mm': '2.0', 'best_swap': '-9'}
        chk = {k: 0 for k in ('windows_swap_file_order_not_tie_order', 'windows_tied_max_swap',
                              'windows_tied_max_deletion', 'windows_a_star_ne_windows_csv_best_swap')}
        chk.update({k: 0.0 for k in ('max_abs_D_minus_J0_minus_J_mm', 'max_abs_dH_vs_windows_csv_mm',
                                     'max_abs_dJS0_vs_windows_csv_mm', 'max_abs_dHdel_vs_windows_csv_max_G_del_mm')})
        r = X.seed_window(rows, w, chk)
        self.assertEqual(r['swap_keys'][r['a_star']], (2, b'a10'))
        self.assertEqual(r['del_o'][r['d_star']], 4)          # deletion tie o4 / o7 -> lowest slot
        self.assertEqual(chk['windows_swap_file_order_not_tie_order'], 1)
        self.assertEqual(chk['windows_tied_max_swap'], 1)
        self.assertEqual(chk['windows_tied_max_deletion'], 1)


class TestSynthetic(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d, reg, argv = setup_dir()
        a = X.argparse.Namespace(**{k.lstrip('-').replace('-', '_'): v for k, v in zip(argv[0::2], argv[1::2])})
        cls.rc, cls.p = X.analyze(a, reg, RECON_SYN)
        cls.v = cls.p['builder'].values
        cls.out = os.path.join(cls.d, 'out')

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.d, ignore_errors=True)

    def test_rc_and_files(self):
        self.assertEqual(self.rc, 0)
        for n in list(X.TABLE_FILES.values()) + ['window_cross.csv', 'BANDS.json', 'RUN_CHECKS.json']:
            self.assertTrue(os.path.exists(os.path.join(self.out, n)), n)
        self.assertEqual(self.p['checks']['n_actions'], 4 * 29 + 43 + 6)

    def test_table1(self):
        self.assertAlmostEqual(self.v['T1|rep'], 9 / math.sqrt(85.5), places=13)
        self.assertAlmostEqual(self.v['T1|all'], 15 / math.sqrt(247.5), places=13)

    def test_table2(self):
        r1, r2, r3, r5 = 1 - 12 / 2730, 0.0, 1 - 252 / 2730, -1.0
        want = (((r1 + r2) / 2 + r3) / 2 + r5) / 2
        self.assertAlmostEqual(self.v['T2|mean'], want, places=13)
        rec = [r for r in self.p['builder'].out if r['table'] == 2]
        self.assertEqual((rec[0]['n_windows'], rec[0]['n_days'], rec[0]['n_na_windows'], rec[0]['n_na_days']), (4, 2, 1, 0))
        q = {r['stat']: r['value'] for r in rec[1:]}
        hand = sorted([r1, r2, r3, r5])                 # -1, 0, r3, r1
        self.assertAlmostEqual(q['min'], -1.0, places=14)
        self.assertAlmostEqual(q['q25'], -1 + 0.75 * 1.0, places=14)
        self.assertAlmostEqual(q['median'], (hand[1] + hand[2]) / 2, places=14)
        self.assertAlmostEqual(q['q75'], hand[2] + 0.25 * (hand[3] - hand[2]), places=14)
        self.assertAlmostEqual(q['max'], r1, places=14)

    def test_table3(self):
        self.assertEqual(self.v['T3|st|mean'], 1.375)
        self.assertEqual(self.v['T3|st|Hbar_dst'], 4.5)
        self.assertAlmostEqual(self.v['T3|st|ratio'], 1.375 / 4.5, places=15)
        self.assertEqual(self.v['T3|ts|mean'], 1.125)
        self.assertEqual(self.v['T3|ts|Hbar_dst'], 4.5)
        self.assertEqual(self.v['T3|ts|ratio'], 0.25)
        self.assertEqual(self.v['T3|st|mean'], lvl3(14, -4, 0, 0, 1, 0))
        self.assertEqual(self.v['T3|ts|mean'], lvl3(14, 8, -7, 0, 1, 0))

    def test_table4(self):
        v = self.v
        self.assertEqual((v['T4|same'], v['T4|both_abstain'], v['T4|same_incl_abstain']), (1, 1, 2))
        self.assertEqual((v['T4|st|>m'], v['T4|st|within'], v['T4|st|<-m'], v['T4|st|eq_m']), (1, 1, 1, 0))
        self.assertEqual((v['T4|ts|>m'], v['T4|ts|within'], v['T4|ts|<-m'], v['T4|ts|eq_m']), (2, 1, 1, 0))
        rec = [r for r in self.p['builder'].out if r['table'] == 4 and r['item'].startswith('2: transfer gain window')]
        qs = {(r['direction'].split(' ')[0], r['stat']): r['value'] for r in rec}
        self.assertEqual([qs[(X.SEED_S, s)] for s in ('min', 'q25', 'median', 'q75', 'max')], [-4.0, -1.5, 1.0, 7.5, 14.0])
        self.assertEqual([qs[(X.SEED_T, s)] for s in ('min', 'q25', 'median', 'q75', 'max')], [-7.0, -1.0, 4.5, 9.5, 14.0])
        self.assertEqual(v['T4|st|gd_mean'], 0.25)
        self.assertEqual(v['T4|st|Hdel_dst'], 1.5)
        self.assertAlmostEqual(v['T4|st|gd_ratio'], 1 / 6, places=15)
        self.assertEqual(v['T4|ts|gd_mean'], -0.125)
        self.assertEqual(v['T4|ts|Hdel_dst'], 1.625)
        self.assertAlmostEqual(v['T4|ts|gd_ratio'], -1 / 13, places=15)
        self.assertEqual((v['T4|absdJ0|day'], v['T4|absdJ0|wmean'], v['T4|absdJ0|median']), (2.0, 2.5, 1.5))

    def test_reconciliation(self):
        rec = self.p['reconcile']
        self.assertTrue(rec['ok'])
        self.assertEqual(rec['2|%s->%s' % (X.SEED_S, X.SEED_S)]['ratio'], 1.0)
        self.assertEqual(rec['2|%s->%s' % (X.SEED_T, X.SEED_T)]['ratio'], 1.0)
        self.assertEqual(rec['3|%s self Spearman' % X.SEED_S]['valid_windows'], 4)     # W4 constant in seed s
        self.assertEqual(rec['3|%s self Spearman' % X.SEED_T]['valid_windows'], 5)

    def test_checks(self):
        c = self.p['checks']
        self.assertEqual(c['seed_%s' % X.SEED_S]['windows_tied_max_swap'], 1)
        self.assertEqual(c['seed_%s' % X.SEED_T]['windows_tied_max_deletion'], 2)
        for s in (X.SEED_S, X.SEED_T):
            self.assertEqual(c['seed_%s' % s]['windows_a_star_ne_windows_csv_best_swap'], 0)
            self.assertEqual(c['seed_%s' % s]['windows_swap_file_order_not_tie_order'], 0)

    def test_bands_present_for_table3_only(self):
        self.assertEqual(sorted(self.p['builder'].bands), sorted('3|oracle-action transfer: day-equal mean of '
                         'D^(dst)_w(a*_src), all windows (zero extension)|%s' % d
                         for d in ('%s -> %s' % (X.SEED_S, X.SEED_T), '%s -> %s' % (X.SEED_T, X.SEED_S))))


class TestStops(unittest.TestCase):
    def _run(self, mutate_t=None, recon=RECON_SYN, reg_over=None):
        d, reg, argv = setup_dir(mutate_t)
        reg.update(reg_over or {})
        try:
            rc = X.main(argv, reg, recon)
            files = sorted(os.listdir(os.path.join(d, 'out'))) if os.path.isdir(os.path.join(d, 'out')) else []
        finally:
            shutil.rmtree(d, ignore_errors=True)
        return rc, files

    def test_identity_mismatch_stops(self):
        def mut(acts):
            for r in acts:
                if r['window_id'] == 'W5' and r['a_type'] == 2 and r['o_slot'] == 3:
                    r['o_slot'] = 4
                    break
        rc, files = self._run(mut)
        self.assertEqual((rc, files), (4, []))

    def test_sha_mismatch_stops(self):
        rc, files = self._run(reg_over={'actions_t': '0' * 64})
        self.assertEqual((rc, files), (4, []))

    def test_reconciliation_failure_still_writes(self):
        bad = {X.SEED_S: {'H': 4.5, 'Hdel': 1.625}, X.SEED_T: {'H': 4.5000001, 'Hdel': 1.5}}
        rc, files = self._run(recon=bad)
        self.assertEqual(rc, 3)
        self.assertIn('T3_oracle_transfer.csv', files)
        self.assertIn('RUN_CHECKS.json', files)


if __name__ == '__main__':
    unittest.main()
