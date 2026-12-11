"""CL152: seed-2 oracle-layer descriptives as post-processing of the CL151 scoring.

Specification: registration amendment v1.0 FROZEN (9bc95cf8...), part 乙: general rules, B1 (policy-free part),
B2 items 1/2/3/5 plus H by L_w, B4, B5, B9.  Nothing here fits or evaluates a policy.

Inputs: CL151 actions.csv / windows.csv, the seed-2 ledger (stored probabilities and trajectories, for the per-mode
ADE of the probability-weighted metric), cache_v2 (history-only anchor-frame distances and validity, ego v0), the
registered city table, the CL133 783 list and the registered stat_inference.py (analyze_effect, B column = 1).
Dev truth is read only in `run`, only through cl131.scoring.H5Truth (purpose 'scoring', split gate first), fields
center_gt_trajs / center_gt_trajs_mask only.  ADE and multimodal metrics are ego_scorer's own functions.

Gap rulings (reviewer, 2026-11-13; option 甲 for all five, plus three additions):
 G1 boundary swap i: argmin of cache feat_dist_t0_m over anchor-valid outside candidates; exact ties -> ledger order
    (outside candidates are in object-ID UTF-8 byte order); count exact ties and nearest/second-nearest gaps < 1e-4 m.
    o or i anchor-invalid -> 'distance undefined', count only.  The overall D / |D| means and the |D| distribution
    use the windows whose i is identified (the three tiers plus d_i - d_o < 0).
 G2 argmax ties: ledger order (o slot ascending, then i in ledger order); count tied windows and, among them, the
    windows whose tied best actions disagree on the mode switch.
 G3 nominal bands for every day-equal mean of a window-level scalar (incl. the three B1 references and H^same, in
    all three metrics); the day mean of the within-window SD and stratified values are point only.
    analyze_effect gets expected_cities = the registered five strata.  Nominal level 98.75 % (fixed quantile).
 G4 shares: window-count ratio (primary) and the day-equal three-level mean of the 0/1 indicator, both shown.
    B4 item 2 = three-level mean of H*s / three-level mean of H (all windows, zero extension).
 G5 quantiles: numpy.quantile default (linear, Hyndman-Fan type 7).
 Probability-weighted ADE uses the stored probabilities as they are; |sum p - 1| > 1e-6 stops the run.
"""
import argparse
import csv
import importlib.util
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

REGISTERED = {
    'stat_inference': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
    'city_csv': '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df',
    'list783': 'b40aafc4dd72ec5abfb251dd8af8aeb876dc87c73397596c396a940b2691070d',
    'actions': 'c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be',
    'windows': '01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe',
}
CL151 = {'H_top1': 63.99400844873285, 'S0_top1': 324.95481599264366, 'S0_min': 123.8370636509273, 'n_H_pos': 2454}
TOL_J_MM = 1e-6          # recomputed Top-1 ADE vs actions.csv (dispatch section 2)
TOL_PSUM = 1e-6          # stored probabilities must sum to 1 within this
TOL_RECON_MM = 1e-9      # dispatch section 5.4
NEAR_TIE_M = 1e-4        # ruling addition 2
SMALL_WINDOWS, SMALL_DAYS = 30, 5
LW_LAYERS = (('L_w=0', 0, 0), ('L_w 1-26', 1, 26), ('L_w 27-52', 27, 52), ('L_w>=53', 53, None))
V0_LAYERS = (('v0<0.5', None, 0.5), ('0.5<=v0<5', 0.5, 5.0), ('v0>=5', 5.0, None))
METRICS = (('top1', 'Top-1 ADE'), ('pw', 'prob-weighted ADE'), ('min', 'minADE@6'))
QUANTS = (('min', 0.0), ('q25', 0.25), ('median', 0.5), ('q75', 0.75), ('max', 1.0))
B_CLASSES = ('d<=1', '1<d<=5', 'd>5', 'd<0', 'distance undefined', 'L_w=0')


