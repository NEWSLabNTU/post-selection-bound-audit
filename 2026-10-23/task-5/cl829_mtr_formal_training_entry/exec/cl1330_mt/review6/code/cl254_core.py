"""CL254 core (SPEC_CL254_v1_1.md a3828752...): pure functions shared by the training-split driver (cl254_train.py)
and the dev driver (cl254_dev.py).  No file, truth, ledger or model access here.

Notation (spec 1): output frame of the record (anchor position = origin, +x = anchor heading); y = truth of the first
30 future frames (m); y0 = Top-1 trajectory; e = y0 - y; e_mix = y_mix - y; yCV = constant-velocity extrapolation;
u = y - yCV (so the CV error is -u).  Bound functions are called unchanged: cl240_core.speed_tier / top1_xy / ade_mm,
cl243_core.decile_cuts / stratum_p10 / stratum_p3, cl244_core.corr_gain / stratum_median,
cl247_core.cv_pred / a0_est / a0_tier / y_mix / wmedian.
"""
import math

import numpy as np

import cl240_core as C
import cl243_core as P
import cl244_core as Q
import cl247_core as Z

T_IDX = (9, 19, 29)                     # output frames 10, 20, 30
T_NAMES = ('t10', 't20', 't30')
NEAR_M = 0.1                            # share of |u_x| < 0.1 m
QS = (0.10, 0.25, 0.75, 0.90)
P3_NAMES = ('static', 'mid', 'high')    # v0 < 0.5 | 0.5 <= v0 < 5 | v0 >= 5 m/s (cl240_core.speed_tier)
A0_NAMES = ('dec', 'flat', 'acc')       # a0 < -0.5 | |a0| <= 0.5 | a0 > 0.5 m/s^2 (cl247_core.a0_tier)
HIST_NEED = (19, 20)                    # history frames that must be valid (spec 1)


# ------------------------------------------------------------------------------------------------ statistics
def hsm(x):
    """Half-sample mode (spec 2): ascending values; while n > 2: h = ceil(n / 2), among all runs of h consecutive
    values take the one with the smallest range (leftmost on ties) and repeat on it; n <= 2 -> mean.  Empty -> NaN."""
    v = np.sort(np.asarray(x, dtype=np.float64), kind='mergesort')
    n = len(v)
    if n == 0:
        return math.nan
    while n > 2:
        h = (n + 1) // 2
        width = v[h - 1:] - v[:n - h + 1]
        j = int(np.argmin(width))               # first minimum = leftmost
        v = v[j:j + h]
        n = h
    return float(v.mean())


def wquantile(x, w, q):
    """cl247_core.wmedian generalized to any q in (0, 1): values sorted ascending (stable), cumulative normalized
    weight; the first value whose cumulative weight reaches q; if it equals q (within 1e-12) the mean of that value
    and the next.  q = 0.5 is wmedian."""
    x = np.asarray(x, dtype=np.float64); w = np.asarray(w, dtype=np.float64)
    m = w > 0
    x, w = x[m], w[m]
    if len(x) == 0:
        return math.nan
    o = np.argsort(x, kind='mergesort')
    xs, cw = x[o], np.cumsum(w[o]) / w.sum()
    j = int(np.searchsorted(cw, q - 1e-12, side='left'))
    j = min(j, len(xs) - 1)
    if abs(cw[j] - q) <= 1e-12 and j + 1 < len(xs):
        return 0.5 * (xs[j] + xs[j + 1])
    return float(xs[j])


def rec_weights(rec, keep):
    """Recording-equal weights inside keep: every recording with a kept window has the same total weight, shared
    equally by its kept windows; 0 outside.  Sums to 1 (all zeros when nothing is kept)."""
    rec = np.asarray(rec); keep = np.asarray(keep, dtype=bool)
    w = np.zeros(len(rec))
    idx = np.flatnonzero(keep)
    if len(idx) == 0:
        return w
    _, inv, cnt = np.unique(rec[idx], return_inverse=True, return_counts=True)
    w[idx] = 1.0 / (len(cnt) * cnt[inv])
    return w


