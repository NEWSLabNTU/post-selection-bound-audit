"""CL162 unit tests T1, T2, T3, T7 (hand-computed expectations) and fixture-level T4 / T6.

Run from the code directory:  python -B -m unittest -v tests.test_cl162
Environment: CL162_INPUTS = directory holding stat_inference.py, development_v2_matched_recordings.csv and the
cl131 tool package (cl131/) plus cl100 ego_scorer.py / reference_predictors.py (scorer/).
"""
import csv
import filecmp
import json
import math
import os
import shutil
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from cl162 import core as C          # noqa: E402
from cl162 import features_v1 as FV  # noqa: E402
from cl162 import labels as LB       # noqa: E402
from cl162 import report as RP       # noqa: E402

INPUTS = os.environ.get('CL162_INPUTS', os.path.join(os.path.dirname(HERE), 'inputs'))
CITIES = ['boston', 'las_vegas', 'pittsburgh', 'singapore', '未认证']


# ------------------------------------------------------------------------------------------------ fixture
def make_fixture(root, seed=7, n_days=20, recs=2, wins=3):
    rng = np.random.Generator(np.random.PCG64(seed))
    feat = os.path.join(root, 'features')
    os.makedirs(feat)
    ev = []
    for d in range(n_days):
        for r in range(recs):
            for t in range(wins):
                ev.append({'window_id': 'D%02d_r%d|%d|ego' % (d, r, 1000 + t), 'vehicle_day': 'D%02d' % d,
                           'recording_id': 'D%02d_r%d' % (d, r), 'city_stratum': CITIES[d % 5], 'fold': d % 5})
    ev.sort(key=lambda x: x['window_id'].encode())
    Ls = rng.integers(0, 5, len(ev))
    Ls[0] = 0
    Ls[1] = 1
    xr, xo, idx, mo, mi, wrows = [], [], [], [], [], []
    off = coff = widx = 0
    for e, r in enumerate(ev):
        L = int(Ls[e])
        r.update(N_w=14 + L if L else 12, L_w=L, replaceable=int(L > 0), widx=-1,
                 ego_speed_t0_mps=float(rng.uniform(0, 12)))
        if L == 0:
            continue
        r['widx'] = widx
        X = rng.normal(size=(14 * L, 111))
        X[:, 7] = 1.0                                   # a constant column: masked by the standardization
        o_part = rng.normal(size=(14, 111))
        for o in range(14):
            X[o * L:(o + 1) * L, FV.X_O_POS] = o_part[o, FV.X_O_POS]
        xr.append(X)
        xo.append(o_part[:, FV.X_O_POS])
        oo = np.repeat(np.arange(1, 15), L)
        ii = np.tile(np.arange(L), 14)
        idx.append(np.column_stack([np.full(14 * L, widx), oo, ii, 15 + ii]))
        m_o = rng.uniform(0, 30, 14)
        m_o[rng.random(14) < 0.2] = np.nan
        m_i = rng.uniform(0, 30, L)
        if widx == 1:
            m_i[:] = np.nan                             # an H_cv-unscoreable window
        mo.append(m_o)
        mi.append(m_i)
        wrows.append({'widx': widx, 'window_id': r['window_id'], 'vehicle_day': r['vehicle_day'],
                      'recording_id': r['recording_id'], 'N_w': r['N_w'], 'L_w': L, 'row_offset': off,
                      'n_rows': 14 * L, 'cand_offset': coff})
        off += 14 * L
        coff += L
        widx += 1
    np.save(os.path.join(feat, 'x_oi.npy'), np.concatenate(xr))
    np.save(os.path.join(feat, 'x_o.npy'), np.concatenate(xo))
    np.save(os.path.join(feat, 'index_oi.npy'), np.concatenate(idx).astype(np.int32))
    np.save(os.path.join(feat, 'hcv_m_o.npy'), np.stack(mo))
    np.save(os.path.join(feat, 'hcv_m_i.npy'), np.concatenate(mi))
    FV.wcsv(os.path.join(feat, 'eval_windows.csv'), ev, ['window_id', 'vehicle_day', 'recording_id', 'city_stratum',
                                                          'fold', 'N_w', 'L_w', 'replaceable', 'widx', 'ego_speed_t0_mps'])
    FV.wcsv(os.path.join(feat, 'windows_index.csv'), wrows, ['widx', 'window_id', 'vehicle_day', 'recording_id', 'N_w',
                                                             'L_w', 'row_offset', 'n_rows', 'cand_offset'])
    FV.write_manifest(feat)
    n_oi, n_o, n = off, 14 * widx, len(ev)
    D = rng.normal(-5, 30, (3, 3, n_oi))
    D[:, :, 0] = 60.0                                     # make some H_w > 0
    G = rng.normal(-5, 20, (3, 3, n_o))
    J = rng.uniform(500, 1500, (3, 3, n))
    S = rng.integers(0, 2, (3, n)).astype(np.int8)
    LB.write_label_table(os.path.join(root, 'labels'), {'D': D, 'Gdel': G, 'JS0': J, 'switch': S},
                         {'generator': {'kind': 'unit-test fixture', 'seed': seed}}, feat)
    return feat, os.path.join(root, 'labels')


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='cl162t_')
        cls.feat, cls.labdir = make_fixture(cls.tmp)
        cls.dev = C.Dev(cls.feat)
        cls.lab = LB.open_label_table(cls.labdir, cls.feat)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)


