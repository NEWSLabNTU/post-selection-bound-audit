"""CL156 CANDIDATE (not frozen): policy-stage features of POLICY_STAGE_REGISTRATION_v0_1_DRAFT.md (1f9b4e65...)
P3, the H_cv quantities of P4 and the V1.2 section 6.1 fold table.  Label-free: reads only cache_v2 inputs
(s0_/cand_ obj_trajs and obj_trajs_mask, per-window meta) and the registered development split file.

obj_trajs layout (writer base_dataset_provenance_cl133.py 651d3030, read config c9986209: past_len 21,
masked_attributes [z_axis, size]): 0-1 x, y in the ego frame at the anchor frame (origin = ego position at frame 20,
+x = ego heading at frame 20); 2 z (zeroed); 3-5 length, width, height (zeroed); 6-8 type one-hot vehicle /
pedestrian / cyclist; 9 centre flag; 10 sdc flag; 11-31 frame one-hot; 32 timestamp; 33-34 sin, cos of the heading
relative to the ego anchor heading; 35-36 vx, vy (rotated); 37-38 ax, ay.  Every column is 0 on invalid frames.

Frames k = 0..20, anchor k = 20, t_k = 0.1 (k - 20) s (nominal 10 Hz).  Time differences are 0.1 * (k' - k).

Two readings are implemented where the draft is ambiguous (see READINGS):
 'A': "path length between adjacent valid frames" = consecutive elements of V_x (a gap is bridged by one segment);
 'B': only frame pairs (k-1, k) that are both valid (a gap contributes nothing).
Only h column 12 (and therefore ctx column 12) differs between the readings; ego is fully valid in every eligible
window, so the ego path length in ctx is the same under both.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys
import time

import numpy as np

PAST, ANCHOR, DT, K = 21, 20, 0.1, 14
COL_TYPE = (6, 7, 8)
COL_SIN, COL_COS = 33, 34
COL_LEN, COL_WID = 3, 4
COL_TS = 32
HCV_HORIZON = 3.0
READINGS = ('A', 'B')
FOLD_PREFIX = 'selector-fold-v1|'
N_FOLDS = 5

H_NAMES = ['last_x', 'last_y', 'vavg_x', 'vavg_y', 'dist_last', 'dist_min', 'dist_mean', 'type_vehicle',
           'type_pedestrian', 'type_cyclist', 'speed_last2', 'path_rate', 'heading_sin', 'heading_cos',
           'valid_frac', 'time_span']
C_NAMES = ['last_x', 'last_y', 'dv_x', 'dv_y', 'heading_sin', 'heading_cos', 'length', 'width']
RANK_NAMES = ['o_slot_div14', 'ri_div_Nw', 'ri_minus_o_div_Nw', 'Nw_div100', 'Lw_div100']
CTX_NAMES = ['mean_h%02d_%s' % (j + 1, n) for j, n in enumerate(H_NAMES)] + ['ego_speed_anchor', 'ego_path_len',
                                                                             'ego_valid_frac']
X_OI_NAMES = (['rank_' + n for n in RANK_NAMES]
              + ['ho%02d_%s' % (j + 1, n) for j, n in enumerate(H_NAMES)]
              + ['hi%02d_%s' % (j + 1, n) for j, n in enumerate(H_NAMES)]
              + ['hd%02d_%s' % (j + 1, n) for j, n in enumerate(H_NAMES)]
              + ['ha%02d_%s' % (j + 1, n) for j, n in enumerate(H_NAMES)]
              + ['ctx_' + n for n in CTX_NAMES]
              + ['co%d_%s' % (j + 1, n) for j, n in enumerate(C_NAMES)]
              + ['ci%d_%s' % (j + 1, n) for j, n in enumerate(C_NAMES)]
              + ['cd%d_%s' % (j + 1, n) for j, n in enumerate(C_NAMES)]
              + ['ca%d_%s' % (j + 1, n) for j, n in enumerate(C_NAMES)])
# x(o): rank columns 1, 4, 5; h(o); ctx; c(o)  -> positions inside x(o, i)
X_O_POS = [0, 3, 4] + list(range(5, 21)) + list(range(69, 88)) + list(range(88, 96))
X_O_NAMES = [X_OI_NAMES[p] for p in X_O_POS]
assert len(X_OI_NAMES) == 120 and len(X_O_POS) == 46 and len(CTX_NAMES) == 19


class FeatureError(Exception):
    pass


# ------------------------------------------------------------------------------------------------ per object
def valid_frames(mask):
    v = np.flatnonzero(np.asarray(mask).astype(bool))
    if len(v) == 0:
        raise FeatureError('object without a valid history frame')
    return v


def path_length(p, V, reading):
    if reading == 'A':
        return math.fsum(float(np.hypot(*(p[V[j + 1]] - p[V[j]]))) for j in range(len(V) - 1))
    if reading == 'B':
        return math.fsum(float(np.hypot(*(p[V[j + 1]] - p[V[j]]))) for j in range(len(V) - 1) if V[j + 1] == V[j] + 1)
    raise ValueError(reading)


def h_vec(traj, mask, reading):
    """h(x), 16 values (draft P3)."""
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
        kp = int(V[-2])
        dv = (pl - p[kp]) / (DT * (kl - kp))
        speed = float(np.hypot(*dv))
        rate = path_length(p, V, reading) / span
    else:
        speed, rate = 0.0, 0.0
    ty = [float(traj[kl, c]) for c in COL_TYPE]
    return np.array([pl[0], pl[1], vavg[0], vavg[1], d[-1], d.min(), d.mean(), ty[0], ty[1], ty[2], speed, rate,
                     float(traj[kl, COL_SIN]), float(traj[kl, COL_COS]), n / PAST, span], dtype=np.float64)


def c_vec(traj, mask):
    """c(x), 8 values at the last valid frame (draft P3)."""
    traj = np.asarray(traj)
    V = valid_frames(mask)
    p = traj[:, 0:2].astype(np.float64)
    kl = int(V[-1])
    if len(V) >= 2:
        kp = int(V[-2])
        dv = (p[kl] - p[kp]) / (DT * (kl - kp))
    else:
        dv = np.zeros(2)
    return np.array([p[kl, 0], p[kl, 1], dv[0], dv[1], float(traj[kl, COL_SIN]), float(traj[kl, COL_COS]),
                     float(traj[kl, COL_LEN]), float(traj[kl, COL_WID])], dtype=np.float64)


def anchor_dist(traj, mask):
    """(anchor valid, anchor-frame planar distance to the ego origin or None)."""
    if not bool(np.asarray(mask)[ANCHOR]):
        return False, None
    xy = np.asarray(traj)[ANCHOR, 0:2].astype(np.float64)
    return True, float(np.hypot(xy[0], xy[1]))


# ------------------------------------------------------------------------------------------------ H_cv
def hcv_scoreable(mask):
    m = np.asarray(mask).astype(bool)
    return bool(m[ANCHOR - 1] and m[ANCHOR])


def hcv_velocity(traj):
    p = np.asarray(traj)[:, 0:2].astype(np.float64)
    return p[ANCHOR], (p[ANCHOR] - p[ANCHOR - 1]) / DT


def hcv_m(traj, ego_traj):
    """m(x) = min over t in [0, 3] s of |r + u t|, r = p20(x) - p20(ego), u = v_x - v_ego (closed form)."""
    px, vx = hcv_velocity(traj)
    pe, ve = hcv_velocity(ego_traj)
    r, u = px - pe, vx - ve
    uu = float(u @ u)
    t = 0.0 if uu == 0.0 else min(max(-float(r @ u) / uu, 0.0), HCV_HORIZON)
    return float(np.hypot(*(r + u * t)))


def hcv_window(s0_trajs, s0_mask, cand_trajs, cand_mask):
    """Per-object m (None when not scoreable), (o*, i*) and s_w (None when the window abstains)."""
    if not hcv_scoreable(s0_mask[0]):
        raise FeatureError('ego not scoreable (frames 19/20)')
    ego = s0_trajs[0]
    m_o = [hcv_m(s0_trajs[s], ego) if hcv_scoreable(s0_mask[s]) else None for s in range(1, K + 1)]
    m_i = [hcv_m(cand_trajs[i], ego) if hcv_scoreable(cand_mask[i]) else None for i in range(len(cand_trajs))]
    o_star = i_star = None
    for s, m in enumerate(m_o, 1):              # slots ascending, strict > keeps the smaller slot on ties
        if m is not None and (o_star is None or m > m_o[o_star - 1]):
            o_star = s
    for i, m in enumerate(m_i):                 # ledger order, strict < keeps the earlier candidate on ties
        if m is not None and (i_star is None or m < m_i[i_star]):
            i_star = i
    s_w = None if o_star is None or i_star is None else m_o[o_star - 1] - m_i[i_star]
    return {'m_o': m_o, 'm_i': m_i, 'o_star': o_star, 'i_star': i_star, 's_w': s_w,
            'n_scoreable_o': sum(m is not None for m in m_o), 'n_scoreable_i': sum(m is not None for m in m_i)}


# ------------------------------------------------------------------------------------------------ per window
def candidate_ranks(cand_trajs, cand_mask, cand_ids):
    """r_i = 14 + 1-based position in the order (anchor valid first, anchor distance ascending, ID UTF-8 bytes)."""
    keys = []
    for i in range(len(cand_ids)):
        ok, d = anchor_dist(cand_trajs[i], cand_mask[i])
        keys.append((0 if ok else 1, d if ok else 0.0, cand_ids[i].encode('utf-8'), i))
    order = sorted(keys)
    r = np.empty(len(cand_ids), dtype=np.int64)
    for pos, key in enumerate(order):
        r[key[3]] = K + 1 + pos
    return r


def ctx_vec(s0_trajs, s0_mask, reading):
    H = np.stack([h_vec(s0_trajs[s], s0_mask[s], reading) for s in range(1, K + 1)])
    ego_t, ego_m = s0_trajs[0], s0_mask[0]
    if not (bool(ego_m[ANCHOR]) and bool(ego_m[ANCHOR - 1])):
        raise FeatureError('ego frames 19/20 not both valid')
    p = np.asarray(ego_t)[:, 0:2].astype(np.float64)
    speed = float(np.hypot(*(p[ANCHOR] - p[ANCHOR - 1]))) / DT
    V = valid_frames(ego_m)
    return np.concatenate([H.mean(axis=0), [speed, path_length(p, V, reading), len(V) / PAST]])


def window_features(w, reading):
    """w: dict with s0_obj_trajs (15,21,39), s0_obj_trajs_mask (15,21), cand_obj_trajs (L,21,39),
    cand_obj_trajs_mask (L,21), slot_ids, cand_ids, N_w, L_w.  Returns x_oi (14 L, 120), x_o (14, 46), index rows."""
    s0t, s0m = np.asarray(w['s0_obj_trajs']), np.asarray(w['s0_obj_trajs_mask']).astype(bool)
    ct, cm = np.asarray(w['cand_obj_trajs']), np.asarray(w['cand_obj_trajs_mask']).astype(bool)
    L, N = int(w['L_w']), int(w['N_w'])
    if L < 1 or N != K + L or len(w['cand_ids']) != L or ct.shape[0] != L:
        raise FeatureError('not an eligible window or inconsistent N_w / L_w')
    if any(x is None for x in w['slot_ids'][:K + 1]):
        raise FeatureError('S0 not full in an eligible window')
    h_o = np.stack([h_vec(s0t[s], s0m[s], reading) for s in range(1, K + 1)])
    h_i = np.stack([h_vec(ct[i], cm[i], reading) for i in range(L)])
    c_o = np.stack([c_vec(s0t[s], s0m[s]) for s in range(1, K + 1)])
    c_i = np.stack([c_vec(ct[i], cm[i]) for i in range(L)])
    ctx = ctx_vec(s0t, s0m, reading)
    r = candidate_ranks(ct, cm, w['cand_ids'])
    o_idx = np.repeat(np.arange(1, K + 1), L)            # ledger order: o ascending, then i in ledger order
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
    """The four CL156 checks for one window; returns a dict of booleans and details."""
    out = {}
    out['finite'] = bool(np.isfinite(feats['x_oi']).all() and np.isfinite(feats['x_o']).all())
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
    bad = [j for j in range(1, len(dv)) if dv[j] < dv[j - 1]]
    out['s0_dist_nondecreasing'] = not bad
    out['s0_dist_ties'] = sum(1 for j in range(1, len(dv)) if dv[j] == dv[j - 1])
    out['s0_anchor_invalid_slots'] = [s for s, x in zip(range(1, K + 1), d) if not x[0]]
    out['r_i_permutation'] = sorted(feats['r_i'].tolist()) == list(range(K + 1, int(w['N_w']) + 1))
    return out


# ------------------------------------------------------------------------------------------------ folds
def fold_table(split_rows):
    """V1.2 section 6.1: per city stratum, ascending SHA256('selector-fold-v1|' + vehicle_day), round robin 0-4."""
    city = {}
    for r in split_rows:
        if city.setdefault(r['vehicle_day'], r['city']) != r['city']:
            raise FeatureError('vehicle_day %s has more than one city' % r['vehicle_day'])
    strata = {}
    for day, c in city.items():
        strata.setdefault(c, []).append(day)
    out = []
    for c in sorted(strata, key=lambda s: s.encode('utf-8')):
        ranked = sorted(strata[c], key=lambda d: (hashlib.sha256((FOLD_PREFIX + d).encode('utf-8')).hexdigest(),
                                                  d.encode('utf-8')))
        for pos, d in enumerate(ranked):
            out.append({'vehicle_day': d, 'city_stratum': c, 'rank_in_stratum': pos, 'fold': pos % N_FOLDS,
                        'sha256': hashlib.sha256((FOLD_PREFIX + d).encode('utf-8')).hexdigest()})
    return out


# ------------------------------------------------------------------------------------------------ driver (241)
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def read_jsonl(path):
    with open(path, encoding='utf-8') as f:
        return [json.loads(line) for line in f if line.strip()]


def load_cache_window(cache_dir, row, keys=('s0_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs', 'cand_obj_trajs_mask')):
    mp = os.path.join(cache_dir, row['meta_file'])
    if sha256_file(mp) != row['meta_sha256']:
        raise FeatureError('cache meta SHA mismatch %s' % mp)
    with open(mp, encoding='utf-8') as f:
        meta = json.load(f)
    arrays = None
    if row.get('npz_file'):
        ap = os.path.join(cache_dir, row['npz_file'])
        if sha256_file(ap) != row['npz_sha256']:
            raise FeatureError('cache npz SHA mismatch %s' % ap)
        with np.load(ap, allow_pickle=False) as z:
            arrays = {k: np.asarray(z[k]) for k in keys}
    return meta, arrays


def column_summary(path, table, names, weights, chunk=100000):
    """min, max, window-equal mean and SD (ddof 0) per column; `weights` sum to the number of windows."""
    X = np.load(path, mmap_mode='r')
    W = float(weights.sum())
    s1 = np.zeros(X.shape[1])
    lo, hi = np.full(X.shape[1], np.inf), np.full(X.shape[1], -np.inf)
    for a0 in range(0, X.shape[0], chunk):
        B = np.asarray(X[a0:a0 + chunk], dtype=np.float64)
        s1 += weights[a0:a0 + chunk] @ B
        lo, hi = np.minimum(lo, B.min(axis=0)), np.maximum(hi, B.max(axis=0))
    mean = s1 / W
    s2 = np.zeros(X.shape[1])
    for a0 in range(0, X.shape[0], chunk):
        B = np.asarray(X[a0:a0 + chunk], dtype=np.float64)
        s2 += weights[a0:a0 + chunk] @ ((B - mean) ** 2)
    sd = np.sqrt(s2 / W)
    return [{'table': table, 'column': c + 1, 'name': n, 'min': float(lo[c]), 'max': float(hi[c]),
             'mean_window_equal': float(mean[c]), 'sd_window_equal_ddof0': float(sd[c])} for c, n in enumerate(names)]


def run(a):
    t0 = time.time()
    hdr = os.path.join(a.cache, 'HEADER.json')
    got = sha256_file(hdr)
    if got != a.cache_header_sha256:
        raise FeatureError('cache HEADER.json SHA %s != %s' % (got, a.cache_header_sha256))
    if sha256_file(a.split_csv) != a.split_sha256:
        raise FeatureError('split file SHA mismatch')
    rows = {r['window_id']: r for r in read_jsonl(os.path.join(a.cache, 'WINDOWS.jsonl'))}
    wids = sorted(rows)
    metas = {}
    for wid in wids:
        metas[wid], _ = load_cache_window(a.cache, dict(rows[wid], npz_file=None))
    elig = [wid for wid in wids if int(metas[wid]['N_w']) > K]
    n_rows = sum(K * int(metas[w]['L_w']) for w in elig)
    os.makedirs(a.out, exist_ok=True)
    mm = {}
    for rd in READINGS:
        mm['x_oi_' + rd] = np.lib.format.open_memmap(os.path.join(a.out, 'x_oi_%s.npy' % rd), 'w+', np.float64, (n_rows, 120))
        mm['x_o_' + rd] = np.lib.format.open_memmap(os.path.join(a.out, 'x_o_%s.npy' % rd), 'w+', np.float64, (len(elig) * K, 46))
    idx_oi = np.lib.format.open_memmap(os.path.join(a.out, 'index_oi.npy'), 'w+', np.int32, (n_rows, 4))   # widx, o, i, r_i
    idx_o = np.lib.format.open_memmap(os.path.join(a.out, 'index_o.npy'), 'w+', np.int32, (len(elig) * K, 2))
    m_o = np.lib.format.open_memmap(os.path.join(a.out, 'hcv_m_o.npy'), 'w+', np.float64, (len(elig), K))
    n_cand = sum(int(metas[w]['L_w']) for w in elig)
    m_i = np.lib.format.open_memmap(os.path.join(a.out, 'hcv_m_i.npy'), 'w+', np.float64, (n_cand,))
    checks = {'windows': len(wids), 'eligible': len(elig), 'rows_x_oi': n_rows, 'candidates': n_cand,
              'finite': True, 'x_o_identical': True, 'r_i_permutation': True, 's0_nonmonotone_windows': [],
              's0_dist_ties': 0, 's0_anchor_invalid_slots': 0, 'windows_with_s0_anchor_invalid': 0,
              'objects': 0, 'objects_single_valid_frame': 0, 'objects_anchor_invalid': 0, 'objects_frame19_invalid': 0,
              'objects_with_gap': 0, 'readingAB_windows_differ': 0, 'readingAB_rows_differ': 0,
              'readingAB_max_abs_diff_by_column': {}, 'max_abs_ts_minus_nominal_s': 0.0,
              'hcv_ego_slot0_could_matter': 0}
    win_rows, hcv_rows = [], []
    acc = {}
    off, coff = 0, 0
    for widx, wid in enumerate(elig):
        meta, arr = load_cache_window(a.cache, rows[wid])
        w = dict(arr, slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=meta['N_w'], L_w=meta['L_w'])
        L = int(meta['L_w'])
        feats = {rd: window_features(w, rd) for rd in READINGS}
        for rd in READINGS:
            ck = mechanical_checks(w, feats[rd])
            checks['finite'] &= ck['finite']
            checks['x_o_identical'] &= ck['x_o_identical']
            checks['r_i_permutation'] &= ck['r_i_permutation']
            if rd == 'A':
                if not ck['s0_dist_nondecreasing']:
                    checks['s0_nonmonotone_windows'].append(wid)
                checks['s0_dist_ties'] += ck['s0_dist_ties']
                checks['s0_anchor_invalid_slots'] += len(ck['s0_anchor_invalid_slots'])
                checks['windows_with_s0_anchor_invalid'] += int(bool(ck['s0_anchor_invalid_slots']))
        n = K * L
        for rd in READINGS:
            mm['x_oi_' + rd][off:off + n] = feats[rd]['x_oi']
            mm['x_o_' + rd][widx * K:(widx + 1) * K] = feats[rd]['x_o']
        dif = np.abs(feats['A']['x_oi'] - feats['B']['x_oi'])
        if dif.any():
            checks['readingAB_windows_differ'] += 1
            checks['readingAB_rows_differ'] += int((dif.max(axis=1) > 0).sum())
            for c in np.flatnonzero(dif.max(axis=0) > 0):
                name = X_OI_NAMES[c]
                checks['readingAB_max_abs_diff_by_column'][name] = max(checks['readingAB_max_abs_diff_by_column'].get(name, 0.0),
                                                                       float(dif[:, c].max()))
        idx_oi[off:off + n] = np.column_stack([np.full(n, widx), feats['A']['o'], feats['A']['i'], feats['A']['r_i'][feats['A']['i']]])
        idx_o[widx * K:(widx + 1) * K] = np.column_stack([np.full(K, widx), np.arange(1, K + 1)])
        # object-level counts and the timestamp column
        for t_, m_ in [(w['s0_obj_trajs'][s], w['s0_obj_trajs_mask'][s]) for s in range(1, K + 1)] + \
                      [(w['cand_obj_trajs'][i], w['cand_obj_trajs_mask'][i]) for i in range(L)]:
            V = valid_frames(m_)
            checks['objects'] += 1
            checks['objects_single_valid_frame'] += int(len(V) == 1)
            checks['objects_anchor_invalid'] += int(not bool(m_[ANCHOR]))
            checks['objects_frame19_invalid'] += int(not bool(m_[ANCHOR - 1]))
            checks['objects_with_gap'] += int(len(V) >= 2 and bool(np.any(np.diff(V) > 1)))
            ts = np.asarray(t_)[V, COL_TS].astype(np.float64)
            checks['max_abs_ts_minus_nominal_s'] = max(checks['max_abs_ts_minus_nominal_s'], float(np.max(np.abs(ts - DT * V))))
        hv = hcv_window(w['s0_obj_trajs'], w['s0_obj_trajs_mask'], w['cand_obj_trajs'], w['cand_obj_trajs_mask'])
        if hv['o_star'] is not None and hv['m_o'][hv['o_star'] - 1] == 0.0:
            checks['hcv_ego_slot0_could_matter'] += 1
        m_o[widx] = [np.nan if x is None else x for x in hv['m_o']]
        m_i[coff:coff + L] = [np.nan if x is None else x for x in hv['m_i']]
        win_rows.append({'widx': widx, 'window_id': wid, 'vehicle_day': meta['vehicle_day'], 'recording_id': meta['recording_id'],
                         'N_w': meta['N_w'], 'L_w': L, 'row_offset': off, 'n_rows': n, 'cand_offset': coff})
        hcv_rows.append({'widx': widx, 'window_id': wid, 'n_scoreable_o': hv['n_scoreable_o'], 'n_scoreable_i': hv['n_scoreable_i'],
                         'o_star': hv['o_star'], 'i_star': hv['i_star'],
                         'i_star_id': meta['cand_ids'][hv['i_star']] if hv['i_star'] is not None else None,
                         's_w': hv['s_w'], 'abstain': int(hv['s_w'] is None)})
        off += n
        coff += L
        if (widx + 1) % 250 == 0:
            print('[cl156] %d / %d windows, %.0f s' % (widx + 1, len(elig), time.time() - t0), flush=True)
    for v in list(mm.values()) + [idx_oi, idx_o, m_o, m_i]:
        v.flush()
    # ---- per-column summaries, window-equal weights (each window weight 1, spread over its rows)
    summ = []
    w_rows = np.concatenate([np.full(K * r['L_w'], 1.0 / (K * r['L_w'])) for r in win_rows])
    for rd in READINGS:
        for table, names, weights in (('x_oi_' + rd, X_OI_NAMES, w_rows), ('x_o_' + rd, X_O_NAMES, np.full(len(win_rows) * K, 1.0 / K))):
            summ.extend(column_summary(os.path.join(a.out, table + '.npy'), table, names, weights))
    # ---- folds
    with open(a.split_csv, newline='', encoding='utf-8') as f:
        split_rows = list(csv.DictReader(f))
    folds = fold_table(split_rows)
    fold_of = {r['vehicle_day']: r['fold'] for r in folds}
    fsum = []
    for k in range(N_FOLDS):
        days = {r['vehicle_day'] for r in folds if r['fold'] == k}
        fsum.append({'fold': k, 'vehicle_days': len(days),
                     'recordings': len({r['recording_id'] for r in split_rows if r['vehicle_day'] in days}),
                     'eligible_windows': sum(1 for r in win_rows if r['vehicle_day'] in days),
                     'all_windows': sum(1 for wid in wids if metas[wid]['vehicle_day'] in days)})
    missing = sorted({metas[w]['vehicle_day'] for w in wids} - set(fold_of))
    if missing:
        raise FeatureError('cache vehicle_days not in the split file: %s' % missing)
    # ---- write
    def wcsv(name, rows_, cols):
        with open(os.path.join(a.out, name), 'w', newline='', encoding='utf-8') as f:
            wr = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
            wr.writeheader()
            for r_ in rows_:
                wr.writerow({k: ('' if r_.get(k) is None else (repr(r_[k]) if isinstance(r_[k], float) else r_[k])) for k in cols})
    wcsv('windows_index.csv', win_rows, ['widx', 'window_id', 'vehicle_day', 'recording_id', 'N_w', 'L_w', 'row_offset', 'n_rows', 'cand_offset'])
    wcsv('hcv_windows.csv', hcv_rows, ['widx', 'window_id', 'n_scoreable_o', 'n_scoreable_i', 'o_star', 'i_star', 'i_star_id', 's_w', 'abstain'])
    wcsv('feature_summary.csv', summ, ['table', 'column', 'name', 'min', 'max', 'mean_window_equal', 'sd_window_equal_ddof0'])
    wcsv('folds.csv', folds, ['vehicle_day', 'city_stratum', 'rank_in_stratum', 'fold', 'sha256'])
    wcsv('fold_summary.csv', fsum, ['fold', 'vehicle_days', 'recordings', 'eligible_windows', 'all_windows'])
    with open(os.path.join(a.out, 'columns.json'), 'w', encoding='utf-8') as f:
        json.dump({'x_oi': X_OI_NAMES, 'x_o': X_O_NAMES, 'x_o_positions_in_x_oi': X_O_POS}, f, indent=1)
    hc = {'eligible': len(hcv_rows), 'scoreable_windows': sum(1 for r in hcv_rows if not r['abstain']),
          'abstain_windows': sum(r['abstain'] for r in hcv_rows),
          'windows_no_scoreable_o': sum(1 for r in hcv_rows if r['n_scoreable_o'] == 0),
          'windows_no_scoreable_i': sum(1 for r in hcv_rows if r['n_scoreable_i'] == 0),
          'windows_no_scoreable_both': sum(1 for r in hcv_rows if r['n_scoreable_o'] == 0 and r['n_scoreable_i'] == 0),
          'scoreable_objects_o': int(sum(r['n_scoreable_o'] for r in hcv_rows)), 'objects_o': len(hcv_rows) * K,
          'scoreable_objects_i': int(sum(r['n_scoreable_i'] for r in hcv_rows)), 'objects_i': n_cand}
    checks['hcv_counts'] = hc
    checks['sum_14_Lw_cache_meta'] = n_rows
    checks['seconds'] = time.time() - t0
    checks['numpy_version'] = np.__version__
    checks['python_version'] = sys.version
    with open(os.path.join(a.out, 'CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(checks, f, indent=1, sort_keys=True, ensure_ascii=False)
    man = {}
    for name in sorted(os.listdir(a.out)):
        p = os.path.join(a.out, name)
        if name == 'MANIFEST.json' or not os.path.isfile(p):
            continue
        ent = {'sha256': sha256_file(p), 'bytes': os.path.getsize(p)}
        if name.endswith('.npy'):
            arr = np.load(p, mmap_mode='r')
            ent.update(rows=int(arr.shape[0]), shape=list(arr.shape), dtype=str(arr.dtype))
        elif name.endswith('.csv'):
            with open(p, encoding='utf-8') as f:
                ent['rows'] = sum(1 for _ in f) - 1
        man[name] = ent
    with open(os.path.join(a.out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=1, sort_keys=True)
    ok = checks['finite'] and checks['x_o_identical'] and checks['r_i_permutation'] and not checks['s0_nonmonotone_windows']
    print('[cl156] done; mechanical checks pass=%s' % ok, file=sys.stderr)
    return 0 if ok else 5


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL156 candidate: label-free policy features, H_cv quantities, folds')
    ap.add_argument('--cache', required=True)
    ap.add_argument('--cache-header-sha256', required=True)
    ap.add_argument('--split-csv', required=True)
    ap.add_argument('--split-sha256', required=True)
    ap.add_argument('--out', required=True)
    return run(ap.parse_args(argv))


if __name__ == '__main__':
    sys.exit(main())