# ----------------------------------------------------------------------------------------------- inputs
def load_stat_inference(path, want=REGISTERED['stat_inference']):
    got = sha256_file(path)
    if got != want:
        raise InvariantFailed('stat_inference.py SHA %s != %s' % (got, want))
    spec = importlib.util.spec_from_file_location('stat_inference_f102a34b', path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def load_city_map(path, want=REGISTERED['city_csv']):
    got = sha256_file(path)
    if got != want:
        raise InvariantFailed('city table SHA %s != %s' % (got, want))
    city = {}
    with open(path, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if city.setdefault(r['vehicle_day'], r['city']) != r['city']:
                raise InvariantFailed('vehicle_day %s has more than one city' % r['vehicle_day'])
    return city


def load_783(path, want=REGISTERED['list783']):
    got = sha256_file(path)
    if got != want:
        raise InvariantFailed('783 list SHA %s != %s' % (got, want))
    with open(path, newline='', encoding='utf-8') as f:
        ids = ['%s|%s|ego' % (r['recording_id'], r['actual_anchor_timestamp_us']) for r in csv.DictReader(f)]
    if len(set(ids)) != len(ids):
        raise InvariantFailed('783 list has duplicate windows')
    return set(ids)


def read_windows_csv(path, want):
    got = sha256_file(path)
    if got != want:
        raise InvariantFailed('windows.csv SHA %s != %s' % (got, want))
    with open(path, newline='', encoding='utf-8') as f:
        rows = {r['window_id']: r for r in csv.DictReader(f)}
    return rows


def iter_action_groups(path):
    """CL151 actions.csv rows grouped by window, in file order (= sorted ledger order, ledger action order)."""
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
        meta, carr = CB.load_window(cache_dir, crows[wid])
        if side['window_id'] != wid or meta['window_id'] != wid:
            raise InvariantFailed('%s: ledger/cache window id mismatch' % wid)
        feats = {'feat_dist_t0_m': np.asarray(carr['feat_dist_t0_m']), 'feat_cur_valid': np.asarray(carr['feat_cur_valid'])}
        yield wid, arrays, side, meta, feats, lrows[wid]


# ----------------------------------------------------------------------------------------------- per window
def _pos_max(values):
    return max(0.0, float(np.max(values))) if len(values) else 0.0


def structure(side, meta, feats):
    """Label-free part: slot/candidate structure and the boundary swap b_w = (o_b, i_b) with its distance class."""
    slot_ids, cand_ids = side['slot_ids'], side['cand_ids']
    nv = S.n_valid(slot_ids)
    if sum(1 for x in slot_ids if x is not None) != nv or len(slot_ids) != A:
        raise InvariantFailed('%s: slot layout' % side['window_id'])
    if list(meta['cand_ids']) != list(cand_ids) or list(meta['slot_ids']) != list(slot_ids):
        raise InvariantFailed('%s: cache and ledger slot/candidate ids differ' % side['window_id'])
    fid = list(meta['feat_ids'])
    if fid != list(slot_ids[1:nv]) + list(cand_ids):
        raise InvariantFailed('%s: feat_ids are not S0 non-target slots + candidates' % side['window_id'])
    fd = np.asarray(feats['feat_dist_t0_m'], dtype=np.float64)
    fv = np.asarray(feats['feat_cur_valid']).astype(bool)
    if len(fd) != len(fid) or len(fv) != len(fid) or not np.array_equal(np.isfinite(fd), fv):
        raise InvariantFailed('%s: anchor validity and distance finiteness disagree' % side['window_id'])
    L_w = len(cand_ids)
    if L_w and nv != A:
        raise InvariantFailed('%s: outside candidates with S0 not full' % side['window_id'])
    st = {'nv': nv, 'L_w': L_w, 'n_occ': nv - 1, 'b_class': None, 'b_o': None, 'b_i': None, 'b_dd': None,
          'b_exact_tie': 0, 'b_near_tie': 0}
    if L_w == 0:
        st['b_class'] = 'L_w=0'
        return st
    ob = nv - 1                       # S0 slots are in native order: the natively farthest S0 object is the last one
    vo, do = bool(fv[ob - 1]), float(fd[ob - 1])
    cv, cd = fv[nv - 1:], fd[nv - 1:]
    st['b_o'] = ob
    if not vo or not cv.any():
        st['b_class'] = 'distance undefined'
        return st
    dmin = float(np.min(cd[cv]))
    tied = [i for i in range(L_w) if cv[i] and float(cd[i]) == dmin]
    ib = tied[0]                      # exact ties: ledger order (G1)
    srt = np.sort(cd[cv])
    st['b_exact_tie'] = int(len(tied) > 1)
    st['b_near_tie'] = int(len(srt) >= 2 and float(srt[1] - srt[0]) < NEAR_TIE_M)
    dd = float(cd[ib]) - do
    st['b_i'], st['b_dd'] = ib, dd
    st['b_class'] = 'd<0' if dd < 0 else 'd<=1' if dd <= 1.0 else '1<d<=5' if dd <= 5.0 else 'd>5'
    return st


def window_row(ES, arrays, side, meta, feats, gt, mask, acts, city_of_day, set783):
    """All window-level scalars of one window.  `acts` are the window's CL151 actions.csv rows in ledger order."""
    wid = side['window_id']
    st = structure(side, meta, feats)
    kind = np.asarray(arrays['a_type']).astype(np.int64)
    o = np.asarray(arrays['o_slot']).astype(np.int64)
    ii = np.asarray(arrays['i_index']).astype(np.int64)
    probs = np.asarray(arrays['probs'])
    traj = np.asarray(arrays['traj'])[..., :2]
    n = len(kind)
    if len(acts) != n:
        raise InvariantFailed('%s: %d actions.csv rows for %d ledger actions' % (wid, len(acts), n))
    m30 = np.asarray(mask)[:SCORE_FRAMES]
    if not np.all(m30.astype(bool)):
        raise InvariantFailed('%s: not all 30 scoring frames valid' % wid)
    cand_ids = side['cand_ids']
    Jt, Jm, Jp = np.empty(n), np.empty(n), np.empty(n)
    top1 = np.empty(n, dtype=np.int64)
    chk = {'max_abs_dJ_top1_mm': 0.0, 'max_abs_dminADE_mm': 0.0, 'max_abs_psum_minus_1': 0.0}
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
        dj, dm = abs(m['top1_ade'] - Jt[j]), abs(m['min_ade'] - Jm[j])
        chk['max_abs_dJ_top1_mm'] = max(chk['max_abs_dJ_top1_mm'], dj)
        chk['max_abs_dminADE_mm'] = max(chk['max_abs_dminADE_mm'], dm)
        if dj > TOL_J_MM or dm > TOL_J_MM or m['top1_mode'] != top1[j]:
            raise InvariantFailed('%s action %d: recomputed Top-1 ADE/minADE/mode differs from actions.csv '
                                  '(%.3g / %.3g mm)' % (wid, j, dj, dm))
        Jp[j] = math.fsum(float(p[k]) * float(m['per_mode_ade'][k]) for k in range(len(p)))
    s0 = np.flatnonzero(kind == A_S0)
    if len(s0) != 1:
        raise InvariantFailed('%s: %d S0 rows' % (wid, len(s0)))
    s0 = int(s0[0])
    swap, dele = kind == A_REP, kind == A_DEL
    if int(dele.sum()) != st['n_occ'] or int(swap.sum()) != st['n_occ'] * st['L_w'] * (st['L_w'] > 0):
        raise InvariantFailed('%s: action counts do not match the slot structure' % wid)
    legal_del = st['L_w'] >= 1        # policy-legal deletions only when N_w > K (B1); there S0 is full
    row = {'window_id': wid, 'vehicle_day': meta['vehicle_day'], 'recording_id': meta['recording_id'],
           'city': city_of_day[meta['vehicle_day']], 'in783': int(wid in set783), 'N_w': int(meta['N_w']),
           'L_w': st['L_w'], 'n_occ': st['n_occ'], 'v0_mps': float(meta['ego_speed_t0_mps'])}
    for name, X in (('top1', Jt), ('pw', Jp), ('min', Jm)):
        D = X[s0] - X
        row['S0_' + name] = float(X[s0])
        row['H_' + name] = _pos_max(D[swap])
        row['W_' + name] = _pos_max(-D[swap])
        row['Hdel_' + name] = _pos_max(D[dele]) if legal_del else 0.0
        row['Hdelall_' + name] = _pos_max(D[dele])
        row['Hcomb_' + name] = _pos_max(D[swap | dele]) if legal_del else 0.0
    D = Jt[s0] - Jt
    Ds = D[swap]
    m0 = int(top1[s0])
    row['E_rand'] = math.fsum(Ds.tolist()) / len(Ds) if len(Ds) else 0.0
    row['SD_rand'] = float(np.std(Ds, ddof=1)) if len(Ds) >= 2 else None
    row['H_pos'] = int(row['H_top1'] > 0)
    row.update(a_star=None, s_star=0, tie=0, tie_switch_disagree=0, margin_s0=None)
    if len(Ds) and float(Ds.max()) > 0:
        best = float(Ds.max())
        tied = sorted((j for j in np.flatnonzero(swap) if D[j] == best), key=lambda j: (int(o[j]), int(ii[j])))
        a = tied[0]
        row['a_star'], row['s_star'] = int(a), int(top1[a] != m0)
        row['tie'] = int(len(tied) > 1)
        row['tie_switch_disagree'] = int(len({int(top1[j] != m0) for j in tied}) > 1)
    if row['H_pos'] != int(row['a_star'] is not None):
        raise InvariantFailed('%s: H_w > 0 and the oracle action disagree' % wid)
    row['Hs'] = row['H_top1'] * row['s_star']
    row['H_same'] = _pos_max(D[swap & (top1 == m0)])
    if row['s_star']:
        ps = np.sort(np.asarray(probs[s0], dtype=np.float64))[::-1]
        row['margin_s0'] = float(ps[0] - ps[1])
    row.update(b_class=st['b_class'], b_dd=st['b_dd'], b_exact_tie=st['b_exact_tie'], b_near_tie=st['b_near_tie'],
               b_D=None, b_absD=None)
    if st['b_i'] is not None:
        jb = [j for j in range(n) if kind[j] == A_REP and o[j] == st['b_o'] and ii[j] == st['b_i']]
        if len(jb) != 1:
            raise InvariantFailed('%s: boundary swap not found exactly once in the ledger' % wid)
        row['b_D'] = float(D[jb[0]])
        row['b_absD'] = abs(row['b_D'])
    return row, chk


# ----------------------------------------------------------------------------------------------- aggregation
def agg(ES, rows, field):
    """Window -> recording -> vehicle-day, equal day weight (ego_scorer.aggregate); NA windows must be removed."""
    if not rows:
        return None
    a = ES.aggregate([{'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day'],
                       'recording_id': r['recording_id'], field: r[field]} for r in rows], field)
    return {'total': a['total'], 'days': {k[0]: v for k, v in a['days'].items()}, 'n_windows': a['n_windows'],
            'n_days': a['n_days'], 'n_recordings': a['n_recordings']}


def band(SI, a, city_of_day):
    rows = [{'city': city_of_day[d], 'vehicle_day': d, 'B': 1.0, 'D': v} for d, v in sorted(a['days'].items())]
    e = SI.analyze_effect(rows, expected_cities=SI.EXPECTED_CITIES)
    out = {'usable': bool(e['usable']), 'theta_hat': e['theta_hat'], 'se': e['se'], 'q': e.get('q'),
           'ci_low': e['ci_low'], 'ci_high': e['ci_high'], 'interval_quantile': e['interval_quantile'],
           'reasons': list(e['reasons']), 'bootstrap_index_sha256': e.get('bootstrap_index_sha256'),
           'city_sizes': e['city_sizes']}
    return out


COLUMNS = ['table', 'item', 'metric', 'stratum', 'stat', 'value', 'band_low', 'band_high', 'band_status',
           'band_se', 'band_q', 'n_windows', 'n_days', 'n_na_windows', 'n_na_days', 'note']


class Tables:
    def __init__(self, rows, ES, SI, city_of_day):
        self.rows, self.ES, self.SI, self.city = rows, ES, SI, city_of_day
        self.out = {t: [] for t in range(1, 6)}
        self.bands = {}

    def _base(self, table, item, metric, stratum, stat, value, sel, valid, note=''):
        days_sel = {r['vehicle_day'] for r in sel}
        days_valid = {r['vehicle_day'] for r in valid}
        return {'table': table, 'item': item, 'metric': metric, 'stratum': stratum, 'stat': stat, 'value': value,
                'band_low': None, 'band_high': None, 'band_status': 'point only', 'band_se': None, 'band_q': None,
                'n_windows': len(valid), 'n_days': len(days_valid), 'n_na_windows': len(sel) - len(valid),
                'n_na_days': len(days_sel - days_valid), 'note': note}

    def mean(self, table, item, field, metric='Top-1 ADE', where=None, with_band=True, stratum='all', note=''):
        sel = [r for r in self.rows if where is None or where(r)]
        valid = [r for r in sel if r[field] is not None]
        a = agg(self.ES, valid, field)
        rec = self._base(table, item, metric, stratum, 'day-equal mean', a['total'] if a else None, sel, valid, note)
        if with_band and a:
            b = band(self.SI, a, self.city)
            self.bands['%s|%s|%s|%s' % (table, item, metric, stratum)] = b
            rec['band_q'] = b['q']
            rec['band_se'] = b['se']
            if b['usable']:
                rec['band_low'], rec['band_high'] = b['ci_low'], b['ci_high']
                rec['band_status'] = 'nominal 98.75%% (stat_inference f102a34b, quantile %.4f, B=1)' % b['interval_quantile']
            else:
                rec['band_status'] = 'not reported: ' + '; '.join(b['reasons'])
        self.out[table].append(rec)
        return a

    def point(self, table, item, stat, value, sel, valid, metric='Top-1 ADE', stratum='all', note=''):
        self.out[table].append(self._base(table, item, metric, stratum, stat, value, sel, valid, note))

    def share(self, table, item, indicator, where=None, stratum='all', note=''):
        sel = [r for r in self.rows if where is None or where(r)]
        k = sum(1 for r in sel if indicator(r))
        self.point(table, item, 'count', k, sel, sel, stratum=stratum, note=note)
        self.point(table, item, 'share (window count ratio)', k / len(sel) if sel else None, sel, sel,
                   stratum=stratum, note=note if sel else 'zero denominator: NA')
        tmp = [dict(r, _ind=int(bool(indicator(r)))) for r in sel]
        a = agg(self.ES, tmp, '_ind')
        self.point(table, item, 'share (day-equal mean of 0/1 indicator)', a['total'] if a else None, sel, sel,
                   stratum=stratum, note=note)

    def quantiles(self, table, item, field, where, metric='Top-1 ADE'):
        sel = [r for r in self.rows if where(r)]
        valid = [r for r in sel if r[field] is not None]
        x = np.array([r[field] for r in valid], dtype=np.float64)
        for name, q in QUANTS:
            v = float(np.quantile(x, q)) if len(x) else None
            self.point(table, item, name, v, sel, valid, metric=metric,
                       note='window distribution, numpy.quantile linear (type 7)')

    def layer_block(self, table, item, stratum, where, fields):
        sel = [r for r in self.rows if where(r)]
        days = {r['vehicle_day'] for r in sel}
        small = len(sel) < SMALL_WINDOWS or len(days) < SMALL_DAYS
        self.point(table, item, 'windows', len(sel), sel, sel, stratum=stratum)
        self.point(table, item, 'vehicle-days', len(days), sel, sel, stratum=stratum)
        if small:
            self.point(table, item, 'values', None, sel, sel, stratum=stratum,
                       note='small layer (<%d windows or <%d vehicle-days): counts only' % (SMALL_WINDOWS, SMALL_DAYS))
            return
        for label, field in fields:
            self.mean(table, item + ': ' + label, field, where=where, with_band=False, stratum=stratum)


def build_tables(rows, ES, SI, city_of_day):
    T = Tables(rows, ES, SI, city_of_day)
    allw = lambda r: True
    # ---- table 1: B1
    T.mean(1, 'H (oracle headroom)', 'H_top1')
    T.share(1, 'H_w > 0', lambda r: r['H_top1'] > 0)
    T.mean(1, 'H^del (policy-legal deletion oracle)', 'Hdel_top1')
    T.mean(1, 'H^{del,all} (all-slot deletion reference, B9)', 'Hdelall_top1')
    T.mean(1, 'H^{comb} (swaps + policy-legal deletions)', 'Hcomb_top1')
    # ---- table 2: B2
    T.mean(2, 'W (worst loss)', 'W_top1')
    ident = lambda r: r['b_D'] is not None
    T.mean(2, 'boundary swap D(b_w)', 'b_D', note='windows with identified i (three tiers + d_i-d_o<0)')
    T.mean(2, 'boundary swap |D(b_w)|', 'b_absD', note='windows with identified i (three tiers + d_i-d_o<0)')
    T.quantiles(2, 'boundary swap |D(b_w)| distribution', 'b_absD', allw)
    for cls in B_CLASSES:
        sel = [r for r in rows if r['b_class'] == cls]
        T.point(2, 'boundary swap class ' + cls, 'windows', len(sel), sel, sel, stratum=cls)
        if cls in ('d<=1', '1<d<=5', 'd>5'):
            in_cls = (lambda c: lambda r: r['b_class'] == c)(cls)
            T.mean(2, 'boundary swap D(b_w) in tier', 'b_D', where=in_cls, with_band=False, stratum=cls)
            T.mean(2, 'boundary swap |D(b_w)| in tier', 'b_absD', where=in_cls, with_band=False, stratum=cls)
    l1 = [r for r in rows if r['L_w'] >= 1]
    T.point(2, 'boundary swap: exact cache-distance tie for nearest candidate', 'windows',
            sum(r['b_exact_tie'] for r in rows), l1, l1, note='taken in ledger order (G1)')
    T.point(2, 'boundary swap: nearest - second-nearest cache distance < 1e-4 m', 'windows',
            sum(r['b_near_tie'] for r in rows), l1, l1)
    T.mean(2, 'random swap E_a[D_w(a)]', 'E_rand', note='L_w = 0 windows: 0 (zero extension)')
    T.mean(2, 'random swap within-window SD of D (ddof=1)', 'SD_rand', with_band=False,
           note='L_w = 0 windows undefined, excluded')
    a = agg(ES, rows, 'S0_top1')
    dm = np.array([v for _, v in sorted(a['days'].items())], dtype=np.float64)
    T.point(2, 'S0 loss dispersion (i): SD across vehicle-days of the day mean J(S0)', 'SD ddof=1',
            float(np.std(dm, ddof=1)), rows, rows)
    T.point(2, 'S0 loss dispersion (ii): window-equal SD of J_w(S0)', 'SD ddof=1 (window-equal)',
            float(np.std(np.array([r['S0_top1'] for r in rows], dtype=np.float64), ddof=1)), rows, rows)
    for name, lo, hi in LW_LAYERS:
        where = (lambda lo, hi: lambda r: r['L_w'] >= lo and (hi is None or r['L_w'] <= hi))(lo, hi)
        T.layer_block(2, 'H by L_w layer', name, where, (('H', 'H_top1'),))
    # ---- table 3: B4
    hpos = lambda r: r['H_top1'] > 0
    T.share(3, 'item 1: oracle action switches the Top-1 mode (among H_w > 0)', lambda r: r['s_star'] == 1, where=hpos)
    hp = [r for r in rows if hpos(r)]
    T.point(3, 'tie at the maximum gain (H_w > 0)', 'windows', sum(r['tie'] for r in hp), hp, hp,
            note='earliest in ledger order (G2)')
    T.point(3, 'tie at the maximum gain: tied best actions disagree on mode switch', 'windows',
            sum(r['tie_switch_disagree'] for r in hp), hp, hp)
    num, den = agg(ES, rows, 'Hs'), agg(ES, rows, 'H_top1')
    T.point(3, 'item 2: share of H from switching windows', 'ratio of day-equal means (sum H*s / sum H)',
            num['total'] / den['total'] if den['total'] != 0 else None, rows, rows,
            note='' if den['total'] != 0 else 'zero denominator: NA')
    T.mean(3, 'item 3: H^same (no-switch swaps)', 'H_same')
    sw = lambda r: r['H_top1'] > 0 and r['s_star'] == 1
    T.quantiles(3, 'item 4: S0 top-1 minus second mode probability, switching windows', 'margin_s0', sw)
    for key, label in METRICS[1:]:
        T.mean(3, 'H', 'H_' + key, metric=label)
        T.mean(3, 'W', 'W_' + key, metric=label)
        T.mean(3, 'H^del', 'Hdel_' + key, metric=label)
        T.mean(3, 'H^{del,all}', 'Hdelall_' + key, metric=label)
        T.mean(3, 'H^{comb}', 'Hcomb_' + key, metric=label)
    # ---- table 4: B5
    fields = (('S0 loss', 'S0_top1'), ('H', 'H_top1'), ('W', 'W_top1'))
    for name, lo, hi in LW_LAYERS:
        T.layer_block(4, 'L_w', name, (lambda lo, hi: lambda r: r['L_w'] >= lo and (hi is None or r['L_w'] <= hi))(lo, hi),
                      fields)
    for name, lo, hi in V0_LAYERS:
        T.layer_block(4, 'ego v0', name,
                      (lambda lo, hi: lambda r: (lo is None or r['v0_mps'] >= lo) and (hi is None or r['v0_mps'] < hi))(lo, hi),
                      fields)
    for name, val in (('in 783', 1), ('not in 783', 0)):
        T.layer_block(4, '783 completion windows', name, (lambda v: lambda r: r['in783'] == v)(val), fields)
    # ---- table 5: B9
    T.share(5, 'N_w <= K (L_w = 0)', lambda r: r['L_w'] == 0)
    T.point(5, 'N_w = 0', 'windows', sum(1 for r in rows if r['N_w'] == 0), rows, rows)
    T.point(5, 'n_occ = 0 (H^{del,all} = 0)', 'windows', sum(1 for r in rows if r['n_occ'] == 0), rows, rows)
    T.point(5, 'L_w >= 1', 'windows', sum(1 for r in rows if r['L_w'] >= 1), rows, rows)
    return T


def reconcile(rows, ES):
    out = {}
    for key, field in (('H_top1', 'H_top1'), ('S0_top1', 'S0_top1'), ('S0_min', 'S0_min')):
        a = agg(ES, rows, field)
        out[key] = {'script': a['total'], 'cl151': CL151[key], 'abs_diff': abs(a['total'] - CL151[key]),
                    'n_windows': a['n_windows'], 'n_days': a['n_days'], 'n_recordings': a['n_recordings']}
    n = sum(r['H_pos'] for r in rows)
    out['n_H_pos'] = {'script': n, 'cl151': CL151['n_H_pos']}
    out['ok'] = all(out[k]['abs_diff'] <= TOL_RECON_MM for k in ('H_top1', 'S0_top1', 'S0_min')) and n == CL151['n_H_pos']
    return out


# ----------------------------------------------------------------------------------------------- output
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


WINDOW_COLUMNS = ['window_id', 'vehicle_day', 'recording_id', 'city', 'in783', 'N_w', 'L_w', 'n_occ', 'v0_mps',
                  'S0_top1', 'S0_pw', 'S0_min'] + ['%s_%s' % (q, m) for m, _ in METRICS for q in ('H', 'W', 'Hdel', 'Hdelall', 'Hcomb')] + \
                 ['E_rand', 'SD_rand', 'H_pos', 'a_star', 's_star', 'tie', 'tie_switch_disagree', 'Hs', 'H_same', 'margin_s0',
                  'b_class', 'b_dd', 'b_exact_tie', 'b_near_tie', 'b_D', 'b_absD']
TABLE_FILES = {1: 'T1_B1.csv', 2: 'T2_B2.csv', 3: 'T3_B4.csv', 4: 'T4_B5.csv', 5: 'T5_B9.csv'}


def process(ES, windows_iter, action_groups, truth, city_of_day, set783, windows_csv, log=print):
    """Join ledger/cache windows with the CL151 action rows and the truth; returns window rows and check maxima."""
    rows, checks = [], {'max_abs_dJ_top1_mm': 0.0, 'max_abs_dminADE_mm': 0.0, 'max_abs_psum_minus_1': 0.0,
                        'max_abs_dH_vs_windows_csv_mm': 0.0, 'max_abs_dJS0_vs_windows_csv_mm': 0.0, 'n_actions': 0}
    t0 = time.time()
    for k, (wid, arrays, side, meta, feats, lrow) in enumerate(windows_iter):
        gwid, acts = next(action_groups, (None, None))
        if gwid != wid:
            raise InvariantFailed('actions.csv window %s where the ledger has %s' % (gwid, wid))
        if int(lrow['n_actions']) != len(acts):
            raise InvariantFailed('%s: ledger index n_actions %s != %d rows' % (wid, lrow['n_actions'], len(acts)))
        gt, mask = truth.get(wid)
        row, chk = window_row(ES, arrays, side, meta, feats, gt, mask, acts, city_of_day, set783)
        w = windows_csv[wid]
        for f in ('L_w', 'n_occ', 'N_w'):
            if int(w[f]) != row[f]:
                raise InvariantFailed('%s: %s differs from CL151 windows.csv' % (wid, f))
        if w['vehicle_day'] != row['vehicle_day'] or w['recording_id'] != row['recording_id']:
            raise InvariantFailed('%s: vehicle_day/recording differs from CL151 windows.csv' % wid)
        dh, dj = abs(float(w['H_w_mm']) - row['H_top1']), abs(float(w['J_S0_mm']) - row['S0_top1'])
        if dh > TOL_RECON_MM or dj > TOL_RECON_MM:
            raise InvariantFailed('%s: H_w / J(S0) differs from CL151 windows.csv' % wid)
        for key in ('max_abs_dJ_top1_mm', 'max_abs_dminADE_mm', 'max_abs_psum_minus_1'):
            checks[key] = max(checks[key], chk[key])
        checks['max_abs_dH_vs_windows_csv_mm'] = max(checks['max_abs_dH_vs_windows_csv_mm'], dh)
        checks['max_abs_dJS0_vs_windows_csv_mm'] = max(checks['max_abs_dJS0_vs_windows_csv_mm'], dj)
        checks['n_actions'] += len(acts)
        rows.append(row)
        if log and (k + 1) % 250 == 0:
            log('[cl152] %d windows, %.0f s' % (k + 1, time.time() - t0))
    if next(action_groups, None) is not None:
        raise InvariantFailed('actions.csv has windows beyond the ledger')
    if set(windows_csv) != {r['window_id'] for r in rows}:
        raise InvariantFailed('CL151 windows.csv window set differs from the ledger')
    missing = sorted(set783 - {r['window_id'] for r in rows})
    if missing:
        raise InvariantFailed('783 list windows not in the ledger: %d' % len(missing))
    return rows, checks


def write_tables(out_dir, T):
    for t, name in TABLE_FILES.items():
        write_csv(os.path.join(out_dir, name), T.out[t], COLUMNS)
    with open(os.path.join(out_dir, 'BANDS.json'), 'w', encoding='utf-8') as f:
        json.dump(T.bands, f, indent=1, sort_keys=True, ensure_ascii=False)


def preflight(a):
    """Label-free: SHAs, joins, city / 783 mapping, slot structure and the boundary-swap distance classes."""
    city = load_city_map(a.city_csv)
    s783 = load_783(a.list783)
    load_stat_inference(a.stat_inference)
    wcsv = read_windows_csv(a.windows, REGISTERED['windows'])
    header = load_json(os.path.join(a.ledger, 'HEADER.json'))
    lrows = L._ledger_rows(a.ledger)
    _, crows = CB.cache_index(a.cache)
    if set(lrows) != set(crows):
        raise InvariantFailed('ledger and cache window sets differ')
    counts = {c: 0 for c in B_CLASSES}
    ex = near = n_actions = 0
    days, wids = set(), []
    for wid in sorted(crows):          # cache only (ledger shards are not opened here)
        meta, carr = CB.load_window(a.cache, crows[wid])
        side = {'window_id': wid, 'slot_ids': meta['slot_ids'], 'cand_ids': meta['cand_ids']}
        feats = {'feat_dist_t0_m': np.asarray(carr['feat_dist_t0_m']), 'feat_cur_valid': np.asarray(carr['feat_cur_valid'])}
        st = structure(side, meta, feats)
        want = 1 + st['n_occ'] + st['n_occ'] * st['L_w']
        if int(lrows[wid]['n_actions']) != want:
            raise InvariantFailed('%s: ledger n_actions %s != %d' % (wid, lrows[wid]['n_actions'], want))
        n_actions += want
        counts[st['b_class']] += 1
        ex += st['b_exact_tie']
        near += st['b_near_tie']
        days.add(meta['vehicle_day'])
        city[meta['vehicle_day']]
        w = wcsv[wid]
        if int(w['L_w']) != st['L_w'] or int(w['n_occ']) != st['n_occ']:
            raise InvariantFailed('%s: structure differs from CL151 windows.csv' % wid)
        wids.append(wid)
    out = {'split': header['split'], 'windows': len(wids), 'vehicle_days': len(days), 'ledger_actions': n_actions,
           'days_by_city': {c: sum(1 for d in days if city[d] == c) for c in sorted({city[d] for d in days})},
           'list783_matched': len(s783 & set(wids)), 'windows_csv_same_set': set(wcsv) == set(wids),
           'boundary_class_counts': counts, 'boundary_exact_ties': ex, 'boundary_near_ties_lt_1e-4m': near}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return out


def run(a):
    t_start = time.strftime('%Y-%m-%d %H:%M:%S %z')
    city = load_city_map(a.city_csv)
    s783 = load_783(a.list783)
    SI = load_stat_inference(a.stat_inference)
    ES = SC.load_ego_scorer(a.scorer_dir)
    wcsv = read_windows_csv(a.windows, REGISTERED['windows'])
    got = sha256_file(a.actions)
    if got != REGISTERED['actions']:
        raise InvariantFailed('actions.csv SHA %s != %s' % (got, REGISTERED['actions']))
    header = load_json(os.path.join(a.ledger, 'HEADER.json'))
    unlock = load_json(a.dev_unlock_json) if a.dev_unlock_json else None
    truth = SC.H5Truth(header['split'], a.h5, a.cache, 'scoring', unlock)   # split gate before the H5 is opened
    os.makedirs(a.out, exist_ok=True)
    rows, checks = process(ES, iter_ledger_windows(a.ledger, a.cache), iter_action_groups(a.actions), truth, city, s783, wcsv)
    write_csv(os.path.join(a.out, 'window_quantities.csv'), rows, WINDOW_COLUMNS)
    rec = reconcile(rows, ES)
    checks.update(started=t_start, finished=time.strftime('%Y-%m-%d %H:%M:%S %z'), truth_gate=truth.gate,
                  windows=len(rows))
    with open(os.path.join(a.out, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump({'checks': checks, 'reconcile': rec}, f, indent=1, sort_keys=True, ensure_ascii=False)
    if not rec['ok']:
        print('[cl152] RECONCILIATION FAILED - tables not written', file=sys.stderr)
        return 3
    write_tables(a.out, build_tables(rows, ES, SI, city))
    print('[cl152] done', file=sys.stderr)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL152 oracle-layer descriptives (post-processing of CL151)')
    ap.add_argument('mode', choices=('preflight', 'run'))
    ap.add_argument('--ledger', required=True)
    ap.add_argument('--cache', required=True)
    ap.add_argument('--windows', required=True)
    ap.add_argument('--city-csv', required=True)
    ap.add_argument('--list783', required=True)
    ap.add_argument('--stat-inference', required=True)
    ap.add_argument('--actions')
    ap.add_argument('--h5')
    ap.add_argument('--scorer-dir')
    ap.add_argument('--dev-unlock-json')
    ap.add_argument('--out')
    a = ap.parse_args(argv)
    if a.mode == 'preflight':
        preflight(a)
        return 0
    return run(a)


if __name__ == '__main__':
    sys.exit(main())
