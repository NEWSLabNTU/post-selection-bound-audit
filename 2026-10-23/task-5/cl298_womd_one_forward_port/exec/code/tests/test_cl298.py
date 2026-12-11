"""CL298 closed-set checks (SPEC_CL298_v0_2.md section 7; no truth, synthetic inputs only).

  7.1  CL259 step / limit / basis-projection / zero-field / layer-axis examples (test_cl259.py, N1-N6 only); S_donor with
       the donor forced to the window itself through the whole extended core = S(F0) (scores, first winners, realised
       increments, switches, totals); M1 / M2 against the original CL290 outer block (verbatim transcription below).
  7.2  N6-1se hand calculation of addendum 04 draft v0.5 section 6 and the conditional identity (补充说明 04 未冻结).
  7.4  ten-scenario aggregation (stand_in.check_aggregation) - run here when the CL279 adapters import on this host.
  7.5  C-eval double-empty layer: analysis_core.correction_tables(strict=True) must raise its ValueError.
Also: pooled (fork) pass 2 = sequential pass 2 bit for bit; two runs bit for bit; label-free signatures of the scoring call.
"""
import inspect
import math
import os
import sys
import unittest
from types import SimpleNamespace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
for p in os.environ.get('CL298_EXTRA_PATH', '').split(os.pathsep):
    if p:
        sys.path.insert(0, p)
import analysis_core as AC  # noqa: E402
import cl240_core as C  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl245_core as Z  # noqa: E402
import cl248_core as W  # noqa: E402
import cl259_core as K9  # noqa: E402
import cl298_core as X8  # noqa: E402
import test_cl259 as T259  # noqa: E402
from cl162 import core as PC  # noqa: E402

UNFROZEN = X8.UNFROZEN


def mean_agg(dev, values, keep=None):
    values = np.asarray(values, dtype=np.float64)
    return {'mean': float((values if keep is None else values[keep]).mean())}