def wmean(x, w):
    w = np.asarray(w, dtype=np.float64)
    s = w.sum()
    return float(np.dot(np.asarray(x, dtype=np.float64), w) / s) if s > 0 else math.nan


def dist_stats(v):
    """Window-equal statistics of one scalar (spec 2): count, mean, median, q10/q25/q75/q90 (numpy linear),
    share |v| < 0.1 m, HSM."""
    v = np.asarray(v, dtype=np.float64)
    n = len(v)
    if n == 0:
        return {'n': 0}
    q = np.quantile(v, QS)
    return {'n': int(n), 'mean': float(v.mean()), 'median': float(np.median(v)), 'q10': float(q[0]), 'q25': float(q[1]),
            'q75': float(q[2]), 'q90': float(q[3]), 'near': float(np.mean(np.abs(v) < NEAR_M)), 'hsm': hsm(v)}


def dist_stats_w(v, w):
    """Weighted statistics (recording-equal set): weighted mean, wmedian, wquantile, weighted share; no HSM."""
    v = np.asarray(v, dtype=np.float64); w = np.asarray(w, dtype=np.float64)
    m = w > 0
    if not m.any():
        return {'n': 0}
    return {'n': int(m.sum()), 'mean': wmean(v, w), 'median': Z.wmedian(v, w), 'q10': wquantile(v, w, QS[0]),
            'q25': wquantile(v, w, QS[1]), 'q75': wquantile(v, w, QS[2]), 'q90': wquantile(v, w, QS[3]),
            'near': wmean((np.abs(v) < NEAR_M).astype(np.float64), w)}


def mean_median(v, w=None):
    """Mean and median of one scalar; w None -> window-equal (numpy), else weighted (wmean / wmedian)."""
    v = np.asarray(v, dtype=np.float64)
    if w is None:
        if len(v) == 0:
            return {'n': 0}
        return {'n': int(len(v)), 'mean': float(v.mean()), 'median': float(np.median(v))}
    m = np.asarray(w) > 0
    if not m.any():
        return {'n': 0}
    return {'n': int(m.sum()), 'mean': wmean(v, w), 'median': Z.wmedian(v, w)}


# ------------------------------------------------------------------------------------------------ strata
def cells(st3, tier):
    """Named masks: the three P3 layers, then P3 x a0 (9 cells; a0 not estimable, tier -1, is in no a0 cell)."""
    st3 = np.asarray(st3); tier = np.asarray(tier)
    out = [('P3=%s' % P3_NAMES[l], st3 == l) for l in range(3)]
    out += [('P3=%s|a0=%s' % (P3_NAMES[l], A0_NAMES[a]), (st3 == l) & (tier == a)) for l in range(3) for a in range(3)]
    return out


# ------------------------------------------------------------------------------------------------ per record
def history_quantities(CB, row, mask):
    """Label-free quantities of one centre-object history row (21, 39) with its mask (21,):
    v0 = cache_build.ego_features(...)['ego_speed_t0_mps']; yCV = cl247_core.cv_pred (None with < 2 valid frames);
    a0 = cl247_core.a0_est (NaN when not estimable), tier = a0_tier; hist_ok = frames 19 and 20 valid;
    dt_dev = max |per-frame step of column 32 - 0.1 s| over the valid frames (CL247 check)."""
    t = np.asarray(row, dtype=np.float64)
    m = np.asarray(mask).astype(bool)
    v0 = float(CB.ego_features({'obj_trajs': t[None], 'obj_trajs_mask': m[None]})['ego_speed_t0_mps'])
    V = np.flatnonzero(m)
    dt_dev = float(np.max(np.abs(np.diff(t[V, 32]) / np.diff(V) - Z.DT_HIST))) if len(V) >= 2 else 0.0
    cv = Z.cv_pred(t[:, 0:2], m)
    a0 = Z.a0_est(t[:, 0], m)
    return {'v0': v0, 'cv': cv, 'a0': math.nan if a0 is None else a0, 'tier': Z.a0_tier(a0),
            'hist_ok': bool(m[list(HIST_NEED)].all()), 'dt_dev': dt_dev}


