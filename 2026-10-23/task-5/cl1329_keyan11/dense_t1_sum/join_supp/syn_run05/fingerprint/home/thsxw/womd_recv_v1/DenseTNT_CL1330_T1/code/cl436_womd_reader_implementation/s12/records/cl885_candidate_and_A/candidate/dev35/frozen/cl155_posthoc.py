"""CL155: seed-2 POST-HOC EXPLORATORY analyses (not registered analyses) and an extreme-case listing.

Specification: PROMPT_CL155_seed2_posthoc_analyses.md (1fe0f4ab...) + PROMPT_CL155_SUPPLEMENT_01.md (499b7b9c...;
it wins where the two differ).  Registration addenda 01/02 for context.

Inputs: CL151 actions.csv / windows.csv, CL152 window_quantities.csv (cross-check only), the seed-2 ledger
(stored probabilities and trajectories), cache_v2 (history-only object features).  No new model forward.  Dev truth
is read only through cl131.scoring.H5Truth (purpose 'scoring'), fields center_gt_trajs / center_gt_trajs_mask, to get
the per-action probability-weighted ADE (ego_scorer's own per-mode ADE), as in CL152.

Conventions: D = J(S0) - J(a) in mm; Top-1 ADE is the main metric (analyses 1, 2, 3, 5, cases); analysis 4 uses
Top-1 ADE, probability-weighted ADE and minADE@6.  Three-level aggregation window -> recording -> vehicle-day, equal
day weight (ego_scorer.aggregate) over the windows where a quantity is defined.  Quantiles: numpy.quantile linear.
Ties: earliest in ledger order (o slot ascending, then i in ledger order = object-ID UTF-8 byte order).
Support windows: L_w >= 1.  Caliber (i): support windows only; (ii): all windows, L_w = 0 windows set to 0.
"""
import argparse
import csv
import json
import math
import os
import sys
import time

import numpy as np

from cl131 import cache_build as CB
from cl131 import ledger as L
from cl131 import scoring as SC
from cl131 import semantics as S
from cl131.common import A, A_S0, A_DEL, A_REP, SCORE_FRAMES, InvariantFailed, load_json, sha256_file

M_REF = 3.2495481599264366          # 1 % of the seed-2 S0 Top-1 ADE day-equal mean (temporary reference line)
NS = (1, 2, 4, 8, 16, 32)
REPS = 200
SEED_HEAD = (20261113, 155)
COMMON_MIN_LW = 32
TOP_PCTS = (0.01, 0.05, 0.10, 0.25)
N_CASES = 20
QUANTS = (('min', 0.0), ('Q1', 0.25), ('median', 0.5), ('Q3', 0.75), ('max', 1.0))
METRICS = ('top1', 'pw', 'min')
METRIC_LABEL = {'top1': 'Top-1 ADE', 'pw': 'prob-weighted ADE', 'min': 'minADE@6'}
A4_ROWS = (('best_top1', 'best swap under Top-1 ADE'), ('best_pw', 'best swap under prob-weighted ADE'),
           ('best_min', 'best swap under minADE@6'), ('same_mode', 'best same-mode swap (Top-1 ADE)'),
           ('best_del', 'best policy-legal deletion (Top-1 ADE)'))
REGISTERED = {
    'actions': 'c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be',
    'windows': '01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe',
    'cl152_windows': 'bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767',
}
RECON = {'H': 63.99400844873285, 'pw': 49.75534369391765, 'min': 26.531948697536627}
TOL_RECON = 1e-9
TOL_J_MM = 1e-6
TOL_PSUM = 1e-6


# ------------------------------------------------------------------------------------------------ inputs
def iter_action_groups(path):
    seen = set()
    with open(path, newline='', encoding='utf-8') as f:
        cur, buf = None, []
        for r in csv.DictReader(f):
            if r['window_id'] != cur:
                if buf:
                    yield cur, buf
                if r['window_id'] in seen:
                    raise InvariantFailed('actions.csv: window %s is not contiguous' % r['window_id'])
                seen.add(r['window_id'])
                cur, buf = r['window_id'], []
            buf.append(r)
        if buf:
            yield cur, buf


def iter_ledger_windows(ledger_dir, cache_dir):
    lrows = L._ledger_rows(ledger_dir)
    _, crows = CB.cache_index(cache_dir)
    if set(lrows) != set(crows):
        raise InvariantFailed('ledger and cache window sets differ')
    for widx, wid in enumerate(sorted(lrows)):
        arrays, side = L.load_shard(ledger_dir, lrows[wid])
        meta, carr = CB.load_window(cache_dir, crows[wid])
        if side['window_id'] != wid or meta['window_id'] != wid:
            raise InvariantFailed('%s: ledger/cache window id mismatch' % wid)
        feats = {k: np.asarray(carr[k]) for k in ('feat_dist_t0_m', 'feat_cur_valid', 'feat_hist_valid_frames')}
        yield widx, wid, arrays, side, meta, feats, lrows[wid]


