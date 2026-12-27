"""CL172: B7 within-window additivity and B8 cheap estimators (E-rand, E-add), AutoBot, one seed per run.

Definitions: registration amendment v1.0 FROZEN (9bc95cf8...) general rules of part B, B4/B5 (metrics, strata), B7, B8;
ADDITIVITY_SPEC_DRAFT.md (7075d23c...) sections 1-5 where B7 does not override them.  Readings of ambiguous clauses
follow the CL172 ambiguity census (AMB-xx ids in the comments); where a clause is ambiguous for the numbers, both
readings are computed and the census marks the one closer to the text.

Inputs (no truth is read): the CL169 per-action metric store of the seed (top1_ade, pw_ade, min_ade in mm, top1_mode),
and the seed's window table (CL152-format window_quantities.csv).  Action identity comes from the registered ledger
enumeration (cl131.semantics.enumerate_actions): [S0] + [deletion o = 1..n_occ] + [swap (o = 1..14 major, i minor)],
so swap cell (r, c) is ledger action 1 + n_occ + r*L + c.  This is checked per window against the window table.
Samples come only from cl172_sampler.py (SHA-bound in SAMPLER_BINDING.md).
"""
import csv
import hashlib
import json
import math
import os
import sys
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl172_sampler as SM                                 # noqa: E402

SAMPLER_SHA = 'e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08'
K = 14
METRICS = ('top1', 'pw', 'min')
STORE_FIELD = {'top1': 'top1_ade', 'pw': 'pw_ade', 'min': 'min_ade'}
WT_H = {'top1': 'H_top1', 'pw': 'H_pw', 'min': 'H_min'}
WT_W = {'top1': 'W_top1', 'pw': 'W_pw', 'min': 'W_min'}
WT_S0 = {'top1': 'S0_top1', 'pw': 'S0_pw', 'min': 'S0_min'}
WT_HDEL = {'top1': 'Hdel_top1', 'pw': 'Hdel_pw', 'min': 'Hdel_min'}
WT_HDELALL = {'top1': 'Hdelall_top1', 'pw': 'Hdelall_pw', 'min': 'Hdelall_min'}
TOL = 1e-9
LABELS = ('1', '5', '10', '5%', '10%', '25%')
CONFIGS = ('cross', 'randconn_m1', 'randconn_m2')


class StopRun(Exception):
    pass


