"""CL253 core (SPEC_CL253_v1_1.md 722f9ac2...): pure functions only; no file, truth or ledger access.

Label-free functions (features, gate scores, votes, selections of acted windows): nat_direction, g_nat, votes,
gap_second, quota, top_q, rank_sum, score_bin.  None of them takes truth, e, r or a label.
Evaluation functions (take a residual r or an error field e' and return realized gains): a3_inc, mode_switch_inc,
c_outer, cg_outer, placebo_gain, hnat_true, hnat_placebo.
"""
import math

import numpy as np

from . import cl240_core as C
from . import cl244_core as Q
from . import cl247_core as N7
from . import cl248_core as W

# ------------------------------------------------------------------------------------------------ fixed grids (spec)
ALPHAS_B = (0.1, 10.0, 1e3, 1e5, 1e7)                              # section 3
LAM_GATED_B = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0)             # CG and S
LAM_C_B = (0.0,) + LAM_GATED_B                                     # C
FSETS_B = ('F0', 'F1', 'F3')
A1_TAUS = (100.0, 150.0, 200.0, 250.0, 300.0, 350.0, 400.0, 450.0)
A1_EDGES = (100.0, 150.0, 200.0, 250.0, 300.0, 350.0, 400.0, 450.0)   # bins [100,150) ... [400,450) [450,inf)
A2_TAUS = (200.0, 300.0)
A3_Q = (0.01, 0.02, 0.05, 0.10, 0.20, 0.50, 1.00)
A3_BETA = (0.25, 0.5, 1.0)
EH7_CELL = ('all', 0.05, 0.5)
C_Q = (0.02, 0.05, 0.10, 0.20)
C_Q_MAIN = 0.05
C2_BETA = 0.5
C2_SCORES = ('1_g_nat', '2_g_sw', '3_f', '4_rank_g_nat_plus_rank_g_sw', '5_rank_g_nat_plus_rank_f')
PLACEBOS = ('donor', 'sign', 'rot')


# ------------------------------------------------------------------------------------------------ label-free
def nat_direction(f1x):
    """d_w = y_mix - y_0: the first 60 numbers of cl248_core.f1_extra, as (30, 2)."""
    return np.asarray(f1x, dtype=np.float64)[..., :60].reshape(np.shape(f1x)[:-1] + (30, 2))


def g_nat(d):
    """Gate score of the one-forward direction: 1000 * mean_t |d_t| (mm)."""
    return W.gate_score(d)


def votes(Ysw, y0, M, k0):
    """Votes of all legal swaps of one window.  Ysw (m, 30, 2): Top-1 trajectories of the swaps; y0 (30, 2): S0
    Top-1 trajectory; M (6, 30, 2): native S0 modes; k0: Top-1 mode.
    m(a) = argmin_k ADE(Ysw[a], M[k]) (cl247_core.decompose rule: C.ade_mm, first minimum);
    v_k = #{a: m(a) = k}; f = 1 - v_k0 / m; m_vote = argmax_{k != k0} v_k (lowest index on ties), -1 when f == 0;
    g_sw = 1000 * mean_a mean_t |Ysw[a] - y0| (mm).  Returns (v (6,) int64, f, m_vote, g_sw)."""
    Ysw = np.asarray(Ysw, dtype=np.float64)
    M = np.asarray(M, dtype=np.float64)
    k0 = int(k0)
    d = C.ade_mm(M[None], Ysw[:, None])                              # (m, 6)
    m = np.argmin(d, axis=1)
    v = np.bincount(m, minlength=len(M)).astype(np.int64)
    f = 1.0 - float(v[k0]) / float(len(Ysw))
    if f == 0.0:
        mv = -1
    else:
        vv = v.copy(); vv[k0] = -1
        mv = int(np.argmax(vv))
    gsw = float((1000.0 * np.linalg.norm(Ysw - np.asarray(y0, dtype=np.float64)[None], axis=-1).mean(axis=-1)).mean())
    return v, f, mv, gsw


def gap_second(probs):
    """One-forward probability gap.  p = probs / sum(probs); k0 = argmax of the stored probabilities (lowest index on
    ties, as cl240_core.top1_xy); k2 = argmax of p over k != k0 (lowest index on ties).  Returns (k2, p[k0] - p[k2])."""
    p = np.asarray(probs, dtype=np.float64)
    k0 = int(np.argmax(p))
    p = p / p.sum()
    pp = p.copy(); pp[k0] = -math.inf
    k2 = int(np.argmax(pp))
    return k2, float(p[k0] - p[k2])


def quota(q, n):
    """ceil(q * n); q * n is rounded to 9 decimals first so that binary noise (0.2 * 2000 = 400.00000000000006)
    cannot add a window."""
    return int(math.ceil(round(float(q) * int(n), 9)))


def top_q(score, eligible, Q_):
    """Indices of the Q_ eligible windows with the largest score; ties -> lower dev window index first.  Fewer than Q_
    eligible windows -> all of them."""
    idx = np.flatnonzero(np.asarray(eligible, dtype=bool))
    s = np.asarray(score, dtype=np.float64)[idx]
    if not np.isfinite(s).all():
        raise ValueError('non-finite score among eligible windows')
    order = idx[np.argsort(-s, kind='mergesort')]
    return np.sort(order[:int(Q_)])


def rank_sum(a, b):
    """rank(a) + rank(b), average ranks (cl240_core.avg_ranks; larger value -> larger rank)."""
    return C.avg_ranks(a) + C.avg_ranks(b)


