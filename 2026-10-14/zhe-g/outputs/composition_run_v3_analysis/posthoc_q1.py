"""Q1 composition control: POST HOC, NOT PREREGISTERED descriptive supplements.

These numbers are written up in REPORT_Q1_composition_control.md, section 9.
They are not part of the conclusions. They do not change any registered
statistic, and they are not a test.

Usage:
    python posthoc_q1.py <outputs_root> <out_json>

<outputs_root> must contain:
    composition_run_v3/formal/records_{SF,WF}_{main,swap}.csv
    composition_run_v3_analysis/server/analysis/<part>/{window_statistics.csv,cells.csv}

Contents:
    A. Action-level agreement within windows (per window, then recording-equal
       mean; P10/P90 across recordings).
    B. Main-cell contribution of each target recording to sum(b_real - b_donor),
       plus leave-one-target-recording-out ranges.
    C. Single-window case: WF swap a71778b639335004__0, per-action Top-1 gains.
    D. Count of recording-weighted rho cells whose bootstrap interval excludes 1,
       by family.
"""
import collections
import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

PARTS = ['SF_main', 'SF_swap', 'WF_main', 'WF_swap']
CASE_SID = 'a71778b639335004__0'


def metrics(part):
    return ['top1'] if part.startswith('SF') else ['top1', 'minADE6']


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def load_records(path):
    """Return {sid: {'rec', 'base': {m: J}, 'real': {(row, o): {m: J}}, 'donor': {...}}}."""
    W = collections.defaultdict(lambda: {'rec': None, 'base': None, 'real': {}, 'donor': {}})
    with open(path, newline='') as f:
        for r in csv.DictReader(f):
            w = W[r['sid']]
            w['rec'] = r['rec']
            vals = {'top1': float(r['J_top1'])}
            if r['J_minADE6'] not in ('', None):
                vals['minADE6'] = float(r['J_minADE6'])
            if r['ftype'] == 'baseline':
                w['base'] = vals
            else:
                w[r['ftype']][(int(r['donor_row_id']), int(r['o_rank']))] = vals
    return W


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else float('nan')


def center(d, g):
    c = d.copy()
    for gv in np.unique(g):
        c[g == gv] -= d[g == gv].mean()
    return c


def part_A(W, m):
    per = []
    for sid, w in W.items():
        keys = sorted(w['real'])
        assert keys == sorted(w['donor']), sid
        o = np.array([k[1] for k in keys])
        i = np.array([k[0] for k in keys])
        dr = np.array([w['base'][m] - w['real'][k][m] for k in keys])
        dd = np.array([w['base'][m] - w['donor'][k][m] for k in keys])
        tot = ((dr - dr.mean()) ** 2).sum()
        om = np.array([dr[o == ov].mean() for ov in o])
        between_o = ((om - dr.mean()) ** 2).sum()
        per.append(dict(
            rec=w['rec'], n=len(keys),
            share_o=between_o / tot if tot > 0 else float('nan'),
            corr_raw=corr(dr, dd),
            corr_within_o=corr(center(dr, o), center(dd, o)),
            same_argmax=int(np.argmax(dr) == np.argmax(dd)),
            same_argmax_o=int(o[np.argmax(dr)] == o[np.argmax(dd)]),
            chance_argmax=1 / len(keys),
            n_i=len(np.unique(i))))
    byrec = collections.defaultdict(list)
    for x in per:
        byrec[x['rec']].append(x)

    def recmean(key):
        vals = [np.nanmean([x[key] for x in xs]) for xs in byrec.values()]
        vals = [v for v in vals if np.isfinite(v)]
        return [float(np.mean(vals)), float(np.percentile(vals, 10)), float(np.percentile(vals, 90))]

    res = {k: recmean(k) for k in ['share_o', 'corr_raw', 'corr_within_o', 'same_argmax',
                                   'same_argmax_o', 'chance_argmax']}
    res['windows'] = len(per)
    res['recordings'] = len(byrec)
    res['median_n_i'] = float(np.median([x['n_i'] for x in per]))
    res['note'] = ('per window, then mean within recording, then recording-equal mean; '
                   '[mean, P10, P90 across recordings]')
    return res


