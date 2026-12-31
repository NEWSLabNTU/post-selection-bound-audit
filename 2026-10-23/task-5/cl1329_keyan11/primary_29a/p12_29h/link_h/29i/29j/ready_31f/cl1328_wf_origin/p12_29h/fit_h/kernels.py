"""P12 one-cell numeric functions, copied from the pinned reader software.
Only the local names of the original module references are flattened.
All y operands here are constructed in memory by simulation; there is no reader.
"""
import itertools
import math

import numpy as np

SPEED_CUTS = (0.5, 5.0)
N_NEAREST = 20
SCORE_FRAMES = 30
N_FOLDS = 5


def finite(value, shape):
    x = np.asarray(value, dtype=np.float64)
    if x.shape != shape or not np.isfinite(x).all():
        raise ValueError("finite-array")
    return x


# cl240_core.py


def speed_tier(v0):
    v0 = float(v0)
    return 0 if v0 < SPEED_CUTS[0] else (1 if v0 < SPEED_CUTS[1] else 2)


def ade_mm(Y, y):
    """Top-1 ADE in mm of trajectories Y (..., 30, 2) against truth y (..., 30, 2) (broadcast)."""
    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / SCORE_FRAMES


def gains(Y, s0, y):
    """D(a) = J(S0) - J(a) in mm for truth y (30, 2) or a stack of truths (R, 30, 2) -> (R, n)."""
    y = np.asarray(y, dtype=np.float64)
    if y.ndim == 2:
        J = ade_mm(Y, y[None])
        return J[s0] - J
    J = ade_mm(Y[None], y[:, None])          # (R, n)
    return J[:, s0:s0 + 1] - J


def donor_pools(tiers, days, J0, window_ids, n_nearest=N_NEAREST):
    """For every window: indices of the donor pool (spec 3 'donor').

    Eligible donors: same speed tier, different vehicle-day, J(S0) > 0 (scalable).  The window and its eligible donors
    are sorted by (J(S0), window_id); the pool is the n_nearest eligible donors closest in that rank order
    (key: |rank difference|, then the lower rank first).  Fewer eligible donors -> all of them.
    """
    n = len(J0)
    pools = [None] * n
    for t in sorted(set(tiers)):
        members = [w for w in range(n) if tiers[w] == t]
        for w in members:
            elig = [c for c in members if c != w and days[c] != days[w] and J0[c] > 0]
            seq = sorted(elig + [w], key=lambda c: (J0[c], window_ids[c].encode('utf-8')))
            r_w = seq.index(w)
            ranked = sorted(((abs(r - r_w), r, c) for r, c in enumerate(seq) if c != w))
            pools[w] = np.array([c for _, _, c in ranked[:n_nearest]], dtype=np.int64)
    return pools

# cl243_core.py
DECILES = tuple(k / 10.0 for k in range(1, 10))


def stratum_p3(v0):
    return np.array([speed_tier(v) for v in np.asarray(v0, dtype=np.float64)], dtype=np.int64)


def decile_cuts(v0_train):
    """Cut points of v0 deciles on the training windows (numpy default linear quantile, window-equal)."""
    return np.quantile(np.asarray(v0_train, dtype=np.float64), DECILES)


def stratum_p10(v0, cuts):
    """Layer 0..9: number of cut points <= v0 (searchsorted right)."""
    return np.searchsorted(np.asarray(cuts), np.asarray(v0, dtype=np.float64), side='right').astype(np.int64)


def three_level_mean(E, members, day, rec):
    """Window -> recording -> vehicle-day equal-weight mean of E[members] (each (30, 2)); members: index array."""
    members = np.asarray(members, dtype=np.int64)
    if len(members) == 0:
        return None
    by_rec = {}
    for k in members:
        by_rec.setdefault(int(rec[k]), []).append(k)
    by_day = {}
    for r, ks in by_rec.items():
        by_day.setdefault(int(day[ks[0]]), []).append(E[ks].mean(axis=0))
    return np.mean([np.mean(v, axis=0) for v in by_day.values()], axis=0)


