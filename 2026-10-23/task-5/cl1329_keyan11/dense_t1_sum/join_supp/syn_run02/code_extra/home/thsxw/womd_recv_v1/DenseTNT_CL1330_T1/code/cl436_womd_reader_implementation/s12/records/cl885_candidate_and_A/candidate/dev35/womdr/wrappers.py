"""WOMD ports of the frozen cross-seed wrappers (item 7 rows 054-085; item 10 N2 rows 142-148; W:46-83; X A4-A5).

Within-window rules are the frozen CL168 / CL176 code paths (cl168_cross.py ed64ad2a: seed_window, pair_window, build,
reconcile; cl176_cross.py 20dabc5a: oracle, window_pair, build, reconcile; cl172_analysis.py window_tables / full_fit /
spearman). Registered changes only (W:44, 67, 78-83; X A5):
  - unit and key = scenario (window_id = scenario_id); no vehicle-day / recording grouping; identity check on
    (scenario, a_type, o_slot, incoming Track.id) and the formal integer key (a_type, o_slot, i_index)
  - every mean is a scenario-equal mean, literal 'scenario-equal mean' (and 'sum of the five scenario-equal means')
  - banded ordinary rows: primary 95% and nominal 98.75% on draws 0-1999, missing-ignoring (X A3); ratios point-only
  - N2 (same checkpoint, original -> perturbed): own-H zero exception (A:216; W:82)
  - distributions with <= 4 distinct supporting scenes: count + suppression marker only (W:113)
"""
import math

import numpy as np

from . import draws as DR
from .common import SUPPRESS_AT, LIT_SCENE_EQUAL, LIT_SUM_FIVE, Stop

K = 14
A_S0, A_DEL, A_REP = 0, 1, 2
TOL_RECON = 1e-9
TOL_SELF_RHO = 1e-12
TOL_D_MM = 1e-9
QUANTS168 = (('min', 0.0), ('q25', 0.25), ('median', 0.5), ('q75', 0.75), ('max', 1.0))
QUANTS176 = (('min', 0.0), ('Q1', 0.25), ('median', 0.5), ('Q3', 0.75), ('max', 1.0))
TERMS = (('mu', 'table mean mu_dst'), ('out', 'swap-out term alpha_dst(o*)'), ('in', 'swap-in term beta_dst(i*)'),
         ('resid', 'interaction residual e_dst(o*, i*)'), ('l1', 'L_w = 1 column D_dst(a*_src)'))
STRATA = (('L_w 2-26', 2, 26), ('L_w 27-52', 27, 52), ('L_w >= 53', 53, 10 ** 9))


def smean(vals):
    v = [x for x in vals if x is not None]
    return (math.fsum(v) / len(v)) if v else None


def ratio(num, den):
    return None if den is None or num is None or den == 0 else num / den


def tie_key(o, i_id):
    return (int(o), i_id.encode('utf-8'))


def classify(g, m):
    return '>m' if g > m else '<-m' if g < -m else 'within'


