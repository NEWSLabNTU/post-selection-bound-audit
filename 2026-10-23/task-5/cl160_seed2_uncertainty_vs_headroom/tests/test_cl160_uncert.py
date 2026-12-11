"""CL160 tests: one hand-computed example per table (four tests), synthetic data with exact binary fractions.

Synthetic ledger (tests 1-3): truth = 0; each mode is a constant offset over all 60 frames, so a mode at (x, 0) m has ADE
1000 x mm and endpoint (x, 0).  In every window's S0 output the Top-1 mode sits at X and all other modes at X + delta, so
  u4 = 1000 delta (1 - p1)  and  u5 = 1000 delta sqrt(p1 (1 - p1)).
Probability vectors (u1 / u2 / u3 orderings coincide):
  Pd = (1,0,0,0,0,0)               u1 0      u2 -1
  Pb = (.75,.125,.0625,.0625,0,0)  u1 .25    u2 -.625
  Pf = (.625,.125,.125,.125,0,0)   u1 .375   u2 -.5
  Pa = (.5,.25,.125,.0625,.03125,.03125) u1 .5  u2 -.25
  Pe = (.375,.25,.125,.125,.125,0) u1 .625   u2 -.125
  Pc = (.25,.25,.25,.125,.125,0)   u1 .75    u2 0   (k* = 0 on the tie)
Windows (day / rec; omega in caliber (ii)):
  W1 rA1|1 dA rA1  L=1 Pa X=.5   delta=1    v0=.25  J=500  H=250 W=500  omega 1/8
  W2 rA1|2 dA rA1  L=2 Pb X=.25  delta=4    v0=.5   J=250  H=125 W=250  omega 1/8
  W3 rA2|3 dA rA2  L=0 Pc X=1    delta=.5   v0=7    J=1000 H=0   W=0    omega 1/4
  W4 rB1|4 dB rB1  L=1 Pd X=.75  delta=1    v0=5    J=750  H=750 W=125  omega 1/4
  W5 rB2|5 dB rB2  L=2 Pe X=.125 delta=2    v0=.125 J=125  H=62.5 W=1000 omega 1/8
  W6 rB2|6 dB rB2  L=1 Pf X=.375 delta=.25  v0=3    J=375  H=375 W=62.5 omega 1/8
H and W come from one improving and one worsening swap per replaceable window (all other actions equal S0).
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
T5 = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.environ.get('CL160_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools')))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..')))

import cl160_uncert as P                                  # noqa: E402
from cl131 import scoring as SC                           # noqa: E402
from cl131 import semantics as S                          # noqa: E402
from cl131.common import A, A_S0, A_DEL, A_REP, sha256_file   # noqa: E402

SCORER = os.environ.get('CL160_SCORER', os.path.join(T5, 'cl100_f3_scorer'))
Pa = [0.5, 0.25, 0.125, 0.0625, 0.03125, 0.03125]
Pb = [0.75, 0.125, 0.0625, 0.0625, 0.0, 0.0]
Pc = [0.25, 0.25, 0.25, 0.125, 0.125, 0.0]
Pd = [1.0, 0.0, 0.0, 0.0, 0.0, 0.0]
Pe = [0.375, 0.25, 0.125, 0.125, 0.125, 0.0]
Pf = [0.625, 0.125, 0.125, 0.125, 0.0, 0.0]


def s0(p, X, delta):
    return ([X] + [X + delta] * 5, p)


def c(v):
    return ([v] * 6, Pa)


# id, day, rec, N_w, nv, L_w, v0, S0, overrides, (J, H, W)
WIN = [
    ('rA1|1|ego', 'dA', 'rA1', 15, 15, 1, 0.25, s0(Pa, 0.5, 1.0), {(A_REP, 1, 0): c(0.25), (A_REP, 2, 0): c(1.0)}, (500, 250, 500)),
    ('rA1|2|ego', 'dA', 'rA1', 16, 15, 2, 0.5, s0(Pb, 0.25, 4.0), {(A_REP, 3, 1): c(0.125), (A_REP, 4, 0): c(0.5)}, (250, 125, 250)),
    ('rA2|3|ego', 'dA', 'rA2', 5, 6, 0, 7.0, s0(Pc, 1.0, 0.5), {}, (1000, 0, 0)),
    ('rB1|4|ego', 'dB', 'rB1', 40, 15, 1, 5.0, s0(Pd, 0.75, 1.0), {(A_REP, 1, 0): c(0.0), (A_REP, 5, 0): c(0.875)}, (750, 750, 125)),
    ('rB2|5|ego', 'dB', 'rB2', 15, 15, 2, 0.125, s0(Pe, 0.125, 2.0), {(A_REP, 2, 1): c(0.0625), (A_REP, 6, 0): c(1.125)}, (125, 62.5, 1000)),
    ('rB2|6|ego', 'dB', 'rB2', 15, 15, 1, 3.0, s0(Pf, 0.375, 0.25), {(A_REP, 7, 0): c(0.0), (A_REP, 8, 0): c(0.4375)}, (375, 375, 62.5)),
]
U = {  # hand values (u1, u2, p1, delta)
    'rA1|1|ego': (0.5, -0.25, 0.5, 1.0), 'rA1|2|ego': (0.25, -0.625, 0.75, 4.0), 'rA2|3|ego': (0.75, 0.0, 0.25, 0.5),
    'rB1|4|ego': (0.0, -1.0, 1.0, 1.0), 'rB2|5|ego': (0.625, -0.125, 0.375, 2.0), 'rB2|6|ego': (0.375, -0.5, 0.625, 0.25)}
PROBS = {'rA1|1|ego': Pa, 'rA1|2|ego': Pb, 'rA2|3|ego': Pc, 'rB1|4|ego': Pd, 'rB2|5|ego': Pe, 'rB2|6|ego': Pf}


def build_fixture(tmp):
    led, cache = os.path.join(tmp, 'ledger'), os.path.join(tmp, 'cache')
    os.makedirs(os.path.join(led, 'w'))
    os.makedirs(os.path.join(cache, 'w'))
    for d in (led, cache):
        with open(os.path.join(d, 'HEADER.json'), 'w') as f:
            json.dump({'split': 'synthetic'}, f)
    truth, c152 = {}, {}
    for n, (wid, day, rec, N_w, nv, L_w, v0, base, over, jhw) in enumerate(WIN):
        slot_ids = ['ego'] + ['o%02d' % s for s in range(1, nv)] + [None] * (A - nv)
        cand_ids = ['c%02d' % i for i in range(L_w)]
        acts = S.enumerate_actions(slot_ids, cand_ids)
        k = len(acts)
        probs = np.zeros((k, 6), dtype=np.float32)
        traj = np.zeros((k, 6, 60, 2), dtype=np.float32)
        for j, a in enumerate(acts):
            xs, p = base if a[0] == A_S0 else over.get(a, base)
            probs[j] = p
            for mode in range(6):
                traj[j, mode, :, 0] = xs[mode]
        side = {'window_id': wid, 'slot_ids': slot_ids, 'cand_ids': cand_ids, 'n_actions': k}
        sp = os.path.join(led, 'w', '%d.npz' % n)
        np.savez(sp, side_json=np.frombuffer(json.dumps(side).encode('utf-8'), dtype=np.uint8),
                 a_type=np.array([a[0] for a in acts], dtype=np.int8), o_slot=np.array([a[1] for a in acts], dtype=np.int16),
                 i_index=np.array([a[2] for a in acts], dtype=np.int32), probs=probs, traj=traj,
                 top1=np.argmax(probs, axis=1).astype(np.int8))
        with open(os.path.join(led, 'LEDGER.jsonl'), 'a') as f:
            f.write(json.dumps({'window_id': wid, 'file': 'w/%d.npz' % n, 'sha256': sha256_file(sp), 'n_actions': k}) + '\n')
        meta = {'window_id': wid, 'vehicle_day': day, 'recording_id': rec, 'N_w': N_w, 'L_w': L_w, 'n_occ': nv - 1,
                'slot_ids': slot_ids, 'cand_ids': cand_ids, 'feat_ids': slot_ids[1:nv] + cand_ids,
                'ego_speed_t0_mps': v0, 'status': 'cached'}
        mp = os.path.join(cache, 'w', '%d.json' % n)
        with open(mp, 'w') as f:
            json.dump(meta, f)
        with open(os.path.join(cache, 'WINDOWS.jsonl'), 'a') as f:
            f.write(json.dumps({'window_id': wid, 'meta_file': 'w/%d.json' % n, 'meta_sha256': sha256_file(mp)}) + '\n')
        truth[wid] = (np.zeros((60, 2)), np.ones(60))
        c152[wid] = {'window_id': wid, 'vehicle_day': day, 'recording_id': rec, 'L_w': str(L_w), 'v0_mps': repr(v0),
                     'S0_top1': repr(float(jhw[0])), 'H_top1': repr(float(jhw[1])), 'W_top1': repr(float(jhw[2]))}
    return led, cache, truth, c152


# reconciliation 3 on the fixture: all 6 windows, k = 1, 1, 2 -> W4 (24/37), then W6 (6/37)
R3 = {5: 24 / 37, 10: 24 / 37, 25: 30 / 37}


class F:
    done = False

    @classmethod
    def get(cls):
        if not cls.done:
            cls.tmp = tempfile.mkdtemp(prefix='cl160_')
            led, cache, table, c152 = build_fixture(cls.tmp)
            truth = SC.DictTruth('synthetic', table)
            o151 = os.path.join(cls.tmp, 'cl151')
            SC.score_ledger(led, cache, truth, SCORER, o151)          # CL151-format actions.csv
            cls.ES = SC.load_ego_scorer(SCORER)
            cls.rows, cls.checks = P.process(P.iter_ledger_windows(led, cache),
                                             P.iter_action_groups(os.path.join(o151, 'actions.csv')), c152, log=None)
            cls.out, cls.recon3 = P.build(cls.ES, cls.rows, dispatched=R3)
            cls.done = True
        return cls


def tearDownModule():
    if F.done:
        shutil.rmtree(F.tmp, ignore_errors=True)


def v(t, stat, item=None, variable=None, with_=None, domain=None, stratum=None, out=None):
    rows = (out or F.get().out).t[t]
    hits = [r for r in rows if r['stat'] == stat and (item is None or r['item'] == item)
            and (variable is None or r['variable'] == variable) and (with_ is None or r['with'] == with_)
            and (domain is None or r['domain'] == domain) and (stratum is None or r['stratum'] == stratum)]
    assert len(hits) == 1, (t, stat, item, variable, with_, domain, stratum, len(hits))
    return hits[0]['value']


ITEM_A = 'Spearman (reading A: stored probabilities)'
ITEM_B = 'Spearman (reading B: probabilities renormalised to sum 1)'
REP, ALLW = 'replaceable windows', 'all evaluation windows'


class Tables(unittest.TestCase):
    def assertClose(self, a, b, msg=None):
        self.assertIsNotNone(a, msg)
        self.assertAlmostEqual(a, b, places=9, msg=msg)

    def test_1_uncertainty_and_spearman(self):
        f = F.get()
        # per-window metrics from the S0 output
        for r in f.rows:
            u1, u2, p1, d = U[r['window_id']]
            self.assertClose(r['u1'], u1)
            self.assertClose(r['u2'], u2)
            self.assertClose(r['u3'], -sum(p * math.log(p) for p in PROBS[r['window_id']] if p > 0))
            self.assertClose(r['u4'], 1000 * d * (1 - p1))
            self.assertClose(r['u5'], 1000 * d * math.sqrt(p1 * (1 - p1)))
            self.assertEqual(r['kstar'], 0)
            for k in P.U_KEYS:
                self.assertClose(r[k + '_B'], r[k])
        # u5 off-axis: two modes at (0,0) and (0.75, 1) m with p = (.5, .5): e_bar = (.375, .5), u5 = 625 mm, u4 = 625 mm
        t = np.zeros((6, 60, 2))
        t[1, :, 0], t[1, :, 1] = 0.75, 1.0
        u = P.uncertainty([0.5, 0.5, 0, 0, 0, 0], t)
        self.assertClose(u['u5'], 625.0)
        self.assertClose(u['u4'], 625.0)
        self.assertClose(u['u2'], 0.0)
        self.assertEqual(u['kstar'], 0)
        # Spearman: ties (average ranks) and NA
        self.assertClose(P.spearman([1, 2, 2, 3], [1, 2, 3, 4]), math.sqrt(0.9))
        self.assertIsNone(P.spearman([1, 1, 1], [1, 2, 3]))
        # table 1, replaceable windows (5): rho = 1 - 6 sum d^2 / 120 unless tied
        want = {('u1', 'J'): -0.6, ('u1', 'H'): -0.7, ('u1', 'W'): 0.7,
                ('u4', 'J'): -0.9, ('u4', 'H'): -1.0, ('u4', 'W'): 0.8,
                ('u5', 'J'): -0.8, ('u5', 'H'): -0.9, ('u5', 'W'): 0.6,
                ('v0', 'J'): 0.7, ('v0', 'H'): 0.9, ('v0', 'W'): -0.9,
                ('L_w', 'J'): -math.sqrt(0.75), ('L_w', 'H'): -math.sqrt(0.75), ('L_w', 'W'): 1 / math.sqrt(3)}
        for k in ('J', 'H', 'W'):
            want[('u2', k)] = want[('u3', k)] = want[('u1', k)]
        for (x, y), w in want.items():
            self.assertClose(v(1, 'spearman', ITEM_A, x, y, REP), w, (x, y))
            self.assertClose(v(1, 'spearman', ITEM_B, x, y, REP), w, (x, y))
        # all 6 windows with J: 1 - 6 sum d^2 / 210 unless tied
        want_all = {'u1': 3 / 35, 'u2': 3 / 35, 'u3': 3 / 35, 'u4': -5 / 7, 'u5': -23 / 35, 'v0': 29 / 35,
                    'L_w': -math.sqrt(6 / 7)}
        for x, w in want_all.items():
            self.assertClose(v(1, 'spearman', ITEM_A, x, 'J', ALLW), w, x)
        self.assertClose(v(1, 'spearman', variable='J', with_='H'), 0.9)    # reference row: J vs H on replaceable
        # reconciliations 1, 2, 4 on the fixture
        ck = f.checks
        self.assertEqual(ck['top1_mismatch_windows'], [])
        self.assertEqual(ck['psum_fail_windows'], [])
        self.assertEqual(ck['cl152_mismatch_windows'], [])
        self.assertEqual(ck['max_abs_psum_minus_1'], 0.0)

    def test_2_capture(self):
        # units: H contribution 7.8125 (W1 4, W2 2, W4 24, W5 1, W6 6 -> 37); W contribution 7.8125 (8, 4, 4, 16, 1 -> 33);
        # weight 1/8 (1, 1, 2, 1, 1 -> 6).  N = 5: k = 1, 1, 2, 3 for 5, 10, 25, 50 %.
        want = {  # ranker: [(H, W, weight) for k = 1, 2, 3]
            'u1': [(1, 16, 1), (5, 24, 2), (11, 25, 3)],                 # W5, W1, W6
            'L_w': [(2, 4, 1), (3, 20, 2), (7, 28, 3)],                  # tie L=2: W2 before W5 (bytes); then W1
            'J': [(24, 4, 2), (28, 12, 3), (34, 13, 4)],                 # W4, W1, W6
            'c_w (H contribution) itself': [(24, 4, 2), (30, 5, 3), (34, 13, 4)],     # W4, W6, W1
            'c_w^W (W contribution) itself': [(1, 16, 1), (5, 24, 2), (7, 28, 3)],    # W5, W1, then W2 (tie with W4)
        }
        for name, seq in want.items():
            for pct, idx in ((5, 0), (10, 0), (25, 1), (50, 2)):
                k = (1, 1, 2, 3)[(5, 10, 25, 50).index(pct)]
                st = 'top %d%% (k = ceil(%g * 5) = %d)' % (pct, pct / 100, k)
                h, w, o = seq[idx]
                self.assertClose(v(2, 'H share', variable=name, stratum=st), h / 37, (name, pct))
                self.assertClose(v(2, 'W share', variable=name, stratum=st), w / 33, (name, pct))
                self.assertClose(v(2, 'weight share (random-order expectation)', variable=name, stratum=st), o / 6, (name, pct))
        # reading B (sums are exactly 1 here): identical capture values
        for pct, k in ((5, 1), (10, 1), (25, 2), (50, 3)):
            st = 'top %d%% (k = ceil(%g * 5) = %d)' % (pct, pct / 100, k)
            for x in P.U_KEYS:
                for stat in ('H share', 'W share', 'weight share (random-order expectation)'):
                    self.assertClose(v(2, stat, variable=x + '_B', stratum=st), v(2, stat, variable=x, stratum=st), (x, pct))
        self.assertClose(v(2, 'sum of omega_w * H_w over replaceable windows'), 289.0625)
        self.assertClose(v(2, 'sum of omega_w * W_w over replaceable windows'), 257.8125)
        r3 = F.get().recon3
        for pct in (5, 10, 25):
            self.assertClose(r3['top%d' % pct]['script'], R3[pct])
        self.assertTrue(r3['ok'])
        self.assertEqual([r3['top%d' % p]['k'] for p in (5, 10, 25)], [1, 1, 2])

    def test_3_strata(self):
        s1, s2, s3 = (n for n, _, _ in P.V0_STRATA)
        self.assertEqual(v(3, 'windows', stratum=s1), 2)          # W1 .25, W5 .125
        self.assertEqual(v(3, 'windows', stratum=s2), 2)          # W2 .5 (boundary), W6 3
        self.assertEqual(v(3, 'windows', stratum=s3), 1)          # W4 5 (boundary); W3 not replaceable
        want = {s1: {'u1': (-1, -1), 'u2': (-1, -1), 'u3': (-1, -1), 'u4': (-1, -1), 'u5': (-1, -1), 'L_w': (-1, -1)},
                s2: {'u1': (1, 1), 'u2': (1, 1), 'u3': (1, 1), 'u4': (-1, -1), 'u5': (-1, -1), 'L_w': (-1, -1)}}
        for st, d in want.items():
            for x, (wh, wj) in d.items():
                self.assertClose(v(3, 'spearman', variable=x, with_='H', stratum=st), wh, (st, x))
                self.assertClose(v(3, 'spearman', variable=x, with_='J', stratum=st), wj, (st, x))
        for x in P.U_KEYS + ('L_w',):
            for y in ('H', 'J'):
                self.assertIsNone(v(3, 'spearman', variable=x, with_=y, stratum=s3))
        for st, d in want.items():
            for x in P.U_KEYS:
                for y in ('H', 'J'):
                    self.assertClose(v(3, 'spearman', variable=x + '_B', with_=y, stratum=st),
                                     v(3, 'spearman', variable=x, with_=y, stratum=st))

    def test_4_conditional_means(self):
        # 15 replaceable windows, u4 = i, u1 = (16 - i) / 16, H = i except H_3 = 3.25 (> m), J = 100 H, W = 16 - H
        place = {1: ('d1', 'r1'), 2: ('d1', 'r1'), 3: ('d2', 'r3'), 4: ('d1', 'r1'), 5: ('d1', 'r2'), 6: ('d2', 'r3'),
                 7: ('d2', 'r4'), 8: ('d2', 'r4'), 9: ('d2', 'r4'), 10: ('d1', 'r1'), 11: ('d1', 'r2'), 12: ('d1', 'r2'),
                 13: ('d2', 'r3'), 14: ('d2', 'r4'), 15: ('d1', 'r1')}
        rows = []
        for i in range(1, 16):
            h = 3.25 if i == 3 else float(i)
            rows.append({'window_id': 'w%02d' % i, 'vehicle_day': place[i][0], 'recording_id': place[i][1], 'replaceable': 1,
                         'u4': float(i), 'u1': (16 - i) / 16, 'H': h, 'J': 100 * h, 'W': 16 - h})
            rows[-1]['u4_B'], rows[-1]['u1_B'] = rows[-1]['u4'], rows[-1]['u1']
        out = P.Out(F.get().ES)
        P.table4(out, rows, 'u4')
        P.table4(out, rows, 'u1')
        P.table4(out, rows, 'u4_B')
        P.table4(out, rows, 'u1_B')
        for key in ('u4', 'u1'):
            a = [(r['stat'], r['value']) for r in out.t[4] if r['variable'] == key and r['stat'] != 'cuts (q = 0.2, 0.4, 0.6, 0.8)']
            b = [(r['stat'], r['value']) for r in out.t[4] if r['variable'] == key + '_B' and r['stat'] != 'cuts (q = 0.2, 0.4, 0.6, 0.8)']
            self.assertEqual(a, b)
        cuts = json.loads(v(4, 'cuts (q = 0.2, 0.4, 0.6, 0.8)', variable='u4', out=out))
        for got, w in zip(cuts, (3.8, 6.6, 9.4, 12.2)):
            self.assertClose(got, w)
        cuts1 = json.loads(v(4, 'cuts (q = 0.2, 0.4, 0.6, 0.8)', variable='u1', out=out))
        for got, w in zip(cuts1, (3.8 / 16, 6.6 / 16, 9.4 / 16, 12.2 / 16)):
            self.assertClose(got, w)
        # group H means (recording -> day -> days): g1 ((1+2)/2 + 3.25)/2; g2 ((4+5)/2 + 6)/2; g3 8; g4 (10 + 11.5)/2;
        # g5 (13.5 + 15)/2.  Shares of H > m: g1 (0 + 1)/2, others 1.  Days: 2 2 1 1 2.
        gH = [2.375, 5.25, 8.0, 10.75, 14.25]
        gS = [0.5, 1.0, 1.0, 1.0, 1.0]
        gD = [2, 2, 1, 1, 2]
        for key, order in (('u4', [0, 1, 2, 3, 4]), ('u1', [4, 3, 2, 1, 0])):
            groups = [r for r in out.t[4] if r['variable'] == key and r['stat'] == 'windows']
            self.assertEqual([r['value'] for r in groups], [3] * 5)
            for j, g in enumerate(order):
                st = groups[j]['stratum']
                self.assertTrue(st.startswith('group %d:' % (j + 1)), st)
                self.assertEqual(v(4, 'days', variable=key, stratum=st, out=out), gD[g])
                self.assertClose(v(4, 'H', variable=key, stratum=st, out=out), gH[g], (key, j))
                self.assertClose(v(4, 'J', variable=key, stratum=st, out=out), 100 * gH[g], (key, j))
                self.assertClose(v(4, 'W', variable=key, stratum=st, out=out), 16 - gH[g], (key, j))
                self.assertClose(v(4, 'share of windows with H_w > m', variable=key, stratum=st, out=out), gS[g], (key, j))
        self.assertIn('u1 <= ', groups[4]['stratum'])
        self.assertIn('u1 < ', groups[0]['stratum'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
