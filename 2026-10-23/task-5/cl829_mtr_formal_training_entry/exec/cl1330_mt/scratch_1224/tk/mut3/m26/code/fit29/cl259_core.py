"""CL259 core (SPEC_CL259_v1_2.md bcb272bb...): pure functions only; no file, truth or ledger access.

Label-free functions (direction fields, limited corrections, gate scores, swap scores, pairings): n3_field, n4_field,
step_corr, n2_corr, n5_corr, n6_corr, gate_nan, dir_scores, prior_stack, pick_dhat, pick_dir, window_scores,
rand_subset, perm_partner, first_donor, in_cheap_set.  None of them takes truth, e, r or a label; their inputs are
stored outputs, ledger identities, window structure and already fitted parameters (the ridge prediction, v_k, m_k).
Fit function (reads the residuals of training windows only): n6_fit.
Evaluation function (takes residuals, returns realized gains): window_realized.
"""
import math

import numpy as np

from . import cl240_core as C
from . import cl243_core as P
from . import cl247_core as N7
from . import cl248_core as W
from . import cl253_core as K5

# ------------------------------------------------------------------------------------------------ fixed grids (spec)
ALPHAS = K5.ALPHAS_B                                               # {0.1, 10, 1e3, 1e5, 1e7}
LAM8 = K5.LAM_GATED_B                                              # CL253 S grid (8 values, up to 2.0)
STEPS = (5.0, 10.0, 20.0, 30.0, 50.0, 75.0, 100.0, 150.0)          # s (N1-N4) and b (N5), mm
KAPPAS = (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)                     # N6
LAM_PLUS = LAM8 + (3.0, 5.0, 10.0)                                 # S+ (the pure-direction level is separate)
DIR = math.inf                                                     # lambda key of the pure-direction level (after 10)
RAND_M = 58
RAND_PREFIX = (20261118, 59)
N_ARMS = ('N1', 'N2', 'N3', 'N4', 'N5', 'N6')
T_BASIS = np.stack([N7.T_SEC, N7.T_SEC ** 2], axis=1)              # (30, 2): {t, t^2}, no constant


# ------------------------------------------------------------------------------------------------ direction fields
def n3_field(rhat):
    """N3: least squares of the x and the y component of rhat (..., 30, 2) on {t, t^2}; returns the fitted values."""
    rhat = np.asarray(rhat, dtype=np.float64)
    flat = rhat.reshape(-1, 30, 2)
    rhs = flat.transpose(1, 0, 2).reshape(30, -1)                  # (30, 2 m): one column per window and component
    coef = np.linalg.lstsq(T_BASIS, rhs, rcond=None)[0]
    fit = (T_BASIS @ coef).reshape(30, -1, 2).transpose(1, 0, 2)
    return fit.reshape(rhat.shape)


def n4_field(rhat, M, k0):
    """N4 for one window: rhat (30, 2) as a 60-vector projected on {M[k] - M[k0]: k != k0} (5 vectors) by
    numpy.linalg.lstsq (rcond=None); returns the projection (30, 2).  Six identical modes -> exactly 0."""
    M = np.asarray(M, dtype=np.float64)
    k0 = int(k0)
    B = np.stack([(M[k] - M[k0]).reshape(-1) for k in range(len(M)) if k != k0], axis=1)        # (60, 5)
    coef = np.linalg.lstsq(B, np.asarray(rhat, dtype=np.float64).reshape(-1), rcond=None)[0]
    return (B @ coef).reshape(30, 2)


# ------------------------------------------------------------------------------------------------ limited corrections
def step_corr(u, s):
    """N1 / N3 / N4: c = (s / 1000) * u / mean_t |u_t|, so that gate_score(c) = s (mm).  u (m, 30, 2).
    Returns (c, ok); ok False (and c = 0) where mean_t |u_t| = 0: the window does not act."""
    u = np.asarray(u, dtype=np.float64)
    mu = np.linalg.norm(u, axis=-1).mean(axis=-1)
    ok = mu > 0
    c = (s / 1000.0) * u / np.where(ok, mu, 1.0)[..., None, None]
    return np.where(ok[..., None, None], c, 0.0), ok


def n2_corr(rhat, s):
    """N2: c = rhat * min(1, s / g), g = gate_score(rhat) (mm).  Returns (c, ok); ok False (c = 0) where g = 0."""
    rhat = np.asarray(rhat, dtype=np.float64)
    g = W.gate_score(rhat)
    ok = g > 0
    f = np.minimum(1.0, s / np.where(ok, g, 1.0))
    return np.where(ok[..., None, None], rhat * f[..., None, None], 0.0), ok


def n5_corr(rhat, lam, b):
    """N5: d = rhat with the y component set to 0 (cl243_core.x_only); s_d = gate_score(d); c = d * min(lam, b / s_d).
    Returns (c, s_d, ok); ok False (c = 0) where s_d = 0."""
    d = P.x_only(rhat)
    sd = W.gate_score(d)
    ok = sd > 0
    f = np.minimum(lam, b / np.where(ok, sd, 1.0))
    return np.where(ok[..., None, None], d * f[..., None, None], 0.0), sd, ok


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
        out[int(k)] = (v, float(np.median(W.gate_score(rows))))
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