# ------------------------------------------------------------------------------------------------ CL168: per scene
def seed_window(rows, w, chk):
    """cl168_cross.seed_window on formal rows (a_type,o_slot,o_id,i_id,i_index,J,D)."""
    kind = np.array([r[0] for r in rows], dtype=np.int64)
    o = np.array([r[1] for r in rows], dtype=np.int64)
    J = np.array([r[5] for r in rows], dtype=np.float64)
    D = np.array([r[6] for r in rows], dtype=np.float64)
    s0 = np.flatnonzero(kind == A_S0)
    if len(s0) != 1:
        raise Stop('cl168_identity', 'S0 rows')
    J0 = float(J[int(s0[0])])
    dd = float(np.max(np.abs(D - (J0 - J))))
    chk['max_abs_D_minus_J0_minus_J_mm'] = max(chk['max_abs_D_minus_J0_minus_J_mm'], dd)
    if dd > TOL_D_MM:
        raise Stop('cl168_identity', 'stored D differs from J0 - J')
    L_w, n_occ = int(w['L_w']), int(w['n_occ'])
    swap = np.flatnonzero(kind == A_REP)
    dele = np.flatnonzero(kind == A_DEL)
    if len(dele) != n_occ or len(swap) != n_occ * L_w or (L_w >= 1 and n_occ != K):
        raise Stop('cl168_identity', 'action counts')
    skeys = [tie_key(rows[j][1], rows[j][3]) for j in swap]
    order = sorted(range(len(swap)), key=lambda k: skeys[k])
    if order != list(range(len(swap))):
        chk['windows_swap_file_order_not_tie_order'] += 1
    swap = swap[order]
    dele = np.array(sorted(dele, key=lambda j: int(o[j])), dtype=np.int64)
    Ds = D[swap]
    H = max(0.0, float(Ds.max())) if len(Ds) else 0.0
    a_star = None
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
    dh, dj = abs(H - float(w['H_w_mm'])), abs(J0 - float(w['J_S0_mm']))
    chk['max_abs_dH_vs_windows_csv_mm'] = max(chk['max_abs_dH_vs_windows_csv_mm'], dh)
    chk['max_abs_dJS0_vs_windows_csv_mm'] = max(chk['max_abs_dJS0_vs_windows_csv_mm'], dj)
    if dh > TOL_RECON or dj > TOL_RECON:
        raise Stop('cl168_reconciliation', 'H / J(S0) differs from windows table')
    if legal_del:
        dg = abs(Hdel - max(0.0, float(w['max_G_del_mm'])))
        chk['max_abs_dHdel_vs_windows_csv_max_G_del_mm'] = max(chk['max_abs_dHdel_vs_windows_csv_max_G_del_mm'], dg)
        if dg > TOL_RECON:
            raise Stop('cl168_reconciliation', 'Hdel differs from windows table')
    if a_star is not None and int(swap[a_star]) != int(w['best_swap']):
        chk['windows_a_star_ne_windows_csv_best_swap'] += 1
    return {'J0': J0, 'Ds': Ds, 'Dd': Dd, 'swap_keys': [skeys[k] for k in order], 'del_o': [int(o[j]) for j in dele],
            'H': H, 'a_star': a_star, 'Hdel': Hdel, 'd_star': d_star, 'L_w': L_w,
            'a_star_key': None if a_star is None else (int(swap[a_star]),)}


def spearman168(x, y):
    x, y = np.asarray(x, dtype=np.float64), np.asarray(y, dtype=np.float64)
    if len(x) != len(y):
        raise Stop('cl168_identity', 'spearman length')
    if len(x) < 2 or np.all(x == x[0]) or np.all(y == y[0]):
        return None
    rx, ry = avg_ranks(x), avg_ranks(y)
    rx, ry = rx - rx.mean(), ry - ry.mean()
    return float(np.dot(rx, ry) / math.sqrt(float(np.dot(rx, rx)) * float(np.dot(ry, ry))))


def avg_ranks(x):
    x = np.asarray(x, dtype=np.float64)
    _, inv, cnt = np.unique(x, return_inverse=True, return_counts=True)
    start = np.concatenate(([0], np.cumsum(cnt)[:-1])).astype(np.float64)
    return (start + (cnt + 1) / 2.0)[inv]


