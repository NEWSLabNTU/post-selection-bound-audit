"""CL162 FREEZE CANDIDATE: dev reporting of POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md P7 (with ADDENDUM_01) and P8.

Nominal resampling bands call the registered stat_inference.py (f102a34b..., SHA-checked at load) with B == 1
(A13 point 5): analyze_effect() on one row per vehicle-day {city, vehicle_day, B: 1.0, D: day value}.
"""
import hashlib
import importlib.util
import math
import os

import numpy as np

from ..core import (K, METRICS, SYSTEMS, agg3, components, fsum_mean, quantile7, window_values)

STAT_INFERENCE_SHA256 = 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'
MATCHED_SHA256 = 'fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d'
from .l_contract import CUTS

def strata(cuts):
    a,b=cuts
    return (('L=0',0,0),(f'L=1-{a}',1,a),(f'L={a+1}-{b}',a+1,b),(f'L>={b+1}',b+1,float('inf')))

L_STRATA = strata(CUTS)
V_STRATA = (('v0<0.5', -math.inf, 0.5), ('0.5<=v0<5', 0.5, 5.0), ('v0>=5', 5.0, math.inf))
QUANTILES = (0.01, 0.05, 0.10, 0.50, 0.90)
CONC_Q = (0.01, 0.05, 0.10)
P8_GRID = ('1', '5', '10', '5%', '10%', '25%')


class Options:
    """Switches for readings the registration leaves open (REPORT_CL162 section 'ambiguities').
    band_scope: 'listed' (default) bands only the quantities P7 enumerates; 'all_day_means' also bands the
      action-rate indicator mean and the item-5 indicator means.
    band_strata: 'dev' (default) passes the five dev strata as expected_cities, so a conditional mean whose kept days
      miss a stratum is unusable under the registered code; 'present' passes only the strata present."""

    def __init__(self, band_scope='listed', band_strata='dev', replicates=10000, seed=20261021):
        assert band_scope in ('listed', 'all_day_means') and band_strata in ('dev', 'present')
        self.band_scope, self.band_strata, self.replicates, self.seed = band_scope, band_strata, replicates, seed

    def as_dict(self):
        return dict(band_scope=self.band_scope, band_strata=self.band_strata, replicates=self.replicates, seed=self.seed)


def load_stat_inference(path):
    with open(path, 'rb') as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != STAT_INFERENCE_SHA256:
        raise RuntimeError('stat_inference.py SHA differs from the registered f102a34b...')
    spec = importlib.util.spec_from_file_location('cl162_registered_stat_inference', path)
    mod = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = mod                 # dataclasses resolve the module through sys.modules
    spec.loader.exec_module(mod)
    return mod


