"""CL240 core: placebo-truth quantities of PLACEBO_TRUTH_SPEC_v1_0.md (dea61bbb...), pure functions only.

Notation (spec section 0).  For one window: Yhat[a] = Top-1-mode trajectory of action a (first 30 output frames, x/y, m,
output frame of the predictor); y0 = Yhat[S0]; y = truth (m).  e = y0 - y (native error field), delta_a = Yhat[a] - y0.
D(a) = mean_t |e_t| - mean_t |e_t + delta_a,t| = J(S0) - J(a), in mm (x 1000), |.| the Euclidean norm per frame, which is
exactly cl100 ego_scorer's Top-1 ADE gain (J = 1000 * mean_t ||yhat_t - y_t||).
A placebo replaces e by e' and sets y' = y0 - e'; everything else is unchanged (D'(a) = J'(S0) - J'(a) with truth y').

Nothing here reads files, truth or the ledger; the driver (cl240_run.py) passes arrays in.
"""
import ctypes
import math
from pathlib import Path

import numpy as np

# CL1329 timing tree C: one-thread vector routine, compiled on the host from menu28.c.
_ADE28 = ctypes.CDLL(str(Path(__file__).resolve().with_name('menu28.so'))).ade
_ADE28.argtypes = [ctypes.c_void_p] * 3 + [ctypes.c_int] * 3
_ADE28.restype = None

K = 14
SCORE_FRAMES = 30
A_S0, A_DEL, A_REP = 0, 1, 2
SPEED_CUTS = (0.5, 5.0)              # frozen draft B5 cut points on ego_speed_t0_mps: <0.5 | 0.5-5 | >=5
N_NEAREST = 20                       # donor pool: 20 nearest ranks
R_DONOR = 20                         # donor draws per window
PT3_M = (1, 2, 4, 8, 16, 32)         # plus 'all'
PT3_REPS = 100
STREAM_PREFIX = (20261117, 31)
QUANTS = (0.0, 0.25, 0.5, 0.75, 1.0)


# ------------------------------------------------------------------------------------------------ basic pieces
def stream(seed_no, window_no):
    """Spec 3: Generator(PCG64(SeedSequence([20261117, 31, seed number, window number])))."""
    return np.random.Generator(np.random.PCG64(np.random.SeedSequence([STREAM_PREFIX[0], STREAM_PREFIX[1],
                                                                        int(seed_no), int(window_no)])))


def speed_tier(v0):
    v0 = float(v0)
    return 0 if v0 < SPEED_CUTS[0] else (1 if v0 < SPEED_CUTS[1] else 2)


def top1_xy(traj, probs):
    """Yhat (n, 30, 2) float64 and the Top-1 mode index (argmax of the stored probabilities, lowest index on ties,
    as ego_scorer: np.argmax over float64)."""
    p = np.asarray(probs, dtype=np.float64)
    k = np.argmax(p, axis=1)
    t = np.asarray(traj)
    Y = t[np.arange(len(k)), k, :SCORE_FRAMES, :2].astype(np.float64)
    return Y, k


def ade_mm(Y, y):
    """Top-1 ADE in mm of trajectories Y (..., 30, 2) against truth y (..., 30, 2) (broadcast)."""
    # PC candidate for the DenseTNT E9 stacked action menu only.
    if (type(Y) is np.ndarray and type(y) is np.ndarray and
            Y.dtype == y.dtype == np.float64 and
            Y.flags.c_contiguous and y.flags.c_contiguous and
            Y.ndim == y.ndim == 4 and Y.shape[0] == 1 and
            Y.shape[2:] == (30, 2) and y.shape[1:] == (1, 30, 2) and
            len(y) > 0 and Y.shape[1] > 0 and SCORE_FRAMES == 30):
        m, n = len(y), Y.shape[1]
        out = np.empty((m, n), dtype=np.float64)
        _ADE28(Y.ctypes.data, y.ctypes.data, out.ctypes.data, n, m, 1)
        return out
    if (type(Y) is np.ndarray and type(y) is np.ndarray and
            Y.dtype == y.dtype == np.float64 and
            Y.flags.c_contiguous and y.flags.c_contiguous and
            Y.ndim == 3 and Y.shape[1:] == (30, 2) and y.shape == (1, 30, 2) and
            len(Y) > 0 and SCORE_FRAMES == 30):
        # CL1329 timing tree D: the single-truth call of gains().
        out = np.empty(len(Y), dtype=np.float64)
        _ADE28(Y.ctypes.data, y.ctypes.data, out.ctypes.data, len(Y), 1, 1)
        return out
    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / SCORE_FRAMES