# ================================================================================================ T1
class T1HandComputed(Base):
    def test_hcv_closed_form(self):
        def traj(p19, p20):
            t = np.zeros((21, 39), np.float32)
            t[19, :2], t[20, :2] = p19, p20
            return t
        ego = traj((0.0, 0.0), (0.0, 0.0))
        # r = (10, 0), u = (-5, 0): t* = 2 s, m = 0
        self.assertAlmostEqual(FV.hcv_m(traj((10.5, 0), (10, 0)), ego), 0.0, places=5)
        # u = (-2, 0): t* = 5 s clipped to 3, m = 10 - 6 = 4
        self.assertAlmostEqual(FV.hcv_m(traj((10.2, 0), (10, 0)), ego), 4.0, places=4)   # float32 input
        # u = 0: m = |r| = 5
        self.assertAlmostEqual(FV.hcv_m(traj((3, 4), (3, 4)), ego), 5.0, places=6)
        # moving away (t* < 0 -> 0): m = |r| = 5
        self.assertAlmostEqual(FV.hcv_m(traj((2.9, 4), (3, 4)), ego), 5.0, places=6)

    def test_hcv_window_ties_and_unscoreable(self):
        t = np.zeros((15, 21, 39), np.float32)
        m = np.zeros((15, 21), bool)
        m[:, 19:] = True
        for s in range(1, 15):
            t[s, 19:, 0] = 20.0                        # every S0 object static at x = 20: m ties -> smallest slot
        c = np.zeros((3, 21, 39), np.float32)
        cm = np.zeros((3, 21), bool)
        cm[:, 19:] = True
        c[0, 19:, 0] = 5.0
        c[1, 19:, 0] = 5.0                              # tie with candidate 0 -> earlier in ledger order
        c[2, 19:, 0] = 9.0
        h = FV.hcv_window(t, m, c, cm)
        self.assertEqual((h['o_star'], h['i_star']), (1, 0))
        self.assertAlmostEqual(h['s_w'], 15.0, places=5)
        cm2 = cm.copy(); cm2[:, 19] = False             # no scoreable candidate -> unscoreable
        self.assertIsNone(FV.hcv_window(t, m, c, cm2)['s_w'])
        m3 = m.copy(); m3[0, 19] = False                # ego frame 19 invalid -> nothing scoreable, no error
        h3 = FV.hcv_window(t, m3, c, cm)
        self.assertIsNone(h3['s_w'])
        self.assertEqual(h3['n_scoreable_o'], 0)
        # dev level: the fixture's window widx 1 has no scoreable candidate: score NaN, row -1
        self.assertTrue(math.isnan(self.dev.hcv_s[1]) and self.dev.hcv_row[1] == -1)

    def test_r_i(self):
        c = np.zeros((4, 21, 39), np.float32)
        cm = np.ones((4, 21), bool)
        c[0, 20, :2] = (3, 4)      # id 'b' distance 5
        c[1, 20, :2] = (0, 5)      # id 'a' distance 5 -> before 'b' on the tie
        c[2, 20, :2] = (2, 0)      # id 'c' distance 2
        cm[3, 20] = False          # id 'd' anchor invalid -> after all valid ones
        r = FV.candidate_ranks(c, cm, ['b', 'a', 'c', 'd'])
        self.assertEqual(r.tolist(), [17, 16, 15, 18])
        # two anchor-invalid candidates ordered by ID bytes only (distances ignored)
        cm[0, 20] = False
        r = FV.candidate_ranks(c, cm, ['b', 'a', 'c', 'd'])
        self.assertEqual(r.tolist(), [17, 16, 15, 18])

    def test_ego_rate_and_path(self):
        t = np.zeros((21, 39), np.float32)
        mk = np.zeros(21, bool)
        mk[[16, 18, 20]] = True                           # gaps: path joined across them
        t[16, :2], t[18, :2], t[20, :2] = (0, 0), (3, 4), (3, 10)
        h = FV.h_vec(t, mk)
        self.assertAlmostEqual(h[10], 6.0 / 0.2, places=4)   # last two valid frames 18 -> 20
        self.assertAlmostEqual(h[11], 11.0 / 0.4, places=4)  # (5 + 6) / span 0.4
        one = np.zeros(21, bool); one[20] = True
        h1 = FV.h_vec(t, one)
        self.assertEqual((h1[2], h1[3], h1[10], h1[11]), (0.0, 0.0, 0.0, 0.0))
        s0m = np.zeros((15, 21), bool); s0m[:, 20] = True
        s0m[0, 20] = False
        with self.assertRaises(FV.FeatureError):
            FV.ego_precheck(s0m)

    def test_standardization(self):
        X = np.array([[1.0, 5.0], [3.0, 5.0], [5.0, 5.0]])
        p = np.array([0.5, 0.25, 0.25])
        st = C.Standardizer.fit(X, p)
        self.assertEqual(st.mean.tolist(), [2.5, 5.0])
        self.assertAlmostEqual(st.sd[0], math.sqrt(2.75), places=15)
        self.assertEqual(st.mask.tolist(), [False, True])
        z = st.transform(np.array([[100.0, 7.0], [2.5, 5.0], [-1e9, 1.0]]))
        self.assertEqual(z.dtype, np.float32)
        self.assertEqual(z.tolist(), [[10.0, 0.0], [0.0, 0.0], [-10.0, 0.0]])
        # weight sum 0 -> the fit stops (a training set with no replaceable window)
        empty_day = [d for d in range(len(self.dev.day_names))
                     if not (self.dev.repl & (self.dev.day == d)).any()]
        days = set(empty_day) if empty_day else set()
        with self.assertRaises(C.FitStopped):
            C.TrainTable(self.dev, self.lab, 0, 'G_direct', days)

    def test_quantile_grid(self):
        S = [4.0, 1.0, 3.0, 2.0]
        self.assertEqual(C.quantile7(np.sort(S), 0.75), 3.25)
        self.assertAlmostEqual(C.quantile7(np.sort(S), 0.99), 3.97, places=12)
        g = C.grid_thresholds(S)
        self.assertEqual([x[0] for x in g], list(range(1, 13)))
        self.assertEqual(g[0][1], math.inf)
        self.assertEqual(g[10][1], -math.inf)            # rho = 1.00
        self.assertEqual(g[11][1], 0.0)
        self.assertEqual(g[4][1], C.quantile7(np.sort(S), 0.90))   # rho = 0.10
        self.assertEqual(C.grid_thresholds([])[5][1], math.inf)      # empty: all abstain
        one = C.grid_thresholds([7.0])
        self.assertTrue(all(t == 7.0 for _, t in one[1:10]))
        self.assertEqual((one[10][1], one[11][1]), (-math.inf, 0.0))
        # tied scores and score == threshold: s_w > tau only
        dev = self.dev
        wins = np.sort(dev.widx[dev.repl])[:4]
        e = dev.repl_eval[wins]
        a = C.apply_threshold(dev, 'swap', np.array([2.0, 2.0, 3.0, np.nan]), dev.row_off[wins], 2.0, e)
        self.assertEqual(a.g[e].tolist(), [False, False, True, False])
        a = C.apply_threshold(dev, 'swap', np.array([2.0, 2.0, 3.0, np.nan]), dev.row_off[wins], -math.inf, e)
        self.assertEqual(a.g[e].tolist(), [True, True, True, False])   # unscoreable never acts

    def test_selection_rule(self):
        cands = [{'U': 5.0, 'rate': 0.30, 'T': 3000, 'grid': 4},          # 0.9e-6 below U_max: kept
                 {'U': 5.0000005, 'rate': 0.20, 'T': 10000, 'grid': 6},   # kept
                 {'U': 5.0000009, 'rate': 0.20, 'T': 1000, 'grid': 9},    # U_max
                 {'U': 5.0000009, 'rate': 0.20, 'T': 1000, 'grid': 7},    # U_max
                 {'U': 4.0, 'rate': 0.0, 'T': 1000, 'grid': 1},           # far below: out
                 {'U': 4.999999, 'rate': 0.10, 'T': 1000, 'grid': 3}]     # 1.9e-6 below: out
        # kept rates .30 .20 .20 .20 -> rate .20 (three) -> T 1000 (two) -> grid 7
        self.assertIs(C.select_candidate(cands), cands[3])
        self.assertIs(C.select_candidate([cands[0], cands[4]]), cands[0])
        self.assertIs(C.select_candidate([cands[4], cands[5]]), cands[5])
        hc = [{'U': 0.0, 'rate': 0.0, 'T': None, 'grid': 1}, {'U': 0.0, 'rate': 0.0, 'T': None, 'grid': 12}]
        self.assertEqual(C.select_candidate(hc)['grid'], 1)

    def test_unscoreable_counts_zero(self):
        dev = self.dev
        wins = np.sort(dev.widx[dev.repl])
        e, sc, best = C.hcv_scored(dev, wins)
        S = sc[np.isfinite(sc)]
        self.assertEqual(len(S), int(np.isfinite(dev.hcv_s).sum()))
        a = C.apply_threshold(dev, 'swap', sc, best, -math.inf, e)
        self.assertFalse(a.g[dev.repl_eval[1]])
        u = C.window_values(dev, self.lab, 0, a)
        self.assertEqual(u[dev.repl_eval[1]], 0.0)
        self.assertTrue(np.all(u[~dev.repl] == 0.0))