def build_prior(E, v0, day, rec, eligible, kind, assign=None):
    """Prior table for one exclusion set.

    eligible: boolean mask of windows that may enter the prior (replaceable windows of the allowed days).
    kind 'P3' | 'P10'.  Returns {'strata': per-window stratum (all windows), 'prior': {stratum: (30, 2)},
    'count': {stratum: windows}, 'cuts': cut points (P10) or None}.
    """
    if kind == 'P3':
        st = stratum_p3(v0)
        cuts = None
    else:
        cuts = decile_cuts(np.asarray(v0)[eligible])
        st = stratum_p10(v0, cuts)
    prior, count = {}, {}
    for s in sorted(set(st[eligible].tolist())):
        m = np.flatnonzero(eligible & (st == s))
        prior[s] = three_level_mean(E, m, day, rec)
        count[s] = int(len(m))
    return {'strata': st, 'prior': prior, 'count': count, 'cuts': None if cuts is None else [float(c) for c in cuts]}


def dhat(Y, s0, ebar):
    """Predicted gains D^ (mm) for every action of one window; ebar (30, 2) or a stack (P, 30, 2) -> (P, n)."""
    ebar = np.asarray(ebar, dtype=np.float64)
    if ebar.ndim == 2:
        return gains(Y, s0, Y[s0] - ebar)
    return gains(Y, s0, Y[s0][None] - ebar)


def best_first(scores):
    """First maximum (ledger order on ties) of a 1-D score vector -> (index, value)."""
    k = int(np.argmax(scores))
    return k, float(scores[k])

# cl244_core.py


def corr_gain(e, c):
    """Realized gain (mm) of the corrected prediction y0 - c: 1000 (mean_t |e_t| - mean_t |e_t - c_t|).
    Works on (30, 2) or stacked (..., 30, 2).  c = 0 gives exactly 0."""
    e = np.asarray(e, dtype=np.float64)
    c = np.asarray(c, dtype=np.float64)
    return 1000.0 * (np.linalg.norm(e, axis=-1).mean(axis=-1) - np.linalg.norm(e - c, axis=-1).mean(axis=-1))


def stratum_median(E, members):
    """Per-time, per-component median of E[members] (window-equal)."""
    members = np.asarray(members, dtype=np.int64)
    return None if len(members) == 0 else np.median(E[members], axis=0)


class Ridge:
    """Closed-form ridge, 60 outputs.  X standardized with the training mean / sd (ddof 0); a column with sd 0 on the
    training windows is set to 0 everywhere.  Intercept = training mean of Y (unpenalized).
    beta = (Xs' Xs + alpha I)^-1 Xs' (Y - Ybar)."""

    def __init__(self, X, Y, alpha):
        X = np.asarray(X, dtype=np.float64); Y = np.asarray(Y, dtype=np.float64)
        self.mu = X.mean(axis=0)
        sd = X.std(axis=0)
        self.keep = sd > 0
        self.sd = np.where(self.keep, sd, 1.0)
        Xs = self._std(X)
        self.ybar = Y.mean(axis=0)
        A = Xs.T @ Xs + alpha * np.eye(X.shape[1])
        self.beta = np.linalg.solve(A, Xs.T @ (Y - self.ybar))

    def _std(self, X):
        Z = (np.asarray(X, dtype=np.float64) - self.mu) / self.sd
        Z[:, ~self.keep] = 0.0
        return Z

    def predict(self, X):
        return self.ybar + self._std(X) @ self.beta


def select_lam_alpha(cands):
    """cands: dicts {lam, alpha (None for C-shrink), U}.  Max U; exact ties -> smaller lam, then larger alpha."""
    return min(cands, key=lambda c: (-c['U'], c['lam'], -(c['alpha'] if c['alpha'] is not None else 0.0)))

# cl245_core.py


