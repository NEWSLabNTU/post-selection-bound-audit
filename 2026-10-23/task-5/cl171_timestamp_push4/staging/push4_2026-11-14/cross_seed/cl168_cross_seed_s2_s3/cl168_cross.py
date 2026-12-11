"""CL168: cross-seed analysis of seed pair (20261007, 20261008) - registration amendment v1.0 FROZEN B3 items 1-3,
plus the post-hoc supplement (table 4, not in the registration).

Inputs (read only, SHA-checked): the two seeds' CL151-format scoring outputs actions.csv / windows.csv; the registered
city table and stat_inference.py (nominal bands, B = 1); cl152_desc.py (unchanged, SHA-checked) for the three-level
day-equal aggregation (ego_scorer.aggregate) and the band call.  No truth is read, no predictor is called, no policy is
fitted or evaluated.  D_w(a) = J_w(S0) - J_w(a) is the stored `D_mm` (Top-1 ADE gain, mm).

Rules (amendment 乙部 general rules + supplement 1, 7f8aeb9b):
 - argmax over swaps (a*) or over the 14 policy-legal deletions (d*): max gain <= 0 -> abstain (gain 0); ties -> the
   earliest in ledger action order: o slot ascending, then i in object-ID UTF-8 byte order.
 - Spearman: average ranks; a constant variable -> NA.  Within-window correlations are computed per window, NA windows
   are left out, and the three-level aggregation runs over the valid windows only.  The cross-window correlation
   (table 1) is one window-equal computation over the valid windows.
 - Day-equal means use the three-level aggregation (window -> recording -> vehicle-day) with zero extension; only the
   registered table-3 means carry the nominal resampling band (98.75 %, stat_inference f102a34b, B = 1).  Ratios are
   ratios of means, point only; a zero denominator is NA.
 - Quantiles: numpy.quantile linear (Hyndman-Fan type 7), window-equal.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import sys
import time

import numpy as np

REGISTERED = {
    'cl152_desc': '072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59',
    'stat_inference': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
    'city_csv': '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df',
    'actions_s': 'c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be',     # seed 20261007, CL151
    'windows_s': '01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe',
    'actions_t': '1852e47580318d25d4886879ba3924db2561a88bc8cee4760cde2357ef559884',     # seed 20261008, CL167
    'windows_t': '7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736',
}
SEED_S, SEED_T = '20261007', '20261008'
# Reconciliation targets: REPORT_CL152 / REPORT_CL167, T1_B1.csv (H-bar and the policy-legal deletion oracle H-bar^del).
RECON = {SEED_S: {'H': 63.99400844873285, 'Hdel': 32.26840869812124},
         SEED_T: {'H': 70.34919138811323, 'Hdel': 33.316262458160104}}
M_MM = 3.2495481599264366          # dispatch table 4 item 2
K = 14
A_S0, A_DEL, A_REP = 0, 1, 2       # cl131.common
TOL_RECON = 1e-9
TOL_SELF_RHO = 1e-12
TOL_D_MM = 1e-9                    # stored D_mm vs J(S0) - J(a)
QUANTS = (('min', 0.0), ('q25', 0.25), ('median', 0.5), ('q75', 0.75), ('max', 1.0))
NEED = ('window_id', 'a_type', 'o_slot', 'o_id', 'i_id', 'J_top1_mm', 'D_mm')


class Stop(Exception):
    pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def check_sha(path, want, label):
    got = sha256_file(path)
    if got != want:
        raise Stop('%s SHA %s != %s (%s)' % (label, got, want, path))
    return got


def load_cl152(path, want=REGISTERED['cl152_desc']):
    check_sha(path, want, 'cl152_desc.py')
    spec = importlib.util.spec_from_file_location('cl152_desc_072fa085', path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


# ----------------------------------------------------------------------------------------------- statistics
def avg_ranks(x):
    x = np.asarray(x, dtype=np.float64)
    _, inv, cnt = np.unique(x, return_inverse=True, return_counts=True)
    start = np.concatenate(([0], np.cumsum(cnt)[:-1])).astype(np.float64)
    return (start + (cnt + 1) / 2.0)[inv]                  # 1-based average rank of each tie group


def spearman(x, y):
    """Spearman with average ranks; None when n < 2 or either variable is constant."""
    x, y = np.asarray(x, dtype=np.float64), np.asarray(y, dtype=np.float64)
    if len(x) != len(y):
        raise Stop('spearman: length mismatch')
    if len(x) < 2 or np.all(x == x[0]) or np.all(y == y[0]):
        return None
    rx, ry = avg_ranks(x), avg_ranks(y)
    rx, ry = rx - rx.mean(), ry - ry.mean()
    return float(np.dot(rx, ry) / math.sqrt(float(np.dot(rx, rx)) * float(np.dot(ry, ry))))


def quantiles(vals):
    x = np.asarray(vals, dtype=np.float64)
    return {name: (float(np.quantile(x, q)) if len(x) else None) for name, q in QUANTS}


def classify(g, m=M_MM):
    """Transfer gain class: '>m', 'within' (-m <= g <= m), '<-m'."""
    return '>m' if g > m else '<-m' if g < -m else 'within'


# ----------------------------------------------------------------------------------------------- inputs
def read_windows(path):
    with open(path, newline='', encoding='utf-8') as f:
        return {r['window_id']: r for r in csv.DictReader(f)}


def iter_groups(path):
    """actions.csv rows (only the needed columns) grouped by window, in file order; windows must be contiguous."""
    seen = set()
    with open(path, newline='', encoding='utf-8') as f:
        rd = csv.reader(f)
        head = next(rd)
        idx = [head.index(c) for c in NEED]
        cur, buf = None, []
        for r in rd:
            row = tuple(r[j] for j in idx)
            if row[0] != cur:
                if buf:
                    yield cur, buf
                if row[0] in seen:
                    raise Stop('%s: window %s is not contiguous' % (path, row[0]))
                seen.add(row[0])
                cur, buf = row[0], []
            buf.append(row)
        if buf:
            yield cur, buf


def ident(row):
    """(window_id, action type, o, i) - the dispatch identity tuple."""
    return (row[0], int(row[1]), int(row[2]), row[4])


def tie_key(o, i):
    return (int(o), i.encode('utf-8'))


# ----------------------------------------------------------------------------------------------- per window, per seed
def seed_window(rows, w, chk):
    """One seed's window: D arrays and oracle choices.  `w` is the seed's windows.csv row."""
    wid = rows[0][0]
    kind = np.array([int(r[1]) for r in rows], dtype=np.int64)
    o = np.array([int(r[2]) for r in rows], dtype=np.int64)
    J = np.array([float(r[5]) for r in rows], dtype=np.float64)
    D = np.array([float(r[6]) for r in rows], dtype=np.float64)
    s0 = np.flatnonzero(kind == A_S0)
    if len(s0) != 1:
        raise Stop('%s: %d S0 rows' % (wid, len(s0)))
    s0 = int(s0[0])
    J0 = float(J[s0])
    dd = float(np.max(np.abs(D - (J0 - J))))
    chk['max_abs_D_minus_J0_minus_J_mm'] = max(chk['max_abs_D_minus_J0_minus_J_mm'], dd)
    if dd > TOL_D_MM:
        raise Stop('%s: stored D_mm differs from J(S0) - J(a) by %.3g mm' % (wid, dd))
    L_w, n_occ = int(w['L_w']), int(w['n_occ'])
    swap = np.flatnonzero(kind == A_REP)
    dele = np.flatnonzero(kind == A_DEL)
    if len(dele) != n_occ or len(swap) != n_occ * L_w or (L_w >= 1 and n_occ != K):
        raise Stop('%s: action counts do not match L_w / n_occ' % wid)
    # swaps in tie-rule order (o slot, then i byte order); record whether the file order already is that order
    skeys = [tie_key(rows[j][2], rows[j][4]) for j in swap]
    order = sorted(range(len(swap)), key=lambda k: skeys[k])
    if order != list(range(len(swap))):
        chk['windows_swap_file_order_not_tie_order'] += 1
    swap = swap[order]
    dele = np.array(sorted(dele, key=lambda j: int(o[j])), dtype=np.int64)
    Ds = D[swap]
    H = max(0.0, float(Ds.max())) if len(Ds) else 0.0
    a_star = None                                  # position in `swap` (tie order) of the oracle swap, None = abstain
    if len(Ds) and float(Ds.max()) > 0:
        a_star = int(np.flatnonzero(Ds == Ds.max())[0])
        if int(np.sum(Ds == Ds.max())) > 1:
            chk['windows_tied_max_swap'] += 1
    legal_del = L_w >= 1
    Dd = D[dele] if legal_del else np.array([], dtype=np.float64)
    Hdel = max(0.0, float(Dd.max())) if len(Dd) else 0.0
    d_star = None
    if len(Dd) and float(Dd.max()) > 0:
        d_star = int(np.flatnonzero(Dd == Dd.max())[0])
        if int(np.sum(Dd == Dd.max())) > 1:
            chk['windows_tied_max_deletion'] += 1
    # cross-checks against the seed's own windows.csv
    dh, dj = abs(H - float(w['H_w_mm'])), abs(J0 - float(w['J_S0_mm']))
    chk['max_abs_dH_vs_windows_csv_mm'] = max(chk['max_abs_dH_vs_windows_csv_mm'], dh)
    chk['max_abs_dJS0_vs_windows_csv_mm'] = max(chk['max_abs_dJS0_vs_windows_csv_mm'], dj)
    if dh > TOL_RECON or dj > TOL_RECON:
        raise Stop('%s: H_w / J(S0) differs from windows.csv' % wid)
    if legal_del:
        dg = abs(Hdel - max(0.0, float(w['max_G_del_mm'])))
        chk['max_abs_dHdel_vs_windows_csv_max_G_del_mm'] = max(chk['max_abs_dHdel_vs_windows_csv_max_G_del_mm'], dg)
        if dg > TOL_RECON:
            raise Stop('%s: H^del differs from windows.csv max_G_del_mm' % wid)
    if a_star is not None and int(swap[a_star]) != int(w['best_swap']):
        chk['windows_a_star_ne_windows_csv_best_swap'] += 1
    return {'J0': J0, 'Ds': Ds, 'Dd': Dd, 'swap_keys': [skeys[k] for k in order], 'del_o': [int(o[j]) for j in dele],
            'H': H, 'a_star': a_star, 'Hdel': Hdel, 'd_star': d_star, 'L_w': L_w}


def pair_window(wid, rs, rt, ws, wt, chk):
    if len(rs) != len(rt):
        raise Stop('%s: %d vs %d actions' % (wid, len(rs), len(rt)))
    for x, y in zip(rs, rt):
        if ident(x) != ident(y):
            raise Stop('%s: action identity differs between seeds: %r vs %r' % (wid, ident(x), ident(y)))
        if x[3] != y[3]:
            chk['actions_o_id_differs'] += 1
    chk['n_actions'] += len(rs)
    for f in ('vehicle_day', 'recording_id', 'L_w', 'n_occ'):
        if ws[f] != wt[f]:
            raise Stop('%s: windows.csv %s differs between seeds' % (wid, f))
    S, T = seed_window(rs, ws, chk['seed_' + SEED_S]), seed_window(rt, wt, chk['seed_' + SEED_T])
    if S['swap_keys'] != T['swap_keys'] or S['del_o'] != T['del_o']:
        raise Stop('%s: tie-ordered action keys differ between seeds' % wid)
    L_w = S['L_w']
    row = {'window_id': wid, 'vehicle_day': ws['vehicle_day'], 'recording_id': ws['recording_id'], 'L_w': L_w,
           'J0_s': S['J0'], 'J0_t': T['J0'], 'absdJ0': abs(S['J0'] - T['J0']),
           'H_s': S['H'], 'H_t': T['H'], 'Hdel_s': S['Hdel'], 'Hdel_t': T['Hdel'],
           'rho_D': None, 'rho_self_s': None, 'rho_self_t': None,
           'a_s': None, 'a_t': None, 'same_a': 0, 'both_abstain': 0, 'd_s': None, 'd_t': None}
    def tr(src, dst, D_dst_key, star_key):
        st = src[star_key]
        return float(dst[D_dst_key][st]) if st is not None else 0.0
    for a, b, name in ((S, T, 'st'), (T, S, 'ts'), (S, S, 'ss'), (T, T, 'tt')):
        row['g_' + name] = tr(a, b, 'Ds', 'a_star')
        row['gd_' + name] = tr(a, b, 'Dd', 'd_star')
    if L_w >= 1:
        row['rho_D'] = spearman(S['Ds'], T['Ds'])
        row['rho_self_s'] = spearman(S['Ds'], S['Ds'])
        row['rho_self_t'] = spearman(T['Ds'], T['Ds'])
        ka = lambda X: None if X['a_star'] is None else '%d|%s' % (X['swap_keys'][X['a_star']][0],
                                                                X['swap_keys'][X['a_star']][1].decode('utf-8'))
        row['a_s'], row['a_t'] = ka(S), ka(T)
        row['same_a'] = int(row['a_s'] is not None and row['a_s'] == row['a_t'])
        row['both_abstain'] = int(row['a_s'] is None and row['a_t'] is None)
        row['d_s'] = None if S['d_star'] is None else S['del_o'][S['d_star']]
        row['d_t'] = None if T['d_star'] is None else T['del_o'][T['d_star']]
    return row


def process(actions_s, actions_t, wins_s, wins_t, log=None):
    def seedchk():
        return {'max_abs_D_minus_J0_minus_J_mm': 0.0, 'max_abs_dH_vs_windows_csv_mm': 0.0,
                'max_abs_dJS0_vs_windows_csv_mm': 0.0, 'max_abs_dHdel_vs_windows_csv_max_G_del_mm': 0.0,
                'windows_swap_file_order_not_tie_order': 0, 'windows_tied_max_swap': 0, 'windows_tied_max_deletion': 0,
                'windows_a_star_ne_windows_csv_best_swap': 0}
    chk = {'n_actions': 0, 'actions_o_id_differs': 0, 'seed_' + SEED_S: seedchk(), 'seed_' + SEED_T: seedchk()}
    if set(wins_s) != set(wins_t):
        raise Stop('windows.csv window sets differ between seeds')
    gs, gt = iter_groups(actions_s), iter_groups(actions_t)
    rows, t0 = [], time.time()
    while True:
        a, b = next(gs, None), next(gt, None)
        if a is None and b is None:
            break
        if a is None or b is None or a[0] != b[0]:
            raise Stop('actions.csv window sequence differs between seeds at %s / %s'
                       % (a and a[0], b and b[0]))
        wid = a[0]
        if wid not in wins_s:
            raise Stop('%s: not in windows.csv' % wid)
        rows.append(pair_window(wid, a[1], b[1], wins_s[wid], wins_t[wid], chk))
        if log and len(rows) % 250 == 0:
            log('[cl168] %d windows, %.0f s' % (len(rows), time.time() - t0))
    if {r['window_id'] for r in rows} != set(wins_s):
        raise Stop('actions.csv window set differs from windows.csv')
    chk['windows'] = len(rows)
    chk['identity'] = 'identical (window_id, a_type, o_slot, i_id) sequence in both actions.csv: %d windows, %d actions' % (
        len(rows), chk['n_actions'])
    return rows, chk


# ----------------------------------------------------------------------------------------------- tables
COLUMNS = ['table', 'item', 'direction', 'stat', 'value', 'band_low', 'band_high', 'band_status', 'band_se', 'band_q',
           'n_windows', 'n_days', 'n_na_windows', 'n_na_days', 'note']


class Builder:
    def __init__(self, rows, D152, ES, SI, city):
        self.rows, self.D, self.ES, self.SI, self.city = rows, D152, ES, SI, city
        self.out, self.bands, self.values = [], {}, {}

    def rec(self, table, item, direction, stat, value, sel, valid, note='', key=None):
        ds, dv = {r['vehicle_day'] for r in sel}, {r['vehicle_day'] for r in valid}
        r = {'table': table, 'item': item, 'direction': direction, 'stat': stat, 'value': value, 'band_low': None,
             'band_high': None, 'band_status': 'point only', 'band_se': None, 'band_q': None, 'n_windows': len(valid),
             'n_days': len(dv), 'n_na_windows': len(sel) - len(valid), 'n_na_days': len(ds - dv), 'note': note}
        self.out.append(r)
        if key:
            self.values[key] = value
        return r

    def mean(self, table, item, direction, field, where=None, band=False, note='', key=None):
        sel = [r for r in self.rows if where is None or where(r)]
        valid = [r for r in sel if r[field] is not None]
        a = self.D.agg(self.ES, valid, field)
        r = self.rec(table, item, direction, 'day-equal mean', a['total'] if a else None, sel, valid, note, key)
        if band and a:
            b = self.D.band(self.SI, a, self.city)
            self.bands['%s|%s|%s' % (table, item, direction)] = b
            r['band_q'], r['band_se'] = b['q'], b['se']
            if b['usable']:
                r['band_low'], r['band_high'] = b['ci_low'], b['ci_high']
                r['band_status'] = 'nominal 98.75%% (stat_inference f102a34b, quantile %.4f, B=1)' % b['interval_quantile']
            else:
                r['band_status'] = 'not reported: ' + '; '.join(b['reasons'])
        return a

    def dist(self, table, item, direction, vals, sel, valid, note='window distribution, numpy.quantile linear (type 7)'):
        for name, v in quantiles(vals).items():
            self.rec(table, item, direction, name, v, sel, valid, note)


def ratio(num, den):
    return None if den is None or num is None or den == 0 else num / den


def build(rows, D152, ES, SI, city):
    B = Builder(rows, D152, ES, SI, city)
    allw = rows
    rep = [r for r in rows if r['L_w'] >= 1]
    dirs = (('st', '%s -> %s' % (SEED_S, SEED_T), 'H_t', 'Hdel_t'), ('ts', '%s -> %s' % (SEED_T, SEED_S), 'H_s', 'Hdel_s'))
    # ---- table 1 (B3 item 1)
    for item, sel, note in (('Spearman of H_w between seeds, replaceable windows (L_w >= 1) [main]', rep, ''),
                            ('Spearman of H_w between seeds, all windows', allw, 'includes the L_w = 0 structural zeros')):
        v = spearman([r['H_s'] for r in sel], [r['H_t'] for r in sel])
        B.rec(1, item, 'both', 'Spearman (average ranks, window-equal, one computation)', v, sel, sel if v is not None else [],
              note, key='T1|' + ('rep' if sel is rep else 'all'))
    # ---- table 2 (B3 item 2)
    B.mean(2, 'within-window Spearman of D_w(.) over the 14*L_w swaps', 'both', 'rho_D', where=lambda r: r['L_w'] >= 1,
           note='NA windows (a constant variable) excluded; three-level aggregation over valid windows', key='T2|mean')
    valid = [r for r in rep if r['rho_D'] is not None]
    B.dist(2, 'within-window Spearman of D_w(.): window distribution', 'both', [r['rho_D'] for r in valid], rep, valid)
    # ---- table 3 (B3 item 3)
    for d, label, hcol, _ in dirs:
        a = B.mean(3, 'oracle-action transfer: day-equal mean of D^(dst)_w(a*_src), all windows (zero extension)', label,
                   'g_' + d, band=True, note='a*_src abstains -> 0', key='T3|%s|mean' % d)
        h = B.mean(3, 'H-bar of the destination seed', label, hcol, key='T3|%s|Hbar_dst' % d)
        B.rec(3, 'ratio: transfer mean / H-bar of the destination seed', label, 'ratio of means',
              ratio(a['total'], h['total']), allw, allw, note='point only', key='T3|%s|ratio' % d)
    # ---- table 4 (post hoc, not in the registration)
    NR = 'not in the registration (post hoc)'
    B.rec(4, '1: replaceable windows whose oracle swaps are the same action (both non-abstain)', 'both', 'windows',
          sum(r['same_a'] for r in rep), rep, rep, NR, key='T4|same')
    B.rec(4, '1: replaceable windows where both seeds abstain', 'both', 'windows', sum(r['both_abstain'] for r in rep),
          rep, rep, NR, key='T4|both_abstain')
    for d, label, _, hdel in dirs:
        src = 's' if d == 'st' else 't'
        sel = [r for r in rows if r['a_' + src] is not None]
        g = [r['g_' + d] for r in sel]
        for cls in ('>m', 'within', '<-m'):
            B.rec(4, '2: transfer gain class %s (m = %r; within = [-m, m])' % (cls, M_MM), label, 'windows',
                  sum(1 for x in g if classify(x) == cls), sel, sel, NR + '; windows where a*_src is not abstain',
                  key='T4|%s|%s' % (d, cls))
        B.rec(4, '2: transfer gain exactly equal to +m or -m', label, 'windows', sum(1 for x in g if abs(x) == M_MM),
              sel, sel, NR + '; boundary reading check', key='T4|%s|eq_m' % d)
        B.dist(4, '2: transfer gain window distribution (a*_src not abstain)', label, g, sel, sel)
        a = B.mean(4, '3: best-deletion-slot transfer: day-equal mean of D^(dst)_w(d*_src), all windows (zero extension)',
                   label, 'gd_' + d, note=NR + '; d*_src = argmax over the 14 policy-legal deletions, max <= 0 -> abstain (0); '
                   'L_w = 0 windows: 0', key='T4|%s|gd_mean' % d)
        h = B.mean(4, '3: H-bar^del of the destination seed (policy-legal deletion oracle)', label, hdel, note=NR,
                   key='T4|%s|Hdel_dst' % d)
        B.rec(4, '3: ratio: best-deletion-slot transfer mean / H-bar^del of the destination seed', label, 'ratio of means',
              ratio(a['total'], h['total']), allw, allw, NR + '; point only', key='T4|%s|gd_ratio' % d)
    B.mean(4, '4: |J_w(S0) seed s - J_w(S0) seed s\'|', 'both', 'absdJ0', note=NR, key='T4|absdJ0|day')
    x = np.array([r['absdJ0'] for r in allw], dtype=np.float64)
    B.rec(4, '4: |J_w(S0) seed s - J_w(S0) seed s\'|', 'both', 'window-equal mean', float(np.mean(x)), allw, allw, NR,
          key='T4|absdJ0|wmean')
    B.rec(4, '4: |J_w(S0) seed s - J_w(S0) seed s\'|', 'both', 'window median', float(np.median(x)), allw, allw, NR,
          key='T4|absdJ0|median')
    # ---- alternative reading (ambiguity section): 'same action' including both-abstain
    B.rec(4, '1 (alternative reading): same oracle choice including both-abstain', 'both', 'windows',
          sum(r['same_a'] + r['both_abstain'] for r in rep), rep, rep, NR + '; = row 1 + row 2', key='T4|same_incl_abstain')
    return B


def reconcile(rows, B, D152, ES, recon):
    out, ok = {}, True
    for seed, sfx in ((SEED_S, 's'), (SEED_T, 't')):
        for q, field in (('H', 'H_' + sfx), ('Hdel', 'Hdel_' + sfx)):
            v = D152.agg(ES, rows, field)['total']
            d = abs(v - recon[seed][q])
            out['1|%s|%s' % (seed, q)] = {'script': v, 'reported': recon[seed][q], 'abs_diff': d, 'ok': d <= TOL_RECON}
            ok &= d <= TOL_RECON
    for seed, sfx, self_ in ((SEED_S, 's', 'ss'), (SEED_T, 't', 'tt')):
        m = D152.agg(ES, rows, 'g_' + self_)['total']
        h = D152.agg(ES, rows, 'H_' + sfx)['total']
        r = ratio(m, h)
        ok2 = abs(m - h) <= TOL_RECON and r is not None and abs(r - 1.0) <= TOL_RECON
        out['2|%s->%s' % (seed, seed)] = {'transfer_mean': m, 'H_bar': h, 'abs_diff': abs(m - h), 'ratio': r, 'ok': ok2}
        ok &= ok2
        md = D152.agg(ES, rows, 'gd_' + self_)['total']
        hd = D152.agg(ES, rows, 'Hdel_' + sfx)['total']
        out['2b|%s->%s deletion (extra check)' % (seed, seed)] = {'transfer_mean': md, 'H_bar_del': hd,
                                                                  'abs_diff': abs(md - hd), 'ok': abs(md - hd) <= TOL_RECON}
        ok &= abs(md - hd) <= TOL_RECON
        vals = [r['rho_self_' + sfx] for r in rows if r['L_w'] >= 1]
        valid = [v for v in vals if v is not None]
        dev = max((abs(v - 1.0) for v in valid), default=0.0)
        ok3 = dev <= TOL_SELF_RHO
        out['3|%s self Spearman' % seed] = {'valid_windows': len(valid), 'na_windows': len(vals) - len(valid),
                                            'max_abs_rho_minus_1': dev, 'ok': ok3}
        ok &= ok3
    out['ok'] = bool(ok)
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


WINDOW_COLUMNS = ['window_id', 'vehicle_day', 'recording_id', 'L_w', 'J0_s', 'J0_t', 'absdJ0', 'H_s', 'H_t', 'Hdel_s',
                  'Hdel_t', 'rho_D', 'rho_self_s', 'rho_self_t', 'a_s', 'a_t', 'same_a', 'both_abstain', 'd_s', 'd_t',
                  'g_st', 'g_ts', 'g_ss', 'g_tt', 'gd_st', 'gd_ts', 'gd_ss', 'gd_tt']
TABLE_FILES = {1: 'T1_H_consistency.csv', 2: 'T2_D_within.csv', 3: 'T3_oracle_transfer.csv', 4: 'T4_supplement_posthoc.csv'}


def analyze(a, registered=REGISTERED, recon=RECON, log=None):
    """Everything after the inputs are fixed.  Returns (rc, payload).  rc 3 = reconciliation failed (tables still written)."""
    t_start = time.strftime('%Y-%m-%d %H:%M:%S %z')
    shas = {}
    D152 = load_cl152(a.cl152, registered['cl152_desc'])
    shas['cl152_desc'] = registered['cl152_desc']
    SI = D152.load_stat_inference(a.stat_inference, registered['stat_inference'])
    city = D152.load_city_map(a.city_csv, registered['city_csv'])
    from cl131 import scoring as SC                    # registered scorer (SHA-checked by load_ego_scorer)
    ES = SC.load_ego_scorer(a.scorer_dir)
    for key, path in (('actions_s', a.actions_s), ('windows_s', a.windows_s), ('actions_t', a.actions_t),
                      ('windows_t', a.windows_t)):
        shas[key] = check_sha(path, registered[key], key)
    ws, wt = read_windows(a.windows_s), read_windows(a.windows_t)
    rows, chk = process(a.actions_s, a.actions_t, ws, wt, log=log)
    for r in rows:
        city[r['vehicle_day']]
    os.makedirs(a.out, exist_ok=True)
    write_csv(os.path.join(a.out, 'window_cross.csv'), rows, WINDOW_COLUMNS)
    B = build(rows, D152, ES, SI, city)
    rec = reconcile(rows, B, D152, ES, recon)
    for t, name in TABLE_FILES.items():
        write_csv(os.path.join(a.out, name), [r for r in B.out if r['table'] == t], COLUMNS)
    with open(os.path.join(a.out, 'BANDS.json'), 'w', encoding='utf-8') as f:
        json.dump(B.bands, f, indent=1, sort_keys=True, ensure_ascii=False)
    chk.update(started=t_start, finished=time.strftime('%Y-%m-%d %H:%M:%S %z'), input_sha256=shas,
               m_mm=M_MM, truth_read=False, predictor_called=False)
    with open(os.path.join(a.out, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump({'checks': chk, 'reconcile': rec}, f, indent=1, sort_keys=True, ensure_ascii=False)
    return (0 if rec['ok'] else 3), {'rows': rows, 'builder': B, 'reconcile': rec, 'checks': chk}


def main(argv=None, registered=REGISTERED, recon=RECON):
    ap = argparse.ArgumentParser(description='CL168 cross-seed analysis (B3 items 1-3 + post-hoc supplement)')
    ap.add_argument('--actions-s', required=True, help='seed 20261007 actions.csv')
    ap.add_argument('--windows-s', required=True)
    ap.add_argument('--actions-t', required=True, help='seed 20261008 actions.csv')
    ap.add_argument('--windows-t', required=True)
    ap.add_argument('--cl152', required=True)
    ap.add_argument('--stat-inference', required=True)
    ap.add_argument('--city-csv', required=True)
    ap.add_argument('--scorer-dir', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    try:
        rc, payload = analyze(a, registered, recon, log=lambda s: print(s, file=sys.stderr))
    except Stop as e:
        print('[cl168] STOP: %s' % e, file=sys.stderr)
        return 4
    print('[cl168] %s' % ('done' if rc == 0 else 'done; RECONCILIATION FAILED (tables written, see RUN_CHECKS.json)'),
          file=sys.stderr)
    return rc


if __name__ == '__main__':
    sys.exit(main())