# ================================================================================================ T2
class T2Identities(Base):
    def test_components(self):
        dev, lab = self.dev, self.lab
        rng = np.random.Generator(np.random.PCG64(2))
        wins = np.sort(dev.widx[dev.repl])
        e = dev.repl_eval[wins]
        rows = np.array([dev.row_off[w] + rng.integers(0, dev.n_rows[w]) for w in wins])
        a = C.apply_threshold(dev, 'swap', rng.normal(size=len(wins)), rows, 0.0, e)
        for s in range(3):
            c = C.components(dev, lab, s, a)
            self.assertLessEqual(float(np.max(np.abs(c['U'] - (c['Del'] + c['F'])))), 1e-9)
            # hand check of F_excess on one acted window
            j = int(np.flatnonzero(a.g)[0])
            w = dev.widx[j]; L = dev.n_rows[w] // 14; o = a.o[j]
            rowD = lab['D'][s, 0, dev.row_off[w] + (o - 1) * L: dev.row_off[w] + o * L]
            self.assertAlmostEqual(c['F_excess'][j], lab['D'][s, 0, a.row[j]] - rowD.mean(), places=9)
        # R_swap: F_excess averaged over the uniform distribution of one row o is 0
        rep = RP.Reporter(dev, lab, 1.0, None, RP.Options())
        for w in wins:
            L = dev.n_rows[w] // 14
            for o in range(14):
                seg = lab['D'][0, 0, dev.row_off[w] + o * L: dev.row_off[w] + (o + 1) * L]
                self.assertLessEqual(abs(math.fsum((seg - C.fsum_mean(seg.tolist())).tolist())) / L, 1e-12)
        wv = rep.rswap_window(0)
        self.assertTrue(np.all(wv['F_excess'] == 0.0))
        self.assertLessEqual(float(np.max(np.abs(wv['U'] - (wv['Del'] + wv['F'])))), 1e-9)

    def test_theta(self):
        dev, lab = self.dev, self.lab
        wins = np.sort(dev.widx[dev.repl])
        e = dev.repl_eval[wins]
        slots = np.array([1 + (w % 14) for w in wins])
        a = C.apply_threshold(dev, 'del', np.ones(len(wins)), slots, 0.0, e)
        c = C.components(dev, lab, 0, a)
        G = lab['Gdel'][0, 0].reshape(-1, 14)
        for j, w in zip(e, wins):
            self.assertEqual(c['U'][j], G[w, slots[list(wins).index(w)] - 1])
            self.assertAlmostEqual(c['theta2_term'][j], c['U'][j] - G[w].mean(), places=9)
        th1 = C.agg3(dev, c['U'])['mean']
        th2 = C.agg3(dev, c['theta2_term'])['mean']
        self.assertAlmostEqual(th2, th1 - C.agg3(dev, c['Del_rand'])['mean'], places=9)
        self.assertTrue(np.all(c['F'] == 0.0))


