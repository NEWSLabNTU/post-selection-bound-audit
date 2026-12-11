"""Frozen descriptive composition-control statistics. All gain inputs are metres.

No result is a confirmation, equivalence decision, or causal decomposition.
Group bootstrap uses all frozen T groups, including groups with no matched window.
"""
import math
import numpy as np
from scipy.stats import t as student_t

B = 10000
SEED = 20261014
FIXED_M = (8, 16, 32, 64)
_EM = {}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def E_M(values, M):
    v = np.sort(np.asarray(values, dtype=np.float64))[::-1]
    n, m = len(v), int(M)
    check(1 <= m <= n and np.isfinite(v).all(), 'invalid E_M arguments')
    if (n, m) not in _EM:
        den = math.comb(n, m)
        _EM[n, m] = np.array([math.comb(n-j, m-1)/den for j in range(1, n+1)])
    return math.fsum(float(x*y) for x, y in zip(np.maximum(v, 0), _EM[n, m]))


def counts(draws, size):
    d = np.asarray(draws, dtype=np.int64)
    check(d.ndim == 2 and d.shape[1] == size and d.min() >= 0 and d.max() < size, 'invalid draws')
    c = np.zeros((len(d), size), dtype=np.int32)
    np.add.at(c, (np.repeat(np.arange(len(d)), size), d.ravel()), 1)
    return c


def interval(reps, invalid=None):
    r = np.asarray(reps, dtype=float)
    bad = ~np.isfinite(r) if invalid is None else np.asarray(invalid, bool) | ~np.isfinite(r)
    nbad = int(bad.sum())
    return dict(ci_low=None if nbad else float(np.quantile(r, .025, method='linear')),
                ci_high=None if nbad else float(np.quantile(r, .975, method='linear')),
                boot_invalid=nbad, boot_replicates=len(r))


def linearized(num, den, presence):
    n, d, p = map(lambda x: np.asarray(x, float), (num, den, presence))
    keep = p > 0; g = int(keep.sum()); N = float(n.sum()); D = float(d.sum())
    if g < 2 or D == 0:
        return dict(t_ci_low=None, t_ci_high=None, t_se=None, t_df=max(0, g-1))
    theta = N/D; e = n[keep] - theta*d[keep]
    se = math.sqrt(g/(g-1) * float(e@e) / (D*D))
    q = float(student_t.ppf(.975, g-1))
    return dict(t_ci_low=theta-q*se, t_ci_high=theta+q*se, t_se=se, t_df=g-1)


def ratio_cell(num, den, presence, C, group_names=None):
    n, d, p = map(lambda x: np.asarray(x, float), (num, den, presence))
    check(len(n) == C.shape[1] and np.isfinite(n).all() and np.isfinite(d).all(), 'invalid cell arrays')
    N, D = math.fsum(n.tolist()), math.fsum(d.tolist())
    status = 'no_windows' if p.sum() == 0 else ('undefined' if D == 0 else 'ok')
    nn, dd, pp = C@n, C@d, C@p
    bad = (pp == 0) | (dd == 0)
    rep = np.full(len(C), np.nan); np.divide(nn, dd, out=rep, where=~bad)
    out = dict(status=status, point=None if status != 'ok' else N/D, sum_num=N, sum_den=D,
               G_c=int((p > 0).sum()), boot_no_windows=int((pp == 0).sum()),
               boot_zero_denominator=int(((pp > 0) & (dd == 0)).sum()))
    out.update(interval(rep, bad)); out.update(linearized(n, d, p))
    # These ratios use nonnegative denominators. Signed numerators do not define weights.
    shares = d/D if D > 0 and np.all(d >= 0) else np.zeros_like(d)
    out['group_weight_shares'] = {str(i if group_names is None else group_names[i]): float(shares[i])
                                  for i in range(len(d)) if p[i] > 0}
    ss = float(shares@shares)
    out['G_eff'] = 1/ss if ss else None
    out['max_group_share'] = float(shares.max()) if ss else None
    out['support_reference_pass'] = bool(out['G_c'] >= 20 and out['G_eff'] is not None and
                                         out['G_eff'] >= 10 and out['max_group_share'] <= .2)
    out['interval_reference_position'] = None
    return out, rep


def weighted_quantile(values, weights, q):
    v, w = np.asarray(values, float), np.asarray(weights, float)
    check(len(v) == len(w) and np.all(w >= 0) and np.isfinite(v).all() and np.isfinite(w).all(), 'invalid quantile data')
    if not len(v) or w.sum() == 0:
        return None
    o = np.argsort(v, kind='stable'); c = np.cumsum(w[o]); k = np.searchsorted(c, q*c[-1], side='left')
    return float(v[o[min(int(k), len(v)-1)]])