# ------------------------------------------------------------------------------------------------ swap scores
def dir_scores(delta, rhat):
    """Pure-direction score of every action: -1000 * mean_t (delta_a,t . rhat_t / |rhat_t|); a frame with
    |rhat_t| = 0 contributes -1000 * |delta_a,t| / 30 (the limit of cl243_core.dhat in that frame).
    delta (m, 30, 2); rhat (30, 2) -> (m,), or (A, 30, 2) -> (A, m)."""
    delta = np.asarray(delta, dtype=np.float64)
    rhat = np.asarray(rhat, dtype=np.float64)
    one = rhat.ndim == 2
    rh = rhat[None] if one else rhat
    nr = np.linalg.norm(rh, axis=-1)                                # (A, 30)
    pos = nr > 0
    unit = np.where(pos[..., None], rh / np.where(pos, nr, 1.0)[..., None], 0.0)
    proj = np.einsum('mtc,atc->amt', delta, unit)                   # (A, m, 30)
    nd = np.linalg.norm(delta, axis=-1)                             # (m, 30)
    out = -1000.0 * np.where(pos[:, None, :], proj, nd[None]).sum(axis=-1) / 30.0
    return out[0] if one else out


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
        dh = P.dhat(Y, s0, pri[c0:c0 + chunk])
        for p_ in range(len(dh)):
            row = dh[p_][sw]
            for (sc, jj), sub in zip(out, subsets):
                if sub is None:
                    j, val = P.best_first(row)
                else:
                    j, val = P.best_first(row[sub])
                    j = int(sub[j])
                sc[c0 + p_], jj[c0 + p_] = val, j
    return out


def pick_dir(Y, s0, sw, base):
    """Pure-direction level: first maximum of dir_scores over the swap rows for every base row.
    Returns (score (A,), j (A,))."""
    sc = dir_scores(Y[sw] - Y[s0][None], base)
    j = np.argmax(sc, axis=1)
    return sc[np.arange(len(sc)), j], j.astype(np.int64)


def window_scores(Y, s0, sw, base, subset, cheap=None, donor=None, perm_base=None, lams=LAM_PLUS, n8=len(LAM8)):
    """All swap scores of one replaceable window (label-free).  Y (n_act, 30, 2): its Top-1 trajectories (float64);
    s0: S0 row; sw: swap mask; base (A, 30, 2): rhat for the A (outer fold, alpha) settings; subset: sorted swap
    indices of S_rand58; cheap: the cheap_Y copy of Y or None; donor: (Y_d, s0_d, sw_d) of the donor window or None;
    perm_base (A, 30, 2): the partner's rhat or None.  lams: the S+ grid, its first n8 values are the CL253 grid.
    Returns {arm: (score, j)} with shapes (A, len(lams)) for 'S' and 'cheap', (A, n8) for 'rand', 'donor', 'perm',
    (A,) for 'Sdir' and 'cheapdir'; j is the swap index (ledger order) within the scored menu."""
    A = len(base)
    nl = len(lams)
    pri = prior_stack(base, lams)
    full, rnd = pick_dhat(Y, s0, sw, pri, (None, subset))
    out = {'S': (full[0].reshape(A, nl), full[1].reshape(A, nl)),
           'rand': (rnd[0].reshape(A, nl)[:, :n8], rnd[1].reshape(A, nl)[:, :n8]),
           'Sdir': pick_dir(Y, s0, sw, base)}
    if cheap is not None:
        ch = pick_dhat(cheap, s0, sw, pri)[0]
        out['cheap'] = (ch[0].reshape(A, nl), ch[1].reshape(A, nl))
        out['cheapdir'] = pick_dir(cheap, s0, sw, base)
    pri8 = prior_stack(base, lams[:n8])
    if donor is not None:
        Yd, s0d, swd = donor
        d = pick_dhat(Yd, s0d, swd, pri8)[0]
        out['donor'] = (d[0].reshape(A, n8), d[1].reshape(A, n8))
    if perm_base is not None:
        pm = pick_dhat(Y, s0, sw, prior_stack(perm_base, lams[:n8]))[0]
        out['perm'] = (pm[0].reshape(A, n8), pm[1].reshape(A, n8))
    return out


def window_realized(Y, s0, sw, res5):
    """Evaluation: realized gains (mm) of every swap of the menu Y under the window's residual of each outer fold,
    res5 (5, 30, 2): cl240_core.gains(Y, s0, Y[s0] - r)[:, swaps] -> (5, n_swaps)."""
    return C.gains(Y, s0, np.stack([Y[s0] - res5[a] for a in range(len(res5))]))[:, sw]