def gains(Y, s0, y):
    """D(a) = J(S0) - J(a) in mm for truth y (30, 2) or a stack of truths (R, 30, 2) -> (R, n)."""
    y = np.asarray(y, dtype=np.float64)
    if y.ndim == 2:
        J = ade_mm(Y, y[None])
        return J[s0] - J
    J = ade_mm(Y[None], y[:, None])          # (R, n)
    return J[:, s0:s0 + 1] - J


def pos_max(v, axis=None):
    v = np.asarray(v, dtype=np.float64)
    if v.size == 0:
        return 0.0 if axis is None else np.zeros(v.shape[:-1])
    return np.maximum(0.0, v.max(axis=axis))


def rot(e, quarter_turns):
    """Rotate every 2-D vector of e by 90 deg x quarter_turns (counter-clockwise)."""
    x, yv = e[..., 0], e[..., 1]
    q = quarter_turns % 4
    if q == 0:
        return e.copy()
    if q == 1:
        return np.stack([-yv, x], axis=-1)
    if q == 2:
        return np.stack([-x, -yv], axis=-1)
    return np.stack([yv, -x], axis=-1)


def window_hw(D, kind, L_w):
    """H, W (swaps) and H_del, W_del (policy-legal deletions: only when L_w >= 1) for one D vector (or (R, n) stack)."""
    D = np.asarray(D, dtype=np.float64)
    sw, de = kind == A_REP, kind == A_DEL
    if D.ndim == 1:
        H, W = pos_max(D[sw]), pos_max(-D[sw])
        Hd, Wd = (pos_max(D[de]), pos_max(-D[de])) if L_w >= 1 else (0.0, 0.0)
        return H, W, Hd, Wd
    H, W = pos_max(D[:, sw], axis=1), pos_max(-D[:, sw], axis=1)
    if L_w >= 1:
        Hd, Wd = pos_max(D[:, de], axis=1), pos_max(-D[:, de], axis=1)
    else:
        Hd = Wd = np.zeros(D.shape[0])
    return H, W, Hd, Wd


# ------------------------------------------------------------------------------------------------ donors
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


def scaled_donor_fields(e_donors, J0_target):
    """e' = e_d * J0_target / J0_d, so that 1000 * mean_t |e'_t| = J0_target (mm).  e_donors (R, 30, 2) in m."""
    j = 1000.0 * np.linalg.norm(e_donors, axis=-1).mean(axis=-1)          # (R,)
    return e_donors * (J0_target / j)[:, None, None]


# ------------------------------------------------------------------------------------------------ statistics
def avg_ranks(x):
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(x, kind='mergesort')
    r = np.empty(len(x))
    xs = x[order]
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and xs[j + 1] == xs[i]:
            j += 1
        r[order[i:j + 1]] = 0.5 * (i + j) + 1.0
        i = j + 1
    return r


def pearson(x, y):
    x = np.asarray(x, dtype=np.float64); y = np.asarray(y, dtype=np.float64)
    if len(x) < 2:
        return None
    dx, dy = x - x.mean(), y - y.mean()
    sx, sy = math.sqrt(float(np.dot(dx, dx))), math.sqrt(float(np.dot(dy, dy)))
    if sx == 0.0 or sy == 0.0:
        return None
    return float(np.dot(dx, dy) / (sx * sy))


def spearman(x, y):
    if len(x) < 2:
        return None
    return pearson(avg_ranks(x), avg_ranks(y))


