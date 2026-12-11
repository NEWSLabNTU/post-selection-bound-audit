"""CL152 tests on a synthetic ledger (dispatch section 5.2): one hand-computable example per reported quantity, plus
the four edge tests (L_w = 0; S0 not full; max gain <= 0 -> abstain, no switch; tie -> earliest in ledger order).

Synthetic design (all numbers are exact binary fractions, so every expected value below is exact):
 truth = 0; mode k of an action is the constant offset (ades[k], 0) m, so ADE_k = 1000 * ades[k] mm.
 P0 = (.5, .25, .125, .0625, .03125, .03125) (Top-1 = mode 0); P1 swaps the first two (Top-1 = mode 1).
 S0A: ades (1, .5, 2, 2, 2, 2), P0 -> Top-1 1000, minADE 500, prob-weighted 1125 mm.
 S0B: ades (2, .5, 2, 2, 2, 2), P0 -> Top-1 2000, minADE 500, prob-weighted 1625 mm.
 const(c): all ades c, P0 -> all three metrics 1000c.  switch(c): ades (2, c, 2, 2, 2, 2), P1 -> Top-1 1000c (mode 1,
 a switch), minADE 1000c, prob-weighted 1000 (1 + c/2).  Every action not listed equals its S0 (D = 0).
Days / recordings: dA = {rA1: W1, W2; rA2: W3} (city X); dB = {rB1: W4, W5; rB2: W6, W7} (city Y).
Three-level mean of v: dA = ((v1+v2)/2 + v3)/2, dB = ((v4+v5)/2 + (v6+v7)/2)/2, total = (dA + dB)/2.
"""
import csv
import json
import math
import os
import shutil
import statistics
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.environ.get('CL152_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools')))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..')))

import cl152_desc as D                                   # noqa: E402
from cl131 import scoring as SC                          # noqa: E402
from cl131 import semantics as S                         # noqa: E402
from cl131.common import A, A_S0, A_DEL, A_REP, sha256_file   # noqa: E402

SCORER = os.environ.get('CL152_SCORER', os.path.join(T5, 'cl100_f3_scorer'))
STAT_INFERENCE = os.environ.get('CL152_STAT_INFERENCE',
                                r'D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py')

P0 = [0.5, 0.25, 0.125, 0.0625, 0.03125, 0.03125]
P1 = [0.25, 0.5, 0.125, 0.0625, 0.03125, 0.03125]
S0A = ([1.0, 0.5, 2.0, 2.0, 2.0, 2.0], P0)
S0B = ([2.0, 0.5, 2.0, 2.0, 2.0, 2.0], P0)


def const(c):
    return ([c] * 6, P0)


def switch(c):
    return ([2.0, c, 2.0, 2.0, 2.0, 2.0], P1)


NAN = float('nan')
S14 = [float(s) for s in range(1, 15)]
WIN = [
    # id, day, rec, N_w, nv, L_w, v0, in783, S0, overrides, S0 non-target distances, candidate distances
    ('rA1|1|ego', 'dA', 'rA1', 16, 15, 2, 0.2, 1, S0A,
     {(A_REP, 2, 0): const(.5), (A_REP, 5, 1): switch(.25), (A_REP, 7, 0): const(1.5), (A_REP, 14, 0): const(.875),
      (A_DEL, 4, -1): const(.75), (A_DEL, 6, -1): const(.125)}, S14, [14.5, 20.0]),
    ('rA1|2|ego', 'dA', 'rA1', 15, 15, 1, 3.0, 0, S0A,
     {(A_REP, 1, 0): switch(.5), (A_REP, 3, 0): const(.5), (A_REP, 14, 0): const(1.25), (A_DEL, 9, -1): const(2.0)},
     S14, [20.0]),
    ('rA2|3|ego', 'dA', 'rA2', 10, 11, 0, 10.0, 0, S0B,
     {(A_DEL, 2, -1): const(.5), (A_DEL, 8, -1): const(2.5)}, [float(s) for s in range(1, 11)], []),
    ('rB1|4|ego', 'dB', 'rB1', 44, 15, 30, 0.3, 1, S0A,
     {(A_REP, 2, 1): switch(1.5), (A_REP, 3, 2): switch(1.0)}, S14, [13.0, 30.0, 13.0] + [40.0 + k for k in range(27)]),
    ('rB1|5|ego', 'dB', 'rB1', 16, 15, 2, 6.0, 0, S0A, {(A_REP, 14, 0): const(.75)}, S14, [16.0, 16.00005]),
    ('rB2|6|ego', 'dB', 'rB2', 15, 15, 1, 0.5, 0, S0A, {}, S14[:13] + [NAN], [NAN]),
    ('rB2|7|ego', 'dB', 'rB2', 0, 1, 0, 0.1, 0, S0A, {}, [], []),
]
CITY = {'dA': 'X', 'dB': 'Y'}
SET783 = {w[0] for w in WIN if w[7]}


