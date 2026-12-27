"""CL247 core (SPEC_CL247_v1_0.md 310613e7...): pure functions only; no file, truth or ledger access.

Notation (spec / CL243 / CL244): M (6, 30, 2) = the six native S0 modes (first 30 output frames, x/y, m), p (6,) the stored
mode probabilities, k0 = argmax p (lowest index on ties), y0 = M[k0], e = y0 - y, delta_a = Yhat[a] - y0.
D(a) = J(S0) - J(a) (mm), J = 1000 * mean_t |.|.
"""
import math

import numpy as np

from . import cl240_core as C

SCORE = 30
DT_HIST = 0.1                 # confirmed in step 1: cache column 32 (timestamps) differs by exactly 0.1 s per frame
ANCHOR = 20                   # history frames 0..20, anchor 20 (read config past_len 21)
A0_FRAMES = tuple(range(10, 21))   # last 1 s of observed history: frames 10..20 (11 positions, 1.0 s span)
A0_CUT = 0.5                  # m/s^2
T_SEC = 0.1 * np.arange(1, SCORE + 1)


# ------------------------------------------------------------------------------------------------ native modes
def native_gains(M, k0, y):
    """D(k) = J(S0) - J(M[k]) for the 6 native modes (mm); D(k0) = 0 exactly."""
    return C.gains(np.asarray(M, dtype=np.float64), int(k0), y)


def native_dhat(M, k0, prior):
    """Prior-predicted native gains D^(k) = 1000 (mean|prior| - mean|prior + (M[k] - M[k0])|); prior (30, 2) or (P, 30, 2)."""
    M = np.asarray(M, dtype=np.float64)
    prior = np.asarray(prior, dtype=np.float64)
    if prior.ndim == 2:
        return C.gains(M, int(k0), M[k0] - prior)
    return C.gains(M, int(k0), M[k0][None] - prior)


def native_best(scores, k0):
    """First maximum over k != k0 (index order on ties) -> (k, value)."""
    s = np.asarray(scores, dtype=np.float64)
    idx = [j for j in range(len(s)) if j != int(k0)]
    j = int(np.argmax(s[idx]))
    return idx[j], float(s[idx][j])


def y_mix(M, p):
    """Probability-weighted mean of the modes, p normalized by its stored sum: sum_k (p_k / sum p) M[k]."""
    M = np.asarray(M, dtype=np.float64)
    p = np.asarray(p, dtype=np.float64)
    w = p / p.sum()
    out = np.zeros(M.shape[1:])
    for k in range(len(w)):
        out = out + w[k] * M[k]
    return out


def decompose(Ya, M, y, J0):
    """Spec 2.1 for one chosen action trajectory Ya (30, 2): m = argmin_k ADE(Ya, M[k]) (first on ties);
    Dsw = J(S0) - J(M[m]); Din = J(M[m]) - J(a); also ADE(Ya, M[m]) (mm)."""
    M = np.asarray(M, dtype=np.float64)
    d = C.ade_mm(M, np.asarray(Ya, dtype=np.float64)[None])
    m = int(np.argmin(d))
    Jm = float(C.ade_mm(M[m], y))
    Ja = float(C.ade_mm(Ya, y))
    return m, J0 - Jm, Jm - Ja, float(d[m])


# ------------------------------------------------------------------------------------------------ history
def last_two_valid(mask):
    v = np.flatnonzero(np.asarray(mask).astype(bool))
    if len(v) < 2:
        return None
    return int(v[-2]), int(v[-1])


def cv_pred(hist_xy, mask, dt_hist=DT_HIST, dt_out=DT_HIST):
    """Constant-velocity extrapolation in the output frame from the last two valid observed positions:
    v = (p[kl] - p[kp]) / (dt (kl - kp)); prediction at output frame t (1..30) = p[kl] + v (dt (ANCHOR - kl) + dt_out t).
    Fewer than two valid frames -> None."""
    lt = last_two_valid(mask)
    if lt is None:
        return None
    kp, kl = lt
    p = np.asarray(hist_xy, dtype=np.float64)
    v = (p[kl] - p[kp]) / (dt_hist * (kl - kp))
    tt = dt_hist * (ANCHOR - kl) + dt_out * np.arange(1, SCORE + 1)
    return p[kl][None] + tt[:, None] * v[None]


def a0_est(hist_x, mask, dt=DT_HIST):
    """Initial acceleration along the travel direction (+x = ego heading at the anchor): least-squares quadratic
    x(tau) = c0 + c1 tau + c2 tau^2 on frames 10..20 (tau = dt (k - 20), the last 1 s), a0 = 2 c2.
    Any of these frames invalid -> None (not estimable)."""
    m = np.asarray(mask).astype(bool)
    f = np.array(A0_FRAMES)
    if not m[f].all():
        return None
    tau = dt * (f - ANCHOR)
    A = np.column_stack([np.ones_like(tau), tau, tau ** 2])
    c, *_ = np.linalg.lstsq(A, np.asarray(hist_x, dtype=np.float64)[f], rcond=None)
    return float(2.0 * c[2])