# ================================================================================================ small numerics
def rankdata_avg(x):
    """Average ranks (1-based), ties share the mean rank."""
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(x, kind='mergesort')
    xs = x[order]
    ranks = np.empty(len(x), dtype=np.float64)
    i = 0
    n = len(x)
    while i < n:
        j = i
        while j + 1 < n and xs[j + 1] == xs[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return ranks


def pearson(a, b):
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    da, db = a - a.mean(), b - b.mean()
    sa, sb = float(np.sqrt(np.dot(da, da))), float(np.sqrt(np.dot(db, db)))
    if sa == 0.0 or sb == 0.0:
        return None                                     # general rules: zero denominator -> NA
    r = float(np.dot(da, db) / (sa * sb))
    return min(1.0, max(-1.0, r))                       # rounding can give |r| = 1 + 2e-16 (review F1)


def spearman(a, b):
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if np.all(a == a[0]) or np.all(b == b[0]):
        return None                                     # general rules: constant variable -> NA
    return pearson(rankdata_avg(a), rankdata_avg(b))


def exp_hit(M, t, m):
    """E-rand expected top-1 hit: 1 - C(M - t, m) / C(M, m), exact rational then float."""
    if m > M - t:
        return 1.0
    return float(1 - Fraction(math.comb(M - t, m), math.comb(M, m)))


def first_index(mask):
    idx = np.flatnonzero(mask)
    return int(idx[0]) if len(idx) else None


# ================================================================================================ additive fits
def full_fit(D):
    """Balanced two-way fit on the full K x L table (draft section 1)."""
    Kr, Lc = D.shape
    mu = float(D.mean())
    rm, cm = D.mean(axis=1), D.mean(axis=0)
    alpha, beta = rm - mu, cm - mu
    Dhat = rm[:, None] + cm[None, :] - mu
    sst = float(((D - mu) ** 2).sum())
    ss_o = float(Lc * (alpha ** 2).sum())
    ss_i = float(Kr * (beta ** 2).sum())
    sse = float(((D - Dhat) ** 2).sum())
    out = {'mu': mu, 'rowmean': rm, 'colmean': cm, 'alpha': alpha, 'beta': beta, 'Dhat': Dhat,
           'SST': sst, 'SS_o': ss_o, 'SS_i': ss_i, 'SSE': sse,
           'ss_identity_resid': abs(sst - (ss_o + ss_i + sse))}
    if sst > 0:
        out.update(R2=1.0 - sse / sst, int_share=sse / sst, o_share=ss_o / sst, i_share=ss_i / sst,
                   df_int_share=(sse / ((Kr - 1) * (Lc - 1))) / (sst / (Kr * Lc - 1)))
    else:
        out.update(R2=None, int_share=None, o_share=None, i_share=None, df_int_share=None)
    return out


def design_sum_to_zero(K_, L_, cells):
    """Rows of the effect-coded design [1 | row effects (K-1) | column effects (L-1)] for the given linear cells."""
    cells = np.asarray(cells, dtype=np.int64)
    r, c = cells // L_, cells % L_
    X = np.zeros((len(cells), 1 + (K_ - 1) + (L_ - 1)))
    X[:, 0] = 1.0
    for k in range(K_ - 1):
        X[:, 1 + k] = (r == k).astype(np.float64) - (r == K_ - 1).astype(np.float64)
    for k in range(L_ - 1):
        X[:, K_ + k] = (c == k).astype(np.float64) - (c == L_ - 1).astype(np.float64)
    return X


def design_dummies(K_, L_, cells):
    cells = np.asarray(cells, dtype=np.int64)
    r, c = cells // L_, cells % L_
    X = np.zeros((len(cells), 1 + K_ + L_))
    X[:, 0] = 1.0
    X[np.arange(len(cells)), 1 + r] = 1.0
    X[np.arange(len(cells)), 1 + K_ + c] = 1.0
    return X


def sample_fit(Dflat, K_, L_, cells, solver='sum_to_zero'):
    """E-add fit on the sampled cells (draft section 3; AMB-26): equal-weight least squares, predictions on all cells."""
    y = Dflat[np.asarray(cells, dtype=np.int64)]
    allc = np.arange(K_ * L_)
    if solver == 'sum_to_zero':
        X, Xa = design_sum_to_zero(K_, L_, cells), design_sum_to_zero(K_, L_, allc)
    else:
        X, Xa = design_dummies(K_, L_, cells), design_dummies(K_, L_, allc)
    coef = np.linalg.lstsq(X, y, rcond=None)[0]
    return Xa @ coef


# ================================================================================================ per-window record
def window_tables(store, k, wrow):
    """Returns (dict of metric -> D (K x L), metric -> G_del (n_occ,), switch matrix, layout checks)."""
    off = store['offsets']
    a, b = int(off[k]), int(off[k + 1])
    n = b - a
    L = int(wrow['L_w'])
    n_occ = int(wrow['n_occ'])
    if n != 1 + n_occ + K * L:
        raise StopRun('%s: %d actions != 1 + n_occ + 14 L_w = %d' % (wrow['window_id'], n, 1 + n_occ + K * L))
    if L >= 1 and n_occ != K:
        raise StopRun('%s: L_w >= 1 but n_occ = %d' % (wrow['window_id'], n_occ))
    J = {m: np.asarray(store[STORE_FIELD[m]][a:b], dtype=np.float64) for m in METRICS}
    mode = np.asarray(store['top1_mode'][a:b])
    D, G = {}, {}
    for m in METRICS:
        G[m] = J[m][0] - J[m][1:1 + n_occ]
        D[m] = (J[m][0] - J[m][1 + n_occ:]).reshape(K, L) if L else np.zeros((K, 0))
    sw = (mode[1 + n_occ:] != mode[0]).reshape(K, L) if L else np.zeros((K, 0), dtype=bool)
    chk = {'S0': {m: abs(J[m][0] - float(wrow[WT_S0[m]])) for m in METRICS}}
    return D, G, sw, chk


def reconcile_window(wrow, D, G, sw):
    """Prompt reconciliation (hard) and layout cross-checks (hard: S0, deletion oracles, boundary row; soft: E_rand,
    SD_rand, H_same, a_star/s_star)."""
    L = int(wrow['L_w'])
    out = {'hard': {}, 'soft': {}}
    for m in METRICS:
        if not np.all(np.isfinite(D[m])) or not np.all(np.isfinite(G[m])):
            out['hard']['finite_' + m] = math.inf
        d = D[m]
        h = max(0.0, float(d.max())) if L else 0.0
        w = max(0.0, float(-d.min())) if L else 0.0
        out['hard']['H_' + m] = abs(h - float(wrow[WT_H[m]]))
        out['hard']['W_' + m] = abs(w - float(wrow[WT_W[m]]))
        hdelall = max(0.0, float(G[m].max())) if len(G[m]) else 0.0
        out['hard']['Hdelall_' + m] = abs(hdelall - float(wrow[WT_HDELALL[m]]))
        hdel = hdelall if L >= 1 else 0.0
        out['hard']['Hdel_' + m] = abs(hdel - float(wrow[WT_HDEL[m]]))
    if L >= 1 and wrow.get('b_D', '') != '':
        row13 = D['top1'][K - 1]
        out['hard']['b_D_in_row_14'] = float(np.min(np.abs(row13 - float(wrow['b_D']))))
    if L >= 1:
        d = D['top1'].ravel()
        out['soft']['E_rand'] = abs(math.fsum(d.tolist()) / len(d) - float(wrow['E_rand']))
        if len(d) > 1 and wrow.get('SD_rand', '') != '':
            out['soft']['SD_rand'] = abs(float(np.std(d, ddof=1)) - float(wrow['SD_rand']))
        hs = d[~sw.ravel()]
        if wrow.get('H_same', '') != '':
            out['soft']['H_same'] = abs((max(0.0, float(hs.max())) if len(hs) else 0.0) - float(wrow['H_same']))
    return out


def nan_inf(v):
    """Reconciliation differences: a NaN (or missing) difference counts as a failure."""
    return math.inf if (v is None or not math.isfinite(v)) else v


def exact_switch(Dt, sw):
    """B8 (6) / B4: switch of the exact Top-1 argmax (general rules: max <= 0 -> abstain, s = 0; ties -> earliest)."""
    flat = Dt.ravel()
    if flat.size == 0 or float(flat.max()) <= 0:
        return 0, True
    j = int(np.flatnonzero(flat == flat.max())[0])
    return int(sw.ravel()[j]), False


def exact_switch_min(Dt, sw):
    """AMB-12 reading 2 (b): switch of the exact argmin, for the worst side (min >= 0 -> no worst action, s = 0)."""
    flat = Dt.ravel()
    if flat.size == 0 or float(flat.min()) >= 0:
        return 0, True
    j = int(np.flatnonzero(flat == flat.min())[0])
    return int(sw.ravel()[j]), False


# ------------------------------------------------------------------------------------------------ B7
def b7_window(D, G, metric):
    """Draft sections 1-2 on the full table of one metric (L >= 2)."""
    Dm = D[metric]
    L = Dm.shape[1]
    f = full_fit(Dm)
    F = Dm - G[metric][:, None]
    ff = full_fit(F)
    flat, hat = Dm.ravel(), f['Dhat'].ravel()
    mx, mn = float(flat.max()), float(flat.min())
    H, W = max(0.0, mx), max(0.0, -mn)
    rb = int(np.argmax(f['rowmean']))                    # earliest on ties (row means, census critic 3.1)
    cb = int(np.argmax(f['colmean']))
    rw, cw = int(np.argmin(f['rowmean'])), int(np.argmin(f['colmean']))
    a_best, a_worst = rb * L + cb, rw * L + cw
    hat_best, hat_worst = float(hat[a_best]), float(hat[a_worst])
    rec = {}
    for tag, fit in (('', f), ('F_', ff)):
        for q in ('SST', 'SS_o', 'SS_i', 'SSE', 'R2', 'int_share', 'o_share', 'i_share', 'df_int_share', 'ss_identity_resid'):
            rec[tag + q] = fit[q]
    rec['F_identity_beta'] = float(np.max(np.abs(ff['beta'] - f['beta'])))
    rec['F_identity_SSE'] = abs(ff['SSE'] - f['SSE'])
    rec.update(H=H, W=W, max_D=mx, min_D=mn,
               hit_cell=int(flat[a_best] == mx), hit_cell_worst=int(flat[a_worst] == mn),
               # census critic 4.2 reading B: abstain on both sides when the maximum is <= 0
               hit_abst=int((mx <= 0 and hat_best <= 0) or (mx > 0 and hat_best > 0 and flat[a_best] == mx)),
               hit_abst_worst=int((mn >= 0 and hat_worst >= 0) or (mn < 0 and hat_worst < 0 and flat[a_worst] == mn)),
               realise=(float(flat[a_best]) / H) if H > 0 else None,                       # AMB-10 reading 1
               realise_abst=((float(flat[a_best]) / H if hat_best > 0 else 0.0) if H > 0 else None),   # AMB-10 r2
               realise_worst=(float(flat[a_worst]) / mn) if mn < 0 else None,              # AMB-09 reading 2
               spearman_hat=spearman(hat, flat),
               alpha_gdel_spearman=spearman(f['alpha'], G[metric]),
               alpha_gdel_pearson=pearson(f['alpha'], G[metric]))
    return rec, f


# ------------------------------------------------------------------------------------------------ B8
def maxima_info(flat):
    mx, mn = float(flat.max()), float(flat.min())
    return {'max': mx, 'min': mn, 'H': max(0.0, mx), 'W': max(0.0, -mn),
            'is_max': flat == mx, 'is_min': flat == mn, 't': int(np.sum(flat == mx)), 't_min': int(np.sum(flat == mn))}


def erand_block(wid, M, flats, draws_cache, primitive='choice', m_values=None):
    """E-rand (B8): per budget m, expected hit (exact), expected realisation (1,000 draws), expected cost (exact);
    worst side the same; metrics pw/min for hit and realisation.  Returns {m: {...}}."""
    out = {}
    for m in m_values:
        key = (primitive, m)
        if key not in draws_cache:
            fn = SM.erand_draws if primitive == 'choice' else SM.erand_draws_perm
            draws_cache[key] = fn(wid, M, m)[0]
        dr = draws_cache[key]
        rec = {}
        for metric, flat in flats.items():
            mi = maxima_info(flat)
            vals = flat[dr]
            best, worst = vals.max(axis=1), vals.min(axis=1)
            rec[metric] = {
                'hit': exp_hit(M, mi['t'], m), 'hit_worst': exp_hit(M, mi['t_min'], m),
                'hit_freq': float(np.mean(mi['is_max'][dr].any(axis=1))),
                'realise': (math.fsum((best / mi['H']).tolist()) / len(best)) if mi['H'] > 0 else None,
                'realise_floor': (math.fsum((np.maximum(best, 0.0) / mi['H']).tolist()) / len(best)) if mi['H'] > 0 else None,
                'realise_worst': (math.fsum((worst / mi['min']).tolist()) / len(worst)) if mi['min'] < 0 else None,
                'realise_worst_floor': (math.fsum((np.maximum(-worst, 0.0) / mi['W']).tolist()) / len(worst)) if mi['W'] > 0 else None,
                'cost': (M + 1) / (mi['t'] + 1), 'cost_worst': (M + 1) / (mi['t_min'] + 1)}
        out[m] = rec
    return out


def eadd_eval(flat, hat, cells, M, worst_tie='asc'):
    """E-add verification rule (B7 item 3) for one fitted D-hat: per verification count n, the verified sets on the best
    and worst sides; cost; companion.  worst_tie: 'asc' (reading 1) or 'desc' (census 4.4 reading 2)."""
    S = np.zeros(M, dtype=bool)
    S[np.asarray(cells, dtype=np.int64)] = True
    U = np.flatnonzero(~S)
    lin = U.astype(np.float64)
    best_order = U[np.lexsort((lin, -hat[U]))]                    # D-hat descending, ties: linear id ascending
    if worst_tie == 'asc':
        worst_order = U[np.lexsort((lin, hat[U]))]                # D-hat ascending, ties: linear id ascending
    else:
        worst_order = U[np.lexsort((-lin, hat[U]))]
    mi = maxima_info(flat)
    m_fit = int(S.sum())

    def side(order, is_ext, ext, sign):
        res = {}
        s_vals = flat[S]
        in_S = bool(is_ext[S].any())
        pos = first_index(is_ext[order])
        cost = m_fit if in_S else m_fit + pos + 1
        res['cost'] = cost
        res['cost_verify_only'] = cost - m_fit                    # AMB-16 reading 2
        per_n = {}
        for n in sorted(set(v for _, v in SM.budget_grid(M)[0])):
            ne = min(n, len(order))
            ver = order[:ne]
            ver_vals = flat[ver]
            allv = np.concatenate([s_vals, ver_vals])
            best = float(allv.max()) if sign > 0 else float(allv.min())
            vbest = (float(ver_vals.max()) if sign > 0 else float(ver_vals.min())) if ne else None
            per_n[n] = {'n_eff': ne, 'forwards': m_fit + ne,
                        'hit': int(in_S or bool(is_ext[ver].any())),
                        'hit_verified_only': int(bool(is_ext[ver].any())),            # AMB-15 reading 2
                        'best': best, 'best_verified_only': vbest}
        res['per_n'] = per_n
        return res
    return {'m_fit': m_fit, 'best': side(best_order, mi['is_max'], mi['max'], +1),
            'worst': side(worst_order, mi['is_min'], mi['min'], -1),
            'companion_max_S': float(flat[S].max()), 'mi': mi}


# ================================================================================================ aggregation
def agg3(items):
    """Three-level mean (window -> recording -> vehicle-day, equal day weight) over (day, rec, value) with value not
    None.  Returns (mean, n_windows, n_recordings, n_days) or (None, 0, 0, 0)."""
    days = {}
    for d, r, v in items:
        if v is None:
            continue
        days.setdefault(d, {}).setdefault(r, []).append(float(v))
    if not days:
        return None, 0, 0, 0
    dm = []
    nw = nr = 0
    for d in sorted(days):
        rms = []
        for r in sorted(days[d]):
            vs = days[d][r]
            nw += len(vs)
            nr += 1
            rms.append(math.fsum(vs) / len(vs))
        dm.append(math.fsum(rms) / len(rms))
    return math.fsum(dm) / len(dm), nw, nr, len(dm)


def weights3(items):
    days = {}
    for d, r, v in items:
        if v is None:
            continue
        days.setdefault(d, {}).setdefault(r, 0)
        days[d][r] += 1
    nd = len(days)
    return {(d, r): 1.0 / nd / len(days[d]) / days[d][r] for d in days for r in days[d]}


def weighted_quantile(vals, wts, q):
    """Smallest value whose cumulative weight is >= q (AMB-02 reading 1)."""
    order = np.argsort(vals, kind='mergesort')
    v, w = np.asarray(vals)[order], np.asarray(wts)[order]
    cw = np.cumsum(w) / np.sum(w)
    return float(v[int(np.searchsorted(cw, q - 1e-15))])


BINS_UNIT = [(-math.inf, 0.0, '<0')] + [(k / 10, (k + 1) / 10, '[%.1f,%.1f)' % (k / 10, (k + 1) / 10)) for k in range(9)] + \
    [(0.9, 1.0, '[0.9,1.0]'), (1.0, math.inf, '>1')]
_CE = [(k - 5) / 5 for k in range(11)]                 # exact shared edges -1.0, -0.8, ..., 1.0 (review F2 ops)
BINS_CORR = [(_CE[k], _CE[k + 1], '[%.1f,%.1f)' % (_CE[k], _CE[k + 1])) for k in range(9)] + [(_CE[9], _CE[10], '[0.8,1.0]')]
for _b in (BINS_UNIT, BINS_CORR):
    for _k in range(len(_b) - 1):
        assert _b[_k][1] == _b[_k + 1][0]


def bin_of(v, bins):
    """Half-open bins [lo, hi); a bin whose name ends with ']' also takes v == hi; '>1' is the open interval (1, inf)."""
    for lo, hi, name in bins:
        if name == '>1':
            if v > lo:
                return name
            continue
        if (lo <= v < hi) or (name.endswith(']') and v == hi):
            return name
    raise ValueError('value %r outside every bin' % v)


# ================================================================================================ driver
class Out:
    COLS = ['seed', 'section', 'item', 'metric', 'reading', 'stratum', 'stat', 'value', 'n_windows', 'n_recordings',
            'n_days', 'note']

    def __init__(self, seed):
        self.seed, self.rows = seed, []

    def put(self, section, item, stat, value, nw='', nr='', nd='', metric='top1', reading='', stratum='all', note=''):
        if stratum.startswith(('L:', 'switch', 'worst switch', 'H=0', 'crossed', 'own switch')) and isinstance(nw, int) \
                and (nw < 30 or (isinstance(nd, int) and nd < 5)):
            note = (note + '; ' if note else '') + 'small stratum (<30 windows or <5 days; AMB-07 r1)'
        self.rows.append({'seed': self.seed, 'section': section, 'item': item, 'metric': metric, 'reading': reading,
                          'stratum': stratum, 'stat': stat, 'value': value, 'n_windows': nw, 'n_recordings': nr,
                          'n_days': nd, 'note': note})

    def mean(self, section, item, items, **kw):
        v, nw, nr, nd = agg3(items)
        self.put(section, item, 'three-level mean', v, nw, nr, nd, **kw)
        return v

    def count(self, section, item, n, **kw):
        self.put(section, item, 'count', n, **kw)


def fmt(v):
    if v is None:
        return 'NA'
    if isinstance(v, bool):
        return str(int(v))
    if isinstance(v, (float, np.floating)):
        return repr(float(v))
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    return str(v)


def write_csv(path, rows, cols):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(cols)
        for r in rows:
            w.writerow([fmt(r.get(c)) for c in cols])


def l_stratum(L):
    if L == 0:
        return 'L=0'
    if L <= 26:
        return 'L=1-26'
    if L <= 52:
        return 'L=27-52'
    return 'L>=53'


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()