def day3(v):
    """three-level mean for per-window values v[0..6] (None = NA window)."""
    def mean(xs):
        xs = [x for x in xs if x is not None]
        return sum(xs) / len(xs) if xs else None
    da = mean([mean([v[0], v[1]]), mean([v[2]])])
    db = mean([mean([v[3], v[4]]), mean([v[5], v[6]])])
    return mean([da, db])


def build(tmp):
    led, cache = os.path.join(tmp, 'ledger'), os.path.join(tmp, 'cache')
    os.makedirs(os.path.join(led, 'w'))
    os.makedirs(os.path.join(cache, 'w'))
    for d in (led, cache):
        json.dump({'split': 'synthetic'}, open(os.path.join(d, 'HEADER.json'), 'w'))
    truth = {}
    for n, (wid, day, rec, N_w, nv, L_w, v0, _, s0, over, sd, cd) in enumerate(WIN):
        slot_ids = ['ego'] + ['o%02d' % s for s in range(1, nv)] + [None] * (A - nv)
        cand_ids = ['c%02d' % i for i in range(L_w)]
        acts = S.enumerate_actions(slot_ids, cand_ids)
        k = len(acts)
        a_type = np.array([a[0] for a in acts], dtype=np.int8)
        o_slot = np.array([a[1] for a in acts], dtype=np.int16)
        i_index = np.array([a[2] for a in acts], dtype=np.int32)
        probs = np.zeros((k, 6), dtype=np.float32)
        traj = np.zeros((k, 6, 60, 2), dtype=np.float32)
        for j, a in enumerate(acts):
            ades, p = s0 if a[0] == A_S0 else over.get(a, s0)
            probs[j] = p
            for m in range(6):
                traj[j, m, :, 0] = ades[m]
        top1 = np.argmax(probs, axis=1).astype(np.int8)
        side = {'window_id': wid, 'slot_ids': slot_ids, 'cand_ids': cand_ids, 'n_actions': k}
        sp = os.path.join(led, 'w', '%d.npz' % n)
        np.savez(sp, side_json=np.frombuffer(json.dumps(side).encode('utf-8'), dtype=np.uint8), a_type=a_type,
                 o_slot=o_slot, i_index=i_index, probs=probs, traj=traj, top1=top1)
        with open(os.path.join(led, 'LEDGER.jsonl'), 'a') as f:
            f.write(json.dumps({'window_id': wid, 'file': 'w/%d.npz' % n, 'sha256': sha256_file(sp), 'n_actions': k}) + '\n')
        meta = {'window_id': wid, 'vehicle_day': day, 'recording_id': rec, 'N_w': N_w, 'L_w': L_w, 'n_occ': nv - 1,
                'slot_ids': slot_ids, 'cand_ids': cand_ids, 'feat_ids': slot_ids[1:nv] + cand_ids,
                'ego_speed_t0_mps': v0, 'status': 'cached'}
        mp, cp = os.path.join(cache, 'w', '%d.json' % n), os.path.join(cache, 'w', '%d.npz' % n)
        json.dump(meta, open(mp, 'w'))
        dist = np.array(sd + cd, dtype=np.float64)
        np.savez(cp, feat_dist_t0_m=dist, feat_cur_valid=np.isfinite(dist))
        with open(os.path.join(cache, 'WINDOWS.jsonl'), 'a') as f:
            f.write(json.dumps({'window_id': wid, 'meta_file': 'w/%d.json' % n, 'meta_sha256': sha256_file(mp),
                                'npz_file': 'w/%d.npz' % n, 'npz_sha256': sha256_file(cp)}) + '\n')
        truth[wid] = (np.zeros((60, 2)), np.ones(60))
    return led, cache, truth


