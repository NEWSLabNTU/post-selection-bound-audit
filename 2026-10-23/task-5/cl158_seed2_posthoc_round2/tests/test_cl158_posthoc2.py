"""CL158 tests on a synthetic ledger: one hand-computable example per analysis (three tests).

Design (exact binary fractions): truth = 0; mode k of an action is the constant offset (ades[k], 0) m, so its ADE is
1000 * ades[k] mm.  P0 = (.5, .25, .125, .0625, .03125, .03125), Top-1 = mode 0.
  c(v) = all six modes v with P0: Top-1 = prob-weighted = minADE = 1000 v.
  s    = (1, .5, 1, 1, 1, 1) with P0: Top-1 1000, minADE 500, prob-weighted 875.
u = 1000/256 = 3.90625 mm (u > m = 3.2495 > u/2).  Every action not listed equals the window's S0 (D = 0 in all metrics).
Days / recordings (weights in caliber (ii)): dA = {rA1: W1, W2; rA2: W3, W7}; dB = {rB1: W4; rB2: W5, W6}
  -> omega = 1/8 for every window except W4 (1/4).
 W1 L=2, S0 c(1): D(1,0)=8u D(2,1)=6u D(3,0)=-4u D(5,1)=2.5u; del(1)=2u del(3)=-6u del(5)=3u.
 W2 L=1, S0 s:    D(2,0)=u [c(1-1/256): D_pw=-121.09375, D_min=-496.09375]; del(4)=4u.
 W3 L=0 (N_w=5, 5 deletions), S0 c(1): del(3)=4u del(5)=-u.
 W7 L=0 (N_w=0, n_occ=0), S0 c(1): S0 only.
 W4 L=2, S0 s: a1 (1,0) (.75,1,1,1,1,1)            D=250     D_pw=0         D_min=-250
               a2 (2,1) (.875,.5,2,2,2,2)          D=125     D_pw=-187.5    D_min=0
               a3 (3,0) (.9375,.5,1,1,1,1)         D=62.5    D_pw=31.25     D_min=0
               a5 (4,1) (.90625,.5,1.1953125 x4)   D=93.75   D_pw=-1.953125 D_min=0
               a6 (5,0) (.890625,.5,1.25 x4)       D=109.375 D_pw=-7.8125   D_min=0
               del(6) (.75,.5,1,1,1,1)             D=250.
 W5 L=1, S0 c(1): D(1,0)=u/2 D(7,0)=-8u; del(7)=-2u.
 W6 L=2, S0 c(1): D(2,1)=D(3,0)=-5u (tie: (2,1) first in ledger order); del(2)=u.
"""
import json
import os
import shutil
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.environ.get('CL158_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools')))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..')))

import cl158_posthoc2 as P                               # noqa: E402
from cl131 import scoring as SC                          # noqa: E402
from cl131 import semantics as S                         # noqa: E402
from cl131.common import A, A_S0, A_DEL, A_REP, sha256_file   # noqa: E402

SCORER = os.environ.get('CL158_SCORER', os.path.join(T5, 'cl100_f3_scorer'))
P0 = [0.5, 0.25, 0.125, 0.0625, 0.03125, 0.03125]
u = 1000.0 / 256
m = P.M_REF


def c(v):
    return ([v] * 6, P0)


SS = ([1.0, 0.5, 1.0, 1.0, 1.0, 1.0], P0)
W1 = {(A_REP, 1, 0): c(1 - 8 / 256), (A_REP, 2, 1): c(1 - 6 / 256), (A_REP, 3, 0): c(1 + 4 / 256),
      (A_REP, 5, 1): c(1 - 2.5 / 256), (A_DEL, 1, -1): c(1 - 2 / 256), (A_DEL, 3, -1): c(1 + 6 / 256),
      (A_DEL, 5, -1): c(1 - 3 / 256)}
