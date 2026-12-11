"""Local draft: Wayformer nuPlan 31-slot historical-feature primitive.

Port of CL162 features_v1.py pure array functions only; no cache, scoring,
label, CLI, configuration or training entry. Plan v1.0 lines 136 and 304-309.
Source SHA-256: aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
Production cache/feature manifest and downstream converter are not bound.
"""
import math

import numpy as np

PAST, ANCHOR, DT, K = 21, 20, 0.1, 31
COL_TYPE = (6, 7, 8)
COL_SIN, COL_COS = 33, 34
COL_TS = 32
HCV_HORIZON = 3.0
FEATURE_VERSION = 'policy-features-v1.0'

H_NAMES = ['last_x', 'last_y', 'vavg_x', 'vavg_y', 'dist_last', 'dist_min', 'dist_mean', 'type_vehicle',
           'type_pedestrian', 'type_cyclist', 'speed_last2', 'path_rate', 'heading_sin', 'heading_cos',
           'valid_frac', 'time_span']
H_DEFS = ['x of the last valid frame (m)', 'y of the last valid frame (m)',
          '(p_last - p_first) / (t_last - t_first), x; 0 with one valid frame',
          '(p_last - p_first) / (t_last - t_first), y; 0 with one valid frame',
          'distance of the last valid frame to the origin', 'min of that distance over valid frames',
          'mean of that distance over valid frames', 'obj_trajs col 6 at the last valid frame',
          'obj_trajs col 7 at the last valid frame', 'obj_trajs col 8 at the last valid frame',
          'displacement / time between the last two valid frames; 0 with one valid frame',
          'path length (valid frames joined across gaps) / time_span; 0 with one valid frame',
          'heading sin at the last valid frame', 'heading cos at the last valid frame',
          'valid frames / 21', 't_last - t_first (s)']
C_NAMES = ['last_x', 'last_y', 'dv_x', 'dv_y', 'heading_sin', 'heading_cos']
C_DEFS = ['x at the last valid frame', 'y at the last valid frame', 'velocity x over the last two valid frames (0 if one)',
          'velocity y over the last two valid frames (0 if one)', 'heading sin at the last valid frame',
          'heading cos at the last valid frame']
RANK_NAMES = ['o_slot_div31', 'ri_div_Nw', 'ri_minus_o_div_Nw', 'Nw_div100', 'Lw_div100']
RANK_DEFS = ['slot of o / 31', 'r_i / N_w', '(r_i - slot of o) / N_w', 'N_w / 100', 'L_w / 100']
CTX_NAMES = ['mean_h%02d_%s' % (j + 1, n) for j, n in enumerate(H_NAMES)] + ['ego_speed_last2', 'ego_path_len']
CTX_DEFS = ['mean over S0 slots 1-31 of h column %d' % (j + 1) for j in range(16)] + [
    'ego displacement / time between its last two valid frames', 'ego history path length (valid frames joined across gaps)']


def _block(prefix, names, defs, what):
    return [(prefix + n, '%s: %s' % (what, d)) for n, d in zip(names, defs)]


X_OI_COLS = (_block('rank_', RANK_NAMES, RANK_DEFS, 'rank')
             + [('ho%02d_%s' % (j + 1, n), 'h(o) col %d: %s' % (j + 1, d)) for j, (n, d) in enumerate(zip(H_NAMES, H_DEFS))]
             + [('hi%02d_%s' % (j + 1, n), 'h(i) col %d: %s' % (j + 1, d)) for j, (n, d) in enumerate(zip(H_NAMES, H_DEFS))]
             + [('hd%02d_%s' % (j + 1, n), 'h(i) - h(o) col %d' % (j + 1)) for j, n in enumerate(H_NAMES)]
             + [('ha%02d_%s' % (j + 1, n), '|h(i) - h(o)| col %d' % (j + 1)) for j, n in enumerate(H_NAMES)]
             + [('ctx_' + n, 'ctx: ' + d) for n, d in zip(CTX_NAMES, CTX_DEFS)]
             + [('co%d_%s' % (j + 1, n), 'c(o) col %d: %s' % (j + 1, d)) for j, (n, d) in enumerate(zip(C_NAMES, C_DEFS))]
             + [('ci%d_%s' % (j + 1, n), 'c(i) col %d: %s' % (j + 1, d)) for j, (n, d) in enumerate(zip(C_NAMES, C_DEFS))]
             + [('cd%d_%s' % (j + 1, n), 'c(i) - c(o) col %d' % (j + 1)) for j, n in enumerate(C_NAMES)]
             + [('ca%d_%s' % (j + 1, n), '|c(i) - c(o)| col %d' % (j + 1)) for j, n in enumerate(C_NAMES)])