class Fixture:
    done = False

    @classmethod
    def get(cls):
        if not cls.done:
            cls.tmp = tempfile.mkdtemp(prefix='cl152_')
            led, cache, table = build(cls.tmp)
            truth = SC.DictTruth('synthetic', table)
            out = os.path.join(cls.tmp, 'cl151')
            SC.score_ledger(led, cache, truth, SCORER, out)      # CL151-format actions.csv / windows.csv
            cls.ES = SC.load_ego_scorer(SCORER)
            cls.SI = D.load_stat_inference(STAT_INFERENCE)
            with open(os.path.join(out, 'windows.csv'), newline='', encoding='utf-8') as f:
                wcsv = {r['window_id']: r for r in csv.DictReader(f)}
            cls.rows, cls.checks = D.process(cls.ES, D.iter_ledger_windows(led, cache),
                                             D.iter_action_groups(os.path.join(out, 'actions.csv')), truth, CITY,
                                             SET783, wcsv, log=None)
            cls.T = D.build_tables(cls.rows, cls.ES, cls.SI, CITY)
            cls.done = True
        return cls


def cell(T, table, item, stat, metric='Top-1 ADE', stratum='all'):
    hits = [r for r in T.out[table] if r['item'] == item and r['stat'] == stat and r['metric'] == metric
            and r['stratum'] == stratum]
    assert len(hits) == 1, (table, item, stat, metric, stratum, len(hits))
    return hits[0]


def val(*a, **k):
    return cell(*a, **k)['value']


def row(wid):
    return [r for r in Fixture.get().rows if r['window_id'] == wid][0]