# ================================================================================================ T3
class T3AggregationAgreesWithCl131(Base):
    def test_against_cl131(self):
        sys.path.insert(0, INPUTS)
        from cl131 import scoring as S
        ES = S.load_ego_scorer(os.path.join(INPUTS, 'scorer'))      # cl131's SHA-checked loader
        dev = self.dev
        rng = np.random.Generator(np.random.PCG64(3))
        for trial in range(5):
            v = rng.normal(0, 50, dev.n) * (rng.random(dev.n) < 0.7)
            keep = rng.random(dev.n) < (1.0 if trial == 0 else 0.6)
            ours = C.agg3(dev, v, keep)
            rows = [{'identity': dev.window_id[e], 'vehicle_id': dev.day_names[dev.day[e]],
                     'date': dev.day_names[dev.day[e]], 'recording_id': dev.rec_names[dev.rec[e]], 'x': float(v[e])}
                    for e in range(dev.n) if keep[e]]
            ref = ES.aggregate(rows, 'x')
            self.assertEqual(ours['mean'], ref['total'])
            self.assertEqual((ours['n_windows'], ours['n_recordings'], ours['n_days']),
                             (ref['n_windows'], ref['n_recordings'], ref['n_days']))
            for d, val in ours['day_values'].items():
                self.assertEqual(val, ref['days'][(dev.day_names[d], dev.day_names[d])])