def pair_window(sid, rs, rt, ws, wt, chk, lab_s, lab_t):
    if len(rs) != len(rt):
        raise Stop('cl168_identity', 'action count differs between ledgers')
    for x, y in zip(rs, rt):
        if (x[0], x[1], x[3], x[4]) != (y[0], y[1], y[3], y[4]):
            raise Stop('cl168_identity', 'action identity differs between ledgers')
        if x[2] != y[2]:
            raise Stop('cl168_identity', 'outgoing ID differs between ledgers')      # finding 14: stop, not count
    chk['n_actions'] += len(rs)
    for f in ('L_w', 'n_occ'):
        if int(ws[f]) != int(wt[f]):
            raise Stop('cl168_identity', 'scene structure differs between ledgers')
    S, T = seed_window(rs, ws, chk['seed_' + lab_s]), seed_window(rt, wt, chk['seed_' + lab_t])
    if S['swap_keys'] != T['swap_keys'] or S['del_o'] != T['del_o']:
        raise Stop('cl168_identity', 'tie-ordered keys differ')
    L_w = S['L_w']
    row = {'scenario_id': sid, 'L_w': L_w, 'J0_s': S['J0'], 'J0_t': T['J0'], 'absdJ0': abs(S['J0'] - T['J0']),
           'H_s': S['H'], 'H_t': T['H'], 'Hdel_s': S['Hdel'], 'Hdel_t': T['Hdel'], 'rho_D': None, 'rho_self_s': None,
           'rho_self_t': None, 'a_s': None, 'a_t': None, 'same_a': 0, 'both_abstain': 0, 'd_s': None, 'd_t': None,
           'a_s_key': None, 'a_t_key': None}

    def tr(src, dst, key, star):
        st = src[star]
        return float(dst[key][st]) if st is not None else 0.0
    for a, b, name in ((S, T, 'st'), (T, S, 'ts'), (S, S, 'ss'), (T, T, 'tt')):
        row['g_' + name] = tr(a, b, 'Ds', 'a_star')
        row['gd_' + name] = tr(a, b, 'Dd', 'd_star')
    if L_w >= 1:
        row['rho_D'] = spearman168(S['Ds'], T['Ds'])
        row['rho_self_s'] = spearman168(S['Ds'], S['Ds'])
        row['rho_self_t'] = spearman168(T['Ds'], T['Ds'])
        ka = lambda X: None if X['a_star'] is None else '%d|%s' % (X['swap_keys'][X['a_star']][0],
                                                                X['swap_keys'][X['a_star']][1].decode('utf-8'))
        row['a_s'], row['a_t'] = ka(S), ka(T)
        row['same_a'] = int(row['a_s'] is not None and row['a_s'] == row['a_t'])
        row['both_abstain'] = int(row['a_s'] is None and row['a_t'] is None)
        row['d_s'] = None if S['d_star'] is None else S['del_o'][S['d_star']]
        row['d_t'] = None if T['d_star'] is None else T['del_o'][T['d_star']]
    row['_Ds_s'], row['_Ds_t'] = S['Ds'], T['Ds']
    return row


def seedchk():
    return {'max_abs_D_minus_J0_minus_J_mm': 0.0, 'max_abs_dH_vs_windows_csv_mm': 0.0, 'max_abs_dJS0_vs_windows_csv_mm': 0.0,
            'max_abs_dHdel_vs_windows_csv_max_G_del_mm': 0.0, 'windows_swap_file_order_not_tie_order': 0,
            'windows_tied_max_swap': 0, 'windows_tied_max_deletion': 0, 'windows_a_star_ne_windows_csv_best_swap': 0}


class Table:
    def __init__(self, M2000, final):
        self.out, self.values, self.bands = [], {}, {}
        self.D = DR.Draws(M2000)
        self.pos = {w: i for i, w in enumerate(final)}
        self.n = len(final)

    def rec(self, table, item, direction, stat, value, n_valid, n_sel, note='', key=None, **extra):
        r = {'table': table, 'item': item, 'direction': direction, 'stat': stat, 'value': value,
             'n_scenes': n_valid, 'n_na_scenes': n_sel - n_valid, 'note': note}
        r.update(extra)
        self.out.append(r)
        if key:
            self.values[key] = value
        return r

    def mean(self, table, item, direction, rows, field, band=False, note='', key=None, stat=LIT_SCENE_EQUAL):
        vals = [r[field] for r in rows]
        valid = [v for v in vals if v is not None]
        m = smean(valid)
        extra = {}
        if band and len({r['scenario_id'] for r in rows if r[field] is not None}) <= SUPPRESS_AT:
            extra = {'primary95_low': None, 'primary95_high': None, 'nominal9875_low': None, 'nominal9875_high': None,
                     'band_status': 'suppressed: <= 4 supporting scenes (spec 439)', 'suppressed_small_cell': True}
            self.bands[key or item] = extra
        elif band:
            x = np.full(self.n, np.nan)
            for r in rows:
                if r[field] is not None:
                    x[self.pos[r['scenario_id']]] = r[field]
            dm, _, _ = DR.mean_draws(self.D, x, 2000)
            b95, b9875 = DR.nan_band(dm, 'P95'), DR.nan_band(dm, 'P9875')
            extra = {'primary95_low': b95[0] if b95 else None, 'primary95_high': b95[1] if b95 else None,
                     'nominal9875_low': b9875[0] if b9875 else None, 'nominal9875_high': b9875[1] if b9875 else None,
                     'band_status': 'primary 95% and nominal 98.75% (scene resampling, draws 0-1999)'}
            self.bands[key or item] = extra
        self.rec(table, item, direction, stat, m, len(valid), len(vals), note, key, **extra)
        return m

    def dist(self, table, item, direction, vals, quants, note='scene distribution, numpy.quantile linear'):
        x = np.asarray([v for v in vals if v is not None], dtype=np.float64)
        if len(x) <= 4:
            self.rec(table, item, direction, 'count', len(x), len(x), len(vals), 'suppressed: <= 4 scenes',
                     suppressed_small_cell=True)
            return
        for name, q in quants:
            self.rec(table, item, direction, name, float(np.quantile(x, q)), len(x), len(vals), note)