def all_keys(max_size=3):
    out = []
    for m in range(1, max_size + 1):
        out += [frozenset(c) for c in itertools.combinations(range(N_FOLDS), m)]
    return out


def resid_key(K, g):
    """Exclusion set of the correction that defines the residual of a window of fold g under a model with set K."""
    return frozenset(K) | {int(g)}


def model_key(a, g):
    """Model / prior exclusion set used for a window of fold g when a is the outer fold ({a} if g == a)."""
    return frozenset({int(a), int(g)})


def lookup(table, strata, k, fallback=None):
    """Prior value of window k from {stratum: (30, 2)}; an empty layer uses fallback(k)."""
    s = int(strata[k])
    if s in table:
        return table[s], False
    return fallback(k), True


def grid_candidates(PC, dev, sc, u, eidx, keep):
    """P6 12-point grid on the held-out scores sc (windows eidx); act iff sc > tau.  u: realized increment of each
    window's best action.  U and rate: zero-extended day-equal means over the windows marked by keep."""
    S = sc[np.isfinite(sc)]
    rows = []
    for grid, tau in PC.grid_thresholds(S):
        act = np.isfinite(sc) & (sc > tau)
        inc = np.zeros(dev.n); g = np.zeros(dev.n)
        inc[eidx[act]] = u[act]; g[eidx[act]] = 1.0
        rows.append({'T': None, 'grid': grid, 'tau': tau, 'U': PC.agg3(dev, inc, keep)['mean'],
                     'rate': PC.agg3(dev, g, keep)['mean'], 'acted': int(np.sum(g.astype(bool) & keep)), 'S_size': int(len(S))})
    return rows

# cl248_core.py


def gate_score(p):
    """Gate score of a correction p (30, 2) or (m, 30, 2): 1000 * mean_t |p_t| (mm)."""
    return 1000.0 * np.linalg.norm(np.asarray(p, dtype=np.float64), axis=-1).mean(axis=-1)


def gated(inc, score, tau):
    """CG increment: the correction's increment where score > tau, else 0 (tau = -inf -> inc everywhere finite)."""
    inc = np.asarray(inc, dtype=np.float64)
    act = np.isfinite(score) & (np.asarray(score) > tau)
    return np.where(act, inc, 0.0), act

# cl253_core.py
ALPHAS_B = (0.1, 10.0, 1e3, 1e5, 1e7)                              # section 3
LAM_GATED_B = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0)             # CG and S
LAM_C_B = (0.0,) + LAM_GATED_B                                     # C


def select_joint3(cands, tol):
    """CG / S joint (alpha, lambda, tau) choice: maximum U; candidates within tol of the maximum are ties;
    ties -> smaller lambda, then larger alpha, then the P6 rule (lower rate, then smaller grid point)."""
    umax = max(c['U'] for c in cands)
    kept = [c for c in cands if umax - c['U'] <= tol]
    return min(kept, key=lambda c: (c['lam'], -c['alpha'], c['rate'], c['grid']))


def c_outer(R, base, lam):
    """C increment: corr_gain(r, lam * base)."""
    return corr_gain(R, lam * np.asarray(base, dtype=np.float64))


def cg_outer(R, base, lam, tau):
    """CG increment, acted mask and gate score for p = lam * base, threshold tau."""
    p = lam * np.asarray(base, dtype=np.float64)
    sc = gate_score(p)
    gi, ga = gated(corr_gain(R, p), sc, tau)
    return gi, ga, sc

# cl259_core.py
LAM8 = LAM_GATED_B                                              # CL253 S grid (8 values, up to 2.0)
KAPPAS = (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)                     # N6