def model_quantities(traj, probs, y):
    """One batch of S0 outputs (b, 6, >=30, >=2) float32 + probabilities (b, 6) against truth y (b, 30, 2):
    Top-1 trajectory (cl240_core.top1_xy), e, e_mix (cl247_core.y_mix), Top-1 ADE (mm), Top-1 index."""
    Y0, k = C.top1_xy(traj, probs)
    M6 = np.asarray(traj)[:, :, :C.SCORE_FRAMES, :2].astype(np.float64)
    p = np.asarray(probs, dtype=np.float64)
    Ymix = np.stack([Z.y_mix(M6[j], p[j]) for j in range(len(p))]) if len(p) else np.zeros((0, 30, 2))
    y = np.asarray(y, dtype=np.float64)
    return {'e': Y0 - y, 'e_mix': Ymix - y, 'ade': C.ade_mm(Y0, y), 'k0': k}


# ------------------------------------------------------------------------------------------------ bias tables
def fit_table(E, strata, layers):
    """{layer: per-time, per-component median of E over the records of the layer} (cl244_core.stratum_median)."""
    strata = np.asarray(strata)
    out = {}
    for s in layers:
        med = Q.stratum_median(E, np.flatnonzero(strata == s))
        if med is not None:
            out[int(s)] = med
    return out


def fit_t10(E, v0):
    """Table T10 (spec 4): cuts = cl243_core.decile_cuts(v0); layer = stratum_p10; correction = layer median of E."""
    cuts = P.decile_cuts(v0)
    st = P.stratum_p10(v0, cuts)
    return {'cuts': np.asarray(cuts, dtype=np.float64), 'table': fit_table(E, st, range(10)),
            'count': {int(s): int(np.sum(st == s)) for s in range(10)}}


def fit_t3(E, v0):
    st = P.stratum_p3(v0)
    return {'cuts': None, 'table': fit_table(E, st, range(3)), 'count': {int(s): int(np.sum(st == s)) for s in range(3)}}


def apply_table(E, strata, table):
    """G(w) = cl244_core.corr_gain(e_w, table[layer(w)]) (mm).  A layer missing from the table gets the zero
    correction (gain exactly 0); the number of such records is returned."""
    E = np.asarray(E, dtype=np.float64)
    strata = np.asarray(strata)
    c = np.zeros_like(E)
    missing = 0
    for s in sorted(set(strata.tolist())):
        m = strata == s
        if int(s) in table:
            c[m] = table[int(s)]
        else:
            missing += int(m.sum())
    return Q.corr_gain(E, c), missing


def strata_for(v0, cuts):
    """Layers of v0 for a table: P10 with the table's cut points, P3 when cuts is None."""
    return P.stratum_p3(v0) if cuts is None else P.stratum_p10(v0, cuts)


def six_cells(mean_fn, G, st3, exempt):
    """Zero-extended contributions of P3 layer x {DEV-pass, DEV-exempt}: mean_fn(where(cell, G, 0)) for the 6 cells.
    mean_fn is the linear aggregation used for the total, so the six values add up to mean_fn(G)."""
    G = np.asarray(G, dtype=np.float64); st3 = np.asarray(st3); exempt = np.asarray(exempt, dtype=bool)
    out = {}
    for l in range(3):
        for nm, cls in (('pass', ~exempt), ('exempt', exempt)):
            out['P3=%s|DEV-%s' % (P3_NAMES[l], nm)] = mean_fn(np.where((st3 == l) & cls, G, 0.0))
    return out


# ------------------------------------------------------------------------------------------------ table transport
def table_to_json(t):
    return {'cuts': None if t['cuts'] is None else [float(c) for c in t['cuts']],
            'table': {str(s): np.asarray(v, dtype=np.float64).tolist() for s, v in sorted(t['table'].items())},
            'count': {str(s): int(v) for s, v in sorted(t['count'].items())}}


def table_from_json(d):
    return {'cuts': None if d['cuts'] is None else np.asarray(d['cuts'], dtype=np.float64),
            'table': {int(s): np.asarray(v, dtype=np.float64) for s, v in d['table'].items()},
            'count': {int(s): int(v) for s, v in d['count'].items()}}