def cl168_run(S, T, m_mm, final, M2000, mode='ordinary'):
    """S, T: {'label', 'actions': {sid: [rows]}, 'windows': {sid: row}, 't1': {'H':..,'Hdel':..}}. Returns dict."""
    ls, lt = S['label'], T['label']
    chk = {'n_actions': 0, 'actions_o_id_differs': 0, 'seed_' + ls: seedchk(), 'seed_' + lt: seedchk()}
    if set(S['windows']) != set(final) or set(T['windows']) != set(final):
        raise Stop('cl168_identity', 'scene sets differ from the final list')
    rows = [pair_window(w, S['actions'][w], T['actions'][w], S['windows'][w], T['windows'][w], chk, ls, lt)
            for w in final]
    B = Table(M2000, final)
    rep = [r for r in rows if r['L_w'] >= 1]
    dirs = (('st', '%s -> %s' % (ls, lt), 'H_t', 'Hdel_t'), ('ts', '%s -> %s' % (lt, ls), 'H_s', 'Hdel_s'))
    for item, sel, k_ in (('Spearman of H_w between seeds, replaceable windows (L_w >= 1) [main]', rep, 'rep'),
                          ('Spearman of H_w between seeds, all windows', rows, 'all')):
        v = spearman168([r['H_s'] for r in sel], [r['H_t'] for r in sel])
        B.rec(1, item, 'both', 'Spearman (average ranks, scene-equal, one computation)', v,
              len(sel) if v is not None else 0, len(sel), key='T1|' + k_)
    B.mean(2, 'within-window Spearman of D_w(.) over the 14*L_w swaps', 'both', rep, 'rho_D', key='T2|mean',
           note='NA scenes (a constant variable or fewer than two cells) excluded and counted')
    B.rec(2, 'excluded scenes (fewer than two cells or exact constant on either side)', 'both', 'count',
          sum(1 for r in rep if r['rho_D'] is None), len(rep), len(rep), key='T2|excluded')
    B.dist(2, 'within-window Spearman of D_w(.): scene distribution', 'both', [r['rho_D'] for r in rep], QUANTS168)
    for d, label, hcol, _ in dirs:
        a = B.mean(3, 'oracle-action transfer: scenario-equal mean of D^(dst)_w(a*_src), all windows (zero extension)',
                   label, rows, 'g_' + d, band=True, note='a*_src abstains -> 0', key='T3|%s|mean' % d)
        h = B.mean(3, 'H-bar of the destination seed', label, rows, hcol, key='T3|%s|Hbar_dst' % d)
        B.rec(3, 'ratio: transfer mean / H-bar of the destination seed', label, 'ratio of means', ratio(a, h),
              len(rows), len(rows), 'point only', key='T3|%s|ratio' % d)
    NR = 'not in the registration (post hoc)'
    B.rec(4, '1: replaceable windows whose oracle swaps are the same action (both non-abstain)', 'both', 'windows',
          sum(r['same_a'] for r in rep), len(rep), len(rep), NR, key='T4|same')
    B.rec(4, '1: replaceable windows where both seeds abstain', 'both', 'windows', sum(r['both_abstain'] for r in rep),
          len(rep), len(rep), NR, key='T4|both_abstain')
    for d, label, _, hdel in dirs:
        src = 's' if d == 'st' else 't'
        sel = [r for r in rows if r['a_' + src] is not None]
        g = [r['g_' + d] for r in sel]
        for cls in ('>m', 'within', '<-m'):
            B.rec(4, '2: transfer gain class %s (m = %r; within = [-m, m])' % (cls, m_mm), label, 'windows',
                  sum(1 for x in g if classify(x, m_mm) == cls), len(sel), len(sel), NR, key='T4|%s|%s' % (d, cls))
        B.rec(4, '2: transfer gain exactly equal to +m or -m', label, 'windows', sum(1 for x in g if abs(x) == m_mm),
              len(sel), len(sel), NR, key='T4|%s|eq_m' % d)
        B.dist(4, '2: transfer gain window distribution (a*_src not abstain)', label, g, QUANTS168)
        a = B.mean(4, '3: best-deletion-slot transfer: scenario-equal mean of D^(dst)_w(d*_src), all windows (zero '
                      'extension)', label, rows, 'gd_' + d, note=NR, key='T4|%s|gd_mean' % d)
        h = B.mean(4, '3: H-bar^del of the destination seed (policy-legal deletion oracle)', label, rows, hdel, note=NR,
                   key='T4|%s|Hdel_dst' % d)
        B.rec(4, '3: ratio: best-deletion-slot transfer mean / H-bar^del of the destination seed', label,
              'ratio of means', ratio(a, h), len(rows), len(rows), NR + '; point only', key='T4|%s|gd_ratio' % d)
    B.mean(4, "4: |J_w(S0) seed s - J_w(S0) seed s'|", 'both', rows, 'absdJ0', note=NR, key='T4|absdJ0|scene')
    x = np.array([r['absdJ0'] for r in rows], dtype=np.float64)
    B.rec(4, "4: |J_w(S0) seed s - J_w(S0) seed s'|", 'both', 'window-equal mean', float(np.mean(x)), len(rows),
          len(rows), NR + '; historical flat-mean counterpart', key='T4|absdJ0|wmean')
    if len(rows) > 4:
        B.rec(4, "4: |J_w(S0) seed s - J_w(S0) seed s'|", 'both', 'window median', float(np.median(x)), len(rows),
              len(rows), NR, key='T4|absdJ0|median')
    B.rec(4, '1 (alternative reading): same oracle choice including both-abstain', 'both', 'windows',
          sum(r['same_a'] + r['both_abstain'] for r in rep), len(rep), len(rep), NR, key='T4|same_incl_abstain')
    recon = reconcile168(rows, S, T, mode)
    if not recon['ok']:
        raise Stop('cl168_reconciliation', 'rc 3')
    # ordinary-path directed series on the shared 2,000-row prefix (RAM only; compared with step 1a, spec 61)
    series = {}
    for d, _, hcol, _ in dirs:
        g = np.array([r['g_' + d] for r in rows], dtype=np.float64)
        h = np.array([r[hcol] for r in rows], dtype=np.float64)
        series[d] = {'transfer': DR.mean_draws(B.D, g, 2000)[0], 'Hbar': DR.mean_draws(B.D, h, 2000)[0]}
    return {'tables': B.out, 'values': B.values, 'bands': B.bands, 'rows': rows, 'checks': chk, 'recon': recon,
            'm_mm': m_mm, 'series': series}