def n6_fit(res_train, strata_train):
    """N6 fit on the training windows of one exclusion set.  res_train (n, 30, 2): their residuals; strata_train (n,):
    their P10 speed layer.  Per layer k: v_k = first right singular vector (numpy.linalg.svd, no centring) of the
    (n_k, 60) residual matrix as (30, 2), sign with sum of the x components >= 0, scaled to mean_t |v_k,t| = 1;
    m_k = median of gate_score(residual) (mm).  Returns {k: (v_k, m_k)}."""
    res_train = np.asarray(res_train, dtype=np.float64)
    strata_train = np.asarray(strata_train)
    out = {}
    for k in sorted(set(strata_train.tolist())):
        rows = res_train[strata_train == k]
        v = np.linalg.svd(rows.reshape(len(rows), 60), full_matrices=False)[2][0].reshape(30, 2)
        if v[:, 0].sum() < 0:
            v = -v
        v = v / np.linalg.norm(v, axis=-1).mean()
        out[int(k)] = (v, float(np.median(gate_score(rows))))
    return out


def n6_lookup(fit, strata):
    """Per-window (V (m, 30, 2), m_k (m,), has (m,)) from one fit and the windows' layers; has False (V = 0, m = 0)
    where the layer has no training window."""
    strata = np.asarray(strata)
    V = np.zeros((len(strata), 30, 2)); mk = np.zeros(len(strata)); has = np.zeros(len(strata), dtype=bool)
    for j, k in enumerate(strata.tolist()):
        if int(k) in fit:
            V[j], mk[j] = fit[int(k)]
            has[j] = True
    return V, mk, has


def n6_inner(rhat, V):
    """<rhat, v_k> as 60-vectors, per window."""
    return np.einsum('mtc,mtc->m', np.asarray(rhat, dtype=np.float64), np.asarray(V, dtype=np.float64))


def n6_corr(ip, V, mk, has, kappa):
    """N6: c = (kappa * m_k / 1000) * sign(<rhat, v_k>) * v_k.  Returns (c, |<rhat, v_k>|, ok); ok False (c = 0) where
    the inner product is 0 or the layer has no training window."""
    ip = np.asarray(ip, dtype=np.float64)
    ok = np.asarray(has, dtype=bool) & (ip != 0)
    c = (kappa * np.asarray(mk) / 1000.0 * np.sign(ip))[:, None, None] * np.asarray(V, dtype=np.float64)
    return np.where(ok[:, None, None], c, 0.0), np.abs(ip), ok


def gate_nan(score, ok):
    """Gate score with the windows that are forced not to act set to NaN (before the P6 grid is built)."""
    return np.where(np.asarray(ok, dtype=bool), np.asarray(score, dtype=np.float64), np.nan)


def prior_stack(base, lams):
    """lam * base for every (base row, lam): base (A, 30, 2) -> (A * len(lams), 30, 2), row order [A][lam]."""
    base = np.asarray(base, dtype=np.float64)
    return np.stack([lam * base[i] for i in range(len(base)) for lam in lams])


def pick_dhat(Y, s0, sw, pri, subsets=(None,), chunk=64):
    """For every prior of pri (Pn, 30, 2): cl243_core.dhat on the window's actions, then the first maximum
    (cl243_core.best_first) over the swap rows - once per entry of subsets (None = all swaps; an index array = those
    swap rows in the given order).  Returns [(score (Pn,), j (Pn,) swap index)] per subset."""
    out = [(np.empty(len(pri)), np.empty(len(pri), dtype=np.int64)) for _ in subsets]
    for c0 in range(0, len(pri), chunk):
        dh = dhat(Y, s0, pri[c0:c0 + chunk])
        for p_ in range(len(dh)):
            row = dh[p_][sw]
            for (sc, jj), sub in zip(out, subsets):
                if sub is None:
                    j, val = best_first(row)
                else:
                    j, val = best_first(row[sub])
                    j = int(sub[j])
                sc[c0 + p_], jj[c0 + p_] = val, j
    return out


def window_realized(Y, s0, sw, res5):
    """Evaluation: realized gains (mm) of every swap of the menu Y under the window's residual of each outer fold,
    res5 (5, 30, 2): cl240_core.gains(Y, s0, Y[s0] - r)[:, swaps] -> (5, n_swaps)."""
    return gains(Y, s0, np.stack([Y[s0] - res5[a] for a in range(len(res5))]))[:, sw]