W2 = {(A_REP, 2, 0): c(1 - 1 / 256), (A_DEL, 4, -1): c(1 - 4 / 256)}
W3 = {(A_DEL, 3, -1): c(1 - 4 / 256), (A_DEL, 5, -1): c(1 + 1 / 256)}
W4 = {(A_REP, 1, 0): ([0.75, 1, 1, 1, 1, 1], P0), (A_REP, 2, 1): ([0.875, 0.5, 2, 2, 2, 2], P0),
      (A_REP, 3, 0): ([0.9375, 0.5, 1, 1, 1, 1], P0), (A_REP, 4, 1): ([0.90625, 0.5] + [1.1953125] * 4, P0),
      (A_REP, 5, 0): ([0.890625, 0.5] + [1.25] * 4, P0), (A_DEL, 6, -1): ([0.75, 0.5, 1, 1, 1, 1], P0)}
W5 = {(A_REP, 1, 0): c(1 - 0.5 / 256), (A_REP, 7, 0): c(1 + 8 / 256), (A_DEL, 7, -1): c(1 + 2 / 256)}
W6 = {(A_REP, 2, 1): c(1 + 5 / 256), (A_REP, 3, 0): c(1 + 5 / 256), (A_DEL, 2, -1): c(1 - 1 / 256)}
WIN = [  # id, day, rec, N_w, nv, L_w, S0, overrides
    ('rA1|1|ego', 'dA', 'rA1', 16, 15, 2, c(1.0), W1),
    ('rA1|2|ego', 'dA', 'rA1', 15, 15, 1, SS, W2),
    ('rA2|3|ego', 'dA', 'rA2', 5, 6, 0, c(1.0), W3),
    ('rA2|7|ego', 'dA', 'rA2', 0, 1, 0, c(1.0), {}),
    ('rB1|4|ego', 'dB', 'rB1', 40, 15, 2, SS, W4),
    ('rB2|5|ego', 'dB', 'rB2', 15, 15, 1, c(1.0), W5),
    ('rB2|6|ego', 'dB', 'rB2', 16, 15, 2, c(1.0), W6),
]
H_BAR = 1.1875 * u + 62.5
W_BAR = 2.125 * u


def build_fixture(tmp):
    led, cache = os.path.join(tmp, 'ledger'), os.path.join(tmp, 'cache')
    os.makedirs(os.path.join(led, 'w'))
    os.makedirs(os.path.join(cache, 'w'))
    for d in (led, cache):
        with open(os.path.join(d, 'HEADER.json'), 'w') as f:
            json.dump({'split': 'synthetic'}, f)
    truth = {}
    for n, (wid, day, rec, N_w, nv, L_w, s0, over) in enumerate(WIN):
        slot_ids = ['ego'] + ['o%02d' % s for s in range(1, nv)] + [None] * (A - nv)
        cand_ids = ['c%02d' % i for i in range(L_w)]
        acts = S.enumerate_actions(slot_ids, cand_ids)
        k = len(acts)
        probs = np.zeros((k, 6), dtype=np.float32)
        traj = np.zeros((k, 6, 60, 2), dtype=np.float32)
        for j, a in enumerate(acts):
            ades, p = s0 if a[0] == A_S0 else over.get(a, s0)
            probs[j] = p
            for mode in range(6):
                traj[j, mode, :, 0] = ades[mode]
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
                'ego_speed_t0_mps': 1.0, 'status': 'cached'}
        mp = os.path.join(cache, 'w', '%d.json' % n)
        with open(mp, 'w') as f:
            json.dump(meta, f)
        with open(os.path.join(cache, 'WINDOWS.jsonl'), 'a') as f:
            f.write(json.dumps({'window_id': wid, 'meta_file': 'w/%d.json' % n, 'meta_sha256': sha256_file(mp)}) + '\n')
        truth[wid] = (np.zeros((60, 2)), np.ones(60))
    return led, cache, truth


