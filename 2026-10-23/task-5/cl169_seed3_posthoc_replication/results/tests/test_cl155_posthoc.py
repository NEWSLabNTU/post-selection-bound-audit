"""CL155 tests on a synthetic ledger: one hand-computable example per analysis (six tests), the supplement's added
quantities checked inside the same six.

Design (exact binary fractions): truth = 0; mode k of an action is the constant offset (ades[k], 0) m, so ADE_k =
1000 * ades[k] mm.  P0 = (.5, .25, .125, .0625, .03125, .03125) (Top-1 = mode 0), P1 swaps the first two (mode 1).
c(v) = all ades v with P0: Top-1 = prob-weighted = minADE = 1000 v.  u = 1000/256 = 3.90625 mm, so c(S0 - k/256) has
D = k u in all three metrics.  m = 3.2495... mm, hence 1u > m.  Every action not listed equals its S0 (D = 0).
Days / recordings: dA = {rA1: W1, W2; rA2: W3}; dB = {rB1: W4, W5; rB2: W6, W7}.
 W1 L_w=2: D(1,0)=D(2,1)=10u, D(3,0)=D(4,1)=6u, D(5,0)=D(6,1)=-2u; deletions del(1)=4u, del(7)=8u.
 W2 L_w=1: D(2,0)=8u, D(5,0)=3u, D(9,0)=-u; del(2)=-2u.
 W3 L_w=0 (N_w=5, 5 deletions): del(3)=4u.
 W4 L_w=32, S0 c(.5): D(1,i)=4u, D(2,i)=-u for every i; del(1)=u.
 W5 L_w=32: D(3,i)=2u, D(4,i)=-3u for every i.
 W6 L_w=32, S0 c(1.5): D(5,i)=-2u for every i; all candidates anchor-invalid (boundary distance undefined).
 W7 L_w=1: (1,0) ades (2,.5,2,2,2,2) P1 [switch]: Top-1 +500, pw -250, min +500; (2,0) ades (1.25,.25,1,1,1,1):
    Top-1 -250, pw +62.5, min +750; (3,0) ades (.875,1,...): Top-1 +125, pw +62.5, min +125;
    del(5) ades (.75,1,...): 250 / 125 / 250; del(6) ades (1,.5,1,...): 0 / 125 / 500.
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
sys.path.insert(0, os.environ.get('CL155_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools')))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..')))

import cl155_posthoc as P                                # noqa: E402
from cl131 import scoring as SC                          # noqa: E402
from cl131 import semantics as S                         # noqa: E402
from cl131.common import A, A_S0, A_DEL, A_REP, sha256_file   # noqa: E402

SCORER = os.environ.get('CL155_SCORER', os.path.join(T5, 'cl100_f3_scorer'))
P0 = [0.5, 0.25, 0.125, 0.0625, 0.03125, 0.03125]
P1 = [0.25, 0.5, 0.125, 0.0625, 0.03125, 0.03125]
u = 1000.0 / 256
NAN = float('nan')


def c(v):
    return ([v] * 6, P0)


def every_i(L, o, spec):
    return {(A_REP, o, i): spec for i in range(L)}


S14 = [float(s) for s in range(1, 15)]
W1 = {(A_REP, 1, 0): c(1 - 10 / 256), (A_REP, 2, 1): c(1 - 10 / 256), (A_REP, 3, 0): c(1 - 6 / 256),
      (A_REP, 4, 1): c(1 - 6 / 256), (A_REP, 5, 0): c(1 + 2 / 256), (A_REP, 6, 1): c(1 + 2 / 256),
      (A_DEL, 1, -1): c(1 - 4 / 256), (A_DEL, 7, -1): c(1 - 8 / 256)}
W2 = {(A_REP, 2, 0): c(1 - 8 / 256), (A_REP, 5, 0): c(1 - 3 / 256), (A_REP, 9, 0): c(1 + 1 / 256),
      (A_DEL, 2, -1): c(1 + 2 / 256)}
W4 = {**every_i(32, 1, c(0.5 - 4 / 256)), **every_i(32, 2, c(0.5 + 1 / 256)), (A_DEL, 1, -1): c(0.5 - 1 / 256)}
W5 = {**every_i(32, 3, c(1 - 2 / 256)), **every_i(32, 4, c(1 + 3 / 256))}
W6 = every_i(32, 5, c(1.5 + 2 / 256))
W7 = {(A_REP, 1, 0): ([2.0, 0.5, 2.0, 2.0, 2.0, 2.0], P1), (A_REP, 2, 0): ([1.25, 0.25, 1, 1, 1, 1], P0),
      (A_REP, 3, 0): ([0.875, 1, 1, 1, 1, 1], P0), (A_DEL, 5, -1): ([0.75, 1, 1, 1, 1, 1], P0),
      (A_DEL, 6, -1): ([1.0, 0.5, 1, 1, 1, 1], P0)}
WIN = [  # id, day, rec, N_w, nv, L_w, v0, S0, overrides, S0 distances, candidate distances
    ('rA1|1|ego', 'dA', 'rA1', 16, 15, 2, 1.0, c(1.0), W1, S14, [20.0, 21.0]),
    ('rA1|2|ego', 'dA', 'rA1', 15, 15, 1, 3.0, c(1.0), W2, S14, [20.0]),
    ('rA2|3|ego', 'dA', 'rA2', 5, 6, 0, 0.2, c(1.0), {(A_DEL, 3, -1): c(1 - 4 / 256)}, [1.0, 2.0, 3.0, 4.0, 5.0], []),
    ('rB1|4|ego', 'dB', 'rB1', 46, 15, 32, 4.0, c(0.5), W4, S14, [20.0 + k for k in range(32)]),
    ('rB1|5|ego', 'dB', 'rB1', 46, 15, 32, 6.0, c(1.0), W5, S14, [20.0 + k for k in range(32)]),
    ('rB2|6|ego', 'dB', 'rB2', 46, 15, 32, 0.1, c(1.5), W6, S14, [NAN] * 32),
    ('rB2|7|ego', 'dB', 'rB2', 15, 15, 1, 8.0, c(1.0), W7, S14, [20.0]),
]


def build_fixture(tmp):
    led, cache = os.path.join(tmp, 'ledger'), os.path.join(tmp, 'cache')
    os.makedirs(os.path.join(led, 'w'))
    os.makedirs(os.path.join(cache, 'w'))
    for d in (led, cache):
        with open(os.path.join(d, 'HEADER.json'), 'w') as f:
            json.dump({'split': 'synthetic'}, f)
    truth = {}
    for n, (wid, day, rec, N_w, nv, L_w, v0, s0, over, sd, cd) in enumerate(WIN):
        slot_ids = ['ego'] + ['o%02d' % s for s in range(1, nv)] + [None] * (A - nv)
        cand_ids = ['c%02d' % i for i in range(L_w)]
        acts = S.enumerate_actions(slot_ids, cand_ids)
        k = len(acts)
        probs = np.zeros((k, 6), dtype=np.float32)
        traj = np.zeros((k, 6, 60, 2), dtype=np.float32)
        for j, a in enumerate(acts):
            ades, p = s0 if a[0] == A_S0 else over.get(a, s0)
            probs[j] = p
            for m in range(6):
                traj[j, m, :, 0] = ades[m]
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
        mp, cp = os.path.join(cache, 'w', '%d.json' % n), os.path.join(cache, 'w', '%d.npz' % n)
        with open(mp, 'w') as f:
            json.dump(meta, f)
        dist = np.array(sd + cd, dtype=np.float64)
        hist = np.array([21] * len(sd) + [15 if np.isfinite(x) else 3 for x in cd], dtype=np.int16)
        np.savez(cp, feat_dist_t0_m=dist, feat_cur_valid=np.isfinite(dist), feat_hist_valid_frames=hist)
        with open(os.path.join(cache, 'WINDOWS.jsonl'), 'a') as f:
            f.write(json.dumps({'window_id': wid, 'meta_file': 'w/%d.json' % n, 'meta_sha256': sha256_file(mp),
                                'npz_file': 'w/%d.npz' % n, 'npz_sha256': sha256_file(cp)}) + '\n')
        truth[wid] = (np.zeros((60, 2)), np.ones(60))
    return led, cache, truth


class F:
    done = False

    @classmethod
    def get(cls):
        if not cls.done:
            cls.tmp = tempfile.mkdtemp(prefix='cl155_')
            led, cache, table = build_fixture(cls.tmp)
            truth = SC.DictTruth('synthetic', table)
            o151 = os.path.join(cls.tmp, 'cl151')
            SC.score_ledger(led, cache, truth, SCORER, o151)          # CL151-format actions.csv / windows.csv
            cls.ES = SC.load_ego_scorer(SCORER)
            wcsv = P.read_csv_checked(os.path.join(o151, 'windows.csv'), None)
            cls.rows, cls.cases, cls.checks = P.process(cls.ES, P.iter_ledger_windows(led, cache),
                                                        P.iter_action_groups(os.path.join(o151, 'actions.csv')),
                                                        truth, wcsv, None, log=None)
            cls.out, cls.t6, cls.recon, cls.legality = P.build(cls.ES, cls.rows, cls.cases)
            cls.done = True
        return cls


def v(t, item, stat, caliber=None, stratum='all', metric=None):
    hits = [r for r in F.get().out.t[t] if r['item'] == item and r['stat'] == stat and r['stratum'] == stratum
            and (caliber is None or r['caliber'] == caliber) and (metric is None or r['metric'] == metric)]
    assert len(hits) == 1, (t, item, stat, caliber, stratum, metric, len(hits))
    return hits[0]['value']


def row(wid):
    return [r for r in F.get().rows if r['window_id'] == wid][0]


class Analyses(unittest.TestCase):
    def assertClose(self, a, b, msg=None):
        self.assertAlmostEqual(a, b, places=9, msg=msg)

    def test_analysis1_width(self):
        # day means (i) over support windows W1 W2 | W4 W5 W6 W7 (W3 has L_w = 0)
        self.assertClose(v(1, 'f_pos', 'day-equal mean'), 3 / 28)          # 1/7 1/7 | 1/14 1/14 0 1/7
        self.assertClose(v(1, 'f_neg', 'day-equal mean'), 1 / 14)          # every support window 1/14
        self.assertClose(v(1, 'f_mid', 'day-equal mean'), 23 / 28)
        self.assertClose(v(1, 'gap', 'day-equal mean'), (2.5 * u + 93.75) / 2)   # 0 5u | 0 0 0 375
        self.assertClose(v(1, 'q10', 'day-equal mean'), 0.0)
        self.assertClose(v(1, 'q90', 'day-equal mean'), (4.05 * u + 21.875) / 2)  # 6u 2.1u | 0 0 0 87.5
        self.assertClose(v(1, 'q99', 'day-equal mean'), (8.675 * u + (3 * u + 225.625) / 2) / 2)
        # H_w > m windows: W1 W2 W4 W5 W7
        self.assertClose(v(1, 'f_90', 'day-equal mean'), 1 / 14)
        self.assertClose(v(1, 'n_90', 'day-equal mean'), 9.0)               # 2 1 | 32 32 . 1
        self.assertClose(v(1, 'f_50', 'day-equal mean'), 5 / 56)
        self.assertClose(v(1, 'n_50', 'day-equal mean'), 9.5)
        self.assertClose(v(1, 'rel_gap', 'day-equal mean'), 0.34375)        # 0 5/8 | 0 0 . .75
        for stat, want in (('min', 0.0), ('Q1', 1 / 14), ('median', 3 / 28), ('Q3', 1 / 7), ('max', 1 / 7)):
            self.assertClose(v(1, 'f_pos distribution', stat), want, stat)
        for stat, want in (('min', 0.0), ('Q1', 0.0), ('median', 0.0), ('Q3', 3.75 * u), ('max', 375.0)):
            self.assertClose(v(1, 'gap distribution', stat), want, stat)
        for stat, want in (('min', 1.0), ('Q1', 1.0), ('median', 2.0), ('Q3', 32.0), ('max', 32.0)):
            self.assertClose(v(1, 'n_90 distribution', stat), want, stat)
        self.assertEqual(v(1, 'H_w > m', 'count', '(i)'), 5)
        self.assertClose(v(1, 'H_w > m', 'share (window count ratio)', '(i)'), 5 / 6)
        self.assertClose(v(1, 'H_w > m', 'share (day-equal mean of 0/1 indicator)', '(i)'), 0.875)
        self.assertClose(v(1, 'H_w > m', 'share (window count ratio)', '(ii)'), 5 / 7)
        self.assertClose(v(1, 'H_w > m', 'share (day-equal mean of 0/1 indicator)', '(ii)'), 0.625)
        self.assertEqual(v(1, 'support windows with H_w <= m', 'count'), 1)
        self.assertEqual(v(1, 'support windows with f_pos = 0', 'count'), 1)

    def test_analysis2_candidate_count(self):
        H1 = (9 * u + (3 * u + 250) / 2) / 2                                 # n = 1: every support window
        self.assertClose(v(2, 'own support (L_w >= n): H^(n)', 'day-equal mean', stratum='n=1'), H1)
        self.assertClose(v(2, 'own support (L_w >= n): H^(n)', 'day-equal mean', stratum='n=2'), 5.75 * u)
        self.assertClose(v(2, 'own support (L_w >= n): W^(n)', 'day-equal mean', stratum='n=2'), 2 * u)
        for n in (4, 8, 16, 32):
            self.assertClose(v(2, 'own support (L_w >= n): H^(n)', 'day-equal mean', stratum='n=%d' % n), 1.5 * u)
            self.assertClose(v(2, 'own support (L_w >= n): W^(n)', 'day-equal mean', stratum='n=%d' % n), 2 * u)
        for n in (1, 2, 4, 8, 16, 32):
            self.assertClose(v(2, 'common support (L_w >= 32): H^(n)', 'day-equal mean', stratum='n=%d' % n), 1.5 * u)
        self.assertClose(v(2, 'common support (L_w >= 32): W with all candidates', 'day-equal mean',
                           stratum='all candidates'), 2 * u)
        self.assertClose(v(2, 'S0 loss tertile cut points on the common support', 'c1'), 500 + 500 * 2 / 3)
        self.assertClose(v(2, 'S0 loss tertile cut points on the common support', 'c2'), 1000 + 500 / 3)
        for name, h, w in (('S0 < c1', 4 * u, u), ('c1 <= S0 < c2', 2 * u, 3 * u), ('S0 >= c2', 0.0, 2 * u)):
            self.assertEqual(v(2, 'S0 tertile layer', 'windows', stratum=name), 1)
            self.assertClose(v(2, 'S0 tertile layer: H^(n)', 'day-equal mean', stratum=name + '; n=8'), h)
            self.assertClose(v(2, 'S0 tertile layer: W^(n)', 'day-equal mean', stratum=name + '; n=8'), w)
            self.assertClose(v(2, 'S0 tertile layer: H with all candidates', 'day-equal mean', stratum=name), h)
        # the seeding rule SeedSequence([20261113, 155, window index, n]) on an asymmetric window
        colmax, colmin = np.array([10.0, 0.0, 5.0]), np.array([0.0, -4.0, -1.0])
        rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261113, 155, 7, 2])))
        picks = [rng.choice(3, size=2, replace=False) for _ in range(200)]
        want_h = sum(max(0.0, colmax[p].max()) for p in picks) / 200
        want_w = sum(max(0.0, (-colmin[p]).max()) for p in picks) / 200
        self.assertEqual(P.sample_curve(colmax, colmin, 7, 2), (want_h, want_w))

    def test_analysis3_optimal_action(self):
        Hbar = 3 * u + 62.5
        self.assertClose(v(3, 'H-bar', 'day-equal mean'), Hbar)
        self.assertClose(v(3, 'G_del(o*)', 'day-equal mean'), 0.375 * u)        # 4u -2u . | u 0 . 0
        self.assertClose(v(3, 'G_fill(o*, i*)', 'day-equal mean'), 2.625 * u + 62.5)
        self.assertLess(F.get().recon['Gdel_plus_Gfill']['abs_diff'], 1e-9)
        self.assertEqual(v(3, 'class G_del > 0, G_fill > 0', 'windows (among H_w > 0)', stratum='++'), 2)   # W1 W4
        self.assertEqual(v(3, 'class G_del <= 0, G_fill > 0', 'windows (among H_w > 0)', stratum='-+'), 3)  # W2 W5 W7
        self.assertEqual(v(3, 'class G_del > 0, G_fill <= 0', 'windows (among H_w > 0)', stratum='+-'), 0)
        c_pp = v(3, 'class G_del > 0, G_fill > 0', 'contribution to H-bar (day-equal mean, others 0)', stratum='++')
        c_mp = v(3, 'class G_del <= 0, G_fill > 0', 'contribution to H-bar (day-equal mean, others 0)', stratum='-+')
        self.assertClose(c_pp, 1.75 * u)
        self.assertClose(c_mp, 1.25 * u + 62.5)
        self.assertClose(v(3, 'class G_del > 0, G_fill > 0', 'share of H-bar', stratum='++'), 1.75 * u / Hbar)
        it = 'o* is the slot with the largest deletion gain'
        self.assertEqual(v(3, it, 'count'), 1)                                       # W4 only
        self.assertClose(v(3, it, 'share (window count ratio)'), 0.2)
        self.assertClose(v(3, it, 'share (day-equal mean of 0/1 indicator)'), 0.125)
        self.assertClose(v(3, 'R_w (best row mean)', 'day-equal mean', '(ii)'), 2.375 * u + 62.5)  # 5u 8u 0 | 4u 2u 0 500
        self.assertClose(v(3, 'R_w (best row mean)', 'day-equal mean', '(i)'), 4 * u + 62.5)
        cii = (3 * u / 7 + (3 * u + 375) / 56) / 2                                    # u 5u/7 0 | 3u/14 0 0 375/14
        self.assertClose(v(3, 'C_w (best column mean)', 'day-equal mean', '(ii)'), cii)
        self.assertClose(v(3, 'C_w (best column mean)', 'day-equal mean', '(i)'), (6 * u / 7 + (3 * u + 375) / 56) / 2)
        self.assertClose(v(3, 'R-bar / H-bar', 'ratio of means'), (2.375 * u + 62.5) / Hbar)
        self.assertClose(v(3, 'C-bar / H-bar', 'ratio of means'), cii / Hbar)
        self.assertClose(v(3, 'mean of D(o*, i) over i (row of a*)', 'day-equal mean'), 4 * u + 125)
        self.assertClose(v(3, 'mean of D(o, i*) over o (column of a*)', 'day-equal mean'), (6 * u / 7 + (u + 375) / 28) / 2)

    def test_analysis4_cross_metric(self):
        # rows equal to (10u, 8u, 0, 4u, 2u, 0, x) per window give 3u + x/8; the deletion row gives 1.125u + x/8
        want = {('best swap under Top-1 ADE', 'Top-1 ADE'): (3 * u + 62.5, 0),
                ('best swap under Top-1 ADE', 'prob-weighted ADE'): (3 * u - 31.25, 1),
                ('best swap under Top-1 ADE', 'minADE@6'): (3 * u + 62.5, 0),
                ('best swap under prob-weighted ADE', 'Top-1 ADE'): (3 * u - 31.25, 1),
                ('best swap under prob-weighted ADE', 'prob-weighted ADE'): (3 * u + 7.8125, 0),
                ('best swap under prob-weighted ADE', 'minADE@6'): (3 * u + 93.75, 0),
                ('best swap under minADE@6', 'Top-1 ADE'): (3 * u - 31.25, 1),
                ('best swap under minADE@6', 'minADE@6'): (3 * u + 93.75, 0),
                ('best same-mode swap (Top-1 ADE)', 'Top-1 ADE'): (3 * u + 15.625, 0),
                ('best same-mode swap (Top-1 ADE)', 'prob-weighted ADE'): (3 * u + 7.8125, 0),
                ('best policy-legal deletion (Top-1 ADE)', 'Top-1 ADE'): (1.125 * u + 31.25, 0),
                ('best policy-legal deletion (Top-1 ADE)', 'prob-weighted ADE'): (1.125 * u + 15.625, 0)}
        for (item, metric), (mean, neg) in want.items():
            self.assertClose(v(4, item, 'day-equal mean', metric=metric), mean, (item, metric))
            self.assertEqual(v(4, item, 'windows with gain < 0', metric=metric), neg, (item, metric))
        self.assertEqual(v(4, 'best swap under Top-1 ADE', 'windows without abstention'), 5)
        self.assertEqual(v(4, 'best policy-legal deletion (Top-1 ADE)', 'windows without abstention'), 3)
        self.assertLess(F.get().recon['A4_diag_top1']['abs_diff'], 1e-9)

    def test_analysis5_concentration(self):
        Hbar, Wbar = 3 * u + 62.5, 1.125 * u + 31.25
        # c_w (H): W7 62.5, W1 1.25u, W2 u, W4 .5u, W5 .25u, W3 0, W6 0; N = 7 -> k = 1, 1, 1, 2
        self.assertClose(v(5, 'H: sum of c_w = omega_w * H_w', 'value'), Hbar)
        self.assertLess(F.get().recon['sum_c_w_H']['abs_diff'], 1e-9)
        for p in ('1', '5', '10'):
            self.assertClose(v(5, 'H: share of H-bar from the top %s%% windows by c_w' % p, 'share'), 62.5 / Hbar)
        self.assertClose(v(5, 'H: share of H-bar from the top 25% windows by c_w', 'share'), (62.5 + 1.25 * u) / Hbar)
        self.assertEqual(v(5, 'H: windows needed to reach 50% of H-bar', 'count'), 1)
        a, b = 4.5 * u, 1.5 * u + 125
        for stat, want in (('min', a), ('Q1', a + 0.25 * (b - a)), ('median', (a + b) / 2), ('max', b)):
            self.assertClose(v(5, 'H: day means', stat), want, stat)
        self.assertClose(v(5, 'H: share of H-bar from the 5 days with the largest day mean', 'share'), 1.0)
        self.assertClose(v(5, 'H: leave-one-day-out H-bar', 'min'), a)
        self.assertClose(v(5, 'H: leave-one-day-out H-bar', 'max'), b)
        # W: c_w = W7 31.25, W5 .375u, W1 .25u, W6 .25u, W2 .125u, W4 .125u, W3 0
        self.assertClose(v(5, 'W: sum of c_w = omega_w * W_w', 'value'), Wbar)
        self.assertClose(v(5, 'W: share of W-bar from the top 25% windows by c_w', 'share'), (31.25 + 0.375 * u) / Wbar)
        self.assertEqual(v(5, 'W: windows needed to reach 50% of W-bar', 'count'), 1)
        self.assertClose(v(5, 'W: leave-one-day-out W-bar', 'min'), 0.75 * u)
        self.assertClose(v(5, 'W: leave-one-day-out W-bar', 'max'), 1.5 * u + 62.5)

    def test_extreme_cases(self):
        t6 = F.get().t6
        g = lambda name: [r for r in t6 if r['group'] == name]
        H = g('largest H_w: optimal swap')
        self.assertEqual([r['window_id'] for r in H], ['rB2|7|ego', 'rA1|1|ego', 'rA1|2|ego', 'rB1|4|ego', 'rB1|5|ego'])
        r = H[0]
        self.assertEqual((r['o_slot'], r['o_id'], r['i_id'], r['J_S0_mm'], r['J_a_mm'], r['top1_switch'], r['G_del_mm'],
                          r['G_fill_mm']), (1, 'o01', 'c00', 1000.0, 500.0, 1, 0.0, 500.0))
        self.assertEqual((r['L_w'], r['n_occ'], r['v0_mps'], r['o_hist_valid_frames'], r['o_anchor_valid'],
                          r['o_anchor_dist_m'], r['i_hist_valid_frames'], r['i_anchor_valid'], r['i_anchor_dist_m']),
                         (1, 14, 8.0, 21, 1, 1.0, 15, 1, 20.0))
        self.assertEqual((H[1]['o_slot'], H[1]['i_id']), (1, 'c00'))                  # W1 tie 10u: (1,0) before (2,1)
        Wg = g('largest W_w: worst swap')
        self.assertEqual([r['window_id'] for r in Wg],
                         ['rB2|7|ego', 'rB1|5|ego', 'rA1|1|ego', 'rB2|6|ego', 'rA1|2|ego', 'rB1|4|ego'])
        self.assertEqual((Wg[0]['o_slot'], Wg[0]['J_a_mm'], Wg[0]['G_del_mm'], Wg[0]['G_fill_mm']), (2, 1250.0, 0.0, -250.0))
        self.assertEqual((Wg[1]['o_slot'], Wg[1]['i_id']), (4, 'c00'))                  # W5: -3u on every i
        self.assertEqual((Wg[2]['o_slot'], Wg[2]['i_id']), (5, 'c00'))                  # W1: (5,0) before (6,1)
        self.assertEqual((Wg[3]['i_anchor_valid'], Wg[3]['i_anchor_dist_m'], Wg[3]['i_hist_valid_frames']), (0, None, 3))
        B = g('largest |D(b_w)|: boundary swap')                                       # all |D| = 0: window_id order
        self.assertEqual([r['window_id'] for r in B], ['rA1|1|ego', 'rA1|2|ego', 'rB1|4|ego', 'rB1|5|ego', 'rB2|7|ego'])
        self.assertTrue(all(r['o_slot'] == 14 and r['i_id'] == 'c00' for r in B))
        self.assertEqual(F.get().legality['failed'], [])
        self.assertTrue(all(r['check_i_not_in_S0'] and r['check_i_in_candidates'] and r['check_o_slot_occupied'] for r in t6))


if __name__ == '__main__':
    unittest.main(verbosity=2)
