"""CL156 candidate tests: small hand-computed examples (dispatch item 2)."""
import hashlib
import math
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')))
import policy_features as PF  # noqa: E402


def obj(points, type_col=6, sin=0.0, cos=1.0, length=0.0, width=0.0):
    """points: {frame: (x, y)}; returns (traj (21, 39) float32, mask (21,) bool) with writer-style zeros elsewhere."""
    t = np.zeros((21, 39), dtype=np.float32)
    m = np.zeros(21, dtype=bool)
    for k, (x, y) in points.items():
        m[k] = True
        t[k, 0], t[k, 1] = x, y
        t[k, 3], t[k, 4] = length, width
        t[k, type_col] = 1.0
        t[k, 11 + k] = 1.0
        t[k, 32] = np.float32(0.1 * k)
        t[k, 33], t[k, 34] = sin, cos
    return t, m


def window(s0_objs, cands, cand_ids):
    s0t = np.stack([o[0] for o in s0_objs])
    s0m = np.stack([o[1] for o in s0_objs])
    ct = np.stack([o[0] for o in cands])
    cm = np.stack([o[1] for o in cands])
    return {'s0_obj_trajs': s0t, 's0_obj_trajs_mask': s0m, 'cand_obj_trajs': ct, 'cand_obj_trajs_mask': cm,
            'slot_ids': ['ego'] + ['s%02d' % s for s in range(1, 15)], 'cand_ids': cand_ids,
            'N_w': 14 + len(cands), 'L_w': len(cands)}


ALL = range(21)
EGO = obj({k: (0.0, 0.0) for k in ALL})                        # stationary ego at the origin, all frames valid
S0_STATIC = [obj({k: (float(s), 0.0) for k in ALL}) for s in range(1, 15)]   # slot s parked at (s, 0)