TARGETS = {('bands', 'H'): H_BAR, ('bands', 'Hdel'): u + 62.5, ('bands', 'Hcomb'): 1.6875 * u + 62.5,
           ('bands', 'Hdelall'): 1.5 * u + 62.5, ('bands', 'W'): W_BAR, ('t2', 'W'): W_BAR,
           ('cl155', 'top1', 'top1'): H_BAR, ('cl155', 'top1', 'pw'): 1.0625 * u - 15.13671875,
           ('cl155', 'top1', 'min'): 1.0625 * u - 124.51171875,
           ('cl155', 'pw', 'top1'): 1.0625 * u + 15.625, ('cl155', 'pw', 'pw'): 1.0625 * u + 7.8125,
           ('cl155', 'pw', 'min'): 1.0625 * u,
           ('cl155', 'min', 'top1'): 1.0625 * u, ('cl155', 'min', 'pw'): 1.0625 * u, ('cl155', 'min', 'min'): 1.0625 * u}


class F:
    done = False

    @classmethod
    def get(cls):
        if not cls.done:
            cls.tmp = tempfile.mkdtemp(prefix='cl158_')
            led, cache, table = build_fixture(cls.tmp)
            truth = SC.DictTruth('synthetic', table)
            o151 = os.path.join(cls.tmp, 'cl151')
            SC.score_ledger(led, cache, truth, SCORER, o151)          # CL151-format actions.csv
            cls.ES = SC.load_ego_scorer(SCORER)
            cls.rows, cls.mats, cls.checks = P.process(cls.ES, P.iter_ledger_windows(led, cache),
                                                       P.iter_action_groups(os.path.join(o151, 'actions.csv')),
                                                       truth, None, log=None)
            cls.out, cls.recon, cls.extra = P.build(cls.ES, cls.rows, cls.mats, TARGETS)
            cls.done = True
        return cls


def tearDownModule():
    if F.done:
        shutil.rmtree(F.tmp, ignore_errors=True)


def v(t, item, stat, caliber=None, stratum=None, metric=None):
    hits = [r for r in F.get().out.t[t] if r['item'] == item and r['stat'] == stat
            and (caliber is None or r['caliber'] == caliber) and (stratum is None or r['stratum'] == stratum)
            and (metric is None or r['metric'] == metric)]
    assert len(hits) == 1, (t, item, stat, caliber, stratum, metric, len(hits))
    return hits[0]['value']


SUP = 'deletions on support windows only'
ALL = 'all-slot deletions on all windows'