X_OI_NAMES = [c[0] for c in X_OI_COLS]
# x(o): rank columns 1, 4, 5; h(o); ctx; c(o)  -> positions inside x(o, i)
X_O_POS = [0, 3, 4] + list(range(5, 21)) + list(range(69, 87)) + list(range(87, 93))
X_O_NAMES = [X_OI_NAMES[p] for p in X_O_POS]
assert len(X_OI_NAMES) == 111 and len(X_O_POS) == 43 and len(CTX_NAMES) == 18
assert X_OI_NAMES[69] == 'ctx_mean_h01_last_x' and X_OI_NAMES[87] == 'co1_last_x' and X_OI_NAMES[93] == 'ci1_last_x'


class FeatureError(Exception):
    pass


# ------------------------------------------------------------------------------------------------ per object
def valid_frames(mask):
    v = np.flatnonzero(np.asarray(mask).astype(bool))
    if len(v) == 0:
        raise FeatureError('object without a valid history frame')
    return v


def path_length(p, V):
    """Sum of segment lengths joining consecutive valid frames in time order; gaps are bridged (the only reading)."""
    return math.fsum(float(np.hypot(*(p[V[j + 1]] - p[V[j]]))) for j in range(len(V) - 1))


def last2_velocity(p, V):
    if len(V) < 2:
        return np.zeros(2)
    kl, kp = int(V[-1]), int(V[-2])
    return (p[kl] - p[kp]) / (DT * (kl - kp))


def h_vec(traj, mask):
    """h(x), 16 values (v1.0 P3)."""
    traj = np.asarray(traj)
    V = valid_frames(mask)
    p = traj[:, 0:2].astype(np.float64)
    kf, kl = int(V[0]), int(V[-1])
    pl = p[kl]
    n = len(V)
    span = DT * (kl - kf)
    vavg = (pl - p[kf]) / span if n >= 2 else np.zeros(2)
    d = np.hypot(p[V, 0], p[V, 1])
    if n >= 2:
        speed = float(np.hypot(*last2_velocity(p, V)))
        rate = path_length(p, V) / span
    else:
        speed, rate = 0.0, 0.0
    ty = [float(traj[kl, c]) for c in COL_TYPE]
    return np.array([pl[0], pl[1], vavg[0], vavg[1], d[-1], d.min(), d.mean(), ty[0], ty[1], ty[2], speed, rate,
                     float(traj[kl, COL_SIN]), float(traj[kl, COL_COS]), n / PAST, span], dtype=np.float64)


def c_vec(traj, mask):
    """c(x), 6 values at the last valid frame (v1.0 P3)."""
    traj = np.asarray(traj)
    V = valid_frames(mask)
    p = traj[:, 0:2].astype(np.float64)
    kl = int(V[-1])
    dv = last2_velocity(p, V)
    return np.array([p[kl, 0], p[kl, 1], dv[0], dv[1], float(traj[kl, COL_SIN]), float(traj[kl, COL_COS])],
                    dtype=np.float64)


def anchor_dist(traj, mask):
    if not bool(np.asarray(mask)[ANCHOR]):
        return False, None
    xy = np.asarray(traj)[ANCHOR, 0:2].astype(np.float64)
    return True, float(np.hypot(xy[0], xy[1]))


