"""CL449 stand-in evidence for the fit entry (spec v0.2 section 8, rows 1-4 and the fit-entry part of row 5).
No real label is read anywhere in this file; real dev paths appear only in the label-free fold-count test.

Run:  python -B -m unittest -v tests.test_cl449       (from the code root)
"""
import copy
import hashlib
import json
import math
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import pipeline_local as PL  # noqa: E402  (sets sys.path for the frozen code)
import standin_data as SD  # noqa: E402

import numpy as np  # noqa: E402

from cl162 import core as PC  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl245_core as Z  # noqa: E402
import cl259_core as K9  # noqa: E402
from cl449 import codefiles, fitcore, inputs, pdiff, receipt, seal, wire  # noqa: E402

RT_CPU = {'threads': 2, 'device': 'cpu', 'device_name': 'cpu', 'cuda_visible_devices': '',
          'cublas_workspace_config': ':4096:8', 'torch': '', 'cuda': '', 'numpy': ''}
_TMP = tempfile.mkdtemp(prefix='cl449_test_')
_INFO = {}


def info(seed=3):
    if seed not in _INFO:
        _INFO[seed] = SD.make(os.path.join(_TMP, 'd%d' % seed), seed=seed)
    return _INFO[seed]


def bind(seed=3, system=20261006, **kw):
    _, table = codefiles.manifest(ROOT)
    return SD.binding(info(seed), system, table, RT_CPU, **kw)


class FakeDev:
    """Minimal dev structure for PC.agg3 hand checks: days -> recordings -> windows."""

    def __init__(self, layout):
        self.rec_members, self.day_recs = [], []
        day, rec = [], []
        e = 0
        for d, recs in enumerate(layout):
            self.day_recs.append([])
            for nw in recs:
                r = len(self.rec_members)
                self.day_recs[d].append(r)
                self.rec_members.append(list(range(e, e + nw)))
                day += [d] * nw; rec += [r] * nw
                e += nw
        self.n = e
        self.day = np.array(day); self.rec = np.array(rec)