class Analyses(unittest.TestCase):
    def assertClose(self, a, b, msg=None):
        self.assertAlmostEqual(a, b, places=9, msg=msg)

    def test_A_swap_vs_deletion(self):
        # support: H = 8u u 250 u/2 0 ; Hd = 3u 4u 250 0 u (W1 W2 W4 W5 W6)
        self.assertClose(v(1, 'H-bar', 'day-equal mean', stratum=SUP), H_BAR)
        self.assertClose(v(1, 'Hd-bar (policy-legal deletions)', 'day-equal mean'), u + 62.5)
        self.assertClose(v(1, 'Hc-bar = mean of max(H_w, Hd_w)', 'day-equal mean'), 1.6875 * u + 62.5)
        self.assertClose(v(1, 'mean of (H_w - Hd_w)+', 'day-equal mean'), 0.6875 * u)        # 5u, u/2
        self.assertClose(v(1, 'mean of (Hd_w - H_w)+', 'day-equal mean'), 0.5 * u)           # 3u, u
        want = {1: (1, 0.25), 2: (2, 0.375), 3: (1, 0.25), 4: (1, 0.125)}                # W1 | W2 W6 | W4 | W5
        for (cnum, name) in P.CATS:
            it = 'category %d: %s' % (cnum, name)
            self.assertEqual(v(1, it, 'count'), want[cnum][0], it)
            self.assertClose(v(1, it, 'share (window count ratio)'), want[cnum][0] / 5)
            self.assertClose(v(1, it, 'share (day-equal mean of 0/1 indicator)'), want[cnum][1], it)
        for stat, w in (('min', -3 * u), ('Q1', -u), ('median', 0.0), ('Q3', 0.5 * u), ('max', 5 * u)):
            self.assertClose(v(1, 'H_w - Hd_w distribution', stat), w, stat)
        # item 5: Hd_all = 3u 4u 4u 0 | 250 0 u (W1 W2 W3 W7 | W4 W5 W6)
        self.assertClose(v(1, 'H-bar', 'day-equal mean', stratum=ALL), H_BAR)
        self.assertClose(v(1, 'Hd_all-bar (all-slot deletion reference)', 'day-equal mean'), 1.5 * u + 62.5)
        self.assertClose(v(1, 'Hc_all-bar = mean of max(H_w, Hd_all_w)', 'day-equal mean'), 2.1875 * u + 62.5)
        self.assertClose(v(1, 'mean of (H_w - Hd_all_w)+', 'day-equal mean'), 0.6875 * u)
        self.assertClose(v(1, 'mean of (Hd_all_w - H_w)+', 'day-equal mean'), u)
        want = {1: (1, 0.125), 2: (3, 0.375), 3: (1, 0.25), 4: (2, 0.25)}               # W1 | W2 W3 W6 | W4 | W5 W7
        for (cnum, name) in P.CATS:
            it = 'category %d: %s' % (cnum, name.replace('Hd_w', 'Hd_all_w'))
            self.assertEqual(v(1, it, 'count'), want[cnum][0], it)
            self.assertClose(v(1, it, 'share (window count ratio)'), want[cnum][0] / 7)
            self.assertClose(v(1, it, 'share (day-equal mean of 0/1 indicator)'), want[cnum][1], it)
        rc = F.get().recon
        for k in ('A1_H_bar_vs_CL152_BANDS', 'A1_Hd_bar_vs_CL152_BANDS_Hdel', 'A1_Hc_bar_vs_CL152_BANDS_Hcomb',
                  'A5_Hd_all_bar_vs_CL152_BANDS_Hdelall'):
            self.assertLess(rc[k]['abs_diff'], 1e-9, k)

    def test_B_worst_swap(self):
        # worst swaps: W1 (3,0) -4u [G_del -6u, G_fill 2u]; W5 (7,0) -8u [-2u, -6u]; W6 (2,1) -5u [u, -6u] (tie with (3,0))
        self.assertClose(v(2, 'W-bar', 'day-equal mean', '(ii)'), W_BAR)
        self.assertClose(v(2, 'W-bar', 'day-equal mean', '(i)'), 2.625 * u)
        self.assertEqual(v(2, 'windows with W_w > 0', 'windows'), 3)
        self.assertEqual(v(2, 'support windows with W_w = 0', 'windows'), 2)                 # W2 W4
        self.assertClose(v(2, '-G_del(o-)', 'day-equal mean'), 0.875 * u)
        self.assertClose(v(2, '-G_fill(o-, i-)', 'day-equal mean'), 1.25 * u)
        self.assertLess(F.get().recon['B1_sum_vs_CL152_W_bar_T2']['abs_diff'], 1e-9)
        for cls, name in P.CLASSES:
            want_n, want_c = {'--': (1, u), '-+': (1, 0.5 * u), '+-': (1, 0.625 * u), '++': (0, 0.0)}[cls]
            self.assertEqual(v(2, 'class ' + name, 'windows (among W_w > 0)'), want_n, cls)
            self.assertClose(v(2, 'class ' + name, 'contribution to W-bar (day-equal mean, others 0)'), want_c, cls)
            self.assertClose(v(2, 'class ' + name, 'share of W-bar'), want_c / W_BAR, cls)
        it = 'o- is the slot with the smallest deletion gain (ties: smaller slot)'
        self.assertEqual(v(2, it, 'count'), 2)                                                # W1 W5 (W6: o_d = 1)
        self.assertClose(v(2, it, 'share (window count ratio)'), 2 / 3)
        self.assertClose(v(2, it, 'share (day-equal mean of 0/1 indicator)'), 0.75)
        # R- = 2u 0 0 8u 2.5u ; C- = 0 0 0 7.5u/14 5u/14 (W1 W2 W4 W5 W6)
        self.assertClose(v(2, 'R-_w (worst row mean)', 'day-equal mean', '(ii)'), 1.5625 * u)
        self.assertClose(v(2, 'R-_w (worst row mean)', 'day-equal mean', '(i)'), 1.8125 * u)
        self.assertClose(v(2, 'C-_w (worst column mean)', 'day-equal mean', '(ii)'), 12.5 * u / 112)
        self.assertClose(v(2, 'C-_w (worst column mean)', 'day-equal mean', '(i)'), 12.5 * u / 112)
        self.assertClose(v(2, 'R-bar / W-bar', 'ratio of means', '(ii)'), 1.5625 / 2.125)
        self.assertClose(v(2, 'R-bar / W-bar', 'ratio of means', '(i)'), 1.8125 / 2.625)
        self.assertClose(v(2, 'C-bar / W-bar', 'ratio of means', '(ii)'), (12.5 / 112) / 2.125)
        # item 5: W1 (o_d=3: G_fill 2u 6u; D -4u 0) and W5 (o_d=7: G_fill -6u; D -8u)
        self.assertEqual(v(2, 'worst deletion row: windows', 'windows'), 2)
        self.assertClose(v(2, 'worst deletion row: -G_del(o_d)', 'day-equal mean'), 4 * u)
        self.assertClose(v(2, 'worst deletion row: mean over i of G_fill(o_d, i)', 'day-equal mean'), -u)
        f5 = 'worst deletion row: share of i with '
        self.assertClose(v(2, f5 + 'G_fill(o_d, i) > m', 'day-equal mean'), 0.5)
        self.assertClose(v(2, f5 + 'G_fill(o_d, i) < -m', 'day-equal mean'), 0.5)
        half = f5 + 'D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered)'
        self.assertClose(v(2, half, 'day-equal mean'), 0.25)
        for stat, w in (('min', 0.0), ('Q1', 0.125), ('median', 0.25), ('Q3', 0.375), ('max', 0.5)):
            self.assertClose(v(2, half + ' distribution', stat), w, stat)
        for stat, w in (('min', 0.0), ('Q1', 0.25), ('median', 0.5), ('Q3', 0.75), ('max', 1.0)):
            self.assertClose(v(2, f5 + 'G_fill(o_d, i) > m distribution', stat), w, stat)
        self.assertClose(v(2, 'worst deletion row: max over i of G_fill(o_d, i)', 'day-equal mean'), 0.0)
        # item 6: W1 (o_b=5, 3u; G_fill -3u -u/2), W2 (o_b=4, 4u; -4u), W4 (o_b=6, 250; -250 -250), W6 (o_b=2, u; -u -6u)
        self.assertEqual(v(2, 'best deletion row: windows', 'windows'), 4)
        self.assertClose(v(2, 'best deletion row: G_del(o_b)', 'day-equal mean'), 2 * u + 62.5)
        self.assertClose(v(2, 'best deletion row: mean over i of G_fill(o_b, i)', 'day-equal mean'), -2.3125 * u - 62.5)
        f6 = 'best deletion row: share of i with '
        self.assertClose(v(2, f6 + 'G_fill(o_b, i) < -m', 'day-equal mean'), 0.875)
        lost = f6 + 'D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost)'
        self.assertClose(v(2, lost, 'day-equal mean'), 0.875)
        for stat, w in (('min', 0.5), ('Q1', 0.875), ('median', 1.0), ('Q3', 1.0), ('max', 1.0)):
            self.assertClose(v(2, lost + ' distribution', stat), w, stat)
        self.assertClose(v(2, 'best deletion row: min over i of G_fill(o_b, i)', 'day-equal mean'), -3.25 * u - 62.5)

    def test_C_constrained_headroom(self):
        eps_pw, eps_min = 0.01 * 953.125, 0.01 * 812.5
        self.assertClose(v(3, 'S0 prob-weighted ADE', 'day-equal mean'), 953.125)
        self.assertClose(v(3, 'S0 minADE@6', 'day-equal mean'), 812.5)
        self.assertClose(v(3, 'tolerance (c)', 'eps_pw'), eps_pw)
        self.assertClose(v(3, 'tolerance (c)', 'eps_min'), eps_min)
        self.assertClose(v(3, 'tolerance (b)', 'eps_pw'), m)
        self.assertClose(v(3, 'no constraint', 'day-equal mean'), H_BAR)
        # W4's choice per cell: (Top-1, pw, min) gain; every other window keeps its unconstrained choice except W2,
        # whose only positive swap breaks both constraints (Hk = 0).  Other windows add 1.0625u to each mean.
        w4 = {'pw': {t: (250.0, 0.0, -250.0) for t in 'abc'}, 'min': {t: (125.0, -187.5, 0.0) for t in 'abc'},
              'both': {'a': (62.5, 31.25, 0.0), 'b': (93.75, -1.953125, 0.0), 'c': (109.375, -7.8125, 0.0)}}
        same_a = {'pw': 3, 'min': 2, 'both': 2}
        for s, sname in P.CONSTRAINTS:
            for t in 'abc':
                st = '%s; tolerance (%s)' % (sname, t)
                g = w4[s][t]
                self.assertClose(v(3, 'Hk-bar', 'day-equal mean', stratum=st), 1.0625 * u + g[0] / 4, st)
                self.assertClose(v(3, 'Hk-bar / H-bar', 'ratio of means', stratum=st), (1.0625 * u + g[0] / 4) / H_BAR)
                self.assertClose(v(3, 'gain of the chosen action', 'day-equal mean', stratum=st, metric='prob-weighted ADE'),
                                 1.0625 * u + g[1] / 4, st)
                self.assertClose(v(3, 'gain of the chosen action', 'day-equal mean', stratum=st, metric='minADE@6'),
                                 1.0625 * u + g[2] / 4, st)
                self.assertEqual(v(3, 'windows without abstention', 'count', stratum=st), 3)
                self.assertEqual(v(3, 'constrained best = unconstrained best (reading A: among H_w > 0 windows)', 'count',
                                   stratum=st), same_a[s], st)
                self.assertEqual(v(3, 'constrained best = unconstrained best (reading B: all windows, both abstaining '
                                      'counts as same)', 'count', stratum=st), same_a[s] + 3, st)   # + W3 W6 W7
                self.assertEqual(v(3, 'H_w > m but Hk_w <= m', 'count', stratum=st), 1)              # W2
                self.assertEqual(v(3, 'Hk_w = 0 while H_w > 0', 'count', stratum=st), 1)             # W2
        rc = F.get().recon
        for k in ('C_no_constraint_vs_H_bar', 'C_diag_top1_vs_CL155', 'C_diag_pw_vs_CL155', 'C_diag_min_vs_CL155'):
            self.assertLess(rc[k]['abs_diff'], 1e-9, k)
        for k, d in F.get().extra['C_cross_offdiag_vs_CL155'].items():
            self.assertLess(d['abs_diff'], 1e-9, k)
        self.assertTrue(rc['ok'])
        ck = F.get().checks
        self.assertEqual(ck['max_abs_Gdel_swap_vs_deletion_mm'], 0.0)
        self.assertLess(ck['max_abs_T6_residual_mm'], 1e-9)


if __name__ == '__main__':
    unittest.main(verbosity=2)