# ------------------------------------------------------------------------------------------------ H_cv
def hcv_scoreable(mask):
    m = np.asarray(mask).astype(bool)
    return bool(m[ANCHOR - 1] and m[ANCHOR])


def hcv_m(traj, ego_traj):
    """m(x) = min over t in [0, 3] s of |r + u t| (closed form; u = 0 -> t = 0)."""
    p = np.asarray(traj)[:, 0:2].astype(np.float64)
    pe = np.asarray(ego_traj)[:, 0:2].astype(np.float64)
    r = p[ANCHOR] - pe[ANCHOR]
    u = (p[ANCHOR] - p[ANCHOR - 1]) / DT - (pe[ANCHOR] - pe[ANCHOR - 1]) / DT
    uu = float(u @ u)
    t = 0.0 if uu == 0.0 else min(max(-float(r @ u) / uu, 0.0), HCV_HORIZON)
    return float(np.hypot(*(r + u * t)))


def hcv_window(s0_trajs, s0_mask, cand_trajs, cand_mask):
    """m per S0 slot 1-31 and candidate (None = not scoreable), (o*, i*), s_w (None = H_cv unscoreable)."""
    ego_ok = hcv_scoreable(s0_mask[0])
    ego = s0_trajs[0]
    m_o = [hcv_m(s0_trajs[s], ego) if ego_ok and hcv_scoreable(s0_mask[s]) else None for s in range(1, K + 1)]
    m_i = [hcv_m(cand_trajs[i], ego) if ego_ok and hcv_scoreable(cand_mask[i]) else None for i in range(len(cand_trajs))]
    o_star = i_star = None
    for s, m in enumerate(m_o, 1):              # slots ascending; strict > keeps the smaller slot on ties
        if m is not None and (o_star is None or m > m_o[o_star - 1]):
            o_star = s
    for i, m in enumerate(m_i):                 # ledger order; strict < keeps the earlier candidate on ties
        if m is not None and (i_star is None or m < m_i[i_star]):
            i_star = i
    s_w = None if o_star is None or i_star is None else m_o[o_star - 1] - m_i[i_star]
    return {'m_o': m_o, 'm_i': m_i, 'o_star': o_star, 'i_star': i_star, 's_w': s_w, 'ego_scoreable': ego_ok,
            'n_scoreable_o': sum(m is not None for m in m_o), 'n_scoreable_i': sum(m is not None for m in m_i)}


# ------------------------------------------------------------------------------------------------ per window
def candidate_ranks(cand_trajs, cand_mask, cand_ids):
    """r_i = 31 + 1-based place: anchor-valid candidates first by anchor distance ascending, ties by ID UTF-8 bytes;
    anchor-invalid candidates after them, ordered by ID UTF-8 bytes only."""
    keys = []
    for i in range(len(cand_ids)):
        ok, d = anchor_dist(cand_trajs[i], cand_mask[i])
        keys.append((0, d, cand_ids[i].encode('utf-8'), i) if ok else (1, 0.0, cand_ids[i].encode('utf-8'), i))
    r = np.empty(len(cand_ids), dtype=np.int64)
    for pos, key in enumerate(sorted(keys)):
        r[key[3]] = K + 1 + pos
    return r


def ego_precheck(s0_mask):
    if not bool(np.asarray(s0_mask)[0][ANCHOR]):
        raise FeatureError('ego invalid at the anchor frame (P3: such a window must not exist; stop)')


def ctx_vec(s0_trajs, s0_mask):
    H = np.stack([h_vec(s0_trajs[s], s0_mask[s]) for s in range(1, K + 1)])
    ego_precheck(s0_mask)
    p = np.asarray(s0_trajs[0])[:, 0:2].astype(np.float64)
    V = valid_frames(s0_mask[0])
    speed = float(np.hypot(*last2_velocity(p, V))) if len(V) >= 2 else 0.0
    return np.concatenate([H.mean(axis=0), [speed, path_length(p, V)]])