def first_donor(tier, day, v0, window_ids, repl):
    """S_donor: cl240_core.donor_pools among the replaceable windows only (tiers: P3 speed tier; days: day index;
    ordering key 1 + |v0|, no truth); the donor is the first window of the pool.  Returns the donor's dev index per
    window; -1 for non-replaceable windows and for empty pools."""
    repl = np.asarray(repl, dtype=bool)
    r_idx = np.flatnonzero(repl)
    pools = donor_pools([int(tier[k]) for k in r_idx], [int(day[k]) for k in r_idx],
                          [1.0 + abs(float(v0[k])) for k in r_idx], [window_ids[k] for k in r_idx])
    out = np.full(len(repl), -1, dtype=np.int64)
    for j, k in enumerate(r_idx):
        if len(pools[j]):
            out[k] = int(r_idx[pools[j][0]])
    return out


def _kept(cands, tol):
    umax = max(c['U'] for c in cands)
    return [c for c in cands if umax - c['U'] <= tol]


def select_step(cands, tol):
    """N1-N4 (alpha, s, tau) and N6 (alpha, kappa, tau): maximum U; within tol -> smaller step ('p'), then larger
    alpha, then P6 (lower rate, then smaller grid point)."""
    return min(_kept(cands, tol), key=lambda c: (c['p'], -c['alpha'], c['rate'], c['grid']))


def select_s(cands, tol):
    """S arms: cl253_core.select_joint3 (smaller lam, then larger alpha, then P6); the pure-direction level carries
    lam = +inf, so it sorts after lam = 10."""
    return select_joint3(cands, tol)

# cl298_core.py


def score_menu(Y, s0, sw, pri, chunk=64):
    """Scoring call (label-free): cl243_core.dhat on the source window's original action axis Y for every prior of pri,
    first maximum over the swap rows in ledger order (cl259_core.pick_dhat).  Returns (score (P,), j (P,))."""
    return pick_dhat(Y, s0, sw, pri, chunk=chunk)[0]


def realize_menu(Y, s0, sw, res5, a_p, j):
    """Realisation call: realised gains of the source menu under the receiving window's residuals res5 (5, 30, 2)
    (cl259_core.window_realized), taken at the already fixed swap index j of each prior (outer fold a_p)."""
    return window_realized(Y, s0, sw, res5)[a_p, j]

# analysis_core.py


def correction_tables(dev, error, keys, eligible, strict):
    tables = {}
    for k in keys:
        mask = eligible[k]
        p10 = build_prior(error, dev.v0, dev.day, dev.rec, mask, "P10")
        p3 = build_prior(error, dev.v0, dev.day, dev.rec, mask, "P3")
        st10, st3 = p10["strata"], p3["strata"]
        med10 = {s: stratum_median(error, np.flatnonzero(mask & (st10 == s))) for s in p10["prior"]}
        med3 = {s: stratum_median(error, np.flatnonzero(mask & (st3 == s))) for s in p3["prior"]}
        values = np.empty_like(error)
        for i in range(dev.n):
            values[i], _ = lookup(med10, st10, i, fallback=lambda j: med3.get(int(st3[j])))
        if strict and not np.isfinite(values).all():
            bad = np.flatnonzero(~np.isfinite(values).all(axis=(1, 2)))
            raise ValueError(f"C-eval NaN for exclusion {sorted(k)}, affected windows {len(bad)}")
        tables[k] = values
    return tables

# native.py


class Grid:
    SEL_TOL_MM=1e-6
    @staticmethod
    def grid_thresholds(s):
        rates=(.01,.02,.05,.10,.15,.25,.35,.50,.75)
        md=np.quantile(s,[1-x for x in rates]).tolist() if len(s) else [math.inf]*9
        return enumerate([math.inf]+md+[-math.inf,0.])


def average(dev,values,keep=None):
    x=finite(values,(dev.n,))
    return {'mean':float((x if keep is None else x[keep]).mean())}