# ================================================================================================ row 1: population, weighting
class Population(unittest.TestCase):
    def test_fold_rule_counts_and_refusal(self):
        inf = info()
        lf = PL.label_free(bind(), 20261006)
        self.assertEqual([list(x) for x in lf.fold_counts], inf['counts'])
        bad = os.path.join(_TMP, 'folds_bad.csv')
        rows = open(os.path.join(inf['out'], 'folds.csv'), encoding='utf-8').read().splitlines()
        f = rows[1].split(','); f[3] = str((int(f[3]) + 1) % 5); rows[1] = ','.join(f)
        open(bad, 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
        with self.assertRaises(inputs.InputRefused):
            inputs.check_folds(bad, lf.dev)

    def test_recording_cannot_straddle_days(self):
        inf = info()
        d2 = os.path.join(_TMP, 'straddle'); shutil.rmtree(d2, ignore_errors=True)
        shutil.copytree(inf['features'], d2)
        p = os.path.join(d2, 'eval_windows.csv')
        lines = open(p, encoding='utf-8').read().splitlines()
        a = lines[1].split(','); b = [l for l in lines[2:] if l.split(',')[1] != a[1]][0].split(',')
        a[2] = b[2]                     # recording of another day
        lines[1] = ','.join(a)
        open(p, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
        with self.assertRaises(RuntimeError):
            PC.Dev(d2, verify=False, load_x=False)

    def test_real_registered_fold_counts(self):
        """Label-free: the bound dev evaluation table and folds.csv on 241 give the registered P:51 counts."""
        fd = '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features'
        fc = '/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/folds.csv'
        if not os.path.isdir(fd):
            self.skipTest('real feature table not on this host')
        dev = PC.Dev(fd, verify=False, load_x=False)
        inputs.check_folds(fc, dev)
        c = inputs.fold_counts(dev)
        self.assertEqual([x[0] for x in c], [10, 9, 9, 7, 5])
        self.assertEqual([x[1] for x in c], [47, 34, 27, 23, 15])
        self.assertEqual([x[2] for x in c], [940, 680, 540, 455, 300])
        self.assertEqual([x[3] for x in c], [685, 592, 475, 441, 262])

    def test_agg3_and_pdiff_shares_by_hand(self):
        # day 0: recordings of 1 and 3 windows; day 1: one recording of 2 windows; window 3 is a nonreplaceable zero
        dev = FakeDev([[1, 3], [2]])
        v = np.array([4.0, 1.0, 2.0, 0.0, 5.0, 7.0])
        want = ((4.0 + (1.0 + 2.0 + 0.0) / 3.0) / 2.0 + (5.0 + 7.0) / 2.0) / 2.0
        self.assertEqual(PC.agg3(dev, v)['mean'], want)
        n_rec_day = np.array([2, 2, 2, 2, 1, 1], dtype=float); n_win_rec = np.array([1, 3, 3, 3, 2, 2], dtype=float)
        dev.win_share = 1.0 / (n_rec_day * n_win_rec)
        r_idx = np.array([0, 1, 2, 4, 5])          # window 3 not replaceable: denominators still count it
        raw = np.array([1 / 2, 1 / 6, 1 / 6, 1 / 2, 1 / 2])
        np.testing.assert_array_equal(pdiff.shares(dev, r_idx), raw / math.fsum(raw.tolist()))
        dev.win_share = np.zeros(6)
        with self.assertRaises(pdiff.FitStop):
            pdiff.shares(dev, r_idx)


# ================================================================================================ row 2: exclusions, final state
def synthetic_fd(seed=3, family='A', label_seed=1):
    b = bind(seed, family=family, label_seed=label_seed)
    lf = PL.label_free(b, 20261006)
    E, J0 = PL.labels(b, 20261006, lf)
    return lf, E, J0


class Exclusions(unittest.TestCase):
    def fitted(self, lf, E, k, j):
        fd = fitcore.FitData(PC, lf.dev, E, lf.F0, lf.YALL, lf.KIND)
        K = frozenset({k})
        fr = fd.fold[fd.r_idx]
        tr, te = np.flatnonzero(fr != k), np.flatnonzero(fr == k)
        RK = fd.residuals(K)
        out = {'cal_k': fd.cal(K), 'cal_kj': fd.cal({k, j}), 'cal_j': fd.cal({j}), 'cal_0': fd.cal(frozenset())}
        out['ridge'] = {a: fitcore.ridge(fd.F0[tr], RK[tr], a) for a in fitcore.ALPHAS}
        out['rhat'] = {a: out['ridge'][a].predict(fd.F0[te]) for a in fitcore.ALPHAS}
        out['n6'] = K9.n6_fit(RK[tr], out['cal_k'].p10['strata'][fd.r_idx[tr]])
        out['R_train'] = RK[tr]
        out['R_eval'] = RK[te]
        return out

    @staticmethod
    def same_cal(a, b):
        return (a.p10['cuts'] == b.p10['cuts'] and np.array_equal(a.elig, b.elig) and sorted(a.med10) == sorted(b.med10)
                and all(np.array_equal(a.med10[s], b.med10[s]) for s in a.med10)
                and all(np.array_equal(a.med3[s], b.med3[s]) for s in a.med3))

    def test_labels_of_excluded_folds_do_not_move_fitted_fields(self):
        lf, E, _ = synthetic_fd()
        for k, j in ((0, 1), (2, 4)):
            base = self.fitted(lf, E, k, j)
            E2 = E.copy()
            mk = lf.dev.fold == k
            E2[mk] += 0.37 + 0.11 * np.arange(30)[None, :, None] / 30.0     # identifiable change, fold k only
            ch = self.fitted(lf, E2, k, j)
            self.assertTrue(self.same_cal(base['cal_k'], ch['cal_k']))       # C[{k}]
            self.assertTrue(self.same_cal(base['cal_kj'], ch['cal_kj']))     # C[{k,j}]
            self.assertFalse(self.same_cal(base['cal_j'], ch['cal_j']))      # C[{j}] uses fold k
            self.assertFalse(self.same_cal(base['cal_0'], ch['cal_0']))      # C[empty] uses everything
            np.testing.assert_array_equal(base['R_train'], ch['R_train'])
            for a in fitcore.ALPHAS:
                for f in ('mu', 'sd', 'keep', 'ybar', 'beta'):
                    np.testing.assert_array_equal(getattr(base['ridge'][a], f), getattr(ch['ridge'][a], f))
                np.testing.assert_array_equal(base['rhat'][a], ch['rhat'][a])     # fitted field of evaluated rows
            self.assertEqual(sorted(base['n6']), sorted(ch['n6']))
            for s in base['n6']:
                np.testing.assert_array_equal(base['n6'][s][0], ch['n6'][s][0]); self.assertEqual(base['n6'][s][1], ch['n6'][s][1])
            self.assertFalse(np.array_equal(base['R_eval'], ch['R_eval']))     # realized contribution may change
            # C[{j}] does not move when only fold j changes
            E3 = E.copy(); E3[lf.dev.fold == j] *= 1.7
            self.assertTrue(self.same_cal(self.fitted(lf, E, k, j)['cal_j'], self.fitted(lf, E3, k, j)['cal_j']))

    def test_handcheck_median_cuts_axis_ridge(self):
        rng = np.random.default_rng(5)
        n = 23
        E = rng.normal(size=(n, 30, 2)); v0 = np.sort(rng.uniform(0, 12, n)); v0[3] = v0[4]
        elig = np.ones(n, dtype=bool); elig[[1, 7]] = False
        day = np.arange(n) // 3; rec = np.arange(n)
        pr = P.build_prior(E, v0, day, rec, elig, 'P10')
        x = np.sort(v0[elig]); m = len(x)
        cuts = []
        for q in range(1, 10):                                   # numpy linear (type 7) by hand
            h = (m - 1) * q / 10.0; lo = int(math.floor(h))
            cuts.append(x[lo] + (h - lo) * (x[min(lo + 1, m - 1)] - x[lo]))
        np.testing.assert_allclose(pr['cuts'], cuts, rtol=0, atol=1e-12)
        st = [sum(1 for c in pr['cuts'] if c <= v) for v in v0]  # searchsorted right: equality enters the upper layer
        np.testing.assert_array_equal(pr['strata'], st)
        self.assertEqual(int(P.stratum_p10(np.array([pr['cuts'][2]]), pr['cuts'])[0]), 3)
        self.assertEqual([int(P.stratum_p3(np.array([v]))[0]) for v in (0.4999, 0.5, 4.999, 5.0)], [0, 1, 1, 2])
        members = np.flatnonzero(elig)[:7]
        med = Q.stratum_median(E, members)
        for t in (0, 13, 29):
            for c in (0, 1):
                s = np.sort(E[members, t, c]); self.assertEqual(med[t, c], s[3])
        # N6 axis: first right singular vector of the uncentred n x 60 matrix, x-sum >= 0, mean frame norm 1; amplitude
        R = rng.normal(size=(9, 30, 2)) + 0.8 * np.linspace(0, 1, 30)[None, :, None]
        fit = K9.n6_fit(R, np.zeros(9, dtype=int))
        w, V = np.linalg.eigh(R.reshape(9, 60).T @ R.reshape(9, 60))
        v = V[:, -1].reshape(30, 2)
        if v[:, 0].sum() < 0:
            v = -v
        v = v / np.linalg.norm(v, axis=-1).mean()
        np.testing.assert_allclose(fit[0][0], v, atol=1e-9)
        self.assertEqual(fit[0][1], float(np.median(1000.0 * np.linalg.norm(R, axis=-1).mean(axis=-1))))
        # ridge: (Xs'Xs + aI) b = Xs'(Y - ybar), sd ddof 0, a zero-variance column dropped
        X = rng.normal(size=(15, 4)); X[:, 2] = 3.0; Y = rng.normal(size=(15, 60))
        rg = Q.Ridge(X, Y, 10.0)
        mu = X.mean(axis=0); sd = X.std(axis=0, ddof=0); keep = sd > 0; ssd = np.where(keep, sd, 1.0)
        Xs = (X - mu) / ssd; Xs[:, ~keep] = 0.0
        beta = np.linalg.solve(Xs.T @ Xs + 10.0 * np.eye(4), Xs.T @ (Y - Y.mean(axis=0)))
        np.testing.assert_array_equal(rg.keep, keep)
        np.testing.assert_allclose(rg.beta, beta, atol=1e-12)
        np.testing.assert_array_equal(rg.beta[2], np.zeros(60))

    def test_forced_p10_fallback_and_double_empty_stop(self):
        # Training support = folds 1-4 (windows 2..11) with speeds tied at their minimum 1.0, so the first decile cut is
        # 1.0 and P10 layer 0 (v0 < 1.0) is empty in training.  Evaluated fold-0 windows: v0 = 0.3 (P3 tier 0, also
        # empty in training -> double-empty) and v0 = 0.7 (P3 tier 1, occupied -> one P10 -> P3 fallback).
        n = 12
        E = np.arange(n * 60, dtype=float).reshape(n, 30, 2) / 100.0
        fold = np.array([0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4]); repl = np.ones(n, dtype=bool)
        v0 = np.array([0.3, 0.7, 1.0, 1.0, 1.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0])
        day = np.arange(n); rec = np.arange(n)
        c0 = fitcore.Calib({0}, E, v0, day, rec, fold, repl)
        self.assertEqual(c0.p10['cuts'][0], 1.0)
        self.assertEqual([int(c0.p10['strata'][k]) for k in (0, 1)], [0, 0])
        self.assertNotIn(0, c0.med10)
        self.assertEqual([int(c0.p3['strata'][k]) for k in (0, 1)], [0, 1])
        self.assertNotIn(0, c0.med3); self.assertIn(1, c0.med3)
        lk = fitcore.Lookups(lambda B: c0)
        a = lk.get({0}, 1); b_ = lk.get({0}, 1)
        self.assertEqual(lk.misses, 1)                        # repeated use of the same (key, window) counts once
        self.assertIs(a, b_)
        members = np.flatnonzero(c0.elig & (c0.p3['strata'] == 1))
        np.testing.assert_array_equal(a, np.median(E[members], axis=0))
        with self.assertRaises(fitcore.FitStop):
            lk.get({0}, 0)
        self.assertNotIn((frozenset({0}), 0), lk.memo)       # stopped before assignment
        self.assertEqual(lk.misses, 2)
        empty = fitcore.Calib({0, 1, 2, 3, 4}, E, v0, day, rec, fold, repl)   # no support at all
        with self.assertRaises(fitcore.FitStop):
            fitcore.Lookups(lambda B: empty).get({0, 1, 2, 3, 4}, 3)


# ================================================================================================ row 3: selection, serialization
class Selection(unittest.TestCase):
    def test_n6_gate_signed_zero_subnormal_nonfinite_missing_axis(self):
        ip = np.array([0.0, -0.0, 5e-324, np.nan, np.inf, -np.inf, 2.0, -3.0])
        has = np.array([True] * 6 + [False, True])
        V = np.ones((8, 30, 2)); mk = np.full(8, 100.0)
        sc, c = fitcore.n6_gate(ip, V, mk, has, 0.5)
        self.assertTrue(np.isnan(sc[[0, 1, 3, 4, 5, 6]]).all())       # +-0, NaN, +-inf, missing axis abstain
        self.assertEqual(sc[2], 5e-324)                                 # subnormal p kept
        self.assertEqual(sc[7], 3.0)
        np.testing.assert_array_equal(c[[0, 1, 3, 4, 5, 6]], 0.0)
        np.testing.assert_array_equal(c[7], -0.05 * np.ones((30, 2)))  # (kappa b / 1000) sign(p) V
        act0 = np.isfinite(sc) & (sc > 0.0)
        self.assertEqual(np.flatnonzero(act0).tolist(), [2, 7])        # strict: the subnormal acts at tau = 0
        self.assertFalse((np.isfinite(sc) & (sc > 3.0))[7])            # equality does not act

    def test_grid_singleton_empty_duplicates(self):
        g = PC.grid_thresholds(np.array([]))
        self.assertEqual([t for _, t in g], [math.inf] * 12)
        g = PC.grid_thresholds(np.array([2.5]))
        self.assertEqual([t for _, t in g], [math.inf] + [2.5] * 9 + [-math.inf, 0.0])
        self.assertEqual([gr for gr, _ in g], list(range(1, 13)))
        dev = FakeDev([[2], [2]])
        sc = np.array([1.0, 1.0, 1.0, np.nan]); u = np.array([2.0, -1.0, 0.5, 9.0])
        rows = Z.grid_candidates(PC, dev, sc, u, np.arange(4), np.ones(4, dtype=bool))
        taus = [r['tau'] for r in rows]
        self.assertEqual(taus[1:10], [1.0] * 9)                        # repeated thresholds keep their grid numbers
        self.assertEqual([r['grid'] for r in rows], list(range(1, 13)))
        self.assertEqual(rows[10]['tau'], -math.inf)
        self.assertEqual(rows[10]['U'], ((2.0 - 1.0) / 2 + 0.5 / 2) / 2)   # NaN score never acts, even at -inf

    def test_selection_tolerance_and_tie_orders(self):
        base = 10.0
        def r(U, p, a, rate, grid):
            return {'U': U, 'p': p, 'lam': p, 'alpha': a, 'rate': rate, 'grid': grid}
        rows = [r(base, 0.5, 10.0, 0.2, 3), r(base - 1e-6, 0.3, 0.1, 0.9, 7), r(base - 2e-6, 0.05, 1e7, 0.0, 1)]
        self.assertIs(fitcore.select(rows, 'N6'), rows[1])            # within 1e-6: smaller kappa wins
        rows = [r(base, 0.5, 10.0, 0.2, 3), r(base - 1.5e-6, 0.3, 0.1, 0.9, 7)]
        self.assertIs(fitcore.select(rows, 'N6'), rows[0])
        rows = [r(base, 0.5, 10.0, 0.2, 3), r(base, 0.5, 1e3, 0.2, 3), r(base, 0.5, 1e3, 0.1, 5), r(base, 0.5, 1e3, 0.1, 4)]
        self.assertIs(fitcore.select(rows, 'N6'), rows[3])            # larger alpha, lower rate, smaller grid
        self.assertIs(fitcore.select(rows, 'S'), rows[3])             # S: smaller lambda, larger alpha, rate, grid

    def test_s_first_best_swap_and_strict_gate(self):
        Y = np.zeros((5, 30, 2)); Y[1, :, 0] = 1.0; Y[2, :, 0] = 1.0; Y[3, :, 0] = -1.0; Y[4, :, 0] = 1.0
        kind = np.array([0, 1, 2, 2, 2]); sw = kind == 2
        pri = np.zeros((1, 30, 2)); pri[0, :, 0] = -1.0               # prior favours +x: swaps 0 and 2 tie
        sc, jj = K9.pick_dhat(Y, 0, sw, pri, (None,))[0]
        self.assertEqual(int(jj[0]), 0)                               # first maximum in ledger order
        tau = float(sc[0])
        self.assertFalse(bool((np.isfinite(sc) & (sc > tau))[0]))     # a score equal to tau does not act
        self.assertTrue(bool((np.isfinite(sc) & (sc > np.nextafter(tau, -np.inf)))[0]))

    def test_n6_1se_hand_cases(self):
        def make(day_vals):
            dev = FakeDev([[1] for _ in day_vals])
            class FD:
                pass
            fd = FD(); fd.PC = PC; fd.dev = dev; fd.n = dev.n; fd.r_idx = np.arange(dev.n); fd.keep_all = np.ones(dev.n, dtype=bool)
            sc = np.full(dev.n, 2.0); u = np.array(day_vals, dtype=float)
            U = PC.agg3(dev, u)['mean']
            ch = {'alpha': 10.0, 'p': 0.5, 'tau': 1.0, 'U': U, 'grid': 6, 'row': 5, 'rate': 1.0}
            rows = []
            for g in range(1, 13):
                rows.append(ch if g == 6 else {'alpha': 10.0, 'p': 0.5, 'tau': float(g), 'U': 0.0, 'grid': g, 'row': g - 1, 'rate': 1.0})
            return fd, {'N6': {(10.0, 0.5): (sc, u)}}, rows, ch
        fd, scores, rows, ch = make([3.0])                            # m = 1 -> undefined
        one = fitcore.n6_1se(fd, scores, rows, ch)
        self.assertEqual((one['defined'], one['m'], one['reason'], one['SE'], one['tau'], one['grid']), (False, 1, 1, None, None, None))
        fd, scores, rows, ch = make([3.0, 1.0])                       # m = 2: SE = std([3,1], ddof=1)/sqrt(2) = 1
        rows[0]['U'], rows[0]['rate'] = 1.0, 0.0                      # exactly U* - SE: kept (no tolerance)
        rows[1]['U'], rows[1]['rate'] = np.nextafter(1.0, 0.0), -1.0  # one ulp below: dropped
        one = fitcore.n6_1se(fd, scores, rows, ch)
        self.assertEqual(one['SE'], 1.0)
        self.assertEqual(one['SE'], float(np.std(np.array([3.0, 1.0]), ddof=1) / math.sqrt(2)))
        self.assertEqual((one['grid'], one['tau'], one['m']), (1, 1.0, 2))
        fd, scores, rows, ch = make([2.0, 2.0])                       # zero SD is valid: SE = 0, only U >= U*
        rows[2]['U'], rows[2]['rate'] = 2.0, 0.5
        rows[3]['U'], rows[3]['rate'] = 1.999, 0.0
        one = fitcore.n6_1se(fd, scores, rows, ch)
        self.assertEqual((one['SE'], one['grid']), (0.0, 3))
        one = fitcore.n6_1se(fd, scores, rows, ch, {'force_1se_undefined': True})
        self.assertFalse(one['defined'])

    def test_serialization_infinities_nulls_and_digest_scope(self):
        out = PL.run(bind(), 20261006)
        res, pd = out['res'], out['pd']
        # transfer of numeric thresholds incl. +-inf and repeated thresholds, distinct original indices
        r2 = copy.deepcopy(res)
        r2['rowsN'][0]['tau'] = math.inf; r2['chN'] = r2['rowsN'][0]
        r2['rowsS'][10]['tau'] = -math.inf; r2['chS'] = r2['rowsS'][10]
        r2['rowsN'][1]['tau'] = r2['rowsN'][2]['tau'] = 7.25
        r2['n6_1se'] = {'defined': False, 'm': 1, 'reason': 1, 'SE': None, 'tau': None, 'grid': None, 'row': None}
        arr = seal.handoff_arrays(r2, pd)
        data = seal.serialize(arr, {'t': 1})
        dig = seal.verify(data, arr, {'t': 1}, r2, pd)
        meta, got = seal.parse(data)
        self.assertEqual(got['n6.tau'][0], math.inf); self.assertEqual(int(got['n6.grid'][0]), 1)
        self.assertEqual(got['s.tau'][0], -math.inf); self.assertEqual(int(got['s.grid'][0]), 11)
        self.assertEqual(got['cand_n6.tau'][1], got['cand_n6.tau'][2]); self.assertEqual(list(got['cand_n6.grid'][1:3]), [2, 3])
        self.assertTrue(np.isnan(got['n6_1se.tau'][0]) and int(got['n6_1se.grid'][0]) == -1 and int(got['n6_1se.defined'][0]) == 0)
        # the digest covers the interpretation metadata and the binary
        i = 16 + data[16:].index(b'"interpretation"') + 30
        bad = data[:i] + (b'X' if data[i:i + 1] != b'X' else b'Y') + data[i + 1:]
        self.assertNotEqual(hashlib.sha256(bad).hexdigest(), dig)
        with self.assertRaises(Exception):
            seal.verify(bad, arr, {'t': 1}, r2, pd)
        bad = data[:-5] + bytes([data[-5] ^ 1]) + data[-4:]
        with self.assertRaises(seal.SealError):
            seal.verify(bad, arr, {'t': 1}, r2, pd)
        # a wrong stored threshold is caught by the comparison with the selected row
        arr_bad = dict(arr); arr_bad['n6.tau'] = np.array([1.0])
        with self.assertRaises(seal.SealError):
            seal.verify(seal.serialize(arr_bad, {'t': 1}), arr_bad, {'t': 1}, r2, pd)
        # fixed length: outcome changes do not change the file length
        self.assertEqual(len(data), len(out['data']))

    def test_two_alpha_bindings_and_inheritance(self):
        out = PL.run(bind(), 20261006)
        meta, got = seal.parse(out['data'])
        res = out['res']
        self.assertEqual(got['n6.alpha'][0], res['chN']['alpha']); self.assertEqual(got['s.alpha'][0], res['chS']['alpha'])
        for nm in ('m1', 'm2'):
            self.assertEqual(int(got[nm + '.ref_n6_grid'][0]), res['chN']['grid'])
            self.assertEqual(got[nm + '.ref_n6_tau'][0], res['chN']['tau'])
        self.assertEqual(len(res['rowsN']), 420); self.assertEqual(len(res['rowsS']), 480)
        self.assertEqual(out['digest'], hashlib.sha256(out['data']).hexdigest())


# ================================================================================================ row 4: single network
class SingleNetwork(unittest.TestCase):
    def test_rows_columns_weights_mask(self):
        lf = PL.label_free(bind(), 20261006)
        wids = [lf.dev.window_id[k] for k in lf.r_idx]
        self.assertEqual(wids, sorted(wids, key=lambda s: s.encode('utf-8')))
        self.assertEqual(lf.f0_names[:20], ['ctx_' + n for n in PL.FV.CTX_NAMES] + ['N_w_div100', 'L_w_div100'])
        X = np.ascontiguousarray(lf.F0[:, :20]).copy(); X[:, 5] = 3.25                # a constant column
        p = pdiff.shares(lf.dev, lf.r_idx)
        std = PC.Standardizer.fit(X, p)
        self.assertTrue(std.mask[5])
        np.testing.assert_array_equal(std.transform(X)[:, 5], 0.0)
        self.assertEqual(std.transform(X).dtype, np.float32)
        mean = (p[:, None] * X).sum(axis=0)
        np.testing.assert_allclose(std.mean, mean, atol=1e-12)

    def test_streams_updates_no_evaluation_and_determinism(self):
        import torch
        lf = PL.label_free(bind(), 20261006)
        X = np.ascontiguousarray(lf.F0[:, :20]); p = pdiff.shares(lf.dev, lf.r_idx)
        J = 1000.0 + 10.0 * np.arange(len(p), dtype=float)
        seed = PC.derived_seed(20261006, 5, 5)
        self.assertEqual(seed, 2026100655)
        init, ss = PC.stream_seeds(seed)
        self.assertEqual(init, int(np.random.SeedSequence([seed, 1]).generate_state(1, np.uint64)[0] % (2 ** 63)))
        expect = np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed, 2])))
        cdf = np.cumsum(p)
        draws, steps = [], []
        calls = {'eval': 0, 'step': 0}
        orig_eval, orig_step = torch.nn.Module.eval, torch.optim.AdamW.step
        def bad_eval(self_, *a, **k):
            calls['eval'] += 1
            return orig_eval(self_, *a, **k)
        def cnt_step(self_, *a, **k):
            calls['step'] += 1
            return orig_step(self_, *a, **k)
        torch.nn.Module.eval = bad_eval; torch.optim.AdamW.step = cnt_step
        try:
            pd = pdiff.fit(PC, X, J, p, 20261006, 'cpu', 2, {'pdiff_draw': lambda s, d: draws.append(d.copy()) if s <= 3 else None,
                                                            'pdiff_step': lambda s: steps.append(s)})
        finally:
            torch.nn.Module.eval = orig_eval; torch.optim.AdamW.step = orig_step
        self.assertEqual((pd['n_updates'], steps[-1], len(steps), calls['step'], calls['eval']), (3000, 3000, 3000, 3000, 0))
        for d in draws:                                     # sampling stream: PCG64(SeedSequence([seed, 2])) only
            np.testing.assert_array_equal(d, PC.weighted_draw(expect, cdf, 8192))
        net0 = PC.make_net(20, init)                        # init stream: SeedSequence([seed, 1]) only
        st0 = {k: v.detach().numpy() for k, v in net0.state_dict().items()}
        self.assertEqual(sorted(st0), sorted(pd['state']))
        pd2 = pdiff.fit(PC, X, J, p, 20261006, 'cpu', 2)
        for k in pd['state']:
            self.assertEqual(pd['state'][k].tobytes(), pd2['state'][k].tobytes())
            self.assertEqual(pd['state'][k].dtype, np.float32)