class Reporter:
    def __init__(self, dev, lab, delta, si_module, opts):
        self.dev, self.lab, self.delta, self.SI, self.opts = dev, lab, delta, si_module, opts
        self.strata = sorted(set(dev.day_city.values()), key=lambda s: s.encode('utf-8'))
        D, G = lab['D'], lab['Gdel']
        n = dev.n
        self.H = np.zeros((3, 3, n)); self.W = np.zeros((3, 3, n)); self.Hdel = np.zeros((3, n))
        for e in np.flatnonzero(dev.repl):
            w = dev.widx[e]
            a, m = dev.row_off[w], dev.n_rows[w]
            self.H[:, :, e] = np.maximum(0.0, D[:, :, a:a + m].max(axis=2))
            self.W[:, :, e] = np.maximum(0.0, (-D[:, :, a:a + m]).max(axis=2))
            self.Hdel[:, e] = np.maximum(0.0, G[:, 0, w * K:(w + 1) * K].max(axis=1))

    # ------------------------------------------------------------------ bands and quantities
    def band(self, day_values):
        dev = self.dev
        rows = [{'city': dev.day_city[d], 'vehicle_day': dev.day_names[d], 'B': 1.0, 'D': float(y)}
                for d, y in sorted(day_values.items())]
        if not rows:
            return {'usable': False, 'reasons': ['no day with kept windows']}
        exp = self.strata if self.opts.band_strata == 'dev' else sorted({r['city'] for r in rows}, key=lambda s: s.encode())
        r = self.SI.analyze_effect(rows, replicates=self.opts.replicates, seed=self.opts.seed, expected_cities=exp)
        out = {'usable': bool(r['usable']), 'reasons': r['reasons'], 'n_days': r['n_days'], 'estimate': r['theta_hat'],
               'se': r['se']}
        if r['usable']:
            out.update(low=r['ci_low'], high=r['ci_high'], q=r['q'], bootstrap_index_sha256=r['bootstrap_index_sha256'])
        return out

    def mean_q(self, vals, keep=None, band=True):
        a = agg3(self.dev, vals, keep)
        q = {'value': a['mean'], 'n_windows': a['n_windows'], 'n_recordings': a['n_recordings'], 'n_days': a['n_days'],
             '_days': a['day_values']}
        if band and a['n_days'] > 0:
            q['band'] = self.band(a['day_values'])
        return q

    # ------------------------------------------------------------------ per policy
    def policy(self, s, acts, name, kind_family):
        """P7 items 1-10 for one system.  kind_family: 'swap' (H_cv, G_direct, forced, G_rank) or 'del' (P_del)."""
        dev, lab, dl = self.dev, self.lab, self.delta
        bl = self.opts.band_scope == 'all_day_means'
        comp = components(dev, lab, s, acts)
        U = comp['U']
        R = {}
        # 1, 2
        R['1_U'] = self.mean_q(U)
        R['2_action_rate_count'] = {'value': float(np.sum(acts.g)) / dev.n, 'acted': int(np.sum(acts.g)), 'windows': dev.n}
        R['2_action_rate_day_mean'] = self.mean_q(acts.g.astype(float), band=bl)
        # 3
        H = self.H[s, 0] if kind_family == 'swap' else self.Hdel[s]
        Hq = self.mean_q(H, band=False)
        R['3_oracle_mean'] = {'value': Hq['value'], 'oracle': 'H (replacement)' if kind_family == 'swap' else 'H^del'}
        R['3_regret'] = self.mean_q(H - U)
        R['3_realization_ratio'] = {'value': ratio(R['1_U']['value'], Hq['value'])}
        if kind_family == 'del':
            R['3_U_over_Hswap_cross_space'] = {'value': ratio(R['1_U']['value'], self.mean_q(self.H[s, 0], band=False)['value']),
                                               'note': 'cross-action-space scale comparison'}
        # 4
        for c in (('Del', 'F', 'F_excess') if kind_family == 'swap' else ('Del', 'F')):
            R['4_' + c] = self.mean_q(comp[c])
        if kind_family == 'del':
            R['4_theta1'] = R['1_U']
            R['4_theta2'] = self.mean_q(comp['theta2_term'])
            R['4_Del_rand'] = self.mean_q(comp['Del_rand'])
        # 5
        real = U
        on = acts.g
        for key, ind in (('D<0', on & (real < 0)), ('D<-Delta', on & (real < -dl)), ('D>Delta', on & (real > dl))):
            R['5_ind_' + key] = self.mean_q(ind.astype(float), band=bl)
            R['5_share_of_acted_' + key] = {'value': ratio(float(np.sum(ind)), float(np.sum(on)))}
        acted_vals = np.sort(real[on])
        R['5_quantiles_acted'] = {('q%g' % q): (quantile7(acted_vals, q) if len(acted_vals) else math.nan) for q in QUANTILES}
        R['5_quantiles_acted']['min'] = float(acted_vals[0]) if len(acted_vals) else math.nan
        R['5_quantiles_acted']['n_acted'] = int(len(acted_vals))
        # 6
        R['6_concentration'] = self.concentration(U)
        R['6_leave_one_day_out'] = loo_range(R['1_U']['_days'])
        # 7
        for m in ('pw', 'min6'):
            R['7_U_' + m] = self.mean_q(window_values(dev, lab, s, acts, m))
        # 8 (replaceable windows)
        kr = dev.repl
        R['8_repl_U'] = self.mean_q(U, kr)
        R['8_repl_oracle'] = self.mean_q(H, kr, band=False)
        R['8_repl_regret'] = self.mean_q(H - U, kr)
        R['8_repl_ratio'] = {'value': ratio(R['8_repl_U']['value'], R['8_repl_oracle']['value'])}
        for c in (('Del', 'F', 'F_excess') if kind_family == 'swap' else ('Del', 'F')):
            R['8_repl_' + c] = self.mean_q(comp[c], kr)
        # 10
        R['10_strata'] = self.strata_table(s, U)
        return R, comp

    def item9(self, s, acts):
        """Predicted vs realized on acted windows (MSE models); per-system bands only (addendum 1)."""
        U = window_values(self.dev, self.lab, s, acts)
        on = acts.g
        pred = np.where(on, acts.pred, 0.0)
        return {'9_pred_mean_acted': self.mean_q(pred, on), '9_real_mean_acted': self.mean_q(U, on),
                '9_pred_minus_real_acted': self.mean_q(pred - U, on)}

    def concentration(self, U):
        dev = self.dev
        c = dev.alpha * np.maximum(U, 0.0)
        order = sorted(range(dev.n), key=lambda e: (-c[e], dev.window_id[e].encode('utf-8')))
        tot = math.fsum(c.tolist())
        out = {}
        for q in CONC_Q:
            k = int(math.ceil(q * dev.n))
            out['top%g' % q] = ratio(math.fsum(c[order[:k]].tolist()), tot)
        return out

    def strata_table(self, s, U):
        dev = self.dev
        rows = {}
        for label, lo, hi in L_STRATA:
            rows[label] = self._stratum(s, U, (dev.L >= lo) & (dev.L <= hi))
        for label, lo, hi in V_STRATA:
            rows[label] = self._stratum(s, U, (dev.v0 >= lo) & (dev.v0 < hi))
        return rows

    def _stratum(self, s, U, keep):
        dev = self.dev
        n_w = int(np.sum(keep))
        n_d = len(set(dev.day[keep].tolist()))
        r = {'windows': n_w, 'vehicle_days': n_d}
        if n_w >= 30 and n_d >= 5:
            r['S0_loss'] = agg3(dev, self.lab['JS0'][s, 0], keep)['mean']
            r['H'] = agg3(dev, self.H[s, 0], keep)['mean']
            r['W'] = agg3(dev, self.W[s, 0], keep)['mean']
            r['U'] = agg3(dev, U, keep)['mean']
        else:
            r['display'] = 'counts only (fewer than 30 windows or 5 vehicle-days)'
        return r

    # ------------------------------------------------------------------ R_swap
    def rswap_window(self, s):
        dev, lab, dl = self.dev, self.lab, self.delta
        out = {k: np.zeros(dev.n) for k in ('U', 'U_pw', 'U_min6', 'Del', 'F', 'F_excess', 'f_neg', 'f_negD', 'f_posD')}
        for e in np.flatnonzero(dev.repl):
            w = dev.widx[e]
            a, m = dev.row_off[w], dev.n_rows[w]
            D = lab['D'][s, 0, a:a + m]
            out['U'][e] = fsum_mean(D.tolist())
            out['U_pw'][e] = fsum_mean(lab['D'][s, 1, a:a + m].tolist())
            out['U_min6'][e] = fsum_mean(lab['D'][s, 2, a:a + m].tolist())
            out['Del'][e] = fsum_mean(lab['Gdel'][s, 0, w * K:(w + 1) * K].tolist())   # each o has L_w swaps
            out['F'][e] = out['U'][e] - out['Del'][e]
            out['f_neg'][e] = float(np.mean(D < 0))
            out['f_negD'][e] = float(np.mean(D < -dl))
            out['f_posD'][e] = float(np.mean(D > dl))
        return out

    def rswap(self, s):
        dev = self.dev
        wv = self.rswap_window(s)
        R = {'1_U': self.mean_q(wv['U'])}
        for c in ('Del', 'F', 'F_excess'):
            R['4_' + c] = self.mean_q(wv[c])
        bl = self.opts.band_scope == 'all_day_means'
        R['share_D<0'] = self.mean_q(wv['f_neg'], band=bl)
        R['share_D<-Delta'] = self.mean_q(wv['f_negD'], band=bl)
        R['share_D>Delta'] = self.mean_q(wv['f_posD'], band=bl)
        R['6_concentration'] = self.concentration(wv['U'])
        R['6_leave_one_day_out'] = loo_range(R['1_U']['_days'])
        R['7_U_pw'] = self.mean_q(wv['U_pw'])
        R['7_U_min6'] = self.mean_q(wv['U_min6'])
        kr = dev.repl
        R['8_repl_U'] = self.mean_q(wv['U'], kr)
        R['8_repl_oracle'] = self.mean_q(self.H[s, 0], kr, band=False)
        R['8_repl_regret'] = self.mean_q(self.H[s, 0] - wv['U'], kr)
        R['8_repl_ratio'] = {'value': ratio(R['8_repl_U']['value'], R['8_repl_oracle']['value'])}
        for c in ('Del', 'F', 'F_excess'):
            R['8_repl_' + c] = self.mean_q(wv[c], kr)
        return R, wv

    # ------------------------------------------------------------------ averages over systems
    def average(self, per_system, paired_band=True):
        """Arithmetic mean over the three systems (NA if any is NA); for mean quantities whose day sets agree the band
        is computed on the day-wise average series (P7); paired_band=False gives the point only (addendum 1)."""
        out = {}
        for key in per_system[0]:
            vals = [ps.get(key) for ps in per_system]
            if any(v is None for v in vals):
                continue
            v0 = vals[0]
            if isinstance(v0, dict) and 'value' in v0:
                xs = [v['value'] for v in vals]
                rec = {'value': nan_mean(xs)}
                if paired_band and all('_days' in v for v in vals) and all('band' in v for v in vals):
                    days = [v['_days'] for v in vals]
                    if all(set(d) == set(days[0]) for d in days) and days[0]:
                        avg_days = {d: math.fsum(dd[d] for dd in days) / 3.0 for d in days[0]}
                        rec['band'] = self.band(avg_days)
                        rec['_days'] = avg_days
                    else:
                        rec['band'] = {'usable': False, 'reasons': ['day sets differ across systems: point only']}
                out[key] = rec
            elif isinstance(v0, dict):
                sub = {}
                for k2 in v0:
                    xs = [v.get(k2) for v in vals]
                    if all(isinstance(x, (int, float)) for x in xs):
                        sub[k2] = nan_mean([float(x) for x in xs])
                    elif all(isinstance(x, dict) for x in xs):
                        sub[k2] = {k3: nan_mean([float(x[k3]) for x in xs]) for k3 in xs[0]
                                   if all(isinstance(x.get(k3), (int, float)) for x in xs)}
                out[key] = sub
        return out

    # ------------------------------------------------------------------ B11, positive control, B*
    def b11(self, s, U):
        dev = self.dev
        Hd = agg3(dev, self.H[s, 0])['day_values']
        Ud = agg3(dev, U)['day_values']
        days = sorted(set(Hd) & set(Ud))
        return {'spearman': spearman([Hd[d] for d in days], [Ud[d] for d in days]), 'n_days': len(days)}

    def bstar(self, U_by_policy, matched_recs):
        """U_by_policy: {name: [U array per system]} for S0, R_swap, H_cv, G_direct (nested OOF / exact expectation)."""
        dev = self.dev
        keep = np.isin(np.array([dev.rec_names[r] for r in dev.rec]), sorted(matched_recs))
        out = {}
        for name in ('S0', 'R_swap', 'H_cv', 'G_direct'):
            per = [agg3(dev, self.lab['JS0'][s, 0] - U_by_policy[name][s], keep)['mean'] for s in range(3)]
            out[name] = {'per_system_top1_ade': per, 'mean': nan_mean(per)}
        finite = [(out[n]['mean'], i, n) for i, n in enumerate(('S0', 'R_swap', 'H_cv', 'G_direct'))
                  if math.isfinite(out[n]['mean'])]
        best = min(finite)[2] if len(finite) == 4 else None
        return {'table': out, 'B_star': best, 'matched_windows': int(np.sum(keep)),
                'matched_recordings': len(set(dev.rec[keep].tolist())), 'note': 'descriptive only'}

    # ------------------------------------------------------------------ P8
    def p8(self, s, scores, estimator):
        """E-sel / E-prox: within-window Spearman and budget metrics on both sides; per metric."""
        dev, lab = self.dev, self.lab
        res = {}
        for mi, metric in enumerate(METRICS):
            n = dev.n
            sp = np.full(n, np.nan); share = np.full(n, np.nan)
            best = {k: {g: np.full(n, np.nan) for g in P8_GRID} for k in ('hit', 'real')}
            worst = {k: {g: np.full(n, np.nan) for g in P8_GRID} for k in ('hit', 'real')}
            cost_b = np.full(n, np.nan); cost_w = np.full(n, np.nan)
            for e in np.flatnonzero(dev.repl):
                w = dev.widx[e]
                a, M = dev.row_off[w], int(dev.n_rows[w])
                D = lab['D'][s, mi, a:a + M]
                sc = scores[a:a + M]
                fin = np.isfinite(sc)
                share[e] = float(np.mean(fin))
                if dev.L[e] >= 2:
                    sp[e] = spearman(sc[fin].tolist(), D[fin].tolist()) if fin.sum() >= 2 else math.nan
                pos = np.arange(M)
                filled = np.where(fin, sc, 0.0)
                Hw, Ww = max(0.0, float(D.max())), max(0.0, float((-D).max()))
                grid = p8_grid(M)
                if Hw > 0:
                    order = np.lexsort((pos, -filled, ~fin))
                    top = D == D.max()
                    for g, m in grid:
                        best['hit'][g][e] = float(top[order[:m]].any())
                        best['real'][g][e] = float(D[order[:m]].max()) / Hw
                    cost_b[e] = 1 + int(np.flatnonzero(top[order])[0])
                if Ww > 0:
                    order = np.lexsort((pos, filled, ~fin))
                    bot = D == D.min()
                    for g, m in grid:
                        worst['hit'][g][e] = float(bot[order[:m]].any())
                        worst['real'][g][e] = float((-D[order[:m]]).max()) / Ww
                    cost_w[e] = 1 + int(np.flatnonzero(bot[order])[0])
            r = {'spearman': self._pt(sp), 'scored_share': self._pt(share)}
            sides = (('best', best, cost_b), ('worst', worst, cost_w)) if metric == 'top1' else (('best', best, None),)
            for side, dct, cost in sides:
                for k in ('hit', 'real'):
                    r['%s_%s' % (side, k)] = {g: self._pt(dct[k][g]) for g in P8_GRID}
                if cost is not None:
                    r['%s_cost' % side] = self._pt(cost)
            if metric == 'top1':
                strat = {}
                sw = lab['switch'][s]
                for lab_, keep in (('argmax_switch=1', sw == 1), ('argmax_switch=0', sw == 0)) + tuple(
                        (l, (dev.L >= lo) & (dev.L <= hi)) for l, lo, hi in L_STRATA[1:]):
                    strat[lab_] = {'best_hit': {g: self._pt(best['hit'][g], keep) for g in P8_GRID},
                                   'best_real': {g: self._pt(best['real'][g], keep) for g in P8_GRID},
                                   'best_cost': self._pt(cost_b, keep), 'spearman': self._pt(sp, keep)}
                r['strata'] = strat
            res[metric] = r
        return res

    def _pt(self, vals, keep=None):
        ok = np.isfinite(vals)
        if keep is not None:
            ok &= keep
        if not ok.any():
            return {'value': math.nan, 'n_windows': 0, 'n_days': 0}
        a = agg3(self.dev, np.where(ok, vals, 0.0), ok)
        return {'value': a['mean'], 'n_windows': a['n_windows'], 'n_days': a['n_days']}