def quantiles(v):
    v = np.asarray(v, dtype=np.float64)
    if v.size == 0:
        return None
    q = np.quantile(v, QUANTS)
    return {'min': float(q[0]), 'q25': float(q[1]), 'median': float(q[2]), 'q75': float(q[3]), 'max': float(q[4]),
            'mean': float(v.mean()), 'n': int(v.size)}


# ------------------------------------------------------------------------------------------------ one window
def analyze_window(arrays_kind, o_slot, i_index, Y, s0, y, L_w, seed_no, window_no, donor_e, donor_J0, pool):
    """All per-window quantities for one seed.

    arrays_kind/o_slot/i_index: ledger action identity; Y (n, 30, 2): Top-1 trajectories; s0: S0 row; y: truth (30, 2);
    donor_e: callable(idx array) -> stacked e of those windows (R, 30, 2); donor_J0: J(S0) array of all windows;
    pool: donor pool indices of this window.  Returns (scalars dict, swap D vector, per-swap arrays for pooled stats).
    The random stream is consumed in this order: 20 donor draws (integers(0, len(pool))), then PT-3 subsets
    (for m in 1, 2, 4, 8, 16, 32 with L_w > m: 100 x choice(L_w, m, replace=False)).
    """
    kind = np.asarray(arrays_kind).astype(np.int64)
    y0 = Y[s0]
    e = y0 - y
    J0 = float(ade_mm(y0, y))
    out = {'L_w': int(L_w), 'J0': J0}
    D = gains(Y, s0, y)
    out['H'], out['W'], out['Hdel'], out['Wdel'] = window_hw(D, kind, L_w)
    # identity check (spec 6 test 1 on real data): e' = e through the placebo path
    Did = gains(Y, s0, y0 - e)
    out['id_maxabs_D'] = float(np.max(np.abs(Did - D)))
    # placebos
    rng = stream(seed_no, window_no)
    draws = rng.integers(0, len(pool), size=R_DONOR) if len(pool) else np.zeros(0, dtype=np.int64)
    sw = kind == A_REP
    res = {}
    if len(pool):
        dons = pool[draws]
        ep = scaled_donor_fields(donor_e(dons), J0)
        out['donor_scale_max_rel_dev'] = float(np.max(np.abs(1000.0 * np.linalg.norm(ep, axis=-1).mean(axis=-1) - J0))
                                               / J0) if J0 > 0 else 0.0
        Dd = gains(Y, s0, y0[None] - ep)                                      # (R, n)
        h, w_, hd, wd = window_hw(Dd, kind, L_w)
        res['donor'] = (float(np.mean(h)), float(np.mean(w_)), float(np.mean(hd)), float(np.mean(wd)))
    else:
        Dd = None
        out['donor_scale_max_rel_dev'] = None
        res['donor'] = (None, None, None, None)
    Ds = gains(Y, s0, y0 + e)                                                 # e' = -e
    res['sign'] = window_hw(Ds, kind, L_w)
    Dr = gains(Y, s0, np.stack([y0 - rot(e, 1), y0 - rot(e, 3)]))
    h, w_, hd, wd = window_hw(Dr, kind, L_w)
    res['rot'] = (float(np.mean(h)), float(np.mean(w_)), float(np.mean(hd)), float(np.mean(wd)))
    for name, (h, w_, hd, wd) in res.items():
        out['Hp_' + name], out['Wp_' + name], out['Hdelp_' + name], out['Wdelp_' + name] = h, w_, hd, wd
    # PT-1 (swaps)
    per = {}
    if sw.any():
        dl = Y[sw] - y0[None]                                                  # (m, 30, 2) m
        ne = np.linalg.norm(e, axis=-1)
        ehat = np.where(ne[:, None] > 0, e / np.where(ne > 0, ne, 1.0)[:, None], 0.0)
        g = -1000.0 * np.einsum('mtk,tk->m', dl, ehat) / SCORE_FRAMES        # mm
        Dsw = D[sw]
        out['pt1_pearson'] = pearson(Dsw, g)
        out['pt1_spearman'] = spearman(Dsw, g)
        flat = dl.reshape(len(dl), -1)
        nf = np.linalg.norm(flat, axis=1)
        ne_flat = float(np.linalg.norm(e.reshape(-1)))
        with np.errstate(invalid='ignore', divide='ignore'):
            cos = np.where((nf > 0) & (ne_flat > 0), flat @ (-e.reshape(-1)) / (nf * ne_flat), np.nan)
        mabs = 1000.0 * np.linalg.norm(dl, axis=-1).mean(axis=-1)            # mean_t |delta_t| (mm)
        out['pt1_cos_mean'] = float(np.nanmean(cos)) if np.isfinite(cos).any() else None
        out['mean_abs_delta'] = float(mabs.mean())
        out['n_zero_delta'] = int(np.sum(nf == 0))
        per = {'D': Dsw, 'g': g, 'cos': cos, 'mabs': mabs}
    else:
        out['pt1_pearson'] = out['pt1_spearman'] = out['pt1_cos_mean'] = out['mean_abs_delta'] = None
        out['n_zero_delta'] = 0
    # PT-3
    if L_w >= 1:
        o = np.asarray(o_slot)[sw]; i = np.asarray(i_index)[sw]
        n_occ = int(np.sum(kind == A_DEL))
        if len(o) != n_occ * L_w or not (np.array_equal(o, np.repeat(np.arange(1, n_occ + 1), L_w))
                                         and np.array_equal(i, np.tile(np.arange(L_w), n_occ))):
            raise RuntimeError('swap order is not (o ascending, i ascending)')
        Bt = D[sw].reshape(n_occ, L_w).max(axis=0)                            # best over o per candidate i
        Bd = Dd[:, sw].reshape(len(Dd), n_occ, L_w).max(axis=1) if Dd is not None else None   # (R, L)
        for m in PT3_M:
            if L_w <= m:
                vt = max(0.0, float(Bt.max()))
                vd = float(np.mean(np.maximum(0.0, Bd.max(axis=1)))) if Bd is not None else None
            else:
                st, sd = 0.0, 0.0
                for _ in range(PT3_REPS):
                    idx = rng.choice(L_w, size=m, replace=False)
                    st += max(0.0, float(Bt[idx].max()))
                    if Bd is not None:
                        sd += float(np.mean(np.maximum(0.0, Bd[:, idx].max(axis=1))))
                vt, vd = st / PT3_REPS, (sd / PT3_REPS if Bd is not None else None)
            out['pt3_true_m%d' % m], out['pt3_donor_m%d' % m] = vt, vd
    else:
        for m in PT3_M:
            out['pt3_true_m%d' % m], out['pt3_donor_m%d' % m] = 0.0, (0.0 if len(pool) else None)
    out['pt3_true_mall'], out['pt3_donor_mall'] = out['H'], out['Hp_donor']
    return out, D, per, e


def transfer_value(D_src, D_dst, kind):
    """CL168 rule: a*_src = first argmax over swaps in ledger order; max <= 0 -> abstain (0); value = D_dst(a*_src)."""
    sw = np.flatnonzero(np.asarray(kind) == A_REP)
    if len(sw) == 0:
        return 0.0
    k = int(np.argmax(D_src[sw]))
    if D_src[sw][k] <= 0:
        return 0.0
    return float(D_dst[sw][k])


def cos60(a, b):
    a = np.asarray(a, dtype=np.float64).reshape(-1); b = np.asarray(b, dtype=np.float64).reshape(-1)
    na, nb = float(np.linalg.norm(a)), float(np.linalg.norm(b))
    if na == 0.0 or nb == 0.0:
        return None
    return float(np.dot(a, b) / (na * nb))


def tertiles(values, ids):
    """Split windows (with a finite value) into three equal parts by value (ties: window_id byte order);
    np.array_split on the sorted order (sizes differ by at most one, larger parts first)."""
    order = sorted(range(len(values)), key=lambda k: (values[k], ids[k].encode('utf-8')))
    return [list(p) for p in np.array_split(np.array(order, dtype=np.int64), 3)]