def synth(n=160, seed=11, L_max=3):
    """Synthetic dev, ledger actions, features and error (no file, no truth)."""
    rng = np.random.default_rng(seed)
    day = np.repeat(np.arange(40), n // 40)
    rec = np.arange(n) // 2
    fold = day % 5
    v0 = np.round(rng.uniform(0, 15, size=n), 3)
    v0[:6] = 0.2
    L = rng.integers(0, L_max + 1, size=n)
    L[:4] = 0
    repl = L >= 1
    dev = SimpleNamespace(n=n, window_id=['w%04d' % k for k in range(n)], fold=fold, day=day, rec=rec, v0=v0, L=L,
                          repl=repl)
    t = np.arange(1, 31)[:, None] / 10.0
    F = rng.normal(size=(n, 36))
    F[:, 20] = 1.0                                                  # a constant column (zeroed by Ridge)
    # error with a feature-predictable part (so that the ridge prior carries information) plus noise
    E = t[None] * np.stack([0.6 * F[:, 0], 0.4 * F[:, 1]], axis=1)[:, None, :] + 0.05 * rng.normal(size=(n, 30, 2))
    Y0 = np.empty((n, 30, 2)); acts = {}
    for k in range(n):
        Lk = int(L[k])
        n_act = 1 + 14 + 14 * Lk
        Y = (t * np.array([2.0 + 0.05 * v0[k], 0.1]) + 0.3 * rng.normal(size=(n_act, 30, 2))).astype(np.float32).astype(np.float64)
        if Lk:
            Y[15 + int(rng.integers(0, 14 * Lk))] = (Y[0] - 0.9 * E[k]).astype(np.float32).astype(np.float64)
        kind = np.array([C.A_S0] + [C.A_DEL] * 14 + [C.A_REP] * (14 * Lk))
        M6 = T259.modes(rng); k0 = int(rng.integers(0, 6)); M6[k0] = Y[0]
        Y0[k] = Y[0]
        if repl[k]:
            acts[k] = {'Y': Y, 'kind': kind, 'M6': M6, 'k0': k0}
    X = np.full((n, 36), np.nan)
    X[repl] = F[repl]
    donor = K9.first_donor(K9.P.stratum_p3(v0), day, v0, dev.window_id, repl)
    return dev, X, Y0, E, acts, donor


PCT = SimpleNamespace(grid_thresholds=PC.grid_thresholds, SEL_TOL_MM=PC.SEL_TOL_MM)


def keep_fold(dev):
    return lambda a: ~np.isin(dev.fold, [a])


def run_core(dev, X, Y0, E, acts, donor, workers=1, debug=None, units=X8.scenario_units):
    return X8.score_ext(dev, X, Y0, E, acts, donor, PCT, mean_agg, keep_fold(dev), strict_tables=False,
                        external=None, n6_1se_units=units, workers=workers, chunk=16, log=lambda m: None, _debug=debug)


class T(unittest.TestCase):
    # ---------------------------------------------------------------- 7.1 CL259 examples (N1-N6)
    def test_cl259_examples(self):
        names = ['test_N134_step', 'test_N2', 'test_N3_exact', 'test_N4_exact_and_degenerate', 'test_N5', 'test_N6']
        suite = unittest.TestSuite([T259.T(nm) for nm in names])
        r = unittest.TextTestRunner(stream=open(os.devnull, 'w')).run(suite)
        self.assertTrue(r.wasSuccessful() and r.testsRun == 6, (r.failures, r.errors))

    # ---------------------------------------------------------------- 7.1 S_donor with donor = self = S(F0)
    def test_donor_self_equals_S(self):
        dev, X, Y0, E, acts, donor = synth()
        r_idx = np.flatnonzero(dev.repl)
        self_donor = np.full(dev.n, -1, dtype=np.int64); self_donor[r_idx] = r_idx
        res = run_core(dev, X, Y0, E, acts, self_donor)
        self.assertTrue(np.array_equal(res.totals['Sdonor|F0'], res.totals['S|F0']))
        self.assertTrue(np.array_equal(res.acted['Sdonor|F0'], res.acted['S|F0']))
        self.assertTrue(np.array_equal(res.increments['Sdonor|F0'], res.increments['S|F0']))
        self.assertTrue(np.array_equal(res.donor_choice, res.s_choice))
        for x, y in zip(res.per_fold['Sdonor|F0'], res.per_fold['S|F0']):
            self.assertEqual(x, y)
        self.assertTrue(res.acted['S|F0'].any())
        # scoring call and realisation call on one window: donor = self gives the same score, index and gain
        k = int(r_idx[0]); A = acts[k]
        pri = 0.3 * np.random.default_rng(3).normal(size=(40, 30, 2))
        sw = A['kind'] == C.A_REP
        s1, j1 = X8.score_menu(A['Y'], 0, sw, pri, 16)
        s2, j2 = X8.score_menu(A['Y'], 0, sw, pri, 64)
        self.assertTrue(np.array_equal(s1, s2) and np.array_equal(j1, j2))
        # same as the CL253 single-prior path (dhat then best_first on the swap rows)
        for p_ in range(5):
            jj, vv = K9.P.best_first(K9.P.dhat(A['Y'], 0, pri[p_][None])[0][sw])
            self.assertEqual((int(j1[p_]), float(s1[p_])), (jj, vv))

    # ---------------------------------------------------------------- pooled = sequential, two runs identical
    def test_pool_and_rerun_identical(self):
        dev, X, Y0, E, acts, donor = synth(seed=12)
        a = run_core(dev, X, Y0, E, acts, donor, workers=1)
        b = run_core(dev, X, Y0, E, acts, donor, workers=3)
        c = run_core(dev, X, Y0, E, acts, donor, workers=1)
        for r in (b, c):
            for nm in a.totals:
                self.assertEqual(a.totals[nm].tobytes(), r.totals[nm].tobytes(), nm)
            for nm in a.acted:
                self.assertTrue(np.array_equal(a.acted[nm], r.acted[nm]), nm)
            self.assertEqual(a.per_fold, r.per_fold)
        # gated arms: zero increment where they do not act; nothing acts outside the replaceable set; totals = G_c there
        for nm in X8.GATED:
            self.assertFalse(np.any(a.increments[nm][~a.acted[nm]] != 0), nm)
        for nm in a.acted:
            self.assertFalse(np.any(a.acted[nm] & ~dev.repl), nm)
            self.assertTrue(np.array_equal(a.totals[nm][~dev.repl], a.baseline[~dev.repl]), nm)
        self.assertTrue(all(x['chosen']['flag'] == UNFROZEN for x in a.per_fold['N6-1se']))

    # ---------------------------------------------------------------- 7.1 M1 / M2 = original CL290 outer block
    def test_M1_M2_original_block(self):
        dev, X, Y0, E, acts, donor = synth(seed=13)
        dbg = {}
        res = run_core(dev, X, Y0, E, acts, donor, debug=dbg)
        n, fold, repl = dev.n, dev.fold, dev.repl
        BASEB = {('F0', al): v for al, v in dbg['BASEB'].items()}
        N6sel = {a: dbg['n6'][a]['ch'] for a in range(5)}
        act6, c6_out, Rout, pos_r = dbg['act6'], dbg['c6_out'], dbg['Rout'], dbg['pos_r']

        def fields(arm, fs, a, alpha):
            return dbg['fields'](arm, a, alpha)
        folds_run = range(5)
        # ---- verbatim cl290_run.py:778-803
        incM1 = np.zeros(n); actM1 = np.zeros(n, dtype=bool)
        incM2 = np.zeros(n); actM2 = np.zeros(n, dtype=bool); n_m1_g0 = 0; n_m2_nodonor = 0
        for a in folds_run:
            ch = N6sel[a]
            te = np.flatnonzero((fold == a) & repl)
            pte = pos_r[te]
            F = fields('N6', 'F0', a, ch['alpha'])
            rh = BASEB[('F0', ch['alpha'])][a][te]
            on6 = act6[te]
            g_ = W.gate_score(rh)
            use = on6 & (g_ > 0)
            n_m1_g0 += int(np.sum(on6 & ~(g_ > 0)))
            cM1 = np.where(use[:, None, None], (ch['p'] * (F['mk'][pte] / np.where(use, g_, 1.0)))[:, None, None] * rh, c6_out[te])
            cM1 = np.where(on6[:, None, None], cM1, 0.0)
            incM1[te] = np.where(on6, Q.corr_gain(Rout[te], cM1), 0.0); actM1[te] = on6
            dte = donor[te]
            hasd = dte >= 0
            n_m2_nodonor += int(np.sum(~hasd))
            rhd = np.zeros((len(te), 30, 2))
            rhd[hasd] = BASEB[('F0', ch['alpha'])][a][dte[hasd]]
            ip2 = K9.n6_inner(rhd, F['V'][pte])
            c2, aip2, ok2 = K9.n6_corr(ip2, F['V'][pte], F['mk'][pte], F['has'][pte] & hasd, ch['p'])
            gi2, ga2 = W.gated(Q.corr_gain(Rout[te], c2), K9.gate_nan(aip2, ok2), ch['tau'])
            incM2[te], actM2[te] = gi2, ga2
        # ---- end of the transcription
        self.assertEqual(res.totals['M1'].tobytes(), (res.baseline + incM1).tobytes())
        self.assertEqual(res.totals['M2'].tobytes(), (res.baseline + incM2).tobytes())
        self.assertTrue(np.array_equal(res.acted['M1'], actM1) and np.array_equal(res.acted['M2'], actM2))
        self.assertTrue(np.array_equal(res.acted['M1'], res.acted['N6|F0']))
        self.assertTrue(res.acted['M2'].any() and res.acted['M1'].any())

    # ---------------------------------------------------------------- 7.2 N6-1se hand calculation (补充说明 04 未冻结)
    def test_N6_1se_hand(self):
        dev = SimpleNamespace(n=4, day=np.arange(4), rec=np.arange(4))
        api = SimpleNamespace(grid_thresholds=PC.grid_thresholds, agg3=mean_agg)
        tr = np.arange(4); keep = np.ones(4, dtype=bool)
        sc = np.array([1.0, 2.0, 3.0, 4.0]); u = np.array([0.0, 0.0, 0.0, 4.0])
        rows = []
        for cd in Z.grid_candidates(api, dev, sc, u, tr, keep):
            cd.update(alpha=10.0, p=0.5)
            rows.append(cd)
        self.assertEqual(len(rows), 12)
        ch = K9.select_step(rows, PC.SEL_TOL_MM)                   # N6 on this single (alpha, kappa)
        self.assertEqual(ch['grid'], 2)
        self.assertAlmostEqual(ch['tau'], 3.97, places=12)
        self.assertEqual((ch['U'], ch['rate']), (1.0, 0.25))
        gi, ga = W.gated(u, sc, ch['tau'])
        z = np.zeros(4); z[tr] = gi
        self.assertTrue(np.array_equal(z, [0.0, 0.0, 0.0, 4.0]))
        for units in (X8.scenario_units, X8.day_units):
            zu = units(dev, z, keep)
            se = float(np.std(zu, ddof=1) / math.sqrt(len(zu)))
            self.assertEqual((len(zu), se), (4, 1.0))
            c1 = X8.select_1se(rows, ch['U'], se)                     # bound U* - SE = 0
            self.assertEqual((c1['grid'], c1['tau'], c1['U'], c1['rate']), (1, math.inf, 0.0, 0.0))
            c0 = X8.select_1se(rows, ch['U'], 0.0)                    # SE set to 0 only in this synthetic check
            self.assertIs(c0, ch)
            self.assertEqual((c0['grid'], c0['tau']), (2, ch['tau']))

    def test_N6_1se_conditional_identity(self):
        rng = np.random.default_rng(21)
        api = SimpleNamespace(grid_thresholds=PC.grid_thresholds, agg3=mean_agg)
        for _ in range(300):
            m = int(rng.integers(1, 40))
            dev = SimpleNamespace(n=m)
            sc = np.round(rng.uniform(0, 5, size=m), int(rng.integers(0, 3)))
            sc[rng.random(m) < 0.1] = np.nan
            u = np.round(rng.normal(size=m), int(rng.integers(0, 3)))
            rows = [dict(cd, alpha=1.0, p=0.1) for cd in Z.grid_candidates(api, dev, sc, u, np.arange(m), np.ones(m, dtype=bool))]
            ch = K9.select_step(rows, PC.SEL_TOL_MM)
            self.assertIs(X8.select_1se(rows, ch['U'], 0.0), ch)

    def test_day_units(self):
        dev = SimpleNamespace(n=7, day=np.array([0, 0, 0, 1, 1, 2, 2]), rec=np.array([0, 0, 1, 2, 2, 3, 4]))
        z = np.array([1.0, 3.0, 5.0, 0.0, 0.0, 2.0, 4.0]); keep = np.array([True] * 5 + [False, True])
        self.assertTrue(np.array_equal(X8.day_units(dev, z, keep), [(2.0 + 5.0) / 2, 0.0, 4.0]))

    def test_N6_1se_D_lt_2_stops(self):
        dev, X, Y0, E, acts, donor = synth(seed=14)
        with self.assertRaises(X8.N6SEStop):
            run_core(dev, X, Y0, E, acts, donor, units=lambda d, z, k: np.asarray(z)[np.flatnonzero(k)[:1]])

    # ---------------------------------------------------------------- 7.5 C-eval double-empty layer, strict path
    def test_strict_double_empty(self):
        dev = SimpleNamespace(n=2, v0=np.array([1.0, 0.0]), day=np.array([0, 1]), rec=np.array([0, 1]),
                              fold=np.array([1, 0]), repl=np.array([True, False]))
        err = np.zeros((2, 30, 2))
        K = frozenset({0})
        elig = {K: dev.repl & ~np.isin(dev.fold, [0])}
        self.assertTrue(np.array_equal(elig[K], [True, False]))
        cuts = K9.P.decile_cuts(dev.v0[elig[K]])
        self.assertTrue(np.all(cuts == 1.0))
        self.assertEqual(list(K9.P.stratum_p10(dev.v0, cuts)), [9, 0])
        self.assertEqual(list(K9.P.stratum_p3(dev.v0)), [1, 0])
        with self.assertRaises(ValueError) as cm:
            AC.correction_tables(dev, err, [K], elig, True)
        self.assertEqual(str(cm.exception), 'C-eval NaN for exclusion [0], affected windows 1')
        # the non-strict path returns a table with the target window non-finite (no zero fill, no skip)
        t = AC.correction_tables(dev, err, [K], elig, False)[K]
        self.assertTrue(np.isfinite(t[0]).all() and not np.isfinite(t[1]).any())

    # ---------------------------------------------------------------- 7.4 ten-scenario aggregation
    def test_ten_scenarios(self):
        try:
            import stand_in as SI
        except ImportError as e:                                    # the CL279 adapters need cl131 / cl162 on the path
            self.skipTest('stand_in not importable here: %s' % e)
        SI.check_aggregation()

    # ---------------------------------------------------------------- label-free signatures
    def test_label_free_signatures(self):
        banned = {'y', 'gt', 'truth', 'e', 'E', 'r', 'R', 'res', 'res5', 'Rout', 'label', 'labels', 'lab', 'u'}
        self.assertFalse(set(inspect.signature(X8.score_menu).parameters) & banned)
        self.assertEqual(list(inspect.signature(X8.score_menu).parameters), ['Y', 's0', 'sw', 'pri', 'chunk'])
        self.assertEqual(list(inspect.signature(X8.realize_menu).parameters), ['Y', 's0', 'sw', 'res5', 'a_p', 'j'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