def p8_grid(M):
    vals = (1, 5, 10, math.ceil(0.05 * M), math.ceil(0.10 * M), math.ceil(0.25 * M))
    return [(g, min(int(m), M)) for g, m in zip(P8_GRID, vals)]


def ratio(a, b):
    if b is None or a is None or not math.isfinite(a) or not math.isfinite(b) or b == 0:
        return math.nan
    return a / b


def nan_mean(xs):
    xs = [float(x) for x in xs]
    if any(not math.isfinite(x) for x in xs):
        return math.nan
    return math.fsum(xs) / len(xs)


def loo_range(day_values):
    days = sorted(day_values)
    if len(days) < 2:
        return {'min': math.nan, 'max': math.nan}
    vals = [fsum_mean([day_values[d] for d in days if d != x]) for x in days]
    return {'min': min(vals), 'max': max(vals)}


def avg_ranks(x):
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(x, kind='mergesort')
    ranks = np.empty(len(x))
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return ranks


def spearman(x, y):
    """Spearman with average ranks; NA (NaN) with fewer than two points or a constant variable."""
    if len(x) < 2 or len(set(x)) < 2 or len(set(y)) < 2:
        return math.nan
    rx, ry = avg_ranks(x), avg_ranks(y)
    rx -= rx.mean(); ry -= ry.mean()
    den = math.sqrt(float(rx @ rx) * float(ry @ ry))
    return float(rx @ ry) / den if den > 0 else math.nan


def read_matched(path):
    import csv
    with open(path, 'rb') as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != MATCHED_SHA256:
        raise RuntimeError('development_v2_matched_recordings.csv SHA differs')
    with open(path, newline='', encoding='utf-8') as f:
        return {r['recording_id'] for r in csv.DictReader(f)}


def strip_private(obj):
    """Drop internal '_days' series and make NaN / inf strict-JSON strings."""
    if isinstance(obj, dict):
        return {str(k): strip_private(v) for k, v in obj.items() if not str(k).startswith('_')}
    if isinstance(obj, (list, tuple)):
        return [strip_private(v) for v in obj]
    if isinstance(obj, (np.floating,)):
        obj = float(obj)
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, float) and not math.isfinite(obj):
        return 'NaN' if math.isnan(obj) else ('Infinity' if obj > 0 else '-Infinity')
    return obj