class Features(unittest.TestCase):
    def assertVec(self, got, want):
        self.assertEqual(len(got), len(want))
        for g, w in zip(got, want):
            self.assertAlmostEqual(float(g), float(w), places=9)

    def test_single_valid_frame(self):
        t, m = obj({20: (3.0, 4.0)}, type_col=7, sin=0.6, cos=0.8)
        s, c = float(np.float32(0.6)), float(np.float32(0.8))     # stored as float32 like the writer
        for rd in PF.READINGS:
            self.assertVec(PF.h_vec(t, m, rd), [3, 4, 0, 0, 5, 5, 5, 0, 1, 0, 0, 0, s, c, 1 / 21, 0])
        self.assertVec(PF.c_vec(t, m), [3, 4, 0, 0, s, c, 0, 0])
        self.assertTrue(not PF.hcv_scoreable(m))                 # frame 19 invalid

    def test_anchor_invalid_object(self):
        t, m = obj({15: (0.0, 0.0), 16: (1.0, 0.0), 17: (2.0, 0.0), 18: (3.0, 0.0)}, type_col=8)
        # last valid frame 18; span 0.3 s; average and last-two speeds 10 m/s; path 3 m (no gap) -> rate 10
        for rd in PF.READINGS:
            self.assertVec(PF.h_vec(t, m, rd), [3, 0, 10, 0, 3, 0, 1.5, 0, 0, 1, 10, 10, 0, 1, 4 / 21, 0.3])
        self.assertVec(PF.c_vec(t, m), [3, 0, 10, 0, 0, 1, 0, 0])
        self.assertEqual(PF.anchor_dist(t, m), (False, None))
        self.assertFalse(PF.hcv_scoreable(m))

    def test_frame19_invalid_object(self):
        t, m = obj({17: (0.0, 0.0), 18: (1.0, 0.0), 20: (1.0, 3.0)}, type_col=9, length=4.5, width=2.0)
        # last two valid frames 18, 20: dt 0.2, displacement (0, 3); path A = 1 + 3, path B = 1 (gap 18 -> 20 skipped)
        common = [1, 3, 1 / 0.3, 3 / 0.3, math.sqrt(10), 0, (0 + 1 + math.sqrt(10)) / 3, 0, 0, 0, 15]
        self.assertVec(PF.h_vec(t, m, 'A'), common + [4 / 0.3, 0, 1, 3 / 21, 0.3])
        self.assertVec(PF.h_vec(t, m, 'B'), common + [1 / 0.3, 0, 1, 3 / 21, 0.3])
        self.assertVec(PF.c_vec(t, m), [1, 3, 0, 15, 0, 1, 4.5, 2.0])
        self.assertFalse(PF.hcv_scoreable(m))

    def test_distance_ties_and_ranks(self):
        cands = [obj({19: (20.0, 0.0), 20: (20.0, 0.0)}),       # 'a': anchor distance 20
                 obj({19: (0.0, 20.0), 20: (0.0, 20.0)}),       # 'b': anchor distance 20 (tie with 'a')
                 obj({19: (10.0, 0.0), 20: (10.0, 0.0)}),       # 'c': anchor distance 10
                 obj({18: (5.0, 0.0)})]                          # 'd': anchor invalid
        r = PF.candidate_ranks(np.stack([c[0] for c in cands]), np.stack([c[1] for c in cands]), ['a', 'b', 'c', 'd'])
        self.assertEqual(r.tolist(), [16, 17, 15, 18])          # c, then a before b by ID bytes, then d
        # S0 with two equal distances (slots 3 and 4 both at 3 m): non-decreasing holds, one tie counted
        s0 = list(S0_STATIC)
        s0[3] = obj({k: (0.0, 3.0) for k in ALL})                 # slot 4 at distance 3, same as slot 3
        w = window([EGO] + s0, cands, ['a', 'b', 'c', 'd'])
        f = PF.window_features(w, 'A')
        ck = PF.mechanical_checks(w, f)
        self.assertTrue(ck['s0_dist_nondecreasing'] and ck['finite'] and ck['x_o_identical'] and ck['r_i_permutation'])
        self.assertEqual(ck['s0_dist_ties'], 1)
        # H_cv ties: stationary objects, m = distance; slots 3 and 4 tie at 3 but o* is the maximum (slot 14);
        # candidates 'a' and 'b' tie at 20, 'c' is the minimum (10); 'd' is not scoreable
        hv = PF.hcv_window(w['s0_obj_trajs'], w['s0_obj_trajs_mask'], w['cand_obj_trajs'], w['cand_obj_trajs_mask'])
        self.assertEqual((hv['o_star'], hv['i_star'], hv['n_scoreable_o'], hv['n_scoreable_i']), (14, 2, 14, 3))
        self.assertAlmostEqual(hv['s_w'], 14 - 10, places=9)
        far = [obj({k: (30.0, 0.0) for k in ALL})] * 14           # all S0 objects tie at m = 30 -> slot 1
        hv2 = PF.hcv_window(np.stack([EGO[0]] + [x[0] for x in far]), np.stack([EGO[1]] + [x[1] for x in far]),
                            w['cand_obj_trajs'][:2], w['cand_obj_trajs_mask'][:2])
        self.assertEqual((hv2['o_star'], hv2['i_star']), (1, 0))  # candidate tie at 20 -> ledger order

    def test_window_Lw1_and_hcv_closed_form(self):
        cand = obj({19: (21.0, 0.0), 20: (20.0, 0.0)})          # closing at 10 m/s along -x: meets the ego at t = 2 s
        w = window([EGO] + S0_STATIC, [cand], ['z'])
        f = PF.window_features(w, 'A')
        self.assertEqual(f['x_oi'].shape, (14, 120))
        self.assertEqual(f['x_o'].shape, (14, 46))
        self.assertEqual(f['r_i'].tolist(), [15])
        o = 3
        row = f['x_oi'][o - 1]
        self.assertVec(row[0:5], [3 / 14, 15 / 15, (15 - 3) / 15, 0.15, 0.01])
        h_o = [3, 0, 0, 0, 3, 3, 3, 1, 0, 0, 0, 0, 0, 1, 1, 2.0]      # parked at (3, 0) for 21 frames
        h_i = [20, 0, -10, 0, 20, 20, 20.5, 1, 0, 0, 10, 10, 0, 1, 2 / 21, 0.1]
        self.assertVec(row[5:21], h_o)
        self.assertVec(row[21:37], h_i)
        self.assertVec(row[37:53], np.subtract(h_i, h_o))
        self.assertVec(row[53:69], np.abs(np.subtract(h_i, h_o)))
        ctx = [7.5, 0, 0, 0, 7.5, 7.5, 7.5, 1, 0, 0, 0, 0, 0, 1, 1, 2.0, 0, 0, 1]   # means over slots 1..14; ego at rest
        self.assertVec(row[69:88], ctx)
        self.assertVec(row[88:96], [3, 0, 0, 0, 0, 1, 0, 0])
        self.assertVec(row[96:104], [20, 0, -10, 0, 0, 1, 0, 0])
        self.assertVec(f['x_o'][o - 1], [3 / 14, 0.15, 0.01] + h_o + ctx + [3, 0, 0, 0, 0, 1, 0, 0])
        ck = PF.mechanical_checks(w, f)
        self.assertTrue(all(ck[k] for k in ('finite', 'x_o_identical', 's0_dist_nondecreasing', 'r_i_permutation')))
        hv = PF.hcv_window(w['s0_obj_trajs'], w['s0_obj_trajs_mask'], w['cand_obj_trajs'], w['cand_obj_trajs_mask'])
        self.assertEqual((hv['o_star'], hv['i_star']), (14, 0))
        self.assertAlmostEqual(hv['m_i'][0], 0.0, places=9)      # r = (20, 0), u = (-10, 0): t* = 2 s
        self.assertAlmostEqual(hv['s_w'], 14.0, places=9)
        ego = EGO[0]
        self.assertAlmostEqual(PF.hcv_m(obj({19: (41.0, 0.0), 20: (40.0, 0.0)})[0], ego), 10.0, places=9)  # t* = 4 -> 3
        self.assertAlmostEqual(PF.hcv_m(obj({19: (3.0, 4.0), 20: (3.0, 4.0)})[0], ego), 5.0, places=9)    # u = 0 -> t = 0
        self.assertAlmostEqual(PF.hcv_m(obj({19: (-9.0, 5.0), 20: (-10.0, 5.0)})[0], ego), math.hypot(-10, 5), places=9)  # receding

    def test_fold_rule(self):
        rows = [{'vehicle_day': d, 'city': c, 'recording_id': d + '_r'} for d, c in
                [('d1', 'X'), ('d2', 'X'), ('d3', 'X'), ('d4', 'X'), ('d5', 'X'), ('d6', 'X'), ('e1', 'Y'), ('e2', 'Y')]]
        got = {r['vehicle_day']: r['fold'] for r in PF.fold_table(rows)}
        for city, days in (('X', ['d1', 'd2', 'd3', 'd4', 'd5', 'd6']), ('Y', ['e1', 'e2'])):
            ranked = sorted(days, key=lambda d: hashlib.sha256(('selector-fold-v1|' + d).encode()).hexdigest())
            for pos, d in enumerate(ranked):
                self.assertEqual(got[d], pos % 5)


if __name__ == '__main__':
    unittest.main(verbosity=2)
