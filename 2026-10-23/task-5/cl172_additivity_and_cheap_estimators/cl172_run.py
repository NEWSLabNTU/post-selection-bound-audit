"""CL172 driver: one seed per invocation.  Writes per-window CSVs, the long summary CSV and RUN_CHECKS.json (no
timestamps, paths or host names in any result file; those go to stderr only), so that two runs can be compared byte
for byte.  If the reconciliation fails, only RUN_CHECKS.json is written and the exit code is 6 (stop).

usage: python -B cl172_run.py --store STORE.npz --windows window_quantities.csv --seed LABEL --out DIR
"""
import argparse
import csv
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl172_analysis as A                                 # noqa: E402
import cl172_sampler as SM                                 # noqa: E402

K = A.K
B7_DIST = ('R2', 'int_share', 'o_share', 'i_share', 'df_int_share', 'F_R2', 'F_int_share', 'F_o_share', 'F_i_share',
           'F_df_int_share', 'realise', 'realise_abst', 'realise_worst', 'spearman_hat', 'alpha_gdel_spearman',
           'alpha_gdel_pearson')
CORR = ('spearman_hat', 'alpha_gdel_spearman', 'alpha_gdel_pearson')
R_W1 = 'three-level weighted (AMB-02 r1, closer, weak)'
R_W2 = 'window-equal, numpy linear (AMB-02 r2)'


def load_store(path):
    z = np.load(path, allow_pickle=False)
    hdr = json.loads(bytes(z['header_json']).decode('utf-8'))
    wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    st = {k: z[k] for k in ('offsets', 'top1_ade', 'pw_ade', 'min_ade', 'top1_mode')}
    return hdr, wids, st