def a0_tier(a0):
    if a0 is None or not math.isfinite(a0):
        return -1
    return 0 if a0 < -A0_CUT else (2 if a0 > A0_CUT else 1)


# ------------------------------------------------------------------------------------------------ priors
def wrong_layer(d):
    """NC-1: decile d -> 9 - d."""
    return 9 - int(d)


# ------------------------------------------------------------------------------------------------ thresholds
def grid_candidates(PC, dev, sc, u, eidx, keep):
    """(CL245 grid_candidates.)  P6 12-point grid on held-out scores sc (windows eidx); act iff sc > tau.
    u: realized gain of each window's best choice.  U, rate: zero-extended day-equal means over keep."""
    S = sc[np.isfinite(sc)]
    rows = []
    for grid, tau in PC.grid_thresholds(S):
        act = np.isfinite(sc) & (sc > tau)
        inc = np.zeros(dev.n); g = np.zeros(dev.n)
        inc[eidx[act]] = u[act]; g[eidx[act]] = 1.0
        rows.append({'T': None, 'grid': grid, 'tau': tau, 'U': PC.agg3(dev, inc, keep)['mean'],
                     'rate': PC.agg3(dev, g, keep)['mean'], 'acted': int(np.sum(g.astype(bool) & keep)),
                     'S_size': int(len(S))})
    return rows


# ------------------------------------------------------------------------------------------------ weights / profiles
def weights3(day, rec, keep):
    """Three-level window weights inside the subset keep: 1 / (days x recordings of the day x windows of the recording),
    all counted inside keep; 0 outside.  Sums to 1."""
    keep = np.asarray(keep, dtype=bool)
    w = np.zeros(len(keep))
    idx = np.flatnonzero(keep)
    if len(idx) == 0:
        return w
    days = sorted(set(day[idx].tolist()))
    n_rec_day = {d: len(set(rec[idx][day[idx] == d].tolist())) for d in days}
    n_win_rec = {}
    for k in idx:
        n_win_rec[int(rec[k])] = n_win_rec.get(int(rec[k]), 0) + 1
    for k in idx:
        w[k] = 1.0 / (len(days) * n_rec_day[int(day[k])] * n_win_rec[int(rec[k])])
    return w


def wmedian(x, w):
    """Weighted median: values sorted ascending (stable), cumulative normalized weight; the first value whose cumulative
    weight reaches 0.5; if it equals 0.5 (within 1e-12) the mean of that value and the next.  Equal weights = np.median."""
    x = np.asarray(x, dtype=np.float64); w = np.asarray(w, dtype=np.float64)
    m = w > 0
    x, w = x[m], w[m]
    if len(x) == 0:
        return math.nan
    o = np.argsort(x, kind='mergesort')
    xs, cw = x[o], np.cumsum(w[o]) / w.sum()
    j = int(np.searchsorted(cw, 0.5 - 1e-12, side='left'))
    if abs(cw[j] - 0.5) <= 1e-12 and j + 1 < len(xs):
        return 0.5 * (xs[j] + xs[j + 1])
    return float(xs[j])


def profile(E, w):
    """Weighted mean and weighted median per time and component of E (n, 30, 2) with weights w (n,) -> dict of (30, 2)."""
    m = w > 0
    mean = np.einsum('n,ntc->tc', w[m], E[m]) / w[m].sum()
    med = np.empty((E.shape[1], E.shape[2]))
    for t in range(E.shape[1]):
        for c in range(E.shape[2]):
            med[t, c] = wmedian(E[m, t, c], w[m])
    return {'mean': mean, 'median': med}


# ------------------------------------------------------------------------------------------------ shape fits
MODELS = {'M1_c': ('c',), 'M2_bt': ('b',), 'M3_at2': ('a',), 'M4_c_bt_at2': ('c', 'b', 'a')}


def shape_fit(curve, t=T_SEC):
    """Least squares of a 30-point curve on t (s): M1 c; M2 b t; M3 a t^2; M4 c + b t + a t^2.
    R^2 = 1 - SS_res / SS_tot, SS_tot around the curve mean (can be negative for the one-term models)."""
    y = np.asarray(curve, dtype=np.float64)
    cols = {'c': np.ones_like(t), 'b': t, 'a': t ** 2}
    sst = float(((y - y.mean()) ** 2).sum())
    out = {}
    for name, terms in MODELS.items():
        A = np.column_stack([cols[k] for k in terms])
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        res = y - A @ coef
        out[name] = {'coef': {k: float(v) for k, v in zip(terms, coef)},
                     'R2': (1.0 - float((res ** 2).sum()) / sst) if sst > 0 else math.nan}
    return out