def score_bin(s):
    """A1 score bins: 0..7 for [100,150), ..., [400,450), [450,inf); -1 below 100 or non-finite."""
    s = np.asarray(s, dtype=np.float64)
    b = np.searchsorted(np.asarray(A1_EDGES), s, side='right') - 1
    return np.where(np.isfinite(s), b, -1).astype(np.int64)


def jaccard(a, b):
    """Jaccard coefficient of two boolean masks; both empty -> 0."""
    a = np.asarray(a, dtype=bool); b = np.asarray(b, dtype=bool)
    u = int(np.sum(a | b))
    return 0.0 if u == 0 else float(np.sum(a & b)) / u


# ------------------------------------------------------------------------------------------------ selection (section 3)
def select_joint3(cands, tol):
    """CG / S joint (alpha, lambda, tau) choice: maximum U; candidates within tol of the maximum are ties;
    ties -> smaller lambda, then larger alpha, then the P6 rule (lower rate, then smaller grid point)."""
    umax = max(c['U'] for c in cands)
    kept = [c for c in cands if umax - c['U'] <= tol]
    return min(kept, key=lambda c: (c['lam'], -c['alpha'], c['rate'], c['grid']))


# ------------------------------------------------------------------------------------------------ evaluation
def c_outer(R, base, lam):
    """C increment: corr_gain(r, lam * base)."""
    return Q.corr_gain(R, lam * np.asarray(base, dtype=np.float64))


def cg_outer(R, base, lam, tau):
    """CG increment, acted mask and gate score for p = lam * base, threshold tau."""
    p = lam * np.asarray(base, dtype=np.float64)
    sc = W.gate_score(p)
    gi, ga = W.gated(Q.corr_gain(R, p), sc, tau)
    return gi, ga, sc


def a3_inc(R, d, beta):
    """A3 / C2 action: prediction y_c + beta d; increment = corr_gain(r, -beta d)."""
    return Q.corr_gain(R, -beta * np.asarray(d, dtype=np.float64))


def mode_switch_inc(r_w, M, k0, m):
    """C1 action: Top-1 replaced by native mode m; increment = corr_gain(r, -(M[m] - M[k0]))."""
    M = np.asarray(M, dtype=np.float64)
    return float(Q.corr_gain(r_w, -(M[int(m)] - M[int(k0)])))


def placebo_gain(r_pool, J_target, p):
    """A2: all donors of the pool.  r' = cl240_core.scaled_donor_fields(r_pool (R, 30, 2), J_target) (one call);
    G_pl = mean over donors of corr_gain(r'_d, p)."""
    rp = C.scaled_donor_fields(np.asarray(r_pool, dtype=np.float64), J_target)
    return float(np.mean(Q.corr_gain(rp, np.asarray(p, dtype=np.float64)[None])))


def hnat_true(M, k0, y_ref):
    """H_nat = max(0, max_k D(k)), D = cl247_core.native_gains(M, k0, y_ref)."""
    return float(np.maximum(0.0, N7.native_gains(M, k0, y_ref).max()))


def hnat_placebo(M, k0, e_prime):
    """Placebo path: y' = M[k0] - e'; H'_nat = max(0, max_k D'(k)).  e' (30, 2) -> float; (R, 30, 2) -> (R,)."""
    M = np.asarray(M, dtype=np.float64)
    e_prime = np.asarray(e_prime, dtype=np.float64)
    if e_prime.ndim == 2:
        return float(np.maximum(0.0, N7.native_gains(M, k0, M[int(k0)] - e_prime).max()))
    return np.maximum(0.0, N7.native_gains(M, k0, M[int(k0)][None] - e_prime).max(axis=1))


def donor_draw(seed_no, window_no, pool):
    """CL240's donors: the first call of the window's stream, rng.integers(0, len(pool), size=20) -> pool[draws]."""
    rng = C.stream(seed_no, window_no)
    return pool[rng.integers(0, len(pool), size=C.R_DONOR)]


# ------------------------------------------------------------------------------------------------ concentration
def drop_top_days(PC, dev, d, ks=(1, 3)):
    """CL248 supplement 02 definition: day contribution = fsum over the day's windows of alpha_w * d_w; days ordered by
    (-contribution, day name bytes); the increment is recomputed (agg3) without the first k days."""
    contrib = {}
    for e in range(dev.n):
        contrib.setdefault(int(dev.day[e]), []).append(float(dev.alpha[e] * d[e]))
    day_c = {k: math.fsum(v) for k, v in contrib.items()}
    order = sorted(day_c, key=lambda k: (-day_c[k], dev.day_names[k].encode('utf-8')))
    out = {'days_with_positive_contribution': int(sum(1 for v in day_c.values() if v > 0))}
    for kd in ks:
        keep = ~np.isin(dev.day, sorted(set(order[:kd])))
        out['increment_without_top%d_days' % kd] = {'value': PC.agg3(dev, d, keep)['mean']}
    return out


# ------------------------------------------------------------------------------------------------ readings (section 6)
def state(value, low, high, delta):
    """Section 6.1 table.  Returns 'jia' / 'yi' / 'bing' / 'ding' / 'wu' (甲 乙 丙 丁 戊); None if a number is missing."""
    if value is None or low is None or high is None or not all(math.isfinite(float(x)) for x in (value, low, high)):
        return None
    if low > 0:
        if value >= delta:
            return 'jia'
        return 'yi' if high >= delta else 'bing'
    return 'ding' if high < delta else 'wu'


def overall_61(states):
    """Section 6.1 overall conclusion from the five endpoint states (three-system average)."""
    if any(s is None for s in states):
        return None
    if any(s in ('jia', 'yi') for s in states):
        return 'reopen'
    if all(s in ('bing', 'ding') for s in states):
        return 'closed'
    return 'undetermined'