def read_csv_checked(path, want):
    got = sha256_file(path)
    if want and got != want:
        raise InvariantFailed('%s SHA %s != %s' % (path, got, want))
    with open(path, newline='', encoding='utf-8') as f:
        return {r['window_id']: r for r in csv.DictReader(f)}


# ------------------------------------------------------------------------------------------------ helpers
def first_best(idx, gains, o, ii):
    """Earliest (o asc, i asc) index among `idx` with the maximum gain; None if no candidate or max <= 0."""
    if len(idx) == 0:
        return None
    g = gains[idx]
    best = float(g.max())
    if best <= 0:
        return None
    tied = [int(j) for j in idx if gains[j] == best]
    return min(tied, key=lambda j: (int(o[j]), int(ii[j])))


def first_worst(idx, gains, o, ii):
    if len(idx) == 0:
        return None
    worst = float(gains[idx].min())
    tied = [int(j) for j in idx if gains[j] == worst]
    return min(tied, key=lambda j: (int(o[j]), int(ii[j])))


def sample_curve(colmax, colmin, widx, n, reps=REPS):
    """Mean over `reps` draws of H^(n) = max(0, max D) and W^(n) = max(0, max(J(a)-J(S0))) on 14*n swaps."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([SEED_HEAD[0], SEED_HEAD[1], int(widx), int(n)])))
    hs, ws = [], []
    for _ in range(reps):
        pick = rng.choice(len(colmax), size=n, replace=False)
        hs.append(max(0.0, float(np.max(colmax[pick]))))
        ws.append(max(0.0, float(np.max(-colmin[pick]))))
    return math.fsum(hs) / reps, math.fsum(ws) / reps


def boundary(nv, L_w, fd, fv):
    """CL152 / addendum 01 rule: o = last S0 slot; i = nearest anchor-valid candidate by cache distance (ties: ledger
    order); returns (o, i) or None when L_w = 0 or the distance is undefined."""
    if L_w == 0:
        return None
    ob = nv - 1
    cv, cd = fv[nv - 1:], fd[nv - 1:]
    if not bool(fv[ob - 1]) or not cv.any():
        return None
    dmin = float(np.min(cd[cv]))
    ib = [i for i in range(L_w) if cv[i] and float(cd[i]) == dmin][0]
    return ob, ib


# ------------------------------------------------------------------------------------------------ per window
def window_calc(ES, widx, arrays, side, meta, feats, gt, mask, acts):
    wid = side['window_id']
    kind = np.asarray(arrays['a_type']).astype(np.int64)
    o = np.asarray(arrays['o_slot']).astype(np.int64)
    ii = np.asarray(arrays['i_index']).astype(np.int64)
    probs = np.asarray(arrays['probs'])
    traj = np.asarray(arrays['traj'])[..., :2]
    n = len(kind)
    slot_ids, cand_ids = side['slot_ids'], side['cand_ids']
    nv, L_w = S.n_valid(slot_ids), len(cand_ids)
    if list(meta['slot_ids']) != list(slot_ids) or list(meta['cand_ids']) != list(cand_ids):
        raise InvariantFailed('%s: cache and ledger slot/candidate ids differ' % wid)
    fid = list(meta['feat_ids'])
    if fid != list(slot_ids[1:nv]) + list(cand_ids):
        raise InvariantFailed('%s: feat_ids layout' % wid)
    fd = np.asarray(feats['feat_dist_t0_m'], dtype=np.float64)
    fv = np.asarray(feats['feat_cur_valid']).astype(bool)
    fh = np.asarray(feats['feat_hist_valid_frames']).astype(np.int64)
    if len(acts) != n:
        raise InvariantFailed('%s: %d actions.csv rows for %d ledger actions' % (wid, len(acts), n))
    m30 = np.asarray(mask)[:SCORE_FRAMES]
    if not np.all(m30.astype(bool)):
        raise InvariantFailed('%s: not all 30 scoring frames valid' % wid)
    Jt, Jm, Jp = np.empty(n), np.empty(n), np.empty(n)
    top1 = np.empty(n, dtype=np.int64)
    gdel, gfill = [None] * n, [None] * n
    chk = {'max_abs_dJ_top1_mm': 0.0, 'max_abs_psum_minus_1': 0.0}
    for j in range(n):
        r = acts[j]
        want_i = cand_ids[int(ii[j])] if ii[j] >= 0 else ''
        if r['window_id'] != wid or int(r['a_type']) != int(kind[j]) or int(r['o_slot']) != int(o[j]) or r['i_id'] != want_i:
            raise InvariantFailed('%s action %d: actions.csv row does not match the ledger action' % (wid, j))
        m = ES.multimodal_metrics(traj[j], probs[j], gt, m30)
        p = np.asarray(probs[j], dtype=np.float64)
        dps = abs(math.fsum(p.tolist()) - 1.0)
        chk['max_abs_psum_minus_1'] = max(chk['max_abs_psum_minus_1'], dps)
        if dps > TOL_PSUM:
            raise InvariantFailed('%s action %d: probabilities sum to 1%+.3g' % (wid, j, dps))
        Jt[j], Jm[j], top1[j] = float(r['J_top1_mm']), float(r['minADE_mm']), int(r['top1_mode'])
        dj = abs(m['top1_ade'] - Jt[j])
        chk['max_abs_dJ_top1_mm'] = max(chk['max_abs_dJ_top1_mm'], dj)
        if dj > TOL_J_MM or abs(m['min_ade'] - Jm[j]) > TOL_J_MM or m['top1_mode'] != top1[j]:
            raise InvariantFailed('%s action %d: recomputed metrics differ from actions.csv' % (wid, j))
        Jp[j] = math.fsum(float(p[k]) * float(m['per_mode_ade'][k]) for k in range(len(p)))
        if kind[j] == A_REP:
            gdel[j], gfill[j] = float(r['G_del_mm']), float(r['G_fill_mm'])
    s0 = int(np.flatnonzero(kind == A_S0)[0])
    m0 = int(top1[s0])
    swap_idx = np.flatnonzero(kind == A_REP)
    del_idx = np.flatnonzero(kind == A_DEL)
    D = {'top1': Jt[s0] - Jt, 'pw': Jp[s0] - Jp, 'min': Jm[s0] - Jm}
    Dt = D['top1']
    support = L_w >= 1
    if support and (nv != A or len(swap_idx) != (nv - 1) * L_w):
        raise InvariantFailed('%s: support window structure' % wid)
    H = max(0.0, float(Dt[swap_idx].max())) if support else 0.0
    W = max(0.0, float((-Dt[swap_idx]).max())) if support else 0.0
    row = {'window_id': wid, 'widx': widx, 'vehicle_day': meta['vehicle_day'], 'recording_id': meta['recording_id'],
           'L_w': L_w, 'n_occ': nv - 1, 'N_w': int(meta['N_w']), 'v0_mps': float(meta['ego_speed_t0_mps']),
           'S0_top1': float(Jt[s0]), 'support': int(support), 'H': H, 'W': W,
           'H_pw': max(0.0, float(D['pw'][swap_idx].max())) if support else 0.0,
           'H_min': max(0.0, float(D['min'][swap_idx].max())) if support else 0.0}
    for k in ('f_pos', 'f_neg', 'f_mid', 'gap', 'q10', 'q50', 'q90', 'q99', 'f_90', 'f_50', 'n_90', 'n_50', 'rel_gap',
              'R', 'C', 'row_star', 'col_star', 'cls', 'ostar_is_delmax'):
        row[k] = None
    row['H_gt_m'] = int(H > M_REF)
    row['Gdel_star'], row['Gfill_star'] = 0.0, 0.0
    for n_ in NS:
        row['Hn%d' % n_], row['Wn%d' % n_] = None, None
    cases = {}
    a_star = None
    if support:
        Ds = Dt[swap_idx]
        N = len(Ds)
        # ---- analysis 1
        row['f_pos'] = int(np.sum(Ds > M_REF)) / N
        row['f_neg'] = int(np.sum(Ds < -M_REF)) / N
        row['f_mid'] = 1.0 - row['f_pos'] - row['f_neg']
        srt = np.sort(Ds)[::-1]
        row['gap'] = float(srt[0] - srt[1])
        q = np.quantile(Ds, [0.10, 0.50, 0.90, 0.99])
        row['q10'], row['q50'], row['q90'], row['q99'] = (float(x) for x in q)
        if H > M_REF:
            row['n_90'] = int(np.sum(Ds >= 0.9 * H))
            row['n_50'] = int(np.sum(Ds >= 0.5 * H))
            row['f_90'], row['f_50'] = row['n_90'] / N, row['n_50'] / N
            row['rel_gap'] = row['gap'] / H
        # ---- matrix (row o = 1..14, column i in ledger order)
        Mx = np.full((nv - 1, L_w), np.nan)
        for j in swap_idx:
            Mx[o[j] - 1, ii[j]] = Dt[j]
        if np.isnan(Mx).any():
            raise InvariantFailed('%s: swap grid incomplete' % wid)
        # ---- analysis 2
        colmax, colmin = Mx.max(axis=0), Mx.min(axis=0)
        for n_ in NS:
            if L_w >= n_:
                row['Hn%d' % n_], row['Wn%d' % n_] = sample_curve(colmax, colmin, widx, n_)
        # ---- analysis 3
        row['R'] = max(0.0, float(Mx.mean(axis=1).max()))
        row['C'] = max(0.0, float(Mx.mean(axis=0).max()))
        a_star = first_best(swap_idx, Dt, o, ii)
        if (a_star is not None) != (H > 0):
            raise InvariantFailed('%s: oracle action vs H' % wid)
        if a_star is not None:
            os_, is_ = int(o[a_star]), int(ii[a_star])
            row['Gdel_star'], row['Gfill_star'] = gdel[a_star], gfill[a_star]
            row['cls'] = ('+' if gdel[a_star] > 0 else '-') + ('+' if gfill[a_star] > 0 else '-')
            dmax = float(Dt[del_idx].max())
            o_delmax = min(int(o[j]) for j in del_idx if Dt[j] == dmax)
            row['ostar_is_delmax'] = int(o_delmax == os_)
            row['row_star'] = float(Mx[os_ - 1].mean())
            row['col_star'] = float(Mx[:, is_].mean())
    # ---- analysis 4
    same_idx = np.array([j for j in swap_idx if top1[j] == m0], dtype=np.int64)
    acts4 = {'best_top1': first_best(swap_idx, D['top1'], o, ii), 'best_pw': first_best(swap_idx, D['pw'], o, ii),
             'best_min': first_best(swap_idx, D['min'], o, ii), 'same_mode': first_best(same_idx, D['top1'], o, ii),
             'best_del': first_best(del_idx, D['top1'], o, ii) if int(meta['N_w']) > A - 1 else None}
    if (int(meta['N_w']) > A - 1) != support:
        raise InvariantFailed('%s: N_w > K and L_w >= 1 disagree' % wid)
    for r_, j in acts4.items():
        row['abst_' + r_] = int(j is None)
        for b in METRICS:
            row['g_%s_%s' % (r_, b)] = 0.0 if j is None else float(D[b][j])
    # ---- extreme-case material (Top-1)
    def case(j):
        oj, ij = int(o[j]), int(ii[j])
        oi_feat, ii_feat = oj - 1, (nv - 1) + ij
        i_id = cand_ids[ij]
        return {'window_id': wid, 'L_w': L_w, 'n_occ': nv - 1, 'v0_mps': float(meta['ego_speed_t0_mps']), 'o_slot': oj,
                'o_id': slot_ids[oj], 'i_id': i_id, 'J_S0_mm': float(Jt[s0]), 'J_a_mm': float(Jt[j]),
                'D_mm': float(Dt[j]), 'top1_switch': int(top1[j] != m0), 'G_del_mm': gdel[j], 'G_fill_mm': gfill[j],
                'o_hist_valid_frames': int(fh[oi_feat]), 'o_anchor_valid': int(fv[oi_feat]),
                'o_anchor_dist_m': float(fd[oi_feat]) if fv[oi_feat] else None,
                'i_hist_valid_frames': int(fh[ii_feat]), 'i_anchor_valid': int(fv[ii_feat]),
                'i_anchor_dist_m': float(fd[ii_feat]) if fv[ii_feat] else None,
                'check_i_not_in_S0': int(i_id not in set(slot_ids[1:nv])), 'check_i_in_candidates': int(i_id in set(cand_ids)),
                'check_o_slot_occupied': int(1 <= oj < nv)}
    if support:
        if a_star is not None:
            cases['H'] = dict(case(a_star), rank_value=H)
        if W > 0:
            cases['W'] = dict(case(first_worst(swap_idx, Dt, o, ii)), rank_value=W)
        b = boundary(nv, L_w, fd, fv)
        row['b_D'] = None
        if b is not None:
            jb = [j for j in swap_idx if o[j] == b[0] and ii[j] == b[1]]
            if len(jb) != 1:
                raise InvariantFailed('%s: boundary swap not unique' % wid)
            row['b_D'] = float(Dt[jb[0]])
            cases['B'] = dict(case(jb[0]), rank_value=abs(row['b_D']))
    else:
        row['b_D'] = None
    return row, cases, chk


# ------------------------------------------------------------------------------------------------ aggregation
def agg(ES, rows, field):
    rows = [r for r in rows if r[field] is not None]
    if not rows:
        return None
    a = ES.aggregate([{'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day'],
                       'recording_id': r['recording_id'], field: r[field]} for r in rows], field)
    return {'total': a['total'], 'days': {k[0]: v for k, v in a['days'].items()}, 'n_windows': a['n_windows'],
            'n_days': a['n_days']}


COLUMNS = ['table', 'item', 'metric', 'caliber', 'stratum', 'stat', 'value', 'n_windows', 'n_days', 'note']


class Out:
    def __init__(self, ES, rows):
        self.ES, self.rows, self.t = ES, rows, {k: [] for k in range(1, 6)}

    def put(self, t, item, stat, value, n_windows, n_days, metric='Top-1 ADE', caliber='', stratum='all', note=''):
        self.t[t].append({'table': t, 'item': item, 'metric': metric, 'caliber': caliber, 'stratum': stratum, 'stat': stat,
                          'value': value, 'n_windows': n_windows, 'n_days': n_days, 'note': note})

    def mean(self, t, item, field, rows=None, caliber='', metric='Top-1 ADE', stratum='all', note=''):
        a = agg(self.ES, self.rows if rows is None else rows, field)
        self.put(t, item, 'day-equal mean', a['total'] if a else None, a['n_windows'] if a else 0,
                 a['n_days'] if a else 0, metric, caliber, stratum, note)
        return a

    def dist(self, t, item, field, rows, caliber='', note='window distribution, numpy.quantile linear'):
        vals = [r[field] for r in rows if r[field] is not None]
        days = {r['vehicle_day'] for r in rows if r[field] is not None}
        x = np.array(vals, dtype=np.float64)
        for name, q in QUANTS:
            self.put(t, item, name, float(np.quantile(x, q)) if len(x) else None, len(x), len(days), caliber=caliber,
                     note=note)

    def share(self, t, item, ind, rows, caliber):
        k = sum(1 for r in rows if ind(r))
        days = {r['vehicle_day'] for r in rows}
        self.put(t, item, 'count', k, len(rows), len(days), caliber=caliber)
        self.put(t, item, 'share (window count ratio)', k / len(rows) if rows else None, len(rows), len(days), caliber=caliber)
        a = agg(self.ES, [dict(r, _ind=int(bool(ind(r)))) for r in rows], '_ind')
        self.put(t, item, 'share (day-equal mean of 0/1 indicator)', a['total'] if a else None, len(rows), len(days),
                 caliber=caliber)


def weights(rows):
    days = {}
    for r in rows:
        days.setdefault(r['vehicle_day'], {}).setdefault(r['recording_id'], []).append(r['window_id'])
    w = {}
    nd = len(days)
    for d, recs in days.items():
        for rec, wids in recs.items():
            for wid in wids:
                w[wid] = 1.0 / nd / len(recs) / len(wids)
    return w


def concentration(out, t, rows, field, total, label):
    om = weights(rows)
    c = sorted(((om[r['window_id']] * r[field], r['window_id']) for r in rows), key=lambda x: (-x[0], x[1]))
    csum = math.fsum(v for v, _ in c)
    N = len(rows)
    nd = len({r['vehicle_day'] for r in rows})
    out.put(t, '%s: sum of c_w = omega_w * %s_w' % (label, label), 'value', csum, N, nd)
    day_of = {r['window_id']: r['vehicle_day'] for r in rows}
    for p in TOP_PCTS:
        k = math.ceil(p * N)
        out.put(t, '%s: share of %s-bar from the top %g%% windows by c_w' % (label, label, 100 * p), 'share',
                math.fsum(v for v, _ in c[:k]) / total, k, len({day_of[w] for _, w in c[:k]}),
                note='k = ceil(%g * %d) = %d' % (p, N, k))
    acc, k50 = 0.0, None
    for k, (v, _) in enumerate(c, 1):
        acc += v
        if acc >= 0.5 * total:
            k50 = k
            break
    out.put(t, '%s: windows needed to reach 50%% of %s-bar' % (label, label), 'count', k50, N, nd)
    a = agg(out.ES, rows, field)
    dm = np.array([v for _, v in sorted(a['days'].items())], dtype=np.float64)
    for name, q in QUANTS:
        out.put(t, '%s: day means' % label, name, float(np.quantile(dm, q)), N, len(dm),
                note='numpy.quantile linear over vehicle-days')
    top5 = np.sort(dm)[::-1][:5]
    out.put(t, '%s: share of %s-bar from the 5 days with the largest day mean' % (label, label), 'share',
            math.fsum(top5.tolist()) / math.fsum(dm.tolist()), N, len(dm))
    loo = [math.fsum(np.delete(dm, k).tolist()) / (len(dm) - 1) for k in range(len(dm))]
    out.put(t, '%s: leave-one-day-out %s-bar' % (label, label), 'min', min(loo), N, len(dm) - 1)
    out.put(t, '%s: leave-one-day-out %s-bar' % (label, label), 'max', max(loo), N, len(dm) - 1)
    return csum


def build(ES, rows, cases):
    out = Out(ES, rows)
    sup = [r for r in rows if r['support']]
    hm = [r for r in sup if r['H'] > M_REF]
    # ================= table 1: analysis 1
    for f in ('f_pos', 'f_neg', 'f_mid', 'gap', 'q10', 'q50', 'q90', 'q99'):
        out.mean(1, f, f, sup, caliber='(i)', note='support windows')
    for f in ('f_90', 'f_50', 'n_90', 'n_50', 'rel_gap'):
        out.mean(1, f, f, hm, caliber='(i)', note='windows with H_w > m')
    for f, rr in (('f_pos', sup), ('f_neg', sup), ('gap', sup), ('f_90', hm), ('n_90', hm), ('rel_gap', hm)):
        out.dist(1, f + ' distribution', f, rr, caliber='(i)')
    out.share(1, 'H_w > m', lambda r: r['H'] > M_REF, sup, '(i)')
    out.share(1, 'H_w > m', lambda r: r['H'] > M_REF, rows, '(ii)')
    out.put(1, 'support windows with H_w <= m', 'count', sum(1 for r in sup if r['H'] <= M_REF), len(sup),
            len({r['vehicle_day'] for r in sup}))
    out.put(1, 'support windows with f_pos = 0', 'count', sum(1 for r in sup if r['f_pos'] == 0), len(sup),
            len({r['vehicle_day'] for r in sup}))
    # ================= table 2: analysis 2
    common = [r for r in sup if r['L_w'] >= COMMON_MIN_LW]
    for n_ in NS:
        own = [r for r in sup if r['L_w'] >= n_]
        out.mean(2, 'own support (L_w >= n): H^(n)', 'Hn%d' % n_, own, caliber='(i)', stratum='n=%d' % n_)
        out.mean(2, 'own support (L_w >= n): W^(n)', 'Wn%d' % n_, own, caliber='(i)', stratum='n=%d' % n_)
    for n_ in NS:
        out.mean(2, 'common support (L_w >= 32): H^(n)', 'Hn%d' % n_, common, caliber='(i)', stratum='n=%d' % n_)
        out.mean(2, 'common support (L_w >= 32): W^(n)', 'Wn%d' % n_, common, caliber='(i)', stratum='n=%d' % n_)
    out.mean(2, 'common support (L_w >= 32): H with all candidates', 'H', common, caliber='(i)', stratum='all candidates')
    out.mean(2, 'common support (L_w >= 32): W with all candidates', 'W', common, caliber='(i)', stratum='all candidates')
    c1, c2 = (float(x) for x in np.quantile(np.array([r['S0_top1'] for r in common]), [1.0 / 3.0, 2.0 / 3.0])) \
        if common else (None, None)
    out.put(2, 'S0 loss tertile cut points on the common support', 'c1', c1, len(common), len({r['vehicle_day'] for r in common}),
            note='numpy.quantile linear at 1/3')
    out.put(2, 'S0 loss tertile cut points on the common support', 'c2', c2, len(common), len({r['vehicle_day'] for r in common}),
            note='numpy.quantile linear at 2/3')
    if common:
        layers = (('S0 < c1', lambda r: r['S0_top1'] < c1), ('c1 <= S0 < c2', lambda r: c1 <= r['S0_top1'] < c2),
                  ('S0 >= c2', lambda r: r['S0_top1'] >= c2))
        for name, f in layers:
            lr = [r for r in common if f(r)]
            out.put(2, 'S0 tertile layer', 'windows', len(lr), len(lr), len({r['vehicle_day'] for r in lr}), stratum=name)
            for n_ in NS:
                out.mean(2, 'S0 tertile layer: H^(n)', 'Hn%d' % n_, lr, caliber='(i)', stratum='%s; n=%d' % (name, n_))
                out.mean(2, 'S0 tertile layer: W^(n)', 'Wn%d' % n_, lr, caliber='(i)', stratum='%s; n=%d' % (name, n_))
            out.mean(2, 'S0 tertile layer: H with all candidates', 'H', lr, caliber='(i)', stratum=name)
            out.mean(2, 'S0 tertile layer: W with all candidates', 'W', lr, caliber='(i)', stratum=name)
    # ================= table 3: analysis 3
    hp = [r for r in rows if r['H'] > 0]
    aH = out.mean(3, 'H-bar', 'H', rows, caliber='(ii)')
    gd = out.mean(3, 'G_del(o*)', 'Gdel_star', rows, caliber='(ii)', note='0 when H_w <= 0 or L_w = 0')
    gf = out.mean(3, 'G_fill(o*, i*)', 'Gfill_star', rows, caliber='(ii)', note='0 when H_w <= 0 or L_w = 0')
    for cls, name in (('++', 'G_del > 0, G_fill > 0'), ('+-', 'G_del > 0, G_fill <= 0'),
                      ('-+', 'G_del <= 0, G_fill > 0'), ('--', 'G_del <= 0, G_fill <= 0')):
        k = sum(1 for r in hp if r['cls'] == cls)
        out.put(3, 'class ' + name, 'windows (among H_w > 0)', k, len(hp), len({r['vehicle_day'] for r in hp}), stratum=cls)
        a = agg(out.ES, [dict(r, _c=r['H'] if r['cls'] == cls else 0.0) for r in rows], '_c')
        out.put(3, 'class ' + name, 'contribution to H-bar (day-equal mean, others 0)', a['total'], a['n_windows'],
                a['n_days'], caliber='(ii)', stratum=cls)
        out.put(3, 'class ' + name, 'share of H-bar', a['total'] / aH['total'], a['n_windows'], a['n_days'],
                caliber='(ii)', stratum=cls)
    out.share(3, 'o* is the slot with the largest deletion gain', lambda r: r['ostar_is_delmax'] == 1, hp, 'H_w > 0')
    rr_ii = [dict(r, R=r['R'] if r['support'] else 0.0, C=r['C'] if r['support'] else 0.0) for r in rows]
    aR = agg(out.ES, rr_ii, 'R')
    aC = agg(out.ES, rr_ii, 'C')
    out.put(3, 'R_w (best row mean)', 'day-equal mean', aR['total'], aR['n_windows'], aR['n_days'], caliber='(ii)')
    out.mean(3, 'R_w (best row mean)', 'R', sup, caliber='(i)')
    out.put(3, 'C_w (best column mean)', 'day-equal mean', aC['total'], aC['n_windows'], aC['n_days'], caliber='(ii)')
    out.mean(3, 'C_w (best column mean)', 'C', sup, caliber='(i)')
    out.put(3, 'R-bar / H-bar', 'ratio of means', aR['total'] / aH['total'], aR['n_windows'], aR['n_days'], caliber='(ii)')
    out.put(3, 'C-bar / H-bar', 'ratio of means', aC['total'] / aH['total'], aC['n_windows'], aC['n_days'], caliber='(ii)')
    out.mean(3, 'mean of D(o*, i) over i (row of a*)', 'row_star', hp, caliber='(i), H_w > 0 windows', note='not clipped')
    out.mean(3, 'mean of D(o, i*) over o (column of a*)', 'col_star', hp, caliber='(i), H_w > 0 windows', note='not clipped')
    # ================= table 4: analysis 4
    diag = {}
    for r_, label in A4_ROWS:
        na = sum(1 for r in rows if not r['abst_' + r_])
        for b in METRICS:
            a = out.mean(4, label, 'g_%s_%s' % (r_, b), rows, caliber='(ii)', metric=METRIC_LABEL[b],
                         note='abstention = 0')
            diag[(r_, b)] = a['total']
            out.put(4, label, 'windows with gain < 0', sum(1 for r in rows if not r['abst_' + r_] and r['g_%s_%s' % (r_, b)] < 0),
                    len(rows), len({r['vehicle_day'] for r in rows}), metric=METRIC_LABEL[b])
        out.put(4, label, 'windows without abstention', na, len(rows), len({r['vehicle_day'] for r in rows}), metric='-')
    # ================= table 5: analysis 5
    aW = agg(ES, rows, 'W')
    csum_H = concentration(out, 5, rows, 'H', aH['total'], 'H')
    csum_W = concentration(out, 5, rows, 'W', aW['total'], 'W')
    # ================= table 6: cases
    t6 = []
    for g, key in (('H', 'H'), ('W', 'W'), ('B', 'B')):
        pool = sorted(((c[key]['rank_value'], wid) for wid, c in cases.items() if key in c), key=lambda x: (-x[0], x[1]))
        for rank, (_, wid) in enumerate(pool[:N_CASES], 1):
            t6.append(dict(cases[wid][key], group={'H': 'largest H_w: optimal swap', 'W': 'largest W_w: worst swap',
                                                  'B': 'largest |D(b_w)|: boundary swap'}[g], rank=rank))
    recon = {
        'H_bar_ii': {'script': aH['total'], 'target': RECON['H'], 'abs_diff': abs(aH['total'] - RECON['H'])},
        'Gdel_plus_Gfill': {'script': gd['total'] + gf['total'], 'target': aH['total'],
                            'abs_diff': abs(gd['total'] + gf['total'] - aH['total'])},
        'A4_diag_top1': {'script': diag[('best_top1', 'top1')], 'target': aH['total'],
                         'abs_diff': abs(diag[('best_top1', 'top1')] - aH['total'])},
        'A4_diag_pw': {'script': diag[('best_pw', 'pw')], 'target': RECON['pw'],
                       'abs_diff': abs(diag[('best_pw', 'pw')] - RECON['pw'])},
        'A4_diag_min': {'script': diag[('best_min', 'min')], 'target': RECON['min'],
                        'abs_diff': abs(diag[('best_min', 'min')] - RECON['min'])},
        'sum_c_w_H': {'script': csum_H, 'target': aH['total'], 'abs_diff': abs(csum_H - aH['total'])},
        'sum_c_w_W': {'script': csum_W, 'target': aW['total'], 'abs_diff': abs(csum_W - aW['total'])},
    }
    recon['ok'] = all(v['abs_diff'] <= TOL_RECON for k, v in recon.items() if k != 'sum_c_w_W')
    legality = {'cases': len(t6), 'failed': [(c['group'], c['rank'], c['window_id']) for c in t6
                                              if not (c['check_i_not_in_S0'] and c['check_i_in_candidates']
                                                      and c['check_o_slot_occupied'])]}
    return out, t6, recon, legality


# ------------------------------------------------------------------------------------------------ driver
def process(ES, windows_iter, action_groups, truth, windows_csv=None, cl152=None, log=print):
    rows, cases = [], {}
    checks = {'max_abs_dJ_top1_mm': 0.0, 'max_abs_psum_minus_1': 0.0, 'n_actions': 0, 'cl152_mismatch_windows': 0,
              'cl152_max_abs_diff_mm': 0.0, 'windows_csv_max_abs_dH_mm': 0.0}
    t0 = time.time()
    for k, (widx, wid, arrays, side, meta, feats, lrow) in enumerate(windows_iter):
        gwid, acts = next(action_groups, (None, None))
        if gwid != wid or int(lrow['n_actions']) != len(acts):
            raise InvariantFailed('%s: actions.csv / ledger index mismatch' % wid)
        gt, mask = truth.get(wid)
        row, cs, chk = window_calc(ES, widx, arrays, side, meta, feats, gt, mask, acts)
        for key in ('max_abs_dJ_top1_mm', 'max_abs_psum_minus_1'):
            checks[key] = max(checks[key], chk[key])
        checks['n_actions'] += len(acts)
        if windows_csv is not None:
            checks['windows_csv_max_abs_dH_mm'] = max(checks['windows_csv_max_abs_dH_mm'],
                                                      abs(float(windows_csv[wid]['H_w_mm']) - row['H']))
        if cl152 is not None:
            w = cl152[wid]
            diffs = [abs(float(w['H_top1']) - row['H']), abs(float(w['W_top1']) - row['W']),
                     abs(float(w['H_pw']) - row['H_pw']), abs(float(w['H_min']) - row['H_min'])]
            for f, mine in (('b_D', row['b_D']),):
                if (w[f] == '') != (mine is None):
                    diffs.append(float('inf'))
                elif mine is not None:
                    diffs.append(abs(float(w[f]) - mine))
            dmax = max(diffs)
            checks['cl152_max_abs_diff_mm'] = max(checks['cl152_max_abs_diff_mm'], dmax)
            checks['cl152_mismatch_windows'] += int(dmax > TOL_RECON)
        rows.append(row)
        cases[wid] = cs
        if log and (k + 1) % 250 == 0:
            log('[cl155] %d windows, %.0f s' % (k + 1, time.time() - t0))
    if next(action_groups, None) is not None:
        raise InvariantFailed('actions.csv has windows beyond the ledger')
    return rows, cases, checks


def _fmt(v):
    if v is None:
        return ''
    if isinstance(v, float):
        return repr(v)
    return str(v)


def write_csv(path, rows, columns):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(columns)
        for r in rows:
            w.writerow([_fmt(r.get(c)) for c in columns])


T6_COLUMNS = ['group', 'rank', 'rank_value', 'window_id', 'L_w', 'n_occ', 'v0_mps', 'o_slot', 'o_id', 'i_id', 'J_S0_mm',
              'J_a_mm', 'D_mm', 'top1_switch', 'G_del_mm', 'G_fill_mm', 'o_hist_valid_frames', 'o_anchor_valid',
              'o_anchor_dist_m', 'i_hist_valid_frames', 'i_anchor_valid', 'i_anchor_dist_m', 'check_i_not_in_S0',
              'check_i_in_candidates', 'check_o_slot_occupied']
TABLE_FILES = {1: 'T1_A1_good_action_width.csv', 2: 'T2_A2_candidate_count.csv', 3: 'T3_A3_optimal_action.csv',
               4: 'T4_A4_cross_metric.csv', 5: 'T5_A5_concentration.csv'}


def write_outputs(out_dir, out, t6, recon, legality, checks, extra):
    for t, name in TABLE_FILES.items():
        write_csv(os.path.join(out_dir, name), out.t[t], COLUMNS)
    write_csv(os.path.join(out_dir, 'T6_extreme_cases.csv'), t6, T6_COLUMNS)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump({'reconcile': recon, 'legality': legality, 'checks': checks, **extra}, f, indent=1, sort_keys=True,
                  ensure_ascii=False)


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL155 post-hoc exploratory analyses (seed 2)')
    for k in ('ledger', 'cache', 'windows', 'cl152-windows', 'actions', 'h5', 'scorer-dir', 'dev-unlock-json', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    ES = SC.load_ego_scorer(a.scorer_dir)
    wcsv = read_csv_checked(a.windows, REGISTERED['windows'])
    c152 = read_csv_checked(a.cl152_windows, REGISTERED['cl152_windows'])
    got = sha256_file(a.actions)
    if got != REGISTERED['actions']:
        raise InvariantFailed('actions.csv SHA %s != %s' % (got, REGISTERED['actions']))
    header = load_json(os.path.join(a.ledger, 'HEADER.json'))
    truth = SC.H5Truth(header['split'], a.h5, a.cache, 'scoring', load_json(a.dev_unlock_json))
    os.makedirs(a.out, exist_ok=True)
    rows, cases, checks = process(ES, iter_ledger_windows(a.ledger, a.cache), iter_action_groups(a.actions), truth,
                                  wcsv, c152)
    if set(wcsv) != {r['window_id'] for r in rows}:
        raise InvariantFailed('windows.csv window set differs')
    out, t6, recon, legality = build(ES, rows, cases)
    ks = [math.ceil(p * len(rows)) for p in TOP_PCTS]
    write_outputs(a.out, out, t6, recon, legality, checks,
                  {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'truth_gate': truth.gate,
                   'numpy_version': np.__version__, 'python_version': sys.version, 'windows': len(rows), 'top_k': ks})
    print('[cl155] reconcile ok=%s legality failures=%d' % (recon['ok'], len(legality['failed'])), file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