# ------------------------------------------------------------------------------------------------ pairings (label-free)
def rand_subset(dev_index, n_swaps, m=RAND_M):
    """S_rand58: min(m, n_swaps) swap indices drawn without replacement by
    Generator(PCG64(SeedSequence([20261118, 59, dev index]))).choice, returned in ascending order."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([RAND_PREFIX[0], RAND_PREFIX[1], int(dev_index)])))
    return np.sort(rng.choice(int(n_swaps), size=min(int(m), int(n_swaps)), replace=False)).astype(np.int64)


def perm_partner(fold, tier, repl):
    """S_perm: replaceable windows of the same fold and the same P3 speed tier in dev order; each uses the next one
    (the last uses the first).  Returns the partner's dev index per window; -1 for non-replaceable windows and for
    lists of length 1."""
    fold = np.asarray(fold); tier = np.asarray(tier); repl = np.asarray(repl, dtype=bool)
    out = np.full(len(fold), -1, dtype=np.int64)
    groups = {}
    for k in np.flatnonzero(repl):
        groups.setdefault((int(fold[k]), int(tier[k])), []).append(int(k))
    for ks in groups.values():
        if len(ks) > 1:
            for j, k in enumerate(ks):
                out[k] = ks[(j + 1) % len(ks)]
    return out


def first_donor(tier, day, v0, window_ids, repl):
    """S_donor: cl240_core.donor_pools among the replaceable windows only (tiers: P3 speed tier; days: day index;
    ordering key 1 + |v0|, no truth); the donor is the first window of the pool.  Returns the donor's dev index per
    window; -1 for non-replaceable windows and for empty pools."""
    repl = np.asarray(repl, dtype=bool)
    r_idx = np.flatnonzero(repl)
    pools = C.donor_pools([int(tier[k]) for k in r_idx], [int(day[k]) for k in r_idx],
                          [1.0 + abs(float(v0[k])) for k in r_idx], [window_ids[k] for k in r_idx])
    out = np.full(len(repl), -1, dtype=np.int64)
    for j, k in enumerate(r_idx):
        if len(pools[j]):
            out[k] = int(r_idx[pools[j][0]])
    return out


def in_cheap_set(j, L, i0, n_occ=C.K):
    """True when swap index j (ledger order o asc, i asc) lies in the sampled row o0 = n_occ (last slot) or column i0
    (cl248_core.cheap_set)."""
    return bool(int(j) in set(W.cheap_set(int(L), n_occ, n_occ - 1, int(i0)).tolist()))


# ------------------------------------------------------------------------------------------------ selection
def _kept(cands, tol):
    umax = max(c['U'] for c in cands)
    return [c for c in cands if umax - c['U'] <= tol]


def select_step(cands, tol):
    """N1-N4 (alpha, s, tau) and N6 (alpha, kappa, tau): maximum U; within tol -> smaller step ('p'), then larger
    alpha, then P6 (lower rate, then smaller grid point)."""
    return min(_kept(cands, tol), key=lambda c: (c['p'], -c['alpha'], c['rate'], c['grid']))


def select_n5(cands, tol):
    """N5 (alpha, lam, b, tau): maximum U; within tol -> smaller b, then smaller lam, then larger alpha, then P6."""
    return min(_kept(cands, tol), key=lambda c: (c['b'], c['lam'], -c['alpha'], c['rate'], c['grid']))


def select_s(cands, tol):
    """S arms: cl253_core.select_joint3 (smaller lam, then larger alpha, then P6); the pure-direction level carries
    lam = +inf, so it sorts after lam = 10."""
    return K5.select_joint3(cands, tol)


# ------------------------------------------------------------------------------------------------ readings (section 6)
def reading_62(states):
    """states: {'K1'..'K6', 'E7'} -> section 6.1 state names ('jia' ... 'wu') or None (band missing)."""
    ks = ['K%d' % j for j in range(1, 7)]
    allk = ks + ['E7']
    missing = [k for k in allk if states[k] is None]
    lt = [k for k in ks if states[k] in ('bing', 'ding')]
    e7 = None if states['E7'] is None else states['E7'] in ('bing', 'ding')
    all_jia = None if missing and all(states[k] == 'jia' for k in allk if states[k] is not None) else \
        all(states[k] == 'jia' for k in allk)
    if all_jia:
        case = 'all_seven_jia'
    elif lt or e7:
        case = 'band_high_below_Delta'
    elif missing:
        case = 'cannot_be_determined'
    else:
        case = 'undetermined'
    return {'all_seven_jia': all_jia, 'K_with_band_high_lt_Delta': lt, 'E7_band_high_lt_Delta': e7,
            'endpoints_without_band': missing, 'case': case}


def retention(num, den):
    """Ratio of two three-system average increments: None when the denominator is 0; 'ge_0.8' is judged only when
    the denominator is > 0."""
    if num is None or den is None or den == 0:
        return {'value': None, 'ge_0.8': None}
    v = float(num) / float(den)
    return {'value': v, 'ge_0.8': bool(v >= 0.8) if den > 0 else None}