# ================================================================================================ receipt and wire
class ReceiptWire(unittest.TestCase):
    ARGS = dict(launch_id='T01', system=20261006, status='SUCCESS', code_manifest_sha256='a' * 64, binding_sha256='b' * 64,
                input_sha256=('c' * 64,) * 6, h5_sha256=None, fold_counts=((1, 2, 3, 4),) * 5, fallbacks=0,
                nonfinite_flag=0, n6_1se_m=40, handoff_sha256='d' * 64, receipt_utc=0)

    def test_fixed_encoding(self):
        txt = receipt.build(**self.ARGS)
        self.assertEqual(json.loads(txt)['status'], 'SUCCESS')
        self.assertTrue(txt.endswith(b'}\n'))
        self.assertEqual(list(json.loads(txt)), ['schema', 'entry_version', 'launch_id', 'system', 'status', 'exit_status',
                                                 'code_manifest_sha256', 'binding_sha256', 'input_sha256', 'h5_sha256',
                                                 'fold_counts_days_recordings_windows_replaceable', 'p10_to_p3_fallbacks',
                                                 'nonfinite_flag', 'n6_1se_m', 'handoff_sha256', 'receipt_utc'])

    def test_type_and_state_checks(self):
        for k, v in (('fallbacks', 1.0), ('fallbacks', True), ('n6_1se_m', '40'), ('handoff_sha256', 'D' * 64),
                     ('launch_id', 'a b'), ('status', 'OK'), ('fold_counts', [[1, 2, 3, 4]] * 5), ('nonfinite_flag', 2)):
            a = dict(self.ARGS); a[k] = v
            with self.assertRaises(receipt.ReceiptTypeError):
                receipt.build(**a)
        a = dict(self.ARGS, status='FAILED')                # failure: measured fields must be null
        with self.assertRaises(receipt.ReceiptTypeError):
            receipt.build(**a)
        a = dict(self.ARGS, status='FAILED', fold_counts=None, fallbacks=None, n6_1se_m=None, handoff_sha256=None,
                 nonfinite_flag=None)
        self.assertIn(b'"status":"FAILED","exit_status":3', receipt.build(**a))
        a['nonfinite_flag'] = 0
        with self.assertRaises(receipt.ReceiptTypeError):
            receipt.build(**a)

    def test_wire_roundtrip_and_rejection(self):
        d = wire.pack(0, 20261006, ((1, 2, 3, 4),) * 5, 7, 0, 40, 'e' * 64)
        u = wire.unpack(d, 20261006)
        self.assertEqual((u['status'], u['fallbacks'], u['m'], u['handoff']), ('SUCCESS', 7, 40, 'e' * 64))
        self.assertIsNone(wire.unpack(d, 20261007))
        self.assertIsNone(wire.unpack(d[:-1], 20261006))
        self.assertIsNone(wire.unpack(d + b'x', 20261006))
        self.assertIsNone(wire.unpack(wire.pack(3, 20261006, nonfinite=0), 20261006))
        self.assertEqual(wire.unpack(wire.pack(3, 20261006, nonfinite=1), 20261006)['nonfinite'], 1)
        self.assertIsNone(wire.unpack(wire.pack(3, 20261006, ((1, 2, 3, 4),) * 5), 20261006))


# ================================================================================================ determinism (in process)
class Determinism(unittest.TestCase):
    def test_same_inputs_same_digest(self):
        a = PL.run(bind(), 20261006)
        b = PL.run(bind(), 20261006)
        self.assertEqual(a['digest'], b['digest'])
        c = PL.run(bind(label_seed=2), 20261006)
        self.assertNotEqual(a['digest'], c['digest'])


if __name__ == '__main__':
    unittest.main()