def reconcile168(rows, S, T, mode):
    out, ok = {}, True
    for lab, sfx, X in ((S['label'], 's', S), (T['label'], 't', T)):
        for q, field, tk in (('H', 'H_' + sfx, 'H (oracle headroom)'),
                             ('Hdel', 'Hdel_' + sfx, 'H^del (policy-legal deletion oracle)')):
            v = smean([r[field] for r in rows])
            want = X['t1'][tk]
            d = abs(v - want)
            out['1|%s|%s' % (lab, q)] = {'script': v, 'target': want, 'abs_diff': d, 'ok': d <= TOL_RECON}
            ok &= d <= TOL_RECON
    for lab, sfx, self_ in ((S['label'], 's', 'ss'), (T['label'], 't', 'tt')):
        m = smean([r['g_' + self_] for r in rows])
        h = smean([r['H_' + sfx] for r in rows])
        if mode == 'n2' and h == 0:
            ok2 = m == 0
            out['2|%s self' % lab] = {'transfer_mean': m, 'H_bar': h, 'self_ratio': 'not applicable', 'ok': ok2}
        else:
            r_ = ratio(m, h)
            ok2 = abs(m - h) <= TOL_RECON and r_ is not None and abs(r_ - 1.0) <= TOL_RECON
            out['2|%s self' % lab] = {'transfer_mean': m, 'H_bar': h, 'ratio': r_, 'ok': ok2}
        ok &= ok2
        md = smean([r['gd_' + self_] for r in rows])
        hd = smean([r['Hdel_' + sfx] for r in rows])
        out['2b|%s self deletion' % lab] = {'abs_diff': abs(md - hd), 'ok': abs(md - hd) <= TOL_RECON}
        ok &= abs(md - hd) <= TOL_RECON
        vals = [r['rho_self_' + sfx] for r in rows if r['L_w'] >= 1]
        valid = [v for v in vals if v is not None]
        dev = max((abs(v - 1.0) for v in valid), default=0.0)
        out['3|%s self Spearman' % lab] = {'valid': len(valid), 'na': len(vals) - len(valid), 'max_abs_rho_minus_1': dev,
                                           'ok': dev <= TOL_SELF_RHO}
        ok &= dev <= TOL_SELF_RHO
    out['ok'] = bool(ok)
    return out


