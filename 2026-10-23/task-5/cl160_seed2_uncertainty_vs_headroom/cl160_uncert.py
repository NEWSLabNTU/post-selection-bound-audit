"""CL160: seed-2 POST-HOC EXPLORATORY analysis -- the predictor's own uncertainty vs headroom (not a registered analysis).

Specification: PROMPT_CL160_uncertainty_vs_headroom.md (377fe5a5...) under registration addendum 04 (bcb6868e...).
Method, constraints and deliverables are inherited from CL155 / CL158.

Inputs (read only): the seed-2 ledger (stored S0 probabilities and trajectories -- no labels), cache_v2 metadata (ego v0,
candidate ids, day / recording), CL151 actions.csv (reconciliation 1 and 4 only), CL152 window_quantities.csv (J, H, W per
window).  Reconciliation 3 compares with the CL155 values written in the dispatch (no CL155 file is read).  No predictor call, no truth read.

Per window, from the S0 forward output only (k* = Top-1 mode = argmax p, lowest index on ties; lengths in mm):
  u1 = 1 - p(1);  u2 = -(p(1) - p(2));  u3 = -sum p ln p (0 ln 0 = 0);
  u4 = sum_k p_k ADE(mode k, mode k*) over the 30 scoring steps (+0.1 .. +3.0 s);
  u5 = sqrt(sum_k p_k |e_k - e_bar|^2), e_k = step-30 endpoint, e_bar = sum_k p_k e_k.
Reading A uses the stored probabilities as they are; reading B renormalises them to sum 1 (both reported in all four
tables; reading-B variables carry the suffix _B).

Tables: T1 Spearman (average ranks, equal window weight); T2 capture curves on the 2,455 replaceable windows; T3 Spearman
within the registered v0 strata; T4 conditional means by quintiles of u4 and of u1.  Three-level aggregation
window -> recording -> vehicle-day with equal day weight (ego_scorer.aggregate).  m = 3.2495481599264366 mm.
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
from cl131.common import A, A_S0, A_REP, SCORE_FRAMES, InvariantFailed, load_json, sha256_file

M_REF = 3.2495481599264366
K_SLOTS = A - 1                          # 14
TOL_PSUM = 1e-5                          # reconciliation 2
TOL_RECON = 1e-6                         # reconciliation 3 (as dispatched)
TOL_EXACT = 1e-9                         # reconciliation 4
U_KEYS = ('u1', 'u2', 'u3', 'u4', 'u5')
T1_ROWS = U_KEYS + ('v0', 'L_w')
T2_RANKERS = U_KEYS + ('v0', 'L_w', 'J')
QS = (5, 10, 25, 50)                     # percent
V0_STRATA = (('v0 < 0.5', None, 0.5), ('0.5 <= v0 < 5', 0.5, 5.0), ('v0 >= 5', 5.0, None))
REGISTERED = {
    'actions': 'c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be',
    'cl152_windows': 'bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767',
}
CL155_DISPATCHED = {5: 0.445591, 10: 0.631896, 25: 0.873028}


# ------------------------------------------------------------------------------------------------ per-window metrics
def uncertainty(probs, traj, renormalise=False):
    """probs (6,), traj (6, >=30, >=2) in metres -> u1..u5 (u4, u5 in mm) and k*."""
    p = np.asarray(probs, dtype=np.float64)
    if renormalise:
        p = p / math.fsum(p.tolist())
    t = np.asarray(traj, dtype=np.float64)[:, :SCORE_FRAMES, :2]
    ks = int(np.argmax(p))                                   # lowest index on ties (cl80 convention)
    srt = np.sort(p)[::-1]
    u1 = 1.0 - float(srt[0])
    u2 = -(float(srt[0]) - float(srt[1]))
    u3 = -math.fsum(float(x) * math.log(float(x)) for x in p if x > 0)
    ade = [1000.0 * math.fsum(np.linalg.norm(t[k] - t[ks], axis=1).tolist()) / SCORE_FRAMES for k in range(len(p))]
    u4 = math.fsum(float(p[k]) * ade[k] for k in range(len(p)))
    e = t[:, SCORE_FRAMES - 1, :]
    eb = np.array([math.fsum((p * e[:, 0]).tolist()), math.fsum((p * e[:, 1]).tolist())])
    u5 = 1000.0 * math.sqrt(math.fsum(float(p[k]) * float(np.sum((e[k] - eb) ** 2)) for k in range(len(p))))
    return {'u1': u1, 'u2': u2, 'u3': u3, 'u4': u4, 'u5': u5, 'kstar': ks}


# ------------------------------------------------------------------------------------------------ statistics
def avg_ranks(x):
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(x, kind='mergesort')
    xs = x[order]
    r = np.empty(len(x))
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and xs[j + 1] == xs[i]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return r


def spearman(x, y):
    """Spearman with average ranks; None (NA) when either variable is constant or fewer than 2 values."""
    x, y = np.asarray(x, dtype=np.float64), np.asarray(y, dtype=np.float64)
    if len(x) < 2 or np.all(x == x[0]) or np.all(y == y[0]):
        return None
    rx, ry = avg_ranks(x), avg_ranks(y)
    dx, dy = rx - rx.mean(), ry - ry.mean()
    return math.fsum((dx * dy).tolist()) / math.sqrt(math.fsum((dx * dx).tolist()) * math.fsum((dy * dy).tolist()))


def weights(rows):
    """omega_w of the three-level aggregation over `rows` (caliber (ii): all 2,915 windows)."""
    days = {}
    for r in rows:
        days.setdefault(r['vehicle_day'], {}).setdefault(r['recording_id'], []).append(r['window_id'])
    w, nd = {}, len(days)
    for recs in days.values():
        for wids in recs.values():
            for wid in wids:
                w[wid] = 1.0 / nd / len(recs) / len(wids)
    return w


def top_k(rows, key, k):
    """First k rows by `key` descending, ties by window_id UTF-8 bytes ascending."""
    return sorted(rows, key=lambda r: (-r[key], r['window_id'].encode('utf-8')))[:k]


def ceil_pct(pct, n):
    return -((-pct * n) // 100)                                # exact integer ceil(pct/100 * n)


# ------------------------------------------------------------------------------------------------ inputs
def checked_path(path, want):
    got = sha256_file(path)
    if want and got != want:
        raise InvariantFailed('%s SHA %s != %s' % (path, got, want))
    return path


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


def read_cl152_windows(path, want=REGISTERED['cl152_windows']):
    with open(checked_path(path, want), newline='', encoding='utf-8') as f:
        return {r['window_id']: r for r in csv.DictReader(f)}


# ------------------------------------------------------------------------------------------------ driver
def process(windows_iter, action_groups, cl152, log=print):
    rows = []
    checks = {'n_windows': 0, 'n_actions': 0, 'top1_mismatch_windows': [], 'max_abs_psum_minus_1': 0.0,
              'psum_fail_windows': [], 'cl152_max_abs_diff': {'J': 0.0, 'H': 0.0, 'W': 0.0, 'v0': 0.0, 'L_w': 0},
              'cl152_mismatch_windows': [], 'max_abs_u_readingB_minus_A': {k: 0.0 for k in U_KEYS}}
    t0 = time.time()
    for n, (wid, arrays, side, meta, lrow) in enumerate(windows_iter):
        gwid, acts = next(action_groups, (None, None))
        if gwid != wid or int(lrow['n_actions']) != len(acts):
            raise InvariantFailed('%s: actions.csv / ledger index mismatch' % wid)
        kind = np.asarray(arrays['a_type']).astype(np.int64)
        osl = np.asarray(arrays['o_slot']).astype(np.int64)
        iix = np.asarray(arrays['i_index']).astype(np.int64)
        for j, a in enumerate(acts):
            want_i = side['cand_ids'][int(iix[j])] if iix[j] >= 0 else ''
            if a['window_id'] != wid or int(a['a_type']) != int(kind[j]) or int(a['o_slot']) != int(osl[j]) or a['i_id'] != want_i:
                raise InvariantFailed('%s action %d: actions.csv row does not match the ledger action' % (wid, j))
        s0s = np.flatnonzero(kind == A_S0)
        if len(s0s) != 1 or int(acts[int(s0s[0])]['a_type']) != A_S0:
            raise InvariantFailed('%s: S0 row' % wid)
        s0 = int(s0s[0])
        p0, tr0 = np.asarray(arrays['probs'][s0]), np.asarray(arrays['traj'][s0])
        uA = uncertainty(p0, tr0)
        uB = uncertainty(p0, tr0, renormalise=True)
        for k in U_KEYS:
            checks['max_abs_u_readingB_minus_A'][k] = max(checks['max_abs_u_readingB_minus_A'][k], abs(uB[k] - uA[k]))
        # reconciliation 1: Top-1 of the ledger S0 output vs actions.csv S0 row (and the ledger's stored top1)
        if uA['kstar'] != int(acts[s0]['top1_mode']) or uA['kstar'] != int(arrays['top1'][s0]):
            checks['top1_mismatch_windows'].append(wid)
        # reconciliation 2
        dps = abs(math.fsum(np.asarray(p0, dtype=np.float64).tolist()) - 1.0)
        checks['max_abs_psum_minus_1'] = max(checks['max_abs_psum_minus_1'], dps)
        if dps > TOL_PSUM:
            checks['psum_fail_windows'].append(wid)
        # reconciliation 4: J, H, W from actions.csv vs CL152 window_quantities.csv
        J = np.array([float(a['J_top1_mm']) for a in acts])
        D = J[s0] - J
        sw = D[kind == A_REP]
        J_a, H_a = float(J[s0]), (max(0.0, float(sw.max())) if len(sw) else 0.0)
        W_a = max(0.0, float(-sw.min())) if len(sw) else 0.0
        c = cl152[wid]
        L_w, N_w = len(side['cand_ids']), int(meta['N_w'])
        if (L_w >= 1) != (N_w > K_SLOTS) or int(c['L_w']) != L_w or list(meta['cand_ids']) != list(side['cand_ids']):
            raise InvariantFailed('%s: L_w / N_w / candidate ids inconsistent' % wid)
        v0 = float(meta['ego_speed_t0_mps'])
        diffs = {'J': abs(float(c['S0_top1']) - J_a), 'H': abs(float(c['H_top1']) - H_a), 'W': abs(float(c['W_top1']) - W_a),
                 'v0': abs(float(c['v0_mps']) - v0), 'L_w': abs(int(c['L_w']) - L_w)}
        for k, d in diffs.items():
            checks['cl152_max_abs_diff'][k] = max(checks['cl152_max_abs_diff'][k], d)
        if any(d > TOL_EXACT for d in diffs.values()):
            checks['cl152_mismatch_windows'].append(wid)
        row = {'window_id': wid, 'vehicle_day': meta['vehicle_day'], 'recording_id': meta['recording_id'], 'N_w': N_w,
               'L_w': L_w, 'replaceable': int(L_w >= 1), 'v0': v0, 'kstar': uA['kstar'],
               'J': float(c['S0_top1']), 'H': float(c['H_top1']), 'W': float(c['W_top1'])}
        for k in U_KEYS:
            row[k], row[k + '_B'] = uA[k], uB[k]
        if c['vehicle_day'] != row['vehicle_day'] or c['recording_id'] != row['recording_id']:
            raise InvariantFailed('%s: day / recording differ from CL152' % wid)
        rows.append(row)
        checks['n_windows'] += 1
        checks['n_actions'] += len(acts)
        if log and (n + 1) % 250 == 0:
            log('[cl160] %d windows, %.0f s' % (n + 1, time.time() - t0))
    if next(action_groups, None) is not None:
        raise InvariantFailed('actions.csv has windows beyond the ledger')
    if set(cl152) != {r['window_id'] for r in rows}:
        raise InvariantFailed('CL152 window_quantities.csv window set differs')
    return rows, checks


# ------------------------------------------------------------------------------------------------ tables
COLUMNS = ['table', 'item', 'variable', 'with', 'domain', 'stratum', 'stat', 'value', 'n_windows', 'n_days', 'note']


class Out:
    def __init__(self, ES):
        self.ES, self.t = ES, {k: [] for k in (1, 2, 3, 4)}

    def put(self, t, item, stat, value, n_windows, n_days, variable='', with_='', domain='', stratum='all', note=''):
        self.t[t].append({'table': t, 'item': item, 'variable': variable, 'with': with_, 'domain': domain, 'stratum': stratum,
                          'stat': stat, 'value': value, 'n_windows': n_windows, 'n_days': n_days, 'note': note})

    def agg(self, rows, field):
        if not rows:
            return None
        return self.ES.aggregate([{'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day'],
                                   'recording_id': r['recording_id'], field: r[field]} for r in rows], field)


def ndays(rows):
    return len({r['vehicle_day'] for r in rows})


def table1(out, rows, suffix='', item='Spearman (reading A: stored probabilities)'):
    rep = [r for r in rows if r['replaceable']]
    for v in T1_ROWS:
        key = v + suffix if v in U_KEYS else v
        out.put(1, item, 'spearman', spearman([r[key] for r in rows], [r['J'] for r in rows]), len(rows), ndays(rows),
                variable=v, with_='J', domain='all evaluation windows')
        for y in ('J', 'H', 'W'):
            out.put(1, item, 'spearman', spearman([r[key] for r in rep], [r[y] for r in rep]), len(rep), ndays(rep),
                    variable=v, with_=y, domain='replaceable windows')


def table1_reference(out, rows):
    rep = [r for r in rows if r['replaceable']]
    for y in ('H', 'W'):
        out.put(1, 'reference: J itself (post-hoc, not usable for decisions)', 'spearman',
                spearman([r['J'] for r in rep], [r[y] for r in rep]), len(rep), ndays(rep), variable='J', with_=y,
                domain='replaceable windows')


def table2(out, rows, ukeys=U_KEYS):
    """Capture curves on the replaceable windows; contributions use the caliber-(ii) weights (all windows)."""
    om = weights(rows)
    rep = [dict(r, omega=om[r['window_id']], cH=om[r['window_id']] * r['H'], cW=om[r['window_id']] * r['W'])
           for r in rows if r['replaceable']]
    N = len(rep)
    tot_H = math.fsum(r['cH'] for r in rep)
    tot_W = math.fsum(r['cW'] for r in rep)
    tot_om = math.fsum(r['omega'] for r in rep)
    rankers = [(k, k, '') for k in ukeys + T2_RANKERS[len(U_KEYS):]] + [
        ('c_w (H contribution) itself', 'cH', 'upper reference; reading A for the W column: same order as for H'),
        ('c_w^W (W contribution) itself', 'cW', 'reading B for the W column: order by the W contribution itself')]
    for name, key, note in rankers:
        for pct in QS:
            k = ceil_pct(pct, N)
            top = top_k(rep, key, k)
            nd = ndays(top)
            st = 'top %d%% (k = ceil(%g * %d) = %d)' % (pct, pct / 100, N, k)
            out.put(2, 'capture', 'H share', math.fsum(r['cH'] for r in top) / tot_H, k, nd, variable=name,
                    domain='replaceable windows', stratum=st, note=note)
            out.put(2, 'capture', 'W share', math.fsum(r['cW'] for r in top) / tot_W, k, nd, variable=name,
                    domain='replaceable windows', stratum=st, note=note)
            out.put(2, 'capture', 'weight share (random-order expectation)', math.fsum(r['omega'] for r in top) / tot_om,
                    k, nd, variable=name, domain='replaceable windows', stratum=st, note=note)
    nd = ndays(rep)
    out.put(2, 'totals', 'sum of omega_w * H_w over replaceable windows', tot_H, N, nd)
    out.put(2, 'totals', 'sum of omega_w * W_w over replaceable windows', tot_W, N, nd)
    out.put(2, 'totals', 'sum of omega_w over replaceable windows', tot_om, N, nd)
    return om, tot_H, tot_W


def reconcile3(rows, om, targets, dispatched=CL155_DISPATCHED):
    """Top 5/10/25% by c_w over all 2,915 windows (CL155 table 5) vs CL155 and the dispatched values."""
    allc = [dict(r, cH=om[r['window_id']] * r['H']) for r in rows]
    total = math.fsum(r['cH'] for r in allc)
    res = {}
    for pct in (5, 10, 25):
        k = ceil_pct(pct, len(allc))
        s = math.fsum(r['cH'] for r in top_k(allc, 'cH', k)) / total
        res['top%d' % pct] = {'k': k, 'script': s, 'cl155_file': targets.get(pct) if targets else None,
                    'dispatched': dispatched[pct], 'abs_diff_vs_dispatched': abs(s - dispatched[pct]),
                    'abs_diff_vs_cl155_file': abs(s - targets[pct]) if targets else None}
    res['ok'] = all(res['top%d' % p]['abs_diff_vs_dispatched'] <= TOL_RECON and
                    (res['top%d' % p]['abs_diff_vs_cl155_file'] is None or res['top%d' % p]['abs_diff_vs_cl155_file'] <= TOL_RECON)
                    for p in (5, 10, 25))
    res['sum_c_w_all_windows'] = total
    return res


def in_stratum(v0, lo, hi):
    return (lo is None or v0 >= lo) and (hi is None or v0 < hi)


def table3(out, rows, ukeys=U_KEYS, sizes=True):
    rep = [r for r in rows if r['replaceable']]
    for name, lo, hi in V0_STRATA:
        s = [r for r in rep if in_stratum(r['v0'], lo, hi)]
        if sizes:
            out.put(3, 'stratum size', 'windows', len(s), len(s), ndays(s), domain='replaceable windows', stratum=name)
        for v in ukeys + (('L_w',) if sizes else ()):
            for y in ('H', 'J'):
                out.put(3, 'Spearman within v0 stratum', 'spearman', spearman([r[v] for r in s], [r[y] for r in s]),
                        len(s), ndays(s), variable=v, with_=y, domain='replaceable windows', stratum=name)


def quintile_groups(rows, key):
    x = np.array([r[key] for r in rows], dtype=np.float64)
    cuts = np.quantile(x, [0.2, 0.4, 0.6, 0.8])               # type 7 (numpy linear)
    g = np.searchsorted(cuts, x, side='right')                # [c_{j-1}, c_j), top group [c4, max]
    return cuts, [[r for r, gi in zip(rows, g) if gi == j] for j in range(5)], float(x.min()), float(x.max())


def table4(out, rows, key):
    rep = [dict(r, Hgtm=int(r['H'] > M_REF)) for r in rows if r['replaceable']]
    cuts, groups, lo, hi = quintile_groups(rep, key)
    out.put(4, 'quintile cut points of %s' % key, 'cuts (q = 0.2, 0.4, 0.6, 0.8)', json.dumps([float(c) for c in cuts]),
            len(rep), ndays(rep), variable=key, domain='replaceable windows', note='min %r, max %r' % (lo, hi))
    edges = [lo] + [float(c) for c in cuts] + [hi]
    for j, g in enumerate(groups):
        st = 'group %d: %r <= %s %s %r' % (j + 1, edges[j], key, '<=' if j == 4 else '<', edges[j + 1])
        out.put(4, 'group size', 'windows', len(g), len(g), ndays(g), variable=key, domain='replaceable windows', stratum=st)
        out.put(4, 'group size', 'days', ndays(g), len(g), ndays(g), variable=key, domain='replaceable windows', stratum=st)
        for f, item in (('J', 'J'), ('H', 'H'), ('W', 'W'), ('Hgtm', 'share of windows with H_w > m')):
            a = out.agg(g, f)
            out.put(4, 'conditional mean (recording -> day -> days kept)', item, a['total'] if a else None, len(g), ndays(g),
                    variable=key, domain='replaceable windows', stratum=st)


B_KEYS = tuple(k + '_B' for k in U_KEYS)


def build(ES, rows, dispatched=CL155_DISPATCHED):
    out = Out(ES)
    table1(out, rows)
    table1_reference(out, rows)
    table1(out, rows, suffix='_B', item='Spearman (reading B: probabilities renormalised to sum 1)')
    om, tot_H, tot_W = table2(out, rows)
    table3(out, rows)
    table4(out, rows, 'u4')
    table4(out, rows, 'u1')
    # reading B in tables 2-4 (variables u1_B .. u5_B)
    out2 = Out(ES)
    table2(out2, rows, ukeys=B_KEYS)
    out.t[2] += [r for r in out2.t[2] if r['variable'] in B_KEYS]
    table3(out, rows, ukeys=B_KEYS, sizes=False)
    table4(out, rows, 'u4_B')
    table4(out, rows, 'u1_B')
    recon3 = reconcile3(rows, om, None, dispatched)
    return out, recon3


# ------------------------------------------------------------------------------------------------ outputs
def _fmt(v):
    if v is None:
        return 'NA'
    if isinstance(v, float):
        return repr(v)
    return str(v)


def write_csv(path, rows, columns):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(columns)
        for r in rows:
            w.writerow([_fmt(r.get(c)) for c in columns])


TABLE_FILES = {1: 'T1_spearman.csv', 2: 'T2_capture.csv', 3: 'T3_strata_spearman.csv', 4: 'T4_conditional_means.csv'}
WINDOW_COLUMNS = ['window_id', 'vehicle_day', 'recording_id', 'L_w', 'v0', 'kstar'] + list(U_KEYS) + [k + '_B' for k in U_KEYS]


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL160 post-hoc exploratory analysis: predictor uncertainty vs headroom (seed 2)')
    for k in ('ledger', 'cache', 'actions', 'cl152-windows', 'scorer-dir', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    ES = SC.load_ego_scorer(a.scorer_dir)
    c152 = read_cl152_windows(a.cl152_windows)
    checked_path(a.actions, REGISTERED['actions'])
    if os.path.exists(os.path.join(a.out, 'RUN_CHECKS.json')):
        raise InvariantFailed('output directory already holds a run')
    os.makedirs(a.out, exist_ok=True)
    rows, checks = process(iter_ledger_windows(a.ledger, a.cache), iter_action_groups(a.actions), c152,
                           log=lambda s: print(s, file=sys.stderr))
    out, recon3 = build(ES, rows)
    recon = {
        '1_top1_same_as_actions_csv': {'mismatch_windows': len(checks['top1_mismatch_windows']),
                                       'ok': not checks['top1_mismatch_windows']},
        '2_psum_within_1e-5': {'max_abs_psum_minus_1': checks['max_abs_psum_minus_1'],
                               'fail_windows': len(checks['psum_fail_windows']), 'ok': not checks['psum_fail_windows']},
        '3_c_w_shares': recon3,
        '4_J_H_W_same_as_CL152': {'max_abs_diff': checks['cl152_max_abs_diff'],
                                  'mismatch_windows': len(checks['cl152_mismatch_windows']),
                                  'ok': not checks['cl152_mismatch_windows']},
    }
    recon['ok'] = all(recon[k]['ok'] for k in recon)
    for t, name in TABLE_FILES.items():
        write_csv(os.path.join(a.out, name), out.t[t], COLUMNS)
    write_csv(os.path.join(a.out, 'window_uncertainty.csv'), rows, WINDOW_COLUMNS)
    with open(os.path.join(a.out, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump({'reconcile': recon, 'checks': checks, 'started': started,
                   'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy_version': np.__version__,
                   'python_version': sys.version, 'windows': len(rows),
                   'replaceable_windows': sum(r['replaceable'] for r in rows)}, f, indent=1, sort_keys=True,
                  ensure_ascii=False)
    print('[cl160] reconcile ok=%s' % recon['ok'], file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