def bootstrap_quantiles(values, weights, groups, C, q):
    """One sort; batched binary search of groupwise cumulative weights, retaining multiplicity."""
    v, w, g = np.asarray(values, float), np.asarray(weights, float), np.asarray(groups, int)
    if len(v) == 0:
        return np.full(len(C), np.nan)
    o = np.argsort(v, kind='stable'); v, w, g = v[o], w[o], g[o]
    cg = np.zeros((C.shape[1], len(v)), float)
    cg[g, np.arange(len(v))] = w
    np.cumsum(cg, axis=1, out=cg)
    totals = C@cg[:, -1]; target = q*totals
    lo = np.zeros(len(C), dtype=int); hi = np.full(len(C), len(v)-1, dtype=int)
    while np.any(lo < hi):
        mid = (lo+hi)//2
        cw = np.einsum('ij,ji->i', C, cg[:, mid], optimize=False)
        below = cw < target
        lo = np.where(below, mid+1, lo); hi = np.where(below, hi, mid)
    ans = v[lo].copy(); ans[totals == 0] = np.nan
    return ans


def distribution(values, weights, groups, C, baseline_values=None):
    """Action weights exclude the final normalization; they may total R or W.

    Relative error quantities divide by the baseline averaged with the identical action weights.
    """
    v, w, g = np.asarray(values, float), np.asarray(weights, float), np.asarray(groups, int)
    G = C.shape[1]
    bins = lambda x: np.bincount(g, weights=w*x, minlength=G)
    total = bins(np.ones(len(v))); T = C@total
    base = bins(np.asarray(baseline_values, float)) if baseline_values is not None else None
    out, reps = {}, {}
    for key, x in [('signed', v), ('abs', np.abs(v)), ('positive_mean', np.maximum(v, 0)),
                   ('P_pos', (v > 0).astype(float))]:
        n = bins(x); den = total
        rr = np.full(len(C), np.nan); np.divide(C@n, T, out=rr, where=T > 0)
        pt = float(n.sum()/den.sum()) if den.sum() else None
        out[key] = dict(point=pt, **interval(rr)); reps[key] = rr
        if key != 'P_pos':
            lin = linearized(n, den, total); out[key].update(lin)
            if base is not None:
                db = C@base; rel = np.full(len(C), np.nan); np.divide(C@n, db, out=rel, where=(db != 0) & (T > 0))
                out[key+'_relative'] = dict(point=float(n.sum()/base.sum()) if base.sum() else None, **interval(rel))
                reps[key+'_relative'] = rel
    sum2 = bins(v*v); mean = reps['signed']; var = np.full(len(C), np.nan)
    np.divide(C@sum2, T, out=var, where=T > 0); sd = np.sqrt(np.maximum(0, var-mean*mean))
    ptmean = out['signed']['point']
    out['sd'] = dict(point=math.sqrt(max(0, float(sum2.sum()/total.sum())-ptmean*ptmean)) if total.sum() else None,
                     **interval(sd)); reps['sd'] = sd
    for key, q in [('P90', .9), ('P99', .99)]:
        r = bootstrap_quantiles(v, w, g, C, q)
        out[key] = dict(point=weighted_quantile(v, w, q), **interval(r)); reps[key] = r
    if base is not None:
        j = np.full(len(C), np.nan); np.divide(C@base, T, out=j, where=T > 0)
        jp = float(base.sum()/total.sum()) if total.sum() else None
        out['baseline_mean_m'] = jp
        for key in ['sd', 'P90', 'P99']:
            r = np.full(len(C), np.nan); np.divide(reps[key], j, out=r, where=j != 0)
            out[key+'_relative'] = dict(point=out[key]['point']/jp if jp else None, **interval(r))
            reps[key+'_relative'] = r
    return out, reps


def weighted_slope(x, y, weights, groups, C):
    x, y, w, g = map(np.asarray, (x, y, weights, groups))
    G = C.shape[1]
    b = lambda v: np.bincount(g.astype(int), weights=w*v, minlength=G)
    W, X, Y, XX, XY = [b(z) for z in (np.ones(len(x)), x, y, x*x, x*y)]
    def calc(mult):
        ww, sx, sy, sxx, sxy = [mult@z for z in (W, X, Y, XX, XY)]
        den = ww*sxx-sx*sx; slope = np.full(np.shape(den), np.nan, float)
        np.divide(ww*sxy-sx*sy, den, out=slope, where=(ww > 0) & (den > 0))
        intercept = np.full(np.shape(den), np.nan, float)
        np.divide(sy-slope*sx, ww, out=intercept, where=ww > 0)
        return slope, intercept
    p, pi = calc(np.ones((1, G))); r, _ = calc(C)
    return dict(slope=None if not np.isfinite(p[0]) else float(p[0]),
                intercept=None if not np.isfinite(pi[0]) else float(pi[0]),
                G_c=int((W > 0).sum()), **interval(r))
