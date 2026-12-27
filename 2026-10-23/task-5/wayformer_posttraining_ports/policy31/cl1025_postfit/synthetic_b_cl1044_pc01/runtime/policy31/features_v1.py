"""CL162 FREEZE CANDIDATE: policy-stage features of POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md (3e59ed99...) P3 and
the H_cv geometry of P4.  Ported from the CL156 candidate policy_features.py (978469e1..., draft v0.1).

Label-free: reads only cache_v2 (HEADER.json, WINDOWS.jsonl, per-window meta and the four arrays s0_/cand_
obj_trajs[_mask]) and the registered fold table folds.csv (7eba2e8a...).  It never opens a ledger, truth or scoring
output and never calls a predictor.

Changes against the CL156 candidate (v1.0 P3):
 - length / width (c columns 7-8) and the ego valid-frame fraction (ctx column 19) removed: x(o, i) 111, x(o) 43;
 - path length has one reading only: consecutive valid frames joined across gaps (CL156 reading 'A');
 - the ego rate in ctx is the h column 11 algorithm on the ego (last two valid frames);
 - an evaluation window whose ego is invalid at the anchor frame stops the pre-check (FeatureError);
 - H_cv: a window whose ego is not valid at frames 19 and 20 has no scoreable object (H_cv unscoreable, abstains);
   it is no longer an error.
obj_trajs layout: see REPORT_CL156.md section 1.  Frames k = 0..20, anchor 20, t_k = 0.1 (k - 20) s.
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

from .contract import K
from wfledger.history import load_cache_index, load_window

PAST, ANCHOR, DT = 21, 20, 0.1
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


def history_meta(row):
    slots, cands = row['slot_ids'], row['candidate_ids']
    return dict(window_id=row['window_id'], vehicle_day=row['vehicle_day'],
                recording_id=row['key']['recording_id'], slot_ids=slots, cand_ids=cands,
                N_w=sum(x is not None for x in slots) - 1 + len(cands), L_w=len(cands))


def load_cache_window(cache_dir, row, keys=('s0_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs', 'cand_obj_trajs_mask')):
    native = load_window(cache_dir, row)
    src = {**{'s0_' + k: v for k, v in native.s0.items()},
           **{'cand_' + k: v for k, v in native.candidates.items()}}
    if list(native.slot_ids) != list(row['slot_ids']) or list(native.candidate_ids) != list(row['candidate_ids']):
        raise FeatureError('Wayformer native history slot identities differ from index')
    return history_meta(row), {k: src[k] for k in keys}


def wcsv(path, rows, cols):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        wr = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
        wr.writeheader()
        for r in rows:
            wr.writerow({k: ('' if r.get(k) is None else (repr(r[k]) if isinstance(r[k], float) else r[k])) for k in cols})


def write_manifest(out):
    man = {}
    for name in sorted(os.listdir(out)):
        p = os.path.join(out, name)
        if name == 'MANIFEST.json' or not os.path.isfile(p):
            continue
        ent = {'sha256': sha256_file(p), 'bytes': os.path.getsize(p)}
        if name.endswith('.npy'):
            arr = np.load(p, mmap_mode='r')
            ent.update(shape=list(arr.shape), dtype=str(arr.dtype))
        man[name] = ent
    with open(os.path.join(out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=1, sort_keys=True)
    return man


def run(a):
    t0 = time.time()
    index = load_cache_index(a.cache, a.cache_index_sha256)
    if sha256_file(a.folds_csv) != a.folds_sha256:
        raise FeatureError('folds.csv SHA mismatch')
    with open(a.folds_csv, newline='', encoding='utf-8') as f:
        folds = {r['vehicle_day']: r for r in csv.DictReader(f)}
    rows = {r['window_id']: r for r in index['windows']}
    wids = sorted(rows, key=lambda s: s.encode('utf-8'))
    metas = {wid: history_meta(rows[wid]) for wid in wids}
    missing = sorted({metas[w]['vehicle_day'] for w in wids} - set(folds))
    if missing:
        raise FeatureError('cache vehicle_days not in folds.csv: %s' % missing)
    repl = [wid for wid in wids if int(metas[wid]['N_w']) > K]
    n_rows = sum(K * int(metas[w]['L_w']) for w in repl)
    n_cand = sum(int(metas[w]['L_w']) for w in repl)
    os.makedirs(a.out, exist_ok=False)
    x_oi = np.lib.format.open_memmap(os.path.join(a.out, 'x_oi.npy'), 'w+', np.float64, (n_rows, 111))
    x_o = np.lib.format.open_memmap(os.path.join(a.out, 'x_o.npy'), 'w+', np.float64, (len(repl) * K, 43))
    idx_oi = np.lib.format.open_memmap(os.path.join(a.out, 'index_oi.npy'), 'w+', np.int32, (n_rows, 4))  # widx, o, i, r_i
    m_o = np.lib.format.open_memmap(os.path.join(a.out, 'hcv_m_o.npy'), 'w+', np.float64, (len(repl), K))
    m_i = np.lib.format.open_memmap(os.path.join(a.out, 'hcv_m_i.npy'), 'w+', np.float64, (n_cand,))
    checks = {'feature_version': FEATURE_VERSION, 'evaluation_windows': len(wids), 'replaceable_windows': len(repl),
              'rows_x_oi': n_rows, 'rows_x_o': len(repl) * K, 'candidates': n_cand,
              'ego_anchor_invalid_windows': [], 'finite': True, 'x_o_identical': True, 'r_i_permutation': True,
              's0_nonmonotone_windows': [], 's0_dist_ties': 0, 's0_anchor_invalid_slots': 0,
              'windows_with_s0_anchor_invalid': 0, 'ego_with_gap_windows': 0, 'ego_frame19_invalid_windows': 0}
    # pre-check over every evaluation window: ego valid at the anchor frame
    for wid in wids:
        meta, arr = load_cache_window(a.cache, rows[wid], keys=('s0_obj_trajs_mask', 's0_obj_trajs'))
        # Cache projection's v0 uses native anchor velocity, not a difference approximation.
        metas[wid]['ego_speed_t0_mps'] = float(np.hypot(*arr['s0_obj_trajs'][0, ANCHOR, 35:37].astype(np.float64)))
        if not bool(np.asarray(arr['s0_obj_trajs_mask'])[0][ANCHOR]):
            checks['ego_anchor_invalid_windows'].append(wid)
    if checks['ego_anchor_invalid_windows']:
        with open(os.path.join(a.out, 'CHECKS.json'), 'w', encoding='utf-8') as f:
            json.dump(checks, f, indent=1, sort_keys=True)
        raise FeatureError('pre-check: %d windows with the ego invalid at the anchor frame' % len(checks['ego_anchor_invalid_windows']))
    win_rows, hcv_rows = [], []
    off = coff = 0
    for widx, wid in enumerate(repl):
        meta, arr = load_cache_window(a.cache, rows[wid])
        w = dict(arr, slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=meta['N_w'], L_w=meta['L_w'])
        L = int(meta['L_w'])
        ft = window_features(w)
        ck = mechanical_checks(w, ft)
        checks['finite'] &= ck['finite']
        checks['x_o_identical'] &= ck['x_o_identical']
        checks['r_i_permutation'] &= ck['r_i_permutation']
        if not ck['s0_dist_nondecreasing']:
            checks['s0_nonmonotone_windows'].append(wid)
        checks['s0_dist_ties'] += ck['s0_dist_ties']
        checks['s0_anchor_invalid_slots'] += len(ck['s0_anchor_invalid_slots'])
        checks['windows_with_s0_anchor_invalid'] += int(bool(ck['s0_anchor_invalid_slots']))
        em = np.asarray(arr['s0_obj_trajs_mask'])[0].astype(bool)
        Ve = np.flatnonzero(em)
        checks['ego_with_gap_windows'] += int(len(Ve) >= 2 and bool(np.any(np.diff(Ve) > 1)))
        checks['ego_frame19_invalid_windows'] += int(not em[ANCHOR - 1])
        n = K * L
        x_oi[off:off + n] = ft['x_oi']
        x_o[widx * K:(widx + 1) * K] = ft['x_o']
        idx_oi[off:off + n] = np.column_stack([np.full(n, widx), ft['o'], ft['i'], ft['r_i'][ft['i']]])
        hv = hcv_window(arr['s0_obj_trajs'], arr['s0_obj_trajs_mask'], arr['cand_obj_trajs'], arr['cand_obj_trajs_mask'])
        m_o[widx] = [np.nan if x is None else x for x in hv['m_o']]
        m_i[coff:coff + L] = [np.nan if x is None else x for x in hv['m_i']]
        win_rows.append({'widx': widx, 'window_id': wid, 'vehicle_day': meta['vehicle_day'],
                         'recording_id': meta['recording_id'], 'N_w': meta['N_w'], 'L_w': L, 'row_offset': off,
                         'n_rows': n, 'cand_offset': coff})
        hcv_rows.append({'widx': widx, 'window_id': wid, 'ego_scoreable': int(hv['ego_scoreable']),
                         'n_scoreable_o': hv['n_scoreable_o'], 'n_scoreable_i': hv['n_scoreable_i'],
                         'o_star': hv['o_star'], 'i_star': hv['i_star'], 's_w': hv['s_w'],
                         'unscoreable': int(hv['s_w'] is None)})
        off += n
        coff += L
        if (widx + 1) % 250 == 0:
            print('[cl162-features] %d / %d windows, %.0f s' % (widx + 1, len(repl), time.time() - t0), flush=True)
    for v in (x_oi, x_o, idx_oi, m_o, m_i):
        v.flush()
    widx_of = {r['window_id']: r['widx'] for r in win_rows}
    eval_rows = []
    for wid in wids:
        m = metas[wid]
        fr = folds[m['vehicle_day']]
        eval_rows.append({'window_id': wid, 'vehicle_day': m['vehicle_day'], 'recording_id': m['recording_id'],
                          'city_stratum': fr['city_stratum'], 'fold': int(fr['fold']), 'N_w': int(m['N_w']),
                          'L_w': int(m['L_w']), 'replaceable': int(int(m['N_w']) > K), 'widx': widx_of.get(wid, -1),
                          'ego_speed_t0_mps': float(m['ego_speed_t0_mps'])})
    wcsv(os.path.join(a.out, 'windows_index.csv'), win_rows,
         ['widx', 'window_id', 'vehicle_day', 'recording_id', 'N_w', 'L_w', 'row_offset', 'n_rows', 'cand_offset'])
    wcsv(os.path.join(a.out, 'eval_windows.csv'), eval_rows,
         ['window_id', 'vehicle_day', 'recording_id', 'city_stratum', 'fold', 'N_w', 'L_w', 'replaceable', 'widx',
          'ego_speed_t0_mps'])
    wcsv(os.path.join(a.out, 'hcv_windows.csv'), hcv_rows,
         ['widx', 'window_id', 'ego_scoreable', 'n_scoreable_o', 'n_scoreable_i', 'o_star', 'i_star', 's_w', 'unscoreable'])
    write_column_list(os.path.join(a.out, 'columns_v1_0.csv'))
    checks['hcv_counts'] = {'replaceable': len(hcv_rows), 'scoreable_windows': sum(1 for r in hcv_rows if not r['unscoreable']),
                            'unscoreable_windows': sum(r['unscoreable'] for r in hcv_rows),
                            'windows_ego_not_scoreable': sum(1 for r in hcv_rows if not r['ego_scoreable']),
                            'windows_no_scoreable_o': sum(1 for r in hcv_rows if r['n_scoreable_o'] == 0),
                            'windows_no_scoreable_i': sum(1 for r in hcv_rows if r['n_scoreable_i'] == 0)}
    folds_eval = {}
    for r in eval_rows:
        f_ = folds_eval.setdefault(r['fold'], {'days': set(), 'recordings': set(), 'replaceable': 0, 'evaluation': 0})
        f_['days'].add(r['vehicle_day']); f_['recordings'].add(r['recording_id'])
        f_['replaceable'] += r['replaceable']; f_['evaluation'] += 1
    checks['folds'] = {str(k): {'days': len(v['days']), 'recordings': len(v['recordings']), 'replaceable': v['replaceable'],
                                'evaluation': v['evaluation']} for k, v in sorted(folds_eval.items())}
    checks['seconds'] = time.time() - t0
    checks['numpy_version'] = np.__version__
    checks['python_version'] = sys.version
    with open(os.path.join(a.out, 'CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(checks, f, indent=1, sort_keys=True, ensure_ascii=False)
    write_manifest(a.out)
    ok = (checks['finite'] and checks['x_o_identical'] and checks['r_i_permutation']
          and not checks['s0_nonmonotone_windows'] and not checks['ego_anchor_invalid_windows'])
    print('[cl162-features] done; mechanical checks pass=%s' % ok, file=sys.stderr)
    return 0 if ok else 5


def write_column_list(path):
    rows = [{'table': 'x_oi', 'position': j, 'name': n, 'definition': d} for j, (n, d) in enumerate(X_OI_COLS)]
    rows += [{'table': 'x_o', 'position': j, 'name': X_OI_NAMES[p], 'definition': 'x_oi position %d' % p}
             for j, p in enumerate(X_O_POS)]
    wcsv(path, rows, ['table', 'position', 'name', 'definition'])


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL162: v1.0 label-free policy features, H_cv geometry, column list')
    ap.add_argument('--cache', required=True)
    ap.add_argument('--cache-index-sha256', required=True)
    ap.add_argument('--folds-csv', required=True)
    ap.add_argument('--folds-sha256', required=True)
    ap.add_argument('--out', required=True)
    return run(ap.parse_args(argv))


if __name__ == '__main__':
    sys.exit(main())