def load_windows(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------ per window
def sample_fit_multi(Y, L, cells, solver):
    allc = np.arange(K * L)
    if solver == 'sum_to_zero':
        X, Xa = A.design_sum_to_zero(K, L, cells), A.design_sum_to_zero(K, L, allc)
    else:
        X, Xa = A.design_dummies(K, L, cells), A.design_dummies(K, L, allc)
    coef = np.linalg.lstsq(X, Y[np.asarray(cells, dtype=np.int64)], rcond=None)[0]
    return Xa @ coef


def order_signature(hat, cells, M):
    S = np.zeros(M, dtype=bool)
    S[np.asarray(cells, dtype=np.int64)] = True
    U = np.flatnonzero(~S)
    return U[np.lexsort((U.astype(np.float64), -hat[U]))]


def process_window(k, wrow, st):
    wid = wrow['window_id']
    L = int(wrow['L_w'])
    M = K * L
    D, G, sw, chk = A.window_tables(st, k, wrow)
    rec = {'window_id': wid, 'day': wrow['vehicle_day'], 'rec': wrow['recording_id'], 'L': L, 'M': M,
           'stratum': A.l_stratum(L), 'recon': A.reconcile_window(wrow, D, G, sw), 's0_check': chk['S0']}
    if any(k.startswith('finite_') for k in rec['recon']['hard']):
        rec.update(switch=0, exact_abstain=True, switch_min=0, min_abstain=True, switch_own={})
        return rec                                     # non-finite values: reconciliation fails and the run stops
    s, abst = A.exact_switch(D['top1'], sw)
    rec['switch'], rec['exact_abstain'] = s, abst
    rec['switch_min'], rec['min_abstain'] = A.exact_switch_min(D['top1'], sw)
    rec['switch_own'] = {m: A.exact_switch(D[m], sw)[0] for m in A.METRICS}           # AMB-12 r2 (c)
    if wrow.get('s_star', '') not in ('', 'NA') and not abst:
        rec['recon']['soft']['s_star_mismatch'] = float(int(float(wrow['s_star'])) != s)
    if L == 0:
        return rec
    flats = {m: D[m].ravel() for m in A.METRICS}
    rec['mi'] = {m: {kk: v for kk, v in A.maxima_info(flats[m]).items() if kk not in ('is_max', 'is_min')} for m in A.METRICS}
    full_hat = None
    if L >= 2:                                    # B7: Top-1 primary; secondary metrics = AMB-04 reading 2
        rec['b7'] = {}
        for m in A.METRICS:
            r7, fit = A.b7_window(D, G, m)
            rec['b7'][m] = r7
            if m == 'top1':
                full_hat = fit['Dhat'].ravel()
    lab, uniq = SM.budget_grid(M)
    cache = {}
    rec['erand'] = A.erand_block(wid, M, flats, cache, 'choice', uniq)
    rec['erand_perm'] = A.erand_block(wid, M, {'top1': flats['top1']}, cache, 'perm', uniq)
    rec['grid'] = {l: v for l, v in lab}
    designs = {'cross': SM.cross_design(wid, K, L)}
    m1, m2 = SM.randconn_m_values(K, L)
    designs['randconn_m1'] = SM.randconn_design(wid, K, L, m1)
    designs['randconn_m2'] = SM.randconn_design(wid, K, L, m2)
    rec['eadd'] = {}
    matched_m = set()
    Y = np.stack([flats[m] for m in A.METRICS], axis=1)
    for cfg, d in designs.items():
        cells = d['cells']
        res = {'m_fit': len(cells)}
        for solver in ('sum_to_zero', 'min_norm'):
            hats = sample_fit_multi(Y, L, cells, solver)
            per = {}
            for j, m in enumerate(A.METRICS):
                hat = hats[:, j]
                per[m] = {'spearman': A.spearman(hat, flats[m]) if L >= 2 else None,
                          'eval': A.eadd_eval(flats[m], hat, cells, M, 'asc'),
                          'eval_top1rank': A.eadd_eval(flats[m], hats[:, 0], cells, M, 'asc') if m != 'top1' else None,
                          'spearman_top1rank': (A.spearman(hats[:, 0], flats[m]) if (m != 'top1' and L >= 2) else None)}
                if m == 'top1':
                    per[m]['eval_worst_desc'] = A.eadd_eval(flats[m], hat, cells, M, 'desc')
                    per[m]['order_sig'] = order_signature(hat, cells, M)
            res[solver] = per
        rec['eadd'][cfg] = res
        for _, n in lab:
            matched_m.add(min(len(cells) + min(n, M - len(cells)), M))
    rec['b7_full_hat_spearman'] = A.spearman(full_hat, flats['top1']) if L >= 2 else None
    rec['erand_matched'] = A.erand_block(wid, M, {'top1': flats['top1']}, cache, 'choice', sorted(matched_m))   # AMB-22 r2
    return rec


# ------------------------------------------------------------------------------------------------ summaries
def dist_rows(out, section, item, recs, getter, metric, stratum='all', reading=''):
    items = [(r['day'], r['rec'], getter(r)) for r in recs]
    items = [x for x in items if x[2] is not None]
    v, nw, nr, nd = A.agg3(items)
    out.put(section, item, 'three-level mean', v, nw, nr, nd, metric=metric, stratum=stratum, reading=reading)
    if not items:
        return
    vals = np.array([x[2] for x in items], dtype=np.float64)
    pre = (reading + '; ') if reading else ''
    for name, q in (('min', 0.0), ('Q1', 0.25), ('median', 0.5), ('Q3', 0.75)):
        out.put(section, item, name, float(np.quantile(vals, q)), nw, nr, nd, metric=metric, reading=pre + R_W2, stratum=stratum)
    out.put(section, item, 'IQR', float(np.quantile(vals, 0.75) - np.quantile(vals, 0.25)), nw, nr, nd, metric=metric,
            reading=pre + R_W2, stratum=stratum)
    w = A.weights3(items)
    wts = np.array([w[(x[0], x[1])] for x in items])
    wq = {name: A.weighted_quantile(vals, wts, q) for name, q in (('Q1', 0.25), ('median', 0.5), ('Q3', 0.75))}
    wq['min'] = float(vals.min())
    for name in ('min', 'Q1', 'median', 'Q3'):
        out.put(section, item, name, wq[name], nw, nr, nd, metric=metric, reading=pre + R_W1, stratum=stratum)
    out.put(section, item, 'IQR', wq['Q3'] - wq['Q1'], nw, nr, nd, metric=metric, reading=pre + R_W1, stratum=stratum)
    bins = A.BINS_CORR if item in CORR else A.BINS_UNIT
    names = [b[2] for b in bins]
    cnt = {nm: 0 for nm in names}
    wsum = {nm: 0.0 for nm in names}
    for x, wt in zip(items, wts):
        b = A.bin_of(x[2], bins)
        cnt[b] += 1
        wsum[b] += float(wt)
    if sum(cnt.values()) != len(items):
        raise RuntimeError('decile bins lost windows for %s' % item)
    tot_w = math.fsum(wts.tolist())
    for nm in names:
        out.put(section, item, 'bin share ' + nm, wsum[nm] / tot_w, nw, nr, nd, metric=metric,
                reading=pre + 'value bins (AMB-01 r1, closer); ' + R_W1, stratum=stratum)
        out.put(section, item, 'bin share ' + nm, cnt[nm] / len(items), nw, nr, nd, metric=metric,
                reading=pre + 'value bins (AMB-01 r1, closer); ' + R_W2, stratum=stratum)
    for k in range(1, 10):
        out.put(section, item, 'decile P%d' % (10 * k), float(np.quantile(vals, k / 10)), nw, nr, nd, metric=metric,
                reading=pre + 'empirical decile cut points (AMB-01 r2)', stratum=stratum)


def strata_of(recs, worst=False):
    """B7 item 7 / B8 (6): B5 L_w strata, the exact-argmax switch (AMB-12 r1 two levels; r2 three levels), crossed
    L x switch (census critic 4.1 r2).  worst=True adds the argmin-switch strata for the worst side (AMB-12 r2 (b))."""
    lmin = min((r['L'] for r in recs), default=1)
    first = 'L=1-26' if lmin <= 1 else 'L=2-26 (B5 1-26, L_w >= 2 domain)'
    names = (('L=1-26', first), ('L=27-52', 'L=27-52'), ('L>=53', 'L>=53'))
    out = []
    for key, name in names:
        out.append(('L: ' + name, [r for r in recs if r['stratum'] == key]))
    out.append(('switch=1', [r for r in recs if r['switch'] == 1]))
    out.append(('switch=0 (incl. H=0; AMB-12 r1)', [r for r in recs if r['switch'] == 0]))
    out.append(('switch=0 and H>0 (AMB-12 r2)', [r for r in recs if r['switch'] == 0 and not r['exact_abstain']]))
    out.append(('H=0 (AMB-12 r2)', [r for r in recs if r['exact_abstain']]))
    for key, name in names:
        for s in (1, 0):
            out.append(('crossed (critic 4.1 r2): %s, switch=%d' % (name, s),
                        [r for r in recs if r['stratum'] == key and r['switch'] == s]))
    if worst:
        out.append(('worst switch=1 (argmin switch; AMB-12 r2)', [r for r in recs if r['switch_min'] == 1]))
        out.append(('worst switch=0 (argmin switch; AMB-12 r2)', [r for r in recs if r['switch_min'] == 0]))
    return out


def summarize(out, recs_all):
    recs1 = [r for r in recs_all if r['L'] >= 1]
    recs2 = [r for r in recs_all if r['L'] >= 2]
    sec = 'counts'
    for name, rr in (('all windows', recs_all), ('L_w = 0', [r for r in recs_all if r['L'] == 0]),
                     ('L_w = 1', [r for r in recs_all if r['L'] == 1]), ('L_w >= 2', recs2)):
        out.put(sec, name, 'windows', len(rr), len(rr), len({(r['day'], r['rec']) for r in rr}), len({r['day'] for r in rr}))
    for m in A.METRICS:
        for name, rr in (('L_w >= 2, H_w > 0', [r for r in recs2 if r['mi'][m]['H'] > 0]),
                         ('L_w >= 2, H_w = 0', [r for r in recs2 if r['mi'][m]['H'] == 0]),
                         ('L_w >= 1, H_w > 0', [r for r in recs1 if r['mi'][m]['H'] > 0]),
                         ('L_w >= 1, H_w = 0', [r for r in recs1 if r['mi'][m]['H'] == 0]),
                         ('L_w >= 1, W_w > 0', [r for r in recs1 if r['mi'][m]['W'] > 0]),
                         ('L_w >= 1, W_w = 0', [r for r in recs1 if r['mi'][m]['W'] == 0]),
                         ('L_w >= 1, H_w > 0 and W_w = 0 (NA under AMB-18 r2)', [r for r in recs1 if r['mi'][m]['H'] > 0 and r['mi'][m]['W'] == 0]),
                         ('L_w >= 1, exact max tied (t > 1)', [r for r in recs1 if r['mi'][m]['t'] > 1]),
                         ('L_w >= 1, exact min tied', [r for r in recs1 if r['mi'][m]['t_min'] > 1])):
            out.put(sec, name, 'windows', len(rr), len(rr), len({(r['day'], r['rec']) for r in rr}), len({r['day'] for r in rr}), metric=m)
    for dname, dom in (('L_w >= 2', recs2), ('L_w >= 1', recs1)):
        for name, rr in strata_of(dom, worst=True):
            out.put(sec, dname + ' by stratum', 'windows', len(rr), len(rr), len({(r['day'], r['rec']) for r in rr}),
                    len({r['day'] for r in rr}), stratum=name)
    # =========================== B7
    sec = 'B7'
    for m in A.METRICS:
        reading = '' if m == 'top1' else 'AMB-04 r2 (B7 under a secondary metric)'
        out.put(sec, 'SST = 0 windows', 'count', sum(1 for r in recs2 if r['b7'][m]['SST'] == 0), len(recs2), metric=m, reading=reading)
        out.put(sec, 'SST_F = 0 windows', 'count', sum(1 for r in recs2 if r['b7'][m]['F_SST'] == 0), len(recs2), metric=m, reading=reading)
        out.put(sec, 'H_w = 0 windows (outside realisation ratio)', 'count', sum(1 for r in recs2 if r['b7'][m]['H'] == 0), len(recs2), metric=m, reading=reading)
        out.put(sec, 'max |SST - (SS_o + SS_i + SSE)|', 'max', max((r['b7'][m]['ss_identity_resid'] for r in recs2), default=None), metric=m, reading=reading)
        out.put(sec, 'max |beta_F - beta|', 'max', max((r['b7'][m]['F_identity_beta'] for r in recs2), default=None), metric=m, reading=reading)
        out.put(sec, 'max |SSE_F - SSE|', 'max', max((r['b7'][m]['F_identity_SSE'] for r in recs2), default=None), metric=m, reading=reading)
        groups = [('all', recs2)] + strata_of(recs2)
        for gname, rr in groups:
            for q in B7_DIST:
                tag = {'realise': 'AMB-10 r1, closer', 'realise_abst': 'AMB-10 r2 (abstain when max D-hat <= 0)',
                       'realise_worst': 'AMB-09 r2 (worst-side ratio; r1 = hit only, closer)'}.get(q, '')
                rdq = '; '.join(x for x in (reading, tag) if x)
                dist_rows(out, sec, q, rr, lambda r, q=q: r['b7'][m][q], m, stratum=gname, reading=rdq)
            valid = [r for r in rr if r['b7'][m]['R2'] is not None]
            out.mean(sec, 'R2 > 0.9 share', [(r['day'], r['rec'], int(r['b7'][m]['R2'] > 0.9)) for r in valid], metric=m,
                     reading=(reading + '; ' if reading else '') + 'three-level mean of indicator (AMB-03 r1, closer)', stratum=gname)
            out.put(sec, 'R2 > 0.9 share', 'window count ratio', (sum(r['b7'][m]['R2'] > 0.9 for r in valid) / len(valid)) if valid else None,
                    len(valid), metric=m, reading=(reading + '; ' if reading else '') + 'count ratio (AMB-03 r2)', stratum=gname)
            out.put(sec, 'R2 > 0.9 windows', 'count', sum(r['b7'][m]['R2'] > 0.9 for r in valid), len(valid), metric=m,
                    reading=reading, stratum=gname)
            for q, dom, rd in (('hit_cell', rr, 'domain L>=2 (AMB-08 r1, closer)'),
                               ('hit_cell', [r for r in rr if r['b7'][m]['H'] > 0], 'domain H>0 (AMB-08 r2)'),
                               ('hit_abst', rr, 'abstain-aware, domain L>=2 (critic 4.2 r B)'),
                               ('hit_cell_worst', rr, 'domain L>=2 (AMB-08 r1, closer)'),
                               ('hit_cell_worst', [r for r in rr if r['b7'][m]['W'] > 0], 'domain W>0 (AMB-08 r2)'),
                               ('hit_abst_worst', rr, 'abstain-aware, domain L>=2 (critic 4.2 r B)')):
                rdx = (reading + '; ' if reading else '') + rd
                out.mean(sec, q, [(r['day'], r['rec'], r['b7'][m][q]) for r in dom], metric=m, reading=rdx, stratum=gname)
                out.put(sec, q, 'hits', sum(r['b7'][m][q] for r in dom), len(dom), metric=m, reading=rdx, stratum=gname)
    b8(out, recs1, recs2)


def b8(out, recs1, recs2):
    sec = 'B8 E-rand'
    lab_of = lambda r, l: r['grid'][l]                                               # noqa: E731
    for dom_name, dom in (('L>=1 (AMB-13 r1, closer)', recs1), ('L>=2 (AMB-13 r2)', recs2)):
        for m in A.METRICS:
            hp = [r for r in dom if r['mi'][m]['H'] > 0]
            wp = [r for r in dom if r['mi'][m]['W'] > 0]
            out.put(sec, 'H_w = 0 windows (outside (2)-(4))', 'count', sum(1 for r in dom if r['mi'][m]['H'] == 0), len(dom), metric=m, reading=dom_name)
            for l in A.LABELS:
                g = lambda r, f: r['erand'][lab_of(r, l)][m][f]                      # noqa: E731
                out.mean(sec, '(2) expected hit', [(r['day'], r['rec'], g(r, 'hit')) for r in hp], metric=m, reading=dom_name, stratum='m=' + l)
                out.mean(sec, '(3) expected realisation (no floor, AMB-17 r1, closer)', [(r['day'], r['rec'], g(r, 'realise')) for r in hp], metric=m, reading=dom_name, stratum='m=' + l)
                out.mean(sec, '(3) expected realisation (floor at 0, AMB-17 r2)', [(r['day'], r['rec'], g(r, 'realise_floor')) for r in hp], metric=m, reading=dom_name, stratum='m=' + l)
                if m != 'top1':
                    continue
                hw = [r for r in hp if r['mi'][m]['W'] > 0]
                for wdn, wd in (('domain W>0 (AMB-18 r1, closer)', wp), ('domain H>0 and W>0 (AMB-18 r2)', hw)):
                    out.mean(sec, '(5) worst: expected hit', [(r['day'], r['rec'], g(r, 'hit_worst')) for r in wd], metric=m, reading=dom_name + '; ' + wdn, stratum='m=' + l)
                    out.mean(sec, '(5) worst: expected realisation (no floor)', [(r['day'], r['rec'], g(r, 'realise_worst')) for r in wd], metric=m, reading=dom_name + '; ' + wdn, stratum='m=' + l)
                    out.mean(sec, '(5) worst: expected realisation (floor)', [(r['day'], r['rec'], g(r, 'realise_worst_floor')) for r in wd], metric=m, reading=dom_name + '; ' + wdn, stratum='m=' + l)
                out.mean(sec, '(3) expected realisation, permutation primitive (AMB-20 r2)',
                         [(r['day'], r['rec'], r['erand_perm'][lab_of(r, l)]['top1']['realise']) for r in hp], metric=m, reading=dom_name, stratum='m=' + l)
                out.mean(sec, '(5) worst: expected realisation, permutation primitive (AMB-20 r2)',
                         [(r['day'], r['rec'], r['erand_perm'][lab_of(r, l)]['top1']['realise_worst']) for r in wp], metric=m, reading=dom_name, stratum='m=' + l)
            if m == 'top1':
                out.mean(sec, '(4) expected verified-recall cost', [(r['day'], r['rec'], r['erand'][r['grid']['1']][m]['cost']) for r in hp], metric=m, reading=dom_name)
                out.mean(sec, '(5) worst: expected verified-recall cost', [(r['day'], r['rec'], r['erand'][r['grid']['1']][m]['cost_worst']) for r in wp], metric=m, reading=dom_name)
                out.put(sec, 'W_w = 0 windows (outside worst side)', 'count', sum(1 for r in dom if r['mi'][m]['W'] == 0), len(dom), metric=m, reading=dom_name)
    # (6) strata, Top-1, L>=1 domain (closer) and L>=2
    for dom_name, dom in (('(6) strata, L>=1 (AMB-13 r1, closer)', recs1), ('(6) strata, L>=2 (AMB-13 r2)', recs2)):
        for name, rr in strata_of(dom, worst=True):
            hp = [r for r in rr if r['mi']['top1']['H'] > 0]
            wp = [r for r in rr if r['mi']['top1']['W'] > 0]
            is_worst_stratum = name.startswith('worst switch')
            for l in A.LABELS:
                g = lambda r, f: r['erand'][lab_of(r, l)]['top1'][f]                 # noqa: E731
                if not is_worst_stratum:
                    out.mean(sec, '(2) expected hit', [(r['day'], r['rec'], g(r, 'hit')) for r in hp], reading=dom_name, stratum=name + '; m=' + l)
                    out.mean(sec, '(3) expected realisation (no floor, AMB-17 r1, closer)', [(r['day'], r['rec'], g(r, 'realise')) for r in hp], reading=dom_name, stratum=name + '; m=' + l)
                out.mean(sec, '(5) worst: expected hit', [(r['day'], r['rec'], g(r, 'hit_worst')) for r in wp], reading=dom_name, stratum=name + '; m=' + l)
                out.mean(sec, '(5) worst: expected realisation (no floor)', [(r['day'], r['rec'], g(r, 'realise_worst')) for r in wp], reading=dom_name, stratum=name + '; m=' + l)
            if not is_worst_stratum:
                out.mean(sec, '(4) expected verified-recall cost', [(r['day'], r['rec'], r['erand'][r['grid']['1']]['top1']['cost']) for r in hp], reading=dom_name, stratum=name)
            out.mean(sec, '(5) worst: expected verified-recall cost', [(r['day'], r['rec'], r['erand'][r['grid']['1']]['top1']['cost_worst']) for r in wp], reading=dom_name, stratum=name)
    # AMB-23 r2: (7) stratified (L strata; switch by the Top-1 argmax and by the metric's own argmax, AMB-12 r2 (c))
    for m in ('pw', 'min'):
        groups = [(n, rr) for n, rr in strata_of(recs1) if n.startswith('L:') or n.startswith('switch=1') or n.startswith('switch=0 (incl')]
        groups += [('own switch=1 (metric argmax; AMB-12 r2)', [r for r in recs1 if r['switch_own'][m] == 1]),
                   ('own switch=0 (metric argmax; AMB-12 r2)', [r for r in recs1 if r['switch_own'][m] == 0])]
        for name, rr in groups:
            hp = [r for r in rr if r['mi'][m]['H'] > 0]
            for l in A.LABELS:
                g = lambda r, f: r['erand'][lab_of(r, l)][m][f]                      # noqa: E731
                out.mean(sec, '(2) expected hit', [(r['day'], r['rec'], g(r, 'hit')) for r in hp], metric=m, reading='(7) stratified (AMB-23 r2), L>=1', stratum=name + '; m=' + l)
                out.mean(sec, '(3) expected realisation (no floor, AMB-17 r1, closer)', [(r['day'], r['rec'], g(r, 'realise')) for r in hp], metric=m, reading='(7) stratified (AMB-23 r2), L>=1', stratum=name + '; m=' + l)
    # =========================== E-add
    sec = 'B8 E-add'
    for dom_name, dom in (('L>=1 (AMB-13 r1, closer, weak)', recs1), ('L>=2 (AMB-13 r2)', recs2)):
        for cfg in A.CONFIGS:
            eadd_rows(out, sec, cfg, dom, dom_name, 'sum_to_zero', 'all')
    for cfg in A.CONFIGS:
        eadd_rows(out, sec, cfg, recs1, 'L>=1; solver min-norm (AMB-26 r2)', 'min_norm', 'all', secondary=False)
        for dom_name, dom in (('(6) strata, L>=1 (AMB-13 r1, closer, weak)', recs1), ('(6) strata, L>=2 (AMB-13 r2)', recs2)):
            for name, rr in strata_of(dom, worst=True):
                eadd_rows(out, sec, cfg, rr, dom_name, 'sum_to_zero', name, secondary=False, worst_only=name.startswith('worst switch'))
        for m in ('pw', 'min'):
            groups = [(n, rr) for n, rr in strata_of(recs1) if n.startswith('L:') or n.startswith('switch=1') or n.startswith('switch=0 (incl')]
            groups += [('own switch=1 (metric argmax; AMB-12 r2)', [r for r in recs1 if r['switch_own'][m] == 1]),
                       ('own switch=0 (metric argmax; AMB-12 r2)', [r for r in recs1 if r['switch_own'][m] == 0])]
            for name, rr in groups:
                eadd_rows(out, sec, cfg, rr, '(7) stratified (AMB-23 r2), L>=1', 'sum_to_zero', name, metrics_only=(m,))
        n_ord = sum(1 for r in recs1 if not np.array_equal(r['eadd'][cfg]['sum_to_zero']['top1']['order_sig'],
                                                            r['eadd'][cfg]['min_norm']['top1']['order_sig']))
        out.put(sec, 'windows whose verification order differs between solvers (AMB-26)', 'count', n_ord, len(recs1), stratum=cfg)
        for l in A.LABELS:
            n_hit = sum(1 for r in recs1 if r['mi']['top1']['H'] > 0 and
                        r['eadd'][cfg]['sum_to_zero']['top1']['eval']['best']['per_n'][r['grid'][l]]['hit'] !=
                        r['eadd'][cfg]['min_norm']['top1']['eval']['best']['per_n'][r['grid'][l]]['hit'])
            out.put(sec, 'windows whose hit differs between solvers (AMB-26)', 'count', n_hit, stratum='%s; n=%s' % (cfg, l))
            n_w = sum(1 for r in recs1 if r['mi']['top1']['W'] > 0 and
                      (r['eadd'][cfg]['sum_to_zero']['top1']['eval']['worst']['per_n'][r['grid'][l]]['best'] !=
                       r['eadd'][cfg]['sum_to_zero']['top1']['eval_worst_desc']['worst']['per_n'][r['grid'][l]]['best'] or
                       r['eadd'][cfg]['sum_to_zero']['top1']['eval']['worst']['per_n'][r['grid'][l]]['hit'] !=
                       r['eadd'][cfg]['sum_to_zero']['top1']['eval_worst_desc']['worst']['per_n'][r['grid'][l]]['hit']))
            out.put(sec, 'windows whose worst-side verified minimum or hit differs with descending tie order (critic 4.4 r2)', 'count', n_w,
                    stratum='%s; n=%s' % (cfg, l))
        n_wc = sum(1 for r in recs1 if r['mi']['top1']['W'] > 0 and
                   r['eadd'][cfg]['sum_to_zero']['top1']['eval']['worst']['cost'] != r['eadd'][cfg]['sum_to_zero']['top1']['eval_worst_desc']['worst']['cost'])
        out.put(sec, 'windows whose worst-side cost differs with descending tie order (critic 4.4 r2)', 'count', n_wc, stratum=cfg)
        sp = [abs(r['eadd'][cfg]['sum_to_zero']['top1']['spearman'] - r['eadd'][cfg]['min_norm']['top1']['spearman'])
              for r in recs2 if r['eadd'][cfg]['sum_to_zero']['top1']['spearman'] is not None
              and r['eadd'][cfg]['min_norm']['top1']['spearman'] is not None]
        out.put(sec, 'max |Spearman(sum-to-zero) - Spearman(min-norm)| (AMB-26)', 'max', max(sp) if sp else None, len(sp), stratum=cfg)
    out.mean(sec, '(1) Spearman, full-table D-hat (AMB-14 r2)', [(r['day'], r['rec'], r['b7_full_hat_spearman']) for r in recs2], reading='L>=2')
    for cfg in A.CONFIGS:
        hp = [r for r in recs1 if r['mi']['top1']['H'] > 0]
        for l in A.LABELS:
            def mm(r):
                return min(r['eadd'][cfg]['sum_to_zero']['top1']['eval']['best']['per_n'][r['grid'][l]]['forwards'], r['M'])
            out.mean('B8 E-rand at E-add forwards (AMB-22 r2)', '(2) expected hit', [(r['day'], r['rec'], r['erand_matched'][mm(r)]['top1']['hit']) for r in hp], reading='L>=1', stratum='%s; n=%s' % (cfg, l))
            out.mean('B8 E-rand at E-add forwards (AMB-22 r2)', '(3) expected realisation (no floor)', [(r['day'], r['rec'], r['erand_matched'][mm(r)]['top1']['realise']) for r in hp], reading='L>=1', stratum='%s; n=%s' % (cfg, l))


def eadd_rows(out, sec, cfg, dom, dom_name, solver, stratum, secondary=True, worst_only=False, metrics_only=None):
    st = lambda x: x if stratum == 'all' else stratum + '; ' + x                     # noqa: E731
    metrics = metrics_only or (A.METRICS if secondary else ('top1',))
    for m in metrics:
        hp = [r for r in dom if r['mi'][m]['H'] > 0]
        wp = [r for r in dom if r['mi'][m]['W'] > 0]
        if stratum == 'all' and m != 'top1' and not metrics_only:
            out.put(sec, 'H_w = 0 windows (outside (2)-(3))', 'count', sum(1 for r in dom if r['mi'][m]['H'] == 0), len(dom), metric=m, reading=dom_name, stratum=cfg)
        for variant in (('refit',) if (m == 'top1' or metrics_only) else ('refit', 'top1rank')):
            evk = 'eval' if variant == 'refit' else 'eval_top1rank'
            spk = 'spearman' if variant == 'refit' else 'spearman_top1rank'
            rd = dom_name + ('' if m == 'top1' else ('; refit on this metric (AMB-19 r1, closer)' if variant == 'refit'
                                                     else '; Top-1 D-hat ranking (AMB-19 r2)'))
            E = lambda r: r['eadd'][cfg][solver][m]                                   # noqa: E731
            primary = (m == 'top1' and variant == 'refit')
            if not worst_only:
                out.mean(sec, '(1) Spearman, sample-fit D-hat on all cells (AMB-14 r1, closer)',
                         [(r['day'], r['rec'], E(r)[spk]) for r in dom if r['L'] >= 2], metric=m, reading=rd, stratum=st(cfg))
            for l in A.LABELS:
                P = lambda r, side='best': E(r)[evk][side]['per_n'][r['grid'][l]]    # noqa: E731
                H = lambda r: r['mi'][m]['H']                                         # noqa: E731
                s2 = st('%s; n=%s' % (cfg, l))
                if not worst_only:
                    out.mean(sec, '(2) hit, fitted + verified (AMB-15 r1, closer)', [(r['day'], r['rec'], P(r)['hit']) for r in hp], metric=m, reading=rd, stratum=s2)
                    out.mean(sec, '(3) realisation, fitted + verified, no floor (AMB-15 r1, AMB-17 r1, closer)', [(r['day'], r['rec'], P(r)['best'] / H(r)) for r in hp], metric=m, reading=rd, stratum=s2)
                if not primary:
                    continue
                if not worst_only:
                    out.mean(sec, '(2) hit, verified only (AMB-15 r2)', [(r['day'], r['rec'], P(r)['hit_verified_only']) for r in hp], metric=m, reading=rd, stratum=s2)
                    out.mean(sec, '(3) realisation, floor at 0 (AMB-17 r2)', [(r['day'], r['rec'], max(0.0, P(r)['best']) / H(r)) for r in hp], metric=m, reading=rd, stratum=s2)
                    vo = [(r['day'], r['rec'], (P(r)['best_verified_only'] / H(r)) if P(r)['best_verified_only'] is not None else None) for r in hp]
                    out.mean(sec, '(3) realisation, verified only (AMB-15 r2)', vo, metric=m, reading=rd + '; NA when n_eff = 0', stratum=s2)
                    out.put(sec, '(3) realisation, verified only: NA windows (n_eff = 0)', 'count', sum(1 for x in vo if x[2] is None), len(vo), metric=m, reading=rd, stratum=s2)
                    out.mean(sec, 'total forwards = fitted + newly verified', [(r['day'], r['rec'], P(r)['forwards']) for r in hp], metric=m, reading=rd, stratum=s2)
                    out.mean(sec, 'newly verified cells n_eff', [(r['day'], r['rec'], P(r)['n_eff']) for r in hp], metric=m, reading=rd, stratum=s2)
                hw = [r for r in hp if r['mi'][m]['W'] > 0]
                for wdn, wd in (('domain W>0 (AMB-18 r1, closer)', wp), ('domain H>0 and W>0 (AMB-18 r2)', hw)):
                    if worst_only and wd is hw:
                        continue
                    out.mean(sec, '(5) worst: hit', [(r['day'], r['rec'], P(r, 'worst')['hit']) for r in wd], metric=m, reading=rd + '; ' + wdn, stratum=s2)
                    out.mean(sec, '(5) worst: realisation, no floor', [(r['day'], r['rec'], P(r, 'worst')['best'] / r['mi'][m]['min']) for r in wd], metric=m, reading=rd + '; ' + wdn, stratum=s2)
                    out.mean(sec, '(5) worst: realisation, floor', [(r['day'], r['rec'], max(0.0, -P(r, 'worst')['best']) / r['mi'][m]['W']) for r in wd], metric=m, reading=rd + '; ' + wdn, stratum=s2)
            if primary:
                if not worst_only:
                    out.mean(sec, '(4) verified-recall cost, fitted + verified forwards (AMB-16 r1, closer)', [(r['day'], r['rec'], E(r)[evk]['best']['cost']) for r in hp], metric=m, reading=rd, stratum=st(cfg))
                    out.mean(sec, '(4) verified-recall cost, verification forwards only (AMB-16 r2)', [(r['day'], r['rec'], E(r)[evk]['best']['cost_verify_only']) for r in hp], metric=m, reading=rd, stratum=st(cfg))
                out.mean(sec, '(5) worst: verified-recall cost (AMB-16 r1)', [(r['day'], r['rec'], E(r)[evk]['worst']['cost']) for r in wp], metric=m, reading=rd, stratum=st(cfg))
                if stratum == 'all':
                    out.mean(sec, 'fitted cells m_fit', [(r['day'], r['rec'], r['eadd'][cfg]['m_fit']) for r in dom], metric=m, reading=rd, stratum=st(cfg))
                    out.mean(sec, 'companion: exact max over sampled cells, mm (B7 item 8; AMB-25 r1, closer)', [(r['day'], r['rec'], E(r)[evk]['companion_max_S']) for r in dom], metric=m, reading=rd, stratum=st(cfg))
                    out.mean(sec, 'companion: exact max over sampled cells / H_w (AMB-25 r2)', [(r['day'], r['rec'], E(r)[evk]['companion_max_S'] / r['mi'][m]['H']) for r in hp], metric=m, reading=rd, stratum=st(cfg))


# ------------------------------------------------------------------------------------------------ per-window CSVs
B7_COLS = ['window_id', 'vehicle_day', 'recording_id', 'L_w', 'L_stratum', 'switch', 'exact_abstain', 'metric', 'H', 'W', 'max_D',
           'min_D', 'SST', 'SS_o', 'SS_i', 'SSE', 'R2', 'int_share', 'o_share', 'i_share', 'df_int_share', 'F_SST', 'F_SS_o',
           'F_SS_i', 'F_SSE', 'F_R2', 'F_int_share', 'F_o_share', 'F_i_share', 'F_df_int_share', 'hit_cell', 'hit_cell_worst',
           'hit_abst', 'hit_abst_worst', 'realise', 'realise_abst', 'realise_worst', 'spearman_hat', 'alpha_gdel_spearman',
           'alpha_gdel_pearson']
B8_COLS = ['window_id', 'vehicle_day', 'recording_id', 'L_w', 'M_w', 'L_stratum', 'switch', 'switch_min', 'metric', 'H', 'W', 't',
           't_min', 'estimator', 'config', 'variant', 'label', 'm_or_n', 'n_eff', 'forwards', 'hit', 'hit_verified_only', 'best',
           'realise', 'realise_floor', 'hit_worst', 'best_worst', 'realise_worst', 'cost', 'cost_verify_only', 'cost_worst',
           'spearman', 'companion_max_S']


def per_window_rows(recs):
    b7, b8 = [], []
    for r in recs:
        if r['L'] == 0:
            continue
        base = {'window_id': r['window_id'], 'vehicle_day': r['day'], 'recording_id': r['rec'], 'L_w': r['L'], 'M_w': r['M'],
                'L_stratum': r['stratum'], 'switch': r['switch'], 'switch_min': r['switch_min'],
                'exact_abstain': int(r['exact_abstain'])}
        if r['L'] >= 2:
            for m in A.METRICS:
                b7.append(dict(base, metric=m, **r['b7'][m]))
        for m in A.METRICS:
            mi = r['mi'][m]
            top = (m == 'top1')
            bm = dict(base, metric=m, H=mi['H'], W=mi['W'], t=mi['t'], t_min=mi['t_min'])
            for l in A.LABELS:
                mv = r['grid'][l]
                e = r['erand'][mv][m]
                row = dict(bm, estimator='E-rand', config='', variant='rng.choice', label=l, m_or_n=mv, hit=e['hit'],
                           realise=e['realise'], realise_floor=e['realise_floor'])
                if top:
                    row.update(hit_worst=e['hit_worst'], realise_worst=e['realise_worst'], cost=e['cost'], cost_worst=e['cost_worst'])
                b8.append(row)
                if top:
                    ep = r['erand_perm'][mv]['top1']
                    b8.append(dict(bm, estimator='E-rand', config='', variant='permutation (AMB-20 r2)', label=l, m_or_n=mv,
                                   realise=ep['realise'], realise_floor=ep['realise_floor'], realise_worst=ep['realise_worst']))
            for cfg in A.CONFIGS:
                for solver in ('sum_to_zero', 'min_norm'):
                    E = r['eadd'][cfg][solver][m]
                    for variant, evk, spk in (('refit', 'eval', 'spearman'), ('top1rank', 'eval_top1rank', 'spearman_top1rank')):
                        if E[evk] is None:
                            continue
                        ev = E[evk]
                        for l in A.LABELS:
                            n = r['grid'][l]
                            pb, pw = ev['best']['per_n'][n], ev['worst']['per_n'][n]
                            row = dict(bm, estimator='E-add', config=cfg, variant='%s/%s' % (solver, variant), label=l, m_or_n=n,
                                       n_eff=pb['n_eff'], forwards=pb['forwards'], hit=pb['hit'], best=pb['best'],
                                       realise=(pb['best'] / mi['H']) if mi['H'] > 0 else None,
                                       realise_floor=(max(0.0, pb['best']) / mi['H']) if mi['H'] > 0 else None,
                                       spearman=E[spk])
                            if top:
                                row.update(companion_max_S=ev['companion_max_S'], hit_verified_only=pb['hit_verified_only'], hit_worst=pw['hit'], best_worst=pw['best'],
                                           realise_worst=(pw['best'] / mi['min']) if mi['min'] < 0 else None,
                                           cost=ev['best']['cost'], cost_verify_only=ev['best']['cost_verify_only'],
                                           cost_worst=ev['worst']['cost'])
                            b8.append(row)
    return b7, b8


# ------------------------------------------------------------------------------------------------ main
def main(argv=None):
    ap = argparse.ArgumentParser()
    for k in ('store', 'windows', 'seed', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    got = A.sha256_file(SM.__file__)
    if got != A.SAMPLER_SHA:
        raise SystemExit('sampler SHA %s != bound %s' % (got, A.SAMPLER_SHA))
    os.makedirs(a.out, exist_ok=True)
    hdr, wids, st = load_store(a.store)
    wt = load_windows(a.windows)
    if [r['window_id'] for r in wt] != wids:
        raise SystemExit('store and window table window ids differ (set or order)')
    recs = []
    for k, wrow in enumerate(wt):
        recs.append(process_window(k, wrow, st))
        if (k + 1) % 250 == 0:
            print('[cl172] %s %d windows' % (a.seed, k + 1), file=sys.stderr, flush=True)
    hard, soft = {}, {}
    for r in recs:
        for kk, v in list(r['recon']['hard'].items()) + [('S0_' + x, y) for x, y in r['s0_check'].items()]:
            hard[kk] = max(hard.get(kk, 0.0), A.nan_inf(v))
        for kk, v in r['recon']['soft'].items():
            soft[kk] = max(soft.get(kk, 0.0), A.nan_inf(v))
    soft['s_star_mismatch_windows'] = sum(int(r['recon']['soft'].get('s_star_mismatch', 0.0)) for r in recs)
    fails = sorted(kk for kk, v in hard.items() if not v <= A.TOL)
    checks = {'seed': a.seed, 'store_sha256': A.sha256_file(a.store), 'window_table_sha256': A.sha256_file(a.windows),
              'store_header_ledger_sha256': hdr.get('ledger_header_sha256'), 'store_n_actions': hdr.get('n_actions'),
              'windows': len(recs), 'reconcile_max_abs_diff_hard': hard, 'layout_crosschecks_soft': soft,
              'reconcile_failed_items': fails, 'reconcile_ok': not fails, 'tolerance_mm': A.TOL,
              'sampler_sha256': got, 'numpy_version': np.__version__}
    with open(os.path.join(a.out, 'RUN_CHECKS_%s.json' % a.seed), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(checks, f, indent=1, sort_keys=True)
    if fails:
        print('[cl172] %s reconcile FAILED %s - stop, no result tables written' % (a.seed, fails), file=sys.stderr)
        return 6
    out = A.Out(a.seed)
    summarize(out, recs)
    A.write_csv(os.path.join(a.out, 'SUMMARY_%s.csv' % a.seed), out.rows, A.Out.COLS)
    b7, b8r = per_window_rows(recs)
    A.write_csv(os.path.join(a.out, 'PER_WINDOW_B7_%s.csv' % a.seed), b7, B7_COLS)
    A.write_csv(os.path.join(a.out, 'PER_WINDOW_B8_%s.csv' % a.seed), b8r, B8_COLS)
    print('[cl172] %s reconcile_ok=True' % a.seed, file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