# ------------------------------------------------------------------------------------------------ CL176
def oracle176(flat):
    if flat.size == 0 or float(flat.max()) <= 0:
        return None, 0
    hit = np.flatnonzero(flat == flat.max())
    return int(hit[0]), int(len(hit))


def cl176_run(A, sa, sb, store_a, store_b, wq_a, wq_b, final, t3, same_target, M2000, both_target=None):
    """sa, sb: seed labels; store_*: (ids, arrays); wq_*: {sid: window row}; t3: {'23','32','22','33'} targets from the
    sealed CL168 tables; same_target: CL168 T4 same count. Direction labels as frozen: 23 = a->b, 32 = b->a."""
    ids_a, st_a = store_a
    ids_b, st_b = store_b
    if ids_a != list(final) or ids_b != list(final):
        raise Stop('cl176_identity', 'store scene order differs from the final list')
    DIRS = (('23', 'a', 'b'), ('32', 'b', 'a'), ('22', 'a', 'a'), ('33', 'b', 'b'))
    rows = []
    chk = {'max_abs_dH': 0.0, 'positive_ties': 0, 'identity': 0.0, 'r_means_differ': 0, 'near_const': 0,
           'max_abs_dR2_vs_B7': 0.0, 'R2_na_status_differs': 0, 'B7_windows': 0}
    for k, sid in enumerate(final):
        wa, wb = wq_a[sid], wq_b[sid]
        if int(wa['L_w']) != int(wb['L_w']) or int(wa['n_occ']) != int(wb['n_occ']):
            raise Stop('cl176_identity', 'scene structure differs')
        L = int(wa['L_w'])
        tabs = {'a': A.window_tables(st_a, k, wa), 'b': A.window_tables(st_b, k, wb)}
        D = {s_: tabs[s_][0]['top1'] for s_ in ('a', 'b')}
        row = {'scenario_id': sid, 'L_w': L}
        a, fit = {}, {}
        for s, w in (('a', wa), ('b', wb)):
            flat = D[s].ravel()
            H = max(0.0, float(flat.max())) if L else 0.0
            chk['max_abs_dH'] = max(chk['max_abs_dH'], abs(H - float(w['H_top1'])))
            row['H_' + s] = H
            a[s], t = oracle176(flat) if L else (None, 0)
            if t > 1:
                chk['positive_ties'] += 1
            row['a_' + s] = a[s]
            fit[s] = A.full_fit(D[s]) if L >= 2 else None
            row['R2_' + s] = fit[s]['R2'] if fit[s] else None
            if L >= 2:                                   # B7 reconstructed independently in joint RAM (cl176:136-143)
                b7, _ = A.b7_window(tabs[s][0], tabs[s][1], 'top1')
                chk['B7_windows'] += 1
                if (b7['R2'] is None) != (row['R2_' + s] is None):
                    chk['R2_na_status_differs'] += 1
                elif b7['R2'] is not None:
                    chk['max_abs_dR2_vs_B7'] = max(chk['max_abs_dR2_vs_B7'], abs(b7['R2'] - row['R2_' + s]))
        row['same_a'] = int(L >= 1 and a['a'] is not None and a['a'] == a['b'])
        row['both_abstain'] = int(L >= 1 and a['a'] is None and a['b'] is None)
        for kk in ('common_support', 'r_out', 'r_in', 'd'):
            row[kk] = None
        if L >= 2:
            cs = {}
            for s in ('a', 'b'):
                cs['alpha_' + s] = bool(np.all(fit[s]['alpha'] == fit[s]['alpha'][0]))
                cs['beta_' + s] = bool(np.all(fit[s]['beta'] == fit[s]['beta'][0]))
                row['const_alpha_' + s], row['const_beta_' + s] = int(cs['alpha_' + s]), int(cs['beta_' + s])
            row['common_support'] = int(not any(cs.values()))
            if row['common_support']:
                row['r_out'] = A.spearman(fit['a']['alpha'], fit['b']['alpha'])
                row['r_in'] = A.spearman(fit['a']['beta'], fit['b']['beta'])
                if row['r_out'] is None or row['r_in'] is None:
                    raise Stop('cl176_identity', 'Spearman NA on the common support')
                row['d'] = row['r_out'] - row['r_in']
                # frozen census A1 (cl176_cross.py:165-170): ranks of alpha-hat vs the raw row/column means
                ro_m = A.spearman(fit['a']['rowmean'], fit['b']['rowmean'])
                ri_m = A.spearman(fit['a']['colmean'], fit['b']['colmean'])
                if ro_m != row['r_out'] or ri_m != row['r_in']:
                    chk['r_means_differ'] += 1
            # frozen census A2 (cl176_cross.py:171-176): not exactly constant but range below 1e-9 mm
            for s in ('a', 'b'):
                for v in (fit[s]['alpha'], fit[s]['beta']):
                    rg = float(np.max(v) - np.min(v))
                    if 0.0 < rg < 1e-9:
                        chk['near_const'] += 1
        for dn, src, dst in DIRS:
            terms = {t: 0.0 for t, _ in TERMS}
            total = 0.0
            j = a[src]
            if L >= 1 and j is not None:
                o, i = divmod(j, L)
                total = float(D[dst][o, i])
                if L == 1:
                    terms['l1'] = total
                else:
                    f = fit[dst]
                    terms['mu'] = f['mu']
                    terms['out'] = float(f['alpha'][o])
                    terms['in'] = float(f['beta'][i])
                    terms['resid'] = float(D[dst][o, i] - f['Dhat'][o, i])
                    chk['identity'] = max(chk['identity'], abs(sum(terms[t] for t in ('mu', 'out', 'in', 'resid')) - total))
            for t, _ in TERMS:
                row['%s_%s' % (t, dn)] = terms[t]
            row['total_' + dn] = total
        rows.append(row)
    if chk['positive_ties']:
        raise Stop('cl176_positive_tie', 'positive tied swap maximum (CL176 requires zero, even at L=1)')
    B = Table(M2000, final)
    sup = [r for r in rows if r['L_w'] >= 2]
    cs = [r for r in sup if r['common_support']]
    ex = [r for r in sup if not r['common_support']]
    B.rec(1, 'windows with L_w >= 2', '', 'count', len(sup), len(sup), len(sup))
    B.rec(1, 'common support (all four vectors non-constant)', '', 'count', len(cs), len(cs), len(cs))
    B.rec(1, 'excluded windows (some vector constant; counted, not 0)', '', 'count', len(ex), len(ex), len(ex))
    for kk, lab in (('const_alpha_a', 'alpha source constant'), ('const_alpha_b', 'alpha destination constant'),
                    ('const_beta_a', 'beta source constant'), ('const_beta_b', 'beta destination constant')):
        rr = [r for r in sup if r[kk]]
        B.rec(1, 'excluded by reason (a window can have several): ' + lab, '', 'count', len(rr), len(rr), len(rr))
    for f, lab in (('r_out', 'r_out = Spearman(alpha_a, alpha_b) over the 14 slots'),
                   ('r_in', 'r_in = Spearman(beta_a, beta_b) over the L_w candidates'), ('d', 'd = r_out - r_in')):
        B.mean(1, lab, '', cs, f, band=True, key='T1|%s' % f)
        B.dist(1, lab, '', [r[f] for r in cs], QUANTS176)
        for sname, lo, hi in STRATA:
            B.mean(1, lab + ' [' + sname + ']', '', [r for r in cs if lo <= r['L_w'] <= hi], f, key='T1|%s|%s' % (f, sname))
    B.rec(1, 'common-support windows with L_w = 2 (r_in can only be +1 or -1)', '', 'count',
          sum(1 for r in cs if r['L_w'] == 2), len(cs), len(cs))
    labels = {'23': '%s -> %s' % (sa, sb), '32': '%s -> %s' % (sb, sa), '22': '%s -> %s' % (sa, sa),
              '33': '%s -> %s' % (sb, sb)}
    sums = {}
    for dn, src, dst in DIRS:
        lab = labels[dn]
        means = [B.mean(2, tname, lab, rows, '%s_%s' % (t, dn), band=True, key='T2|%s|%s' % (dn, t)) for t, tname in TERMS]
        sums[dn] = math.fsum(means)
        B.rec(2, LIT_SUM_FIVE, lab, 'value', sums[dn], len(rows), len(rows), key='T2|%s|sum5' % dn)
        B.mean(2, 'scenario-equal mean of D_dst(a*_src) (per-window total)', lab, rows, 'total_' + dn,
               key='T2|%s|total' % dn)
        B.rec(2, 'windows where a*_src is not abstain, L_w >= 2 (split)', lab, 'count',
              sum(1 for r in rows if r['L_w'] >= 2 and r['a_' + src] is not None), len(rows), len(rows))
        B.rec(2, 'windows where a*_src is not abstain, L_w = 1 (fifth term)', lab, 'count',
              sum(1 for r in rows if r['L_w'] == 1 and r['a_' + src] is not None), len(rows), len(rows))
    rep = [r for r in rows if r['L_w'] >= 1]
    same = sum(r['same_a'] for r in rep)
    B.rec(3, 'replaceable windows whose oracle swaps are the same action (both non-abstain)', 'both', 'count', same, len(rep),
          len(rep))
    B.rec(3, 'replaceable windows where both seeds abstain', 'both', 'count', sum(r['both_abstain'] for r in rep), len(rep),
          len(rep))
    rec = {'five_term_sum_%s' % dn: {'script': sums[dn], 'target': t3[dn], 'abs_diff': abs(sums[dn] - t3[dn])}
           for dn in ('23', '32', '22', '33')}
    both = sum(r['both_abstain'] for r in rep)
    ok = all(v['abs_diff'] <= TOL_RECON for v in rec.values()) and same == same_target and \
        (both_target is None or both == both_target) and chk['max_abs_dH'] <= TOL_RECON and \
        chk['identity'] <= TOL_RECON and chk['max_abs_dR2_vs_B7'] <= TOL_RECON and chk['R2_na_status_differs'] == 0
    rec['same_oracle_windows'] = {'script': same, 'target': same_target}
    rec['both_abstain_windows'] = {'script': both, 'target': both_target}           # row 085 (finding 14)
    rec['R2_per_window_max_abs_diff_vs_B7'] = chk['max_abs_dR2_vs_B7']
    rec['R2_na_status_differs'] = chk['R2_na_status_differs']
    rec['ok'] = bool(ok)
    if not ok:
        raise Stop('cl176_reconciliation', 'rc 3')
    return {'tables': B.out, 'values': B.values, 'bands': B.bands, 'rows': rows, 'checks': chk, 'recon': rec}