class Quantities(unittest.TestCase):
    def setUp(self):
        self.F = Fixture.get()
        self.T = self.F.T

    def test_b1_H(self):
        # H_w: W1 750, W2 500, W5 250, others 0 -> dA ((750+500)/2 + 0)/2 = 312.5, dB ((0+250)/2 + 0)/2 = 62.5
        self.assertEqual(val(self.T, 1, 'H (oracle headroom)', 'day-equal mean'), 187.5)
        c = cell(self.T, 1, 'H (oracle headroom)', 'day-equal mean')
        self.assertEqual((c['n_windows'], c['n_days'], c['n_na_windows']), (7, 2, 0))

    def test_b1_H_positive_share(self):
        self.assertEqual(val(self.T, 1, 'H_w > 0', 'count'), 3)
        self.assertEqual(val(self.T, 1, 'H_w > 0', 'share (window count ratio)'), 3 / 7)
        # indicator: dA ((1+1)/2 + 0)/2 = .5, dB ((0+1)/2 + 0)/2 = .25 -> .375
        self.assertEqual(val(self.T, 1, 'H_w > 0', 'share (day-equal mean of 0/1 indicator)'), 0.375)

    def test_b1_H_del(self):
        # policy-legal deletions only when L_w >= 1: W1 del(6) 875; W2 del(9) -1000 -> 0; W3 (L_w = 0) -> 0
        self.assertEqual(val(self.T, 1, 'H^del (policy-legal deletion oracle)', 'day-equal mean'), 109.375)

    def test_b1_H_del_all(self):
        # all occupied slots: W1 875, W3 del(2) 2000-500 = 1500, W7 n_occ = 0 -> 0: dA (437.5 + 1500)/2 = 968.75
        self.assertEqual(val(self.T, 1, 'H^{del,all} (all-slot deletion reference, B9)', 'day-equal mean'), 484.375)

    def test_b1_H_comb(self):
        # W1 max(750, 875) = 875, W2 500, W5 250: dA ((875+500)/2)/2 = 343.75, dB 62.5
        self.assertEqual(val(self.T, 1, 'H^{comb} (swaps + policy-legal deletions)', 'day-equal mean'), 203.125)

    def test_b2_W(self):
        # W1 500 (swap(7,0) 1500), W2 250 (swap(14,0) 1250), W4 500 (switch 1.5): dA ((500+250)/2)/2, dB (500/2)/2
        self.assertEqual(val(self.T, 2, 'W (worst loss)', 'day-equal mean'), (187.5 + 125.0) / 2)

    def test_b2_boundary(self):
        T = self.T
        # b_D: W1 125 (d<=1), W2 -250 (d>5), W4 0 (d<0), W5 250 (1<d<=5); W3/W7 L_w = 0, W6 distance undefined
        self.assertEqual(val(T, 2, 'boundary swap D(b_w)', 'day-equal mean'), ((125 - 250) / 2 + 125.0) / 2)
        self.assertEqual(val(T, 2, 'boundary swap |D(b_w)|', 'day-equal mean'), ((125 + 250) / 2 + 125.0) / 2)
        self.assertEqual(cell(T, 2, 'boundary swap D(b_w)', 'day-equal mean')['n_na_windows'], 3)
        # |D| = 0, 125, 250, 250 -> linear quantiles
        for stat, want in (('min', 0.0), ('q25', 93.75), ('median', 187.5), ('q75', 250.0), ('max', 250.0)):
            self.assertEqual(val(T, 2, 'boundary swap |D(b_w)| distribution', stat), want, stat)
        counts = {'d<=1': 1, '1<d<=5': 1, 'd>5': 1, 'd<0': 1, 'distance undefined': 1, 'L_w=0': 2}
        for cls, n in counts.items():
            self.assertEqual(val(T, 2, 'boundary swap class ' + cls, 'windows', stratum=cls), n, cls)
        for cls, d in (('d<=1', 125.0), ('1<d<=5', 250.0), ('d>5', -250.0)):
            self.assertEqual(val(T, 2, 'boundary swap D(b_w) in tier', 'day-equal mean', stratum=cls), d)
            self.assertEqual(val(T, 2, 'boundary swap |D(b_w)| in tier', 'day-equal mean', stratum=cls), abs(d))
        self.assertEqual(val(T, 2, 'boundary swap: exact cache-distance tie for nearest candidate', 'windows'), 1)
        self.assertEqual(val(T, 2, 'boundary swap: nearest - second-nearest cache distance < 1e-4 m', 'windows'), 2)
        self.assertEqual((row('rB1|4|ego')['b_class'], row('rB1|4|ego')['b_dd']), ('d<0', -1.0))

    def test_b2_random_swap(self):
        e = [875 / 28, 750 / 14, 0.0, -500 / 420, 250 / 28, 0.0, 0.0]
        self.assertAlmostEqual(val(self.T, 2, 'random swap E_a[D_w(a)]', 'day-equal mean'), day3(e), places=9)
        sd = [statistics.stdev([500, 750, -500, 125] + [0] * 24), statistics.stdev([500, 500, -250] + [0] * 11), None,
              statistics.stdev([-500] + [0] * 419), statistics.stdev([250] + [0] * 27), 0.0, None]
        c = cell(self.T, 2, 'random swap within-window SD of D (ddof=1)', 'day-equal mean')
        self.assertAlmostEqual(c['value'], day3(sd), places=9)
        self.assertEqual((c['n_na_windows'], c['band_status']), (2, 'point only'))

    def test_b2_S0_dispersion(self):
        # day means dA 1500, dB 1000; windows 1000 x 6 and 2000
        self.assertAlmostEqual(val(self.T, 2, 'S0 loss dispersion (i): SD across vehicle-days of the day mean J(S0)',
                                   'SD ddof=1'), 500 / math.sqrt(2), places=9)
        self.assertAlmostEqual(val(self.T, 2, 'S0 loss dispersion (ii): window-equal SD of J_w(S0)',
                                   'SD ddof=1 (window-equal)'), math.sqrt(1e6 / 7), places=9)

    def test_b2_H_by_Lw(self):
        self.assertIsNone(val(self.T, 2, 'H by L_w layer', 'values', stratum='L_w 1-26'))   # 4 windows < 30
        old = D.SMALL_WINDOWS, D.SMALL_DAYS
        try:
            D.SMALL_WINDOWS, D.SMALL_DAYS = 1, 1
            T = D.build_tables(self.F.rows, self.F.ES, self.F.SI, CITY)
        finally:
            D.SMALL_WINDOWS, D.SMALL_DAYS = old
        self.assertEqual(val(T, 2, 'H by L_w layer: H', 'day-equal mean', stratum='L_w=0'), 0.0)
        self.assertEqual(val(T, 2, 'H by L_w layer: H', 'day-equal mean', stratum='L_w 1-26'), (625.0 + 125.0) / 2)
        self.assertEqual(val(T, 2, 'H by L_w layer: H', 'day-equal mean', stratum='L_w 27-52'), 0.0)
        self.assertEqual(val(T, 2, 'H by L_w layer', 'windows', stratum='L_w>=53'), 0)

    def test_b4_switch_items(self):
        T = self.T
        it1 = 'item 1: oracle action switches the Top-1 mode (among H_w > 0)'
        self.assertEqual(val(T, 3, it1, 'count'), 2)
        self.assertEqual(val(T, 3, it1, 'share (window count ratio)'), 2 / 3)
        self.assertEqual(val(T, 3, it1, 'share (day-equal mean of 0/1 indicator)'), 0.5)   # dA 1, dB 0
        self.assertEqual(val(T, 3, 'tie at the maximum gain (H_w > 0)', 'windows'), 1)
        self.assertEqual(val(T, 3, 'tie at the maximum gain: tied best actions disagree on mode switch', 'windows'), 1)
        # H*s: W1 750, W2 500 -> 156.25; H 187.5
        self.assertAlmostEqual(val(T, 3, 'item 2: share of H from switching windows',
                                   'ratio of day-equal means (sum H*s / sum H)'), 156.25 / 187.5, places=12)
        # H^same: W1 500, W2 500, W5 250 -> dA 250, dB 62.5
        self.assertEqual(val(T, 3, 'item 3: H^same (no-switch swaps)', 'day-equal mean'), 156.25)
        for stat in ('min', 'q25', 'median', 'q75', 'max'):
            self.assertEqual(val(T, 3, 'item 4: S0 top-1 minus second mode probability, switching windows', stat), 0.25)

    def test_b4_secondary_metrics(self):
        T = self.T
        want = {('prob-weighted ADE', 'H'): 203.125, ('prob-weighted ADE', 'W'): 140.625,
                ('prob-weighted ADE', 'H^del'): 125.0, ('prob-weighted ADE', 'H^{del,all}'): 406.25,
                ('prob-weighted ADE', 'H^{comb}'): 250.0,
                ('minADE@6', 'H'): 31.25, ('minADE@6', 'W'): 375.0, ('minADE@6', 'H^del'): 46.875,
                ('minADE@6', 'H^{del,all}'): 46.875, ('minADE@6', 'H^{comb}'): 46.875}
        for (metric, item), v in want.items():
            self.assertEqual(val(T, 3, item, 'day-equal mean', metric=metric), v, (metric, item))

    def test_b5_strata(self):
        self.assertEqual(val(self.T, 4, 'ego v0', 'windows', stratum='v0<0.5'), 3)
        self.assertIsNone(val(self.T, 4, 'ego v0', 'values', stratum='v0<0.5'))         # small layer: counts only
        old = D.SMALL_WINDOWS, D.SMALL_DAYS
        try:
            D.SMALL_WINDOWS, D.SMALL_DAYS = 1, 1
            T = D.build_tables(self.F.rows, self.F.ES, self.F.SI, CITY)
        finally:
            D.SMALL_WINDOWS, D.SMALL_DAYS = old
        want = {('L_w', 'L_w=0'): (2, 2, 1500.0, 0.0, 0.0), ('L_w', 'L_w 1-26'): (4, 2, 1000.0, 375.0, 187.5),
                ('L_w', 'L_w 27-52'): (1, 1, 1000.0, 0.0, 500.0),
                ('ego v0', 'v0<0.5'): (3, 2, 1000.0, 375.0, 375.0), ('ego v0', '0.5<=v0<5'): (2, 2, 1000.0, 250.0, 125.0),
                ('ego v0', 'v0>=5'): (2, 2, 1500.0, 125.0, 0.0),
                ('783 completion windows', 'in 783'): (2, 2, 1000.0, 375.0, 500.0),
                ('783 completion windows', 'not in 783'): (5, 2, 1250.0, 187.5, 62.5)}
        for (item, st), (nw, nd, s0, h, w) in want.items():
            self.assertEqual(val(T, 4, item, 'windows', stratum=st), nw, st)
            self.assertEqual(val(T, 4, item, 'vehicle-days', stratum=st), nd, st)
            self.assertEqual(val(T, 4, item + ': S0 loss', 'day-equal mean', stratum=st), s0, st)
            self.assertEqual(val(T, 4, item + ': H', 'day-equal mean', stratum=st), h, st)
            self.assertEqual(val(T, 4, item + ': W', 'day-equal mean', stratum=st), w, st)
        self.assertEqual(val(T, 4, 'L_w', 'windows', stratum='L_w>=53'), 0)

    def test_b9_structural(self):
        T = self.T
        self.assertEqual(val(T, 5, 'N_w <= K (L_w = 0)', 'count'), 2)
        self.assertEqual(val(T, 5, 'N_w <= K (L_w = 0)', 'share (window count ratio)'), 2 / 7)
        # dA ((0+0)/2 + 1)/2 = .5, dB ((0+0)/2 + (0+1)/2)/2 = .25
        self.assertEqual(val(T, 5, 'N_w <= K (L_w = 0)', 'share (day-equal mean of 0/1 indicator)'), 0.375)
        self.assertEqual(val(T, 5, 'N_w = 0', 'windows'), 1)
        self.assertEqual(val(T, 5, 'n_occ = 0 (H^{del,all} = 0)', 'windows'), 1)
        self.assertEqual(val(T, 5, 'L_w >= 1', 'windows'), 5)

    def test_band(self):
        SI = Fixture.get().SI
        vals = {'boston': (0, 2, 4, 6), 'las_vegas': (1, 3, 5, 7), 'pittsburgh': (2, 2, 4, 4), 'singapore': (0, 1, 2, 3),
                '未认证': (5, 6, 7, 10)}
        days, city = {}, {}
        for c, vs in vals.items():
            for k, v in enumerate(vs):
                days['%s%d' % (c, k)] = float(v)
                city['%s%d' % (c, k)] = c
        b = D.band(SI, {'days': days}, city)
        # B = 1: theta = day mean = 74/20 = 3.7; var_c (ddof 1) = 20/3, 20/3, 4/3, 5/3, 14/3 (sum 21);
        # se^2 = sum_c (n_c/n)^2 var_c / n_c = (0.2^2 / 4) * 21 = 0.21
        self.assertTrue(b['usable'])
        self.assertAlmostEqual(b['theta_hat'], 3.7, places=12)
        self.assertAlmostEqual(b['se'], math.sqrt(0.21), places=12)
        self.assertEqual(b['interval_quantile'], 0.9875)
        self.assertAlmostEqual(b['ci_low'], 3.7 - b['q'] * math.sqrt(0.21), places=12)
        self.assertAlmostEqual(b['ci_high'], 3.7 + b['q'] * math.sqrt(0.21), places=12)
        for k in (1, 2, 3):
            del days['boston%d' % k]
        self.assertFalse(D.band(SI, {'days': days}, city)['usable'])                  # a city with one day
        c = cell(self.T, 1, 'H (oracle headroom)', 'day-equal mean')                    # fixture: strata absent
        self.assertTrue(c['band_status'].startswith('not reported'))
        self.assertIsNone(c['band_low'])