# ================================================================================================ T7
class T7Bands(Base):
    def test_direct_call_and_addendum(self):
        SI = RP.load_stat_inference(os.path.join(INPUTS, 'stat_inference.py'))
        rep = RP.Reporter(self.dev, self.lab, 1.0, SI, RP.Options(replicates=2000))
        dv = {d: float(x) for d, x in enumerate([3.0, -1.0, 4.0, 1.5, -5.0, 9.0, 2.0, 6.0, -2.0, 0.5,
                                                 7.0, 1.0, -3.0, 2.5, 4.5, -0.5, 8.0, 3.5, -4.0, 1.25])}
        ours = rep.band(dv)
        rows = [{'city': self.dev.day_city[d], 'vehicle_day': self.dev.day_names[d], 'B': 1.0, 'D': y}
                for d, y in sorted(dv.items())]
        ref = SI.analyze_effect(rows, replicates=2000, seed=20261021, expected_cities=sorted(CITIES, key=str.encode))
        self.assertTrue(ref['usable'])
        self.assertEqual((ours['low'], ours['high'], ours['estimate']), (ref['ci_low'], ref['ci_high'], ref['theta_hat']))
        # B == 1: the estimate is the day-equal mean, the SE the city-stratified SE of the mean (direct formula)
        self.assertAlmostEqual(ref['theta_hat'], C.fsum_mean(dv.values()), places=12)
        n = len(dv)
        var = 0.0
        for c in set(self.dev.day_city.values()):
            ys = np.array([y for d, y in dv.items() if self.dev.day_city[d] == c])
            var += (len(ys) / n) ** 2 * float(np.var(ys, ddof=1)) / len(ys)
        self.assertAlmostEqual(ref['se'], math.sqrt(var), places=12)
        # a stratum with one effective day -> unusable (registered rule)
        dv1 = {d: y for d, y in dv.items() if not (self.dev.day_city[d] == 'boston' and d != 0)}
        self.assertFalse(rep.band(dv1)['usable'])
        # addendum 1: a system without acted windows on some day -> per-system bands only, mean point only
        per = []
        for s, drop in enumerate((None, 3, 7)):
            days = {d: y + s for d, y in dv.items() if d != drop}
            per.append({'9_x': {'value': C.fsum_mean(days.values()), '_days': days, 'band': rep.band(days)}})
        avg = rep.average(per, paired_band=False)
        self.assertNotIn('band', avg['9_x'])
        avg2 = rep.average(per)                         # even if asked, unequal day sets give no paired band
        self.assertFalse(avg2['9_x']['band']['usable'])
        same = [{'1_U': {'value': 1.0, '_days': dv, 'band': rep.band(dv)}} for _ in range(3)]
        self.assertTrue(rep.average(same)['1_U']['band']['usable'])