def window_features(w):
    """w: s0_obj_trajs (32,21,39), s0_obj_trajs_mask (32,21), cand_obj_trajs (L,21,39), cand_obj_trajs_mask (L,21),
    slot_ids, cand_ids, N_w, L_w.  Returns x_oi (31 L, 111), x_o (31, 43) and the index columns (ledger order)."""
    s0t, s0m = np.asarray(w['s0_obj_trajs']), np.asarray(w['s0_obj_trajs_mask']).astype(bool)
    ct, cm = np.asarray(w['cand_obj_trajs']), np.asarray(w['cand_obj_trajs_mask']).astype(bool)
    L, N = int(w['L_w']), int(w['N_w'])
    if L < 1 or N != K + L or len(w['cand_ids']) != L or ct.shape[0] != L:
        raise FeatureError('not a replaceable window or inconsistent N_w / L_w')
    if any(x is None for x in w['slot_ids'][:K + 1]):
        raise FeatureError('S0 not full in a replaceable window')
    ego_precheck(s0m)
    h_o = np.stack([h_vec(s0t[s], s0m[s]) for s in range(1, K + 1)])
    h_i = np.stack([h_vec(ct[i], cm[i]) for i in range(L)])
    c_o = np.stack([c_vec(s0t[s], s0m[s]) for s in range(1, K + 1)])
    c_i = np.stack([c_vec(ct[i], cm[i]) for i in range(L)])
    ctx = ctx_vec(s0t, s0m)
    r = candidate_ranks(ct, cm, w['cand_ids'])
    o_idx = np.repeat(np.arange(1, K + 1), L)
    i_idx = np.tile(np.arange(L), K)
    ho, hi, co, ci = h_o[o_idx - 1], h_i[i_idx], c_o[o_idx - 1], c_i[i_idx]
    rank = np.column_stack([o_idx / K, r[i_idx] / N, (r[i_idx] - o_idx) / N, np.full(len(o_idx), N / 100.0),
                            np.full(len(o_idx), L / 100.0)])
    x_oi = np.column_stack([rank, ho, hi, hi - ho, np.abs(hi - ho), np.tile(ctx, (len(o_idx), 1)),
                            co, ci, ci - co, np.abs(ci - co)])
    x_o = np.column_stack([np.arange(1, K + 1) / K, np.full(K, N / 100.0), np.full(K, L / 100.0), h_o,
                           np.tile(ctx, (K, 1)), c_o])
    return {'x_oi': x_oi, 'x_o': x_o, 'o': o_idx, 'i': i_idx, 'r_i': r}


def mechanical_checks(w, feats):
    """The four mechanical checks (CL156): finite; x(o) columns identical over a window's (o, i) rows and equal to
    the separate x(o); S0 anchor distances non-decreasing over valid slots; r_i a permutation of 32..N_w."""
    out = {'finite': bool(np.isfinite(feats['x_oi']).all() and np.isfinite(feats['x_o']).all())}
    L = int(w['L_w'])
    same = True
    for o in range(1, K + 1):
        rows = feats['x_oi'][(o - 1) * L:o * L][:, X_O_POS]
        if not (np.array_equal(rows, np.tile(rows[0], (L, 1))) and np.array_equal(rows[0], feats['x_o'][o - 1])):
            same = False
    out['x_o_identical'] = same
    s0t, s0m = np.asarray(w['s0_obj_trajs']), np.asarray(w['s0_obj_trajs_mask']).astype(bool)
    d = [anchor_dist(s0t[s], s0m[s]) for s in range(1, K + 1)]
    dv = [x[1] for x in d if x[0]]
    out['s0_dist_nondecreasing'] = all(dv[j] >= dv[j - 1] for j in range(1, len(dv)))
    out['s0_dist_ties'] = sum(1 for j in range(1, len(dv)) if dv[j] == dv[j - 1])
    out['s0_anchor_invalid_slots'] = [s for s, x in zip(range(1, K + 1), d) if not x[0]]
    out['r_i_permutation'] = sorted(feats['r_i'].tolist()) == list(range(K + 1, int(w['N_w']) + 1))
    return out
