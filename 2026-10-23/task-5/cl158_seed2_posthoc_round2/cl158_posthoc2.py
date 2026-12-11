"""CL158: seed-2 second batch of POST-HOC EXPLORATORY analyses (three; not registered analyses).

Specification: PROMPT_CL158_seed2_posthoc_round2.md (354fc75b...) under registration addendum 03 (ebd3ebac...).
Method, conventions and deliverables are inherited from CL155 (PROMPT_CL155_seed2_posthoc_analyses.md 1fe0f4ab... and
PROMPT_CL155_SUPPLEMENT_01.md 499b7b9c...).

  A (jia):  swap vs deletion vs union, per support window.
  B (yi):   decomposition of the worst swap; fill effect on the worst deletion (and the best deletion as contrast).
  C (bing): Top-1 headroom when the secondary metrics may not get worse.

Inputs: the seed-2 ledger (stored probabilities and trajectories), cache_v2 metadata, CL151 actions.csv, CL152
window_quantities.csv / BANDS.json / T2_B2.csv and CL155 T4_A4_cross_metric.csv (cross-checks and reconciliation targets).
No predictor is called.  Dev truth is read only through cl131.scoring.H5Truth (purpose 'scoring'), fields
center_gt_trajs / center_gt_trajs_mask, to recompute the per-action probability-weighted ADE (ego_scorer's own per-mode
ADE), exactly as CL152 / CL155 did.

Conventions: D = J(S0) - J(a) in mm; D = G_del + G_fill (actions.csv columns G_del_mm / G_fill_mm).  Support windows:
N_w > 14 (= L_w >= 1).  Caliber (i): support windows only; (ii): all windows, other windows 0.  Three-level aggregation
window -> recording -> vehicle-day with equal day weight (ego_scorer.aggregate) over the windows where a quantity is
defined.  Ties: earliest in ledger order (o slot ascending, then i in ledger order); among deletions the smaller slot.
Window distributions: min / Q1 / median / Q3 / max by numpy.quantile (linear).  m = 3.2495481599264366 mm.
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
K_SLOTS = A - 1                     # 14
QUANTS = (('min', 0.0), ('Q1', 0.25), ('median', 0.5), ('Q3', 0.75), ('max', 1.0))
METRICS = ('top1', 'pw', 'min')
METRIC_LABEL = {'top1': 'Top-1 ADE', 'pw': 'prob-weighted ADE', 'min': 'minADE@6'}
CONSTRAINTS = (('pw', 'D_pw >= -eps_pw'), ('min', 'D_min >= -eps_min'), ('both', 'D_pw >= -eps_pw and D_min >= -eps_min'))
TOLS = ('a', 'b', 'c')
REGISTERED = {
    'actions': 'c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be',
    'cl152_windows': 'bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767',
    'cl152_bands': '434a29d66dbeca9781ba9d17376fabc25add9af6dcb15e026cbbbe8e0cfdc0c5',
    'cl152_t2': '4c3d96c354419cffbc4b7a37e913fd2f67228943d20457fb4e2cc6ca96535994',
    'cl155_t4': '10089f6cf4ebacc63cf8d97d193aba32c01df1a2c17afffc89c33d1aee04df7f',
}
BANDS_KEYS = {'H': '1|H (oracle headroom)|Top-1 ADE|all',
              'Hdel': '1|H^del (policy-legal deletion oracle)|Top-1 ADE|all',
              'Hcomb': '1|H^{comb} (swaps + policy-legal deletions)|Top-1 ADE|all',
              'Hdelall': '1|H^{del,all} (all-slot deletion reference, B9)|Top-1 ADE|all',
              'W': '2|W (worst loss)|Top-1 ADE|all'}
CL155_ROWS = {'top1': 'best swap under Top-1 ADE', 'pw': 'best swap under prob-weighted ADE',
              'min': 'best swap under minADE@6'}
TOL_RECON = 1e-9
TOL_J_MM = 1e-6
TOL_PSUM = 1e-6
# per-window columns compared with CL152 window_quantities.csv
CL152_COMPARE = (('H_top1', 'H'), ('W_top1', 'W'), ('Hdel_top1', 'Hd'), ('Hdelall_top1', 'Hdelall'), ('Hcomb_top1', 'Hc'),
                 ('H_pw', 'H_pw'), ('W_pw', 'W_pw'), ('Hdel_pw', 'Hd_pw'), ('Hdelall_pw', 'Hdelall_pw'),
                 ('Hcomb_pw', 'Hcomb_pw'), ('H_min', 'H_min'), ('W_min', 'W_min'), ('Hdel_min', 'Hd_min'),
                 ('Hdelall_min', 'Hdelall_min'), ('Hcomb_min', 'Hcomb_min'),
                 ('S0_top1', 'S0_top1'), ('S0_pw', 'S0_pw'), ('S0_min', 'S0_min'))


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
    for wid in sorted(lrows):
        arrays, side = L.load_shard(ledger_dir, lrows[wid])
        meta, _ = CB.load_window(cache_dir, dict(crows[wid], npz_file=None))      # metadata only
        if side['window_id'] != wid or meta['window_id'] != wid:
            raise InvariantFailed('%s: ledger/cache window id mismatch' % wid)
        yield wid, arrays, side, meta, lrows[wid]


def checked_path(path, want):
    got = sha256_file(path)
    if want and got != want:
        raise InvariantFailed('%s SHA %s != %s' % (path, got, want))
    return path


def read_targets(bands_path, t2_path, t4_path):
    """Reconciliation targets, read from the SHA-checked CL152 / CL155 result files."""
    bands = load_json(checked_path(bands_path, REGISTERED['cl152_bands']))
    t = {('bands', k): float(bands[key]['theta_hat']) for k, key in BANDS_KEYS.items()}
    with open(checked_path(t2_path, REGISTERED['cl152_t2']), newline='', encoding='utf-8') as f:
        w = [r for r in csv.DictReader(f) if r['item'] == 'W (worst loss)' and r['metric'] == 'Top-1 ADE'
             and r['stat'] == 'day-equal mean']
    if len(w) != 1:
        raise InvariantFailed('CL152 T2_B2.csv: W row not unique')
    t[('t2', 'W')] = float(w[0]['value'])
    with open(checked_path(t4_path, REGISTERED['cl155_t4']), newline='', encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f) if r['stat'] == 'day-equal mean']
    for a, label in CL155_ROWS.items():
        for b in METRICS:
            hit = [r for r in rows if r['item'] == label and r['metric'] == METRIC_LABEL[b]]
            if len(hit) != 1:
                raise InvariantFailed('CL155 T4: %s / %s not unique' % (label, b))
            t[('cl155', a, b)] = float(hit[0]['value'])
    return t


def read_cl152_windows(path):
    with open(checked_path(path, REGISTERED['cl152_windows']), newline='', encoding='utf-8') as f:
        return {r['window_id']: r for r in csv.DictReader(f)}


# ------------------------------------------------------------------------------------------------ helpers
def pos_max(x):
    return max(0.0, float(np.max(x))) if len(x) else 0.0


def pick(Dt, allowed=None):
    """Index (row-major = ledger order) of the largest Dt among `allowed`, earliest on ties; None if nothing is
    allowed or the largest gain is <= 0 (abstention)."""
    if allowed is None:
        cand = Dt
    else:
        if not allowed.any():
            return None
        cand = np.where(allowed, Dt, -np.inf)
    j = int(np.argmax(cand))
    return j if cand[j] > 0 else None


def category(h, hd):
    """Analysis A item 3: 1 = H > Hd + m; 2 = Hd > H + m; 3 = |H - Hd| <= m and max > m; 4 = both <= m."""
    if h > hd + M_REF:
        return 1
    if hd > h + M_REF:
        return 2
    return 3 if max(h, hd) > M_REF else 4


# ------------------------------------------------------------------------------------------------ per window
def window_calc(ES, arrays, side, meta, gt, mask, acts):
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
    if len(acts) != n:
        raise InvariantFailed('%s: %d actions.csv rows for %d ledger actions' % (wid, len(acts), n))
    m30 = np.asarray(mask)[:SCORE_FRAMES]
    if not np.all(m30.astype(bool)):
        raise InvariantFailed('%s: not all 30 scoring frames valid' % wid)
    Jt, Jm, Jp = np.empty(n), np.empty(n), np.empty(n)
    top1 = np.empty(n, dtype=np.int64)
    gdel_csv, gfill_csv = np.full(n, np.nan), np.full(n, np.nan)
    chk = {'max_abs_dJ_top1_mm': 0.0, 'max_abs_dminADE_mm': 0.0, 'max_abs_psum_minus_1': 0.0,
           'max_abs_Gdel_swap_vs_deletion_mm': 0.0, 'max_abs_T6_residual_mm': 0.0}
    for j in range(n):
        r = acts[j]
        want_i = cand_ids[int(ii[j])] if ii[j] >= 0 else ''
        if r['window_id'] != wid or int(r['a_type']) != int(kind[j]) or int(r['o_slot']) != int(o[j]) or r['i_id'] != want_i:
            raise InvariantFailed('%s action %d: actions.csv row does not match the ledger action' % (wid, j))
        mm = ES.multimodal_metrics(traj[j], probs[j], gt, m30)
        p = np.asarray(probs[j], dtype=np.float64)
        dps = abs(math.fsum(p.tolist()) - 1.0)
        chk['max_abs_psum_minus_1'] = max(chk['max_abs_psum_minus_1'], dps)
        if dps > TOL_PSUM:
            raise InvariantFailed('%s action %d: probabilities sum to 1%+.3g' % (wid, j, dps))
        Jt[j], Jm[j], top1[j] = float(r['J_top1_mm']), float(r['minADE_mm']), int(r['top1_mode'])
        dj, dm = abs(mm['top1_ade'] - Jt[j]), abs(mm['min_ade'] - Jm[j])
        chk['max_abs_dJ_top1_mm'] = max(chk['max_abs_dJ_top1_mm'], dj)
        chk['max_abs_dminADE_mm'] = max(chk['max_abs_dminADE_mm'], dm)
        if dj > TOL_J_MM or dm > TOL_J_MM or mm['top1_mode'] != top1[j]:
            raise InvariantFailed('%s action %d: recomputed metrics differ from actions.csv' % (wid, j))
        Jp[j] = math.fsum(float(p[k]) * float(mm['per_mode_ade'][k]) for k in range(len(p)))
        if kind[j] == A_REP:
            gdel_csv[j], gfill_csv[j] = float(r['G_del_mm']), float(r['G_fill_mm'])
    s0 = int(np.flatnonzero(kind == A_S0)[0])
    D = {'top1': Jt[s0] - Jt, 'pw': Jp[s0] - Jp, 'min': Jm[s0] - Jm}
    Dt = D['top1']
    swap_idx = np.flatnonzero(kind == A_REP)
    del_idx = np.flatnonzero(kind == A_DEL)
    N_w = int(meta['N_w'])
    support = N_w > K_SLOTS
    if support != (L_w >= 1):
        raise InvariantFailed('%s: N_w > 14 and L_w >= 1 disagree' % wid)
    if [int(o[j]) for j in del_idx] != list(range(1, nv)):
        raise InvariantFailed('%s: deletions are not one per occupied slot in slot order' % wid)
    if support and (nv != A or len(swap_idx) != K_SLOTS * L_w):
        raise InvariantFailed('%s: support window structure' % wid)
    row = {'window_id': wid, 'vehicle_day': meta['vehicle_day'], 'recording_id': meta['recording_id'], 'N_w': N_w,
           'L_w': L_w, 'n_occ': nv - 1, 'support': int(support),
           'S0_top1': float(Jt[s0]), 'S0_pw': float(Jp[s0]), 'S0_min': float(Jm[s0])}
    # deletion gains by slot (all occupied slots; the 14 deletions on support windows)
    gdel = {b: D[b][del_idx] for b in METRICS}
    row['Hdelall'] = pos_max(gdel['top1'])
    for b in ('pw', 'min'):
        row['Hdelall_' + b] = pos_max(gdel[b])
    for k in ('Hd_' + b for b in ('pw', 'min')):
        row[k] = 0.0
    for k in ('H_minus_Hd', 'cls_minus', 'ominus_is_od', 'Rm', 'Cm', 'd5', 'd6'):
        row[k] = None
    for k in ('negGdel_od', 'fill_mean_od', 'frac_fill_pos_od', 'frac_fill_neg_od', 'frac_half_od', 'fill_max_od',
              'Gdel_ob', 'fill_mean_ob', 'frac_fill_neg_ob', 'frac_half_ob', 'fill_min_ob'):
        row[k] = None
    row['negGdel_minus'], row['negGfill_minus'] = 0.0, 0.0
    mats = None
    if support:
        shape = (K_SLOTS, L_w)
        Mt, Mp, Mm, Gd, Gf = (np.full(shape, np.nan) for _ in range(5))
        for j in swap_idx:
            r_, c_ = o[j] - 1, ii[j]
            Mt[r_, c_], Mp[r_, c_], Mm[r_, c_] = Dt[j], D['pw'][j], D['min'][j]
            Gd[r_, c_], Gf[r_, c_] = gdel_csv[j], gfill_csv[j]
        if any(np.isnan(x).any() for x in (Mt, Mp, Mm, Gd, Gf)):
            raise InvariantFailed('%s: swap grid incomplete' % wid)
        gd = gdel['top1']                                         # slot 1..14 in slot order
        chk['max_abs_Gdel_swap_vs_deletion_mm'] = float(np.max(np.abs(Gd - gd[:, None])))
        chk['max_abs_T6_residual_mm'] = float(np.max(np.abs(Mt - (Gd + Gf))))
        H, Hd = pos_max(Mt.ravel()), pos_max(gd)
        row.update(H=H, Hd=Hd, Hc=max(H, Hd), W=max(0.0, float(-Mt.min())), H_minus_Hd=H - Hd)
        for b, M_ in (('pw', Mp), ('min', Mm)):
            row['H_' + b], row['W_' + b] = pos_max(M_.ravel()), max(0.0, float(-M_.min()))
            row['Hd_' + b] = pos_max(gdel[b])
        # ---- analysis B
        o_d, o_b = int(np.argmin(gd)), int(np.argmax(gd))      # row index = slot - 1; first occurrence = smaller slot
        jm = int(np.argmin(Mt.ravel()))                          # worst swap, earliest in ledger order
        om, im = divmod(jm, L_w)
        if row['W'] > 0:
            row['negGdel_minus'], row['negGfill_minus'] = -float(Gd[om, im]), -float(Gf[om, im])
            row['cls_minus'] = ('-' if Gd[om, im] < 0 else '+') + ('-' if Gf[om, im] < 0 else '+')
            row['ominus_is_od'] = int(om == o_d)
        row['o_minus'], row['o_d'], row['o_b'] = om + 1, o_d + 1, o_b + 1
        row['Rm'] = max(0.0, -float(Mt.mean(axis=1).min()))
        row['Cm'] = max(0.0, -float(Mt.mean(axis=0).min()))
        row['d5'] = int(gd[o_d] < -M_REF)
        if row['d5']:
            g, f, d = float(gd[o_d]), Gf[o_d], Mt[o_d]
            row.update(negGdel_od=-g, fill_mean_od=float(f.mean()), frac_fill_pos_od=float(np.mean(f > M_REF)),
                       frac_fill_neg_od=float(np.mean(f < -M_REF)), frac_half_od=float(np.mean(d >= 0.5 * g)),
                       fill_max_od=float(f.max()))
        row['d6'] = int(gd[o_b] > M_REF)
        if row['d6']:
            g, f, d = float(gd[o_b]), Gf[o_b], Mt[o_b]
            row.update(Gdel_ob=g, fill_mean_ob=float(f.mean()), frac_fill_neg_ob=float(np.mean(f < -M_REF)),
                       frac_half_ob=float(np.mean(d <= 0.5 * g)), fill_min_ob=float(f.min()))
        mats = (Mt.ravel().copy(), Mp.ravel().copy(), Mm.ravel().copy())
    else:
        row.update(H=0.0, Hd=0.0, Hc=0.0, W=0.0, H_pw=0.0, W_pw=0.0, H_min=0.0, W_min=0.0)
        row['o_minus'] = row['o_d'] = row['o_b'] = None
    row['Hc_all'] = max(row['H'], row['Hdelall'])
    row['Hcomb_pw'] = max(row['H_pw'], row['Hd_pw'])
    row['Hcomb_min'] = max(row['H_min'], row['Hd_min'])
    for tag, hd in (('', row['Hd']), ('_all', row['Hdelall'])):
        row['pos_H_Hd' + tag] = max(0.0, row['H'] - hd)
        row['pos_Hd_H' + tag] = max(0.0, hd - row['H'])
    row['cat'] = category(row['H'], row['Hd']) if support else None
    row['cat_all'] = category(row['H'], row['Hdelall'])
    return row, mats, chk


# ------------------------------------------------------------------------------------------------ analysis C
def constrained_rows(rows, mats, eps_c):
    """Adds, per window, the chosen action's (Top-1, pw, min) gains for 'none', the 3 x 3 constraint/tolerance grid and
    the CL155-style best swap under each metric.  Non-support windows abstain everywhere."""
    eps = {'a': (0.0, 0.0), 'b': (M_REF, M_REF), 'c': eps_c}
    for r in rows:
        mt = mats.get(r['window_id'])
        sel = {}
        if mt is None:
            sel = {k: None for k in ['none', 'best_pw', 'best_min'] + ['%s_%s' % (s, t) for s, _ in CONSTRAINTS for t in TOLS]}
        else:
            Dt, Dp, Dm = mt
            sel['none'] = pick(Dt)
            sel['best_pw'] = pick(Dp)
            sel['best_min'] = pick(Dm)
            for t in TOLS:
                ep, em = eps[t]
                ok_p, ok_m = Dp >= -ep, Dm >= -em
                for s, allowed in (('pw', ok_p), ('min', ok_m), ('both', ok_p & ok_m)):
                    sel['%s_%s' % (s, t)] = pick(Dt, allowed)
        for k, j in sel.items():
            r['abst_' + k] = int(j is None)
            r['idx_' + k] = j
            for b, arr in zip(METRICS, mt if mt is not None else (None, None, None)):
                r['g_%s_%s' % (k, b)] = 0.0 if j is None else float(arr[j])
        r['Hk_none'] = r['g_none_top1']


# ------------------------------------------------------------------------------------------------ aggregation
def agg(ES, rows, field):
    rows = [r for r in rows if r.get(field) is not None]
    if not rows:
        return None
    a = ES.aggregate([{'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day'],
                       'recording_id': r['recording_id'], field: r[field]} for r in rows], field)
    return {'total': a['total'], 'n_windows': a['n_windows'], 'n_days': a['n_days']}


COLUMNS = ['table', 'item', 'metric', 'caliber', 'stratum', 'stat', 'value', 'n_windows', 'n_days', 'note']


class Out:
    def __init__(self, ES):
        self.ES, self.t = ES, {k: [] for k in (1, 2, 3)}

    def put(self, t, item, stat, value, n_windows, n_days, metric='Top-1 ADE', caliber='', stratum='all', note=''):
        self.t[t].append({'table': t, 'item': item, 'metric': metric, 'caliber': caliber, 'stratum': stratum, 'stat': stat,
                          'value': value, 'n_windows': n_windows, 'n_days': n_days, 'note': note})

    def mean(self, t, item, field, rows, caliber='', metric='Top-1 ADE', stratum='all', note=''):
        a = agg(self.ES, rows, field)
        self.put(t, item, 'day-equal mean', a['total'] if a else None, a['n_windows'] if a else 0, a['n_days'] if a else 0,
                 metric, caliber, stratum, note)
        return a

    def dist(self, t, item, field, rows, caliber='', stratum='all', note='window distribution, numpy.quantile linear'):
        vals = [r[field] for r in rows if r.get(field) is not None]
        days = {r['vehicle_day'] for r in rows if r.get(field) is not None}
        x = np.array(vals, dtype=np.float64)
        for name, q in QUANTS:
            self.put(t, item, name, float(np.quantile(x, q)) if len(x) else None, len(x), len(days), caliber=caliber,
                     stratum=stratum, note=note)

    def share(self, t, item, ind, rows, caliber, stratum='all', note=''):
        k = sum(1 for r in rows if ind(r))
        days = {r['vehicle_day'] for r in rows}
        self.put(t, item, 'count', k, len(rows), len(days), caliber=caliber, stratum=stratum, note=note)
        self.put(t, item, 'share (window count ratio)', k / len(rows) if rows else None, len(rows), len(days),
                 caliber=caliber, stratum=stratum, note=note)
        a = agg(self.ES, [dict(r, _ind=int(bool(ind(r)))) for r in rows], '_ind')
        self.put(t, item, 'share (day-equal mean of 0/1 indicator)', a['total'] if a else None, len(rows), len(days),
                 caliber=caliber, stratum=stratum, note=note)

    def count(self, t, item, rows, stat='windows', **kw):
        self.put(t, item, stat, len(rows), len(rows), len({r['vehicle_day'] for r in rows}), **kw)


CATS = ((1, 'H_w > Hd_w + m'), (2, 'Hd_w > H_w + m'), (3, '|H_w - Hd_w| <= m and max(H_w, Hd_w) > m'),
        (4, 'H_w <= m and Hd_w <= m'))
CLASSES = (('--', 'G_del(o-) < 0, G_fill(o-, i-) < 0'), ('-+', 'G_del(o-) < 0, G_fill(o-, i-) >= 0'),
           ('+-', 'G_del(o-) >= 0, G_fill(o-, i-) < 0'), ('++', 'G_del(o-) >= 0, G_fill(o-, i-) >= 0'))


def build(ES, rows, mats, targets):
    out = Out(ES)
    sup = [r for r in rows if r['support']]
    nd_all = len({r['vehicle_day'] for r in rows})
    # ================= table 1: analysis A
    aH = out.mean(1, 'H-bar', 'H', rows, caliber='(ii)', stratum='deletions on support windows only')
    aHd = out.mean(1, 'Hd-bar (policy-legal deletions)', 'Hd', rows, caliber='(ii)', stratum='deletions on support windows only')
    aHc = out.mean(1, 'Hc-bar = mean of max(H_w, Hd_w)', 'Hc', rows, caliber='(ii)', stratum='deletions on support windows only')
    out.mean(1, 'mean of (H_w - Hd_w)+', 'pos_H_Hd', rows, caliber='(ii)', stratum='deletions on support windows only')
    out.mean(1, 'mean of (Hd_w - H_w)+', 'pos_Hd_H', rows, caliber='(ii)', stratum='deletions on support windows only')
    for c, name in CATS:
        out.share(1, 'category %d: %s' % (c, name), lambda r, c=c: r['cat'] == c, sup, 'support (2,455)',
                  stratum='deletions on support windows only')
    out.dist(1, 'H_w - Hd_w distribution', 'H_minus_Hd', sup, caliber='support windows')
    aH2 = out.mean(1, 'H-bar', 'H', rows, caliber='(ii)', stratum='all-slot deletions on all windows',
                   note='H_w = 0 on N_w <= 14')
    aHda = out.mean(1, 'Hd_all-bar (all-slot deletion reference)', 'Hdelall', rows, caliber='(ii)',
                    stratum='all-slot deletions on all windows', note='n_occ = 0 -> 0')
    out.mean(1, 'Hc_all-bar = mean of max(H_w, Hd_all_w)', 'Hc_all', rows, caliber='(ii)',
             stratum='all-slot deletions on all windows')
    out.mean(1, 'mean of (H_w - Hd_all_w)+', 'pos_H_Hd_all', rows, caliber='(ii)', stratum='all-slot deletions on all windows')
    out.mean(1, 'mean of (Hd_all_w - H_w)+', 'pos_Hd_H_all', rows, caliber='(ii)', stratum='all-slot deletions on all windows')
    for c, name in CATS:
        out.share(1, 'category %d: %s' % (c, name.replace('Hd_w', 'Hd_all_w')), lambda r, c=c: r['cat_all'] == c, rows,
                  'all windows (2,915)', stratum='all-slot deletions on all windows')
    # ================= table 2: analysis B
    wpos = [r for r in rows if r['W'] > 0]
    aW = out.mean(2, 'W-bar', 'W', rows, caliber='(ii)')
    aW1 = out.mean(2, 'W-bar', 'W', sup, caliber='(i)')
    out.count(2, 'windows with W_w > 0', wpos)
    out.count(2, 'support windows with W_w = 0', [r for r in sup if r['W'] == 0])
    agd = out.mean(2, '-G_del(o-)', 'negGdel_minus', rows, caliber='(ii)', note='0 when W_w = 0 or N_w <= 14')
    agf = out.mean(2, '-G_fill(o-, i-)', 'negGfill_minus', rows, caliber='(ii)', note='0 when W_w = 0 or N_w <= 14')
    for cls, name in CLASSES:
        k = [r for r in wpos if r['cls_minus'] == cls]
        out.count(2, 'class ' + name, k, stat='windows (among W_w > 0)', stratum=cls)
        a = agg(ES, [dict(r, _c=r['W'] if r['cls_minus'] == cls else 0.0) for r in rows], '_c')
        out.put(2, 'class ' + name, 'contribution to W-bar (day-equal mean, others 0)', a['total'], a['n_windows'],
                a['n_days'], caliber='(ii)', stratum=cls)
        out.put(2, 'class ' + name, 'share of W-bar', a['total'] / aW['total'], a['n_windows'], a['n_days'],
                caliber='(ii)', stratum=cls)
    out.share(2, 'o- is the slot with the smallest deletion gain (ties: smaller slot)', lambda r: r['ominus_is_od'] == 1,
              wpos, 'W_w > 0')
    rr = [dict(r, Rm=r['Rm'] if r['support'] else 0.0, Cm=r['Cm'] if r['support'] else 0.0) for r in rows]
    aR, aR1 = out.mean(2, 'R-_w (worst row mean)', 'Rm', rr, caliber='(ii)'), out.mean(2, 'R-_w (worst row mean)', 'Rm', sup, caliber='(i)')
    aC, aC1 = out.mean(2, 'C-_w (worst column mean)', 'Cm', rr, caliber='(ii)'), out.mean(2, 'C-_w (worst column mean)', 'Cm', sup, caliber='(i)')
    out.put(2, 'R-bar / W-bar', 'ratio of means', aR['total'] / aW['total'], aR['n_windows'], aR['n_days'], caliber='(ii)')
    out.put(2, 'C-bar / W-bar', 'ratio of means', aC['total'] / aW['total'], aC['n_windows'], aC['n_days'], caliber='(ii)')
    out.put(2, 'R-bar / W-bar', 'ratio of means', aR1['total'] / aW1['total'], aR1['n_windows'], aR1['n_days'], caliber='(i)')
    out.put(2, 'C-bar / W-bar', 'ratio of means', aC1['total'] / aW1['total'], aC1['n_windows'], aC1['n_days'], caliber='(i)')
    d5 = [r for r in sup if r['d5']]
    st5 = 'item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m'
    out.count(2, 'worst deletion row: windows', d5, stratum=st5)
    out.mean(2, 'worst deletion row: -G_del(o_d)', 'negGdel_od', d5, stratum=st5)
    out.mean(2, 'worst deletion row: mean over i of G_fill(o_d, i)', 'fill_mean_od', d5, stratum=st5)
    for f, item in (('frac_fill_pos_od', 'share of i with G_fill(o_d, i) > m'),
                    ('frac_fill_neg_od', 'share of i with G_fill(o_d, i) < -m'),
                    ('frac_half_od', 'share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered)')):
        out.mean(2, 'worst deletion row: ' + item, f, d5, stratum=st5)
        out.dist(2, 'worst deletion row: ' + item + ' distribution', f, d5, stratum=st5)
    out.mean(2, 'worst deletion row: max over i of G_fill(o_d, i)', 'fill_max_od', d5, stratum=st5)
    d6 = [r for r in sup if r['d6']]
    st6 = 'item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m'
    out.count(2, 'best deletion row: windows', d6, stratum=st6)
    out.mean(2, 'best deletion row: G_del(o_b)', 'Gdel_ob', d6, stratum=st6)
    out.mean(2, 'best deletion row: mean over i of G_fill(o_b, i)', 'fill_mean_ob', d6, stratum=st6)
    for f, item in (('frac_fill_neg_ob', 'share of i with G_fill(o_b, i) < -m'),
                    ('frac_half_ob', 'share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost)')):
        out.mean(2, 'best deletion row: ' + item, f, d6, stratum=st6)
        out.dist(2, 'best deletion row: ' + item + ' distribution', f, d6, stratum=st6)
    out.mean(2, 'best deletion row: min over i of G_fill(o_b, i)', 'fill_min_ob', d6, stratum=st6)
    # ================= table 3: analysis C
    a_s0pw, a_s0min = agg(ES, rows, 'S0_pw'), agg(ES, rows, 'S0_min')
    eps_c = (0.01 * a_s0pw['total'], 0.01 * a_s0min['total'])
    constrained_rows(rows, mats, eps_c)
    out.put(3, 'S0 prob-weighted ADE', 'day-equal mean', a_s0pw['total'], a_s0pw['n_windows'], a_s0pw['n_days'],
            metric='prob-weighted ADE', caliber='all windows')
    out.put(3, 'S0 minADE@6', 'day-equal mean', a_s0min['total'], a_s0min['n_windows'], a_s0min['n_days'],
            metric='minADE@6', caliber='all windows')
    eps_tab = {'a': (0.0, 0.0), 'b': (M_REF, M_REF), 'c': eps_c}
    for t in TOLS:
        out.put(3, 'tolerance (%s)' % t, 'eps_pw', eps_tab[t][0], len(rows), nd_all, metric='prob-weighted ADE')
        out.put(3, 'tolerance (%s)' % t, 'eps_min', eps_tab[t][1], len(rows), nd_all, metric='minADE@6')
    hpos = [r for r in rows if r['H'] > 0]
    an = out.mean(3, 'no constraint', 'Hk_none', rows, caliber='(ii)', stratum='none')
    for s, sname in CONSTRAINTS:
        for t in TOLS:
            k = '%s_%s' % (s, t)
            st = '%s; tolerance (%s)' % (sname, t)
            a = out.mean(3, 'Hk-bar', 'g_%s_top1' % k, rows, caliber='(ii)', stratum=st, note='abstention = 0')
            out.put(3, 'Hk-bar / H-bar', 'ratio of means', a['total'] / aH['total'], a['n_windows'], a['n_days'],
                    caliber='(ii)', stratum=st)
            for b in ('pw', 'min'):
                out.mean(3, 'gain of the chosen action', 'g_%s_%s' % (k, b), rows, caliber='(ii)', metric=METRIC_LABEL[b],
                         stratum=st, note='abstention = 0')
            out.put(3, 'windows without abstention', 'count', sum(1 for r in rows if not r['abst_' + k]), len(rows), nd_all,
                    metric='-', stratum=st)
            same_a = [r for r in hpos if not r['abst_' + k] and r['idx_' + k] == r['idx_none']]
            out.put(3, 'constrained best = unconstrained best (reading A: among H_w > 0 windows)', 'count', len(same_a),
                    len(hpos), len({r['vehicle_day'] for r in hpos}), metric='-', stratum=st)
            same_b = [r for r in rows if r['idx_' + k] == r['idx_none']]
            out.put(3, 'constrained best = unconstrained best (reading B: all windows, both abstaining counts as same)',
                    'count', len(same_b), len(rows), nd_all, metric='-', stratum=st)
            out.put(3, 'H_w > m but Hk_w <= m', 'count',
                    sum(1 for r in rows if r['H'] > M_REF and r['g_%s_top1' % k] <= M_REF), len(rows), nd_all, metric='-',
                    stratum=st)
            out.put(3, 'Hk_w = 0 while H_w > 0', 'count', sum(1 for r in rows if r['H'] > 0 and r['g_%s_top1' % k] == 0),
                    len(rows), nd_all, metric='-', stratum=st)
    cross = {}
    for a_, key in (('top1', 'none'), ('pw', 'best_pw'), ('min', 'best_min')):
        for b in METRICS:
            cross[(a_, b)] = agg(ES, rows, 'g_%s_%s' % (key, b))['total']
            out.put(3, 'cross-check: best swap under %s (CL155 analysis 4)' % METRIC_LABEL[a_], 'day-equal mean',
                    cross[(a_, b)], len(rows), nd_all, metric=METRIC_LABEL[b], caliber='(ii)', note='abstention = 0')
    # ================= reconciliation (does not stop the run; reported first if any item fails)
    def item(script, target):
        return {'script': script, 'target': target, 'abs_diff': abs(script - target) if target is not None else None}
    tg = targets or {}
    recon = {
        'A1_H_bar_vs_CL152_BANDS': item(aH['total'], tg.get(('bands', 'H'))),
        'A1_Hd_bar_vs_CL152_BANDS_Hdel': item(aHd['total'], tg.get(('bands', 'Hdel'))),
        'A1_Hc_bar_vs_CL152_BANDS_Hcomb': item(aHc['total'], tg.get(('bands', 'Hcomb'))),
        'A5_Hd_all_bar_vs_CL152_BANDS_Hdelall': item(aHda['total'], tg.get(('bands', 'Hdelall'))),
        'B1_sum_vs_CL152_W_bar_T2': item(agd['total'] + agf['total'], tg.get(('t2', 'W'))),
        'B1_sum_vs_CL152_W_bar_BANDS': item(agd['total'] + agf['total'], tg.get(('bands', 'W'))),
        'C_no_constraint_vs_H_bar': item(an['total'], aH['total']),
        'C_no_constraint_vs_CL152_BANDS_H': item(an['total'], tg.get(('bands', 'H'))),
        'C_diag_top1_vs_CL155': item(cross[('top1', 'top1')], tg.get(('cl155', 'top1', 'top1'))),
        'C_diag_pw_vs_CL155': item(cross[('pw', 'pw')], tg.get(('cl155', 'pw', 'pw'))),
        'C_diag_min_vs_CL155': item(cross[('min', 'min')], tg.get(('cl155', 'min', 'min'))),
    }
    recon['ok'] = all(v['abs_diff'] is not None and v['abs_diff'] <= TOL_RECON for v in recon.values())
    extra = {'A_H_bar_all_slot_block_equals_H_bar': abs(aH2['total'] - aH['total']),
             'C_cross_offdiag_vs_CL155': {'%s|%s' % k: item(v, tg.get(('cl155',) + k)) for k, v in cross.items()},
             'eps_c': {'eps_pw': eps_c[0], 'eps_min': eps_c[1]}}
    return out, recon, extra


# ------------------------------------------------------------------------------------------------ driver
def process(ES, windows_iter, action_groups, truth, cl152=None, log=print):
    rows, mats = [], {}
    checks = {'max_abs_dJ_top1_mm': 0.0, 'max_abs_dminADE_mm': 0.0, 'max_abs_psum_minus_1': 0.0,
              'max_abs_Gdel_swap_vs_deletion_mm': 0.0, 'max_abs_T6_residual_mm': 0.0, 'n_actions': 0,
              'cl152_max_abs_diff_mm': {k: 0.0 for k, _ in CL152_COMPARE}, 'cl152_mismatch_windows': 0}
    t0 = time.time()
    for k, (wid, arrays, side, meta, lrow) in enumerate(windows_iter):
        gwid, acts = next(action_groups, (None, None))
        if gwid != wid or int(lrow['n_actions']) != len(acts):
            raise InvariantFailed('%s: actions.csv / ledger index mismatch' % wid)
        gt, mask = truth.get(wid)
        row, mt, chk = window_calc(ES, arrays, side, meta, gt, mask, acts)
        for key, v in chk.items():
            checks[key] = max(checks[key], v)
        checks['n_actions'] += len(acts)
        if cl152 is not None:
            w = cl152[wid]
            bad = False
            for col, mine in CL152_COMPARE:
                d = abs(float(w[col]) - row[mine])
                checks['cl152_max_abs_diff_mm'][col] = max(checks['cl152_max_abs_diff_mm'][col], d)
                bad = bad or d > TOL_RECON
            checks['cl152_mismatch_windows'] += int(bad)
        rows.append(row)
        if mt is not None:
            mats[wid] = mt
        if log and (k + 1) % 250 == 0:
            log('[cl158] %d windows, %.0f s' % (k + 1, time.time() - t0))
    if next(action_groups, None) is not None:
        raise InvariantFailed('actions.csv has windows beyond the ledger')
    if cl152 is not None and set(cl152) != {r['window_id'] for r in rows}:
        raise InvariantFailed('CL152 window_quantities.csv window set differs')
    return rows, mats, checks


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


TABLE_FILES = {1: 'T1_A_swap_vs_deletion.csv', 2: 'T2_B_worst_swap.csv', 3: 'T3_C_constrained_headroom.csv'}


def write_outputs(out_dir, out, recon, extra, checks, meta):
    for t, name in TABLE_FILES.items():
        write_csv(os.path.join(out_dir, name), out.t[t], COLUMNS)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump({'reconcile': recon, 'extra': extra, 'checks': checks, **meta}, f, indent=1, sort_keys=True,
                  ensure_ascii=False)


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL158 post-hoc exploratory analyses, round 2 (seed 2)')
    for k in ('ledger', 'cache', 'actions', 'cl152-windows', 'cl152-bands', 'cl152-t2', 'cl155-t4', 'h5', 'scorer-dir',
              'dev-unlock-json', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    ES = SC.load_ego_scorer(a.scorer_dir)
    targets = read_targets(a.cl152_bands, a.cl152_t2, a.cl155_t4)
    c152 = read_cl152_windows(a.cl152_windows)
    checked_path(a.actions, REGISTERED['actions'])
    header = load_json(os.path.join(a.ledger, 'HEADER.json'))
    truth = SC.H5Truth(header['split'], a.h5, a.cache, 'scoring', load_json(a.dev_unlock_json))
    os.makedirs(a.out, exist_ok=True)
    rows, mats, checks = process(ES, iter_ledger_windows(a.ledger, a.cache), iter_action_groups(a.actions), truth, c152)
    out, recon, extra = build(ES, rows, mats, targets)
    write_outputs(a.out, out, recon, extra, checks,
                  {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'truth_gate': truth.gate,
                   'numpy_version': np.__version__, 'python_version': sys.version, 'windows': len(rows),
                   'support_windows': sum(r['support'] for r in rows),
                   'targets': {'|'.join(k): v for k, v in targets.items()}})
    print('[cl158] reconcile ok=%s cl152_mismatch_windows=%d' % (recon['ok'], checks['cl152_mismatch_windows']),
          file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