# ================================================================================================ label guard
class LabelGuard(Base):
    def test_refuses_without_marker(self):
        bad = os.path.join(self.tmp, 'bad')
        shutil.copytree(self.labdir, bad)
        hp = os.path.join(bad, 'HEADER.json')
        h = json.load(open(hp, encoding='utf-8'))
        h['synthetic'] = False
        json.dump(h, open(hp, 'w', encoding='utf-8'))
        with self.assertRaises(LB.LabelRefused):
            LB.open_label_table(bad, self.feat)
        h['synthetic'] = True
        h.pop('synthetic_marker')
        json.dump(h, open(hp, 'w', encoding='utf-8'))
        with self.assertRaises(LB.LabelRefused):
            LB.open_label_table(bad, self.feat)


# ================================================================================================ fixture T4 / T6
class FixturePipeline(Base):
    def run_main(self, out, extra=()):
        from cl162 import run_pipeline as RPL
        args = ['--features', self.feat, '--labels', self.labdir,
                '--matched', os.path.join(INPUTS, 'development_v2_matched_recordings.csv'),
                '--stat-inference', os.path.join(INPUTS, 'stat_inference.py'), '--out', out,
                '--timing', out + '.timing.json', '--budgets', '3,5,8', '--batch', '64', '--rank-windows', '4',
                '--rank-pairs', '16', '--band-replicates', '500', '--threads', '1'] + list(extra)
        return RPL.main(args)

    def test_T6_repeat_identical_and_T4_leakage(self):
        o1, o2, o3 = (os.path.join(self.tmp, x) for x in ('r1', 'r2', 'r3'))
        self.assertEqual(self.run_main(o1), 0)
        self.assertEqual(self.run_main(o2), 0)
        m1 = json.load(open(os.path.join(o1, 'MANIFEST.json')))
        m2 = json.load(open(os.path.join(o2, 'MANIFEST.json')))
        self.assertEqual(m1, m2)
        self.assertEqual(self.run_main(o3, ['--test-shuffle-fold', '2']), 0)
        changed_other = 0
        for p in ('H_cv', 'G_direct', 'P_del', 'G_rank', 'forced', 'H_cv_tau0'):
            for sysv in C.SYSTEMS:
                a = list(csv.DictReader(open(os.path.join(o1, 'actions', '%s_s%d.csv' % (p, sysv)), encoding='utf-8')))
                b = list(csv.DictReader(open(os.path.join(o3, 'actions', '%s_s%d.csv' % (p, sysv)), encoding='utf-8')))
                for x, y in zip(a, b):
                    if x['fold'] == '2':
                        self.assertEqual((x['act'], x['o'], x['i']), (y['act'], y['o'], y['i']), (p, sysv, x['window_id']))
                    elif (x['act'], x['o'], x['i']) != (y['act'], y['o'], y['i']):
                        changed_other += 1
        print('fixture T4: actions changed outside the shuffled fold: %d' % changed_other)


if __name__ == '__main__':
    unittest.main()