def part_B(rows):
    byrec = collections.defaultdict(list)
    for r in rows:
        byrec[r['rec']].append(r)
    br, bd = {}, {}
    for rec, rs in byrec.items():
        br[rec] = sum(float(x['B_real_m']) for x in rs) / len(rs)
        bd[rec] = sum(float(x['B_donor_m']) for x in rs) / len(rs)
    R = len(br)
    SR, SD = sum(br.values()), sum(bd.values())
    dB = (SR - SD) / R
    diffs = sorted(((br[r] - bd[r]) * 1000, r) for r in br)
    loo_rho, loo_dB = [], []
    for r in br:
        sr, sd = SR - br[r], SD - bd[r]
        loo_rho.append(sd / sr)
        loo_dB.append((sr - sd) / (R - 1) * 1000)
    return dict(
        recordings=R, rho=SD / SR, Delta_B_mm=dB * 1000,
        sum_diff_mm=(SR - SD) * 1000,
        sum_positive_mm=sum(d for d, _ in diffs if d > 0),
        sum_negative_mm=sum(d for d, _ in diffs if d < 0),
        n_positive=sum(1 for d, _ in diffs if d > 0),
        n_negative=sum(1 for d, _ in diffs if d < 0),
        largest_positive=[{'rec': r, 'diff_mm': d} for d, r in diffs[::-1][:2]],
        largest_negative=[{'rec': r, 'diff_mm': d} for d, r in diffs[:2]],
        leave_one_target_recording_out=dict(
            rho_min=min(loo_rho), rho_max=max(loo_rho),
            Delta_B_mm_min=min(loo_dB), Delta_B_mm_max=max(loo_dB),
            sign_changes=sum(1 for x in loo_dB if (x > 0) != (dB > 0))))


def main():
    root = Path(sys.argv[1])
    out = Path(sys.argv[2])
    rec_dir = root / 'composition_run_v3' / 'formal'
    ana_dir = root / 'composition_run_v3_analysis' / 'server' / 'analysis'
    result = {'status': 'POST HOC, NOT PREREGISTERED; descriptive only; not part of conclusions',
              'inputs_sha256': {}, 'A_action_agreement': {}, 'B_main_cell_contributions': {},
              'C_single_window_case': {}, 'D_rho_cells_excluding_1': {}}
    for p in PARTS:
        rp = rec_dir / f'records_{p}.csv'
        result['inputs_sha256'][str(rp.relative_to(root)).replace('\\', '/')] = sha(rp)
        for fn in ['window_statistics.csv', 'cells.csv']:
            fp = ana_dir / p / fn
            result['inputs_sha256'][str(fp.relative_to(root)).replace('\\', '/')] = sha(fp)

    for p in PARTS:
        W = load_records(rec_dir / f'records_{p}.csv')
        with open(ana_dir / p / 'window_statistics.csv', newline='') as f:
            ws = list(csv.DictReader(f))
        for m in metrics(p):
            result['A_action_agreement'][f'{p}_{m}'] = part_A(W, m)
            rows = [r for r in ws if r['metric'] == m and r['family'] == 'main' and r['cell'] == 'all']
            result['B_main_cell_contributions'][f'{p}_{m}'] = part_B(rows)
        if p == 'WF_swap':
            w = W[CASE_SID]
            case = {'sid': CASE_SID, 'rec': w['rec'],
                    'baseline_mm': {m: w['base'][m] * 1000 for m in metrics(p)},
                    'actions_top1_gain_mm': []}
            for k in sorted(w['real'], key=lambda k: (k[1], k[0])):
                case['actions_top1_gain_mm'].append({
                    'o_rank': k[1], 'donor_row_id': k[0],
                    'D_real': (w['base']['top1'] - w['real'][k]['top1']) * 1000,
                    'D_donor': (w['base']['top1'] - w['donor'][k]['top1']) * 1000})
            case['window_statistics'] = [
                {k: r[k] for k in ['family', 'cell', 'metric', 'n_actions', 'M',
                                   'B_real_m', 'B_donor_m', 'baseline_m']}
                for r in ws if r['sid'] == CASE_SID and r['family'] in ('main', 'type', 'city_type')]
            result['C_single_window_case'] = case

    tot, exc, lst = collections.Counter(), collections.Counter(), []
    for p in PARTS:
        with open(ana_dir / p / 'cells.csv', newline='') as f:
            for c in csv.DictReader(f):
                if c['quantity'] != 'rho_donor' or c['weighting'] != 'recording':
                    continue
                key = f"{p}|{c['metric']}|{c['family']}"
                if c.get('ci_low') in ('', None):
                    tot[key + '|no_interval'] += 1
                    continue
                tot[key] += 1
                lo, hi = float(c['ci_low']), float(c['ci_high'])
                if lo > 1 or hi < 1:
                    exc[key] += 1
                    lst.append({'part': p, 'metric': c['metric'], 'family': c['family'],
                                'cell': c['cell'], 'rho': float(c['point']), 'ci': [lo, hi],
                                'n_windows': int(c['n_windows']), 'G_c': int(c['G_c'])})
    with_ci = sum(v for k, v in tot.items() if not k.endswith('no_interval'))
    result['D_rho_cells_excluding_1'] = {
        'cells_with_interval': with_ci,
        'cells_without_interval': sum(v for k, v in tot.items() if k.endswith('no_interval')),
        'excluding_1': sum(exc.values()),
        'below_1': sum(1 for x in lst if x['ci'][1] < 1),
        'above_1': sum(1 for x in lst if x['ci'][0] > 1),
        'by_family': {k: [exc.get(k, 0), v] for k, v in sorted(tot.items())},
        'cells': lst,
        'note': 'cells share windows and actions; this count is a visual reference, not a test'}
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding='utf-8')
    print('wrote', out)


if __name__ == '__main__':
    main()