class Edges(unittest.TestCase):
    def test_edge_Lw0(self):
        r = row('rA2|3|ego')
        self.assertEqual((r['L_w'], r['H_top1'], r['W_top1'], r['E_rand'], r['SD_rand'], r['Hdel_top1'], r['Hcomb_top1']),
                         (0, 0.0, 0.0, 0.0, None, 0.0, 0.0))
        self.assertEqual((r['b_class'], r['b_D'], r['a_star'], r['s_star']), ('L_w=0', None, None, 0))

    def test_edge_S0_not_full(self):
        r3, r7 = row('rA2|3|ego'), row('rB2|7|ego')
        self.assertEqual((r3['n_occ'], r3['Hdelall_top1'], r3['Hdelall_pw'], r3['Hdelall_min']), (10, 1500.0, 1125.0, 0.0))
        self.assertEqual((r7['n_occ'], r7['N_w'], r7['Hdelall_top1'], r7['H_top1']), (0, 0, 0.0, 0.0))

    def test_edge_max_gain_not_positive(self):
        r = row('rB1|4|ego')          # best swap has D = 0 and switches the mode: abstain, not a switch
        self.assertEqual((r['H_top1'], r['H_pos'], r['a_star'], r['s_star'], r['tie'], r['Hs'], r['margin_s0']),
                         (0.0, 0, None, 0, 0, 0.0, None))

    def test_edge_tie_earliest_in_ledger_order(self):
        r = row('rA1|2|ego')          # swap(1,0) (switch) and swap(3,0) (no switch) both give D = 500
        acts = S.enumerate_actions(['ego'] + ['o%02d' % s for s in range(1, 15)], ['c00'])
        self.assertEqual(acts[r['a_star']], (A_REP, 1, 0))
        self.assertEqual((r['H_top1'], r['s_star'], r['tie'], r['tie_switch_disagree']), (500.0, 1, 1, 1))


if __name__ == '__main__':
    unittest.main(verbosity=2)
