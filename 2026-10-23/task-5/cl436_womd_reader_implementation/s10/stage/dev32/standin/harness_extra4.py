"""Fourth batch: rows 154-155, CL176 T1 (073-076), CL168 transfer distribution (066), P9-P12 (244-253), the separate
forecasts A1-C1 and their hit count (257-267, thresholds read from WOMD_PREDICTIONS_v1_0.md section 3-4), P1' (271) and
the forecast item counts (272).

Own arithmetic through standin.ref_core / ref_step1a and the other stand-in reference batches; production outputs are
read from the base run only as the objects under test. Nothing here imports a production (womdr) module.
"""
import csv
import math
import os

import numpy as np

from standin import ref_core as RC
from standin import ref_step1a as RS
from standin.harness_extra2 import per_seed
from standin.harness_extra3 import cl168_values, scene

SEEDS = (20261006, 20261007, 20261008)
PAIRS = ((SEEDS[0], SEEDS[1]), (SEEDS[0], SEEDS[2]), (SEEDS[1], SEEDS[2]))
TOL = 1e-9
STRATA = (('L_w 2-26', 2, 26), ('L_w 27-52', 27, 52), ('L_w >= 53', 53, 10 ** 9))
# WOMD_PREDICTIONS_v1_0.md section 3 (b6eab35c...): inclusive intervals
F_RANGE = {'A1': (0.93, None), 'A2': (0.85, None), 'A3': (0.85, None), 'B1': (0.75, 0.90), 'B2': (0.10, 0.35),
           'B3': (0.40, 0.65), 'B4': (None, 0.15), 'B5': (0.40, 0.65), 'B6': (0.05, 0.35), 'C1': (0.40, None)}


def rd_json(p):
    import json
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol                    # absolute (supplement 02 finding 18)


def own_fit(Dg):
    mu = float(Dg.mean())
    return Dg.mean(axis=1) - mu, Dg.mean(axis=0) - mu


def f_outcome(values, lo, hi):
    """Section 4: hit if every applicable instance is inside [lo, hi]; any finite value outside -> miss."""
    if not values:
        return 'not applicable'
    if any(v is not None and math.isfinite(v) and not ((lo is None or v >= lo) and (hi is None or v <= hi))
           for v in values):
        return 'miss'
    if any(v is None or not math.isfinite(v) for v in values):
        return 'not applicable'
    return 'hit'


def extra_checks4(cfg, run):
    out = {'Step 1a': {}, 'Pair': {}, 'Census/Forecasts': {}, 'Literals': {}}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    n = len(final)
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    res = list(csv.DictReader(open(os.path.join(run, 'joint', 'RESULTS.csv'), encoding='utf-8')))
    fc = {(x['list'], x['id']): x for x in csv.DictReader(open(os.path.join(run, 'joint', 'FORECASTS.csv'), encoding='utf-8'))}
    # ---------------------------------------------------------------- rows 154-155
    tg = rd['step1a']['targets']
    r154 = {r['scope']: r for r in res if r['row'] == '154'}
    r155 = {r['scope']: r for r in res if r['row'] == '155'}
    ok = len(r154) == 6 and len(r155) == 3
    for s in SEEDS:
        T = tg[str(s)]['ordinary']['T']['point']
        for eps in ('0.01', '0.1'):
            R = tg[str(s)]['eps'][eps]['R']['point']
            ok &= close(1.0 - R, float(r154['%d|%s' % (s, eps)]['point']))
        ok &= close(tg[str(s)]['eps']['0.1']['R']['point'] - T, float(r155['%d|0.1' % s]['point']))
    out['Step 1a']['rows_154_155_numeric_only'] = bool(ok)
    # ---------------------------------------------------------------- per-seed own quantities
    ps = {s: per_seed(co, final, s) for s in SEEDS}
    sc = {s: {w: scene(co, s, w) for w in final} for s in SEEDS}
    m_mm = rd['thresholds']['m_mm']
    own168 = {p: cl168_values(co, final, sc[p[0]], sc[p[1]], m_mm) for p in PAIRS}
    # ---------------------------------------------------------------- CL176 T1 (073-076)
    own176 = {}
    for a, b in PAIRS:
        got = rd_json(os.path.join(run, 'pair', '%d_%d_cl176' % (a, b), 'WRAPPER_VALUES.json'))['values']
        rows = []
        for w in final:
            L, no = co.meta[w]['L_w'], co.meta[w]['n_occ']
            if L < 2:
                continue
            fa = own_fit((ps[a]['J'][w][0] - ps[a]['J'][w][1 + no:]).reshape(14, L))
            fb = own_fit((ps[b]['J'][w][0] - ps[b]['J'][w][1 + no:]).reshape(14, L))
            if any(np.all(v == v[0]) for v in (fa[0], fb[0], fa[1], fb[1])):
                continue
            ro, ri = RC.spearman(fa[0], fb[0]), RC.spearman(fa[1], fb[1])
            rows.append((L, ro, ri, ro - ri))
        mine = {}
        for j, f in ((1, 'r_out'), (2, 'r_in'), (3, 'd')):
            mine['T1|%s' % f] = math.fsum(r[j] for r in rows) / len(rows) if rows else None
            for sname, lo, hi in STRATA:
                sel = [r[j] for r in rows if lo <= r[0] <= hi]
                mine['T1|%s|%s' % (f, sname)] = math.fsum(sel) / len(sel) if sel else None
        own176[(a, b)] = mine
        out['Pair']['CL176_T1_%d_%d' % (a, b)] = all(close(v, got.get(k)) for k, v in mine.items())
    # ---------------------------------------------------------------- CL168 transfer distribution (066)
    for a, b in PAIRS:
        tab = list(csv.DictReader(open(os.path.join(run, 'pair', '%d_%d_cl168' % (a, b), 'T4_supplement_posthoc.csv'),
                                       encoding='utf-8')))
        ok = True
        for src, dst in ((a, b), (b, a)):
            lab = '%d/original -> %d/original' % (src, dst)
            g = np.array([RS.gain_at(sc[dst][w]['z'], sc[dst][w]['J'], sc[src][w]['a']) for w in final
                          if sc[src][w]['a'] is not None])
            got = {r['stat']: r['value'] for r in tab if r['item'].startswith('2: transfer gain window distribution')
                   and r['direction'] == lab}
            if len(g) <= 4:
                ok &= set(got) == {'count'}
            else:
                for name, q in (('min', 0.0), ('q25', 0.25), ('median', 0.5), ('q75', 0.75), ('max', 1.0)):
                    ok &= name in got and close(float(np.quantile(g, q)), float(got[name]))
        out['Pair']['CL168_transfer_distribution_%d_%d' % (a, b)] = bool(ok)
    # ---------------------------------------------------------------- P9-P12, P1', item counts (244-253, 271, 272)
    ep = rd['endpoints']
    w2 = ep['W2']['AF_state']
    cat = None if w2 is None else ('A' if w2 == '甲' else ('C or D' if w2 in ('丙', '丁') else 'other'))
    cf = out['Census/Forecasts']
    for pid in ('P9', 'P10.1', 'P11.1', 'P12.1'):
        cf['forecast_%s_categorical_not_scored' % pid] = fc[('P', pid)]['outcome'] == 'not scored: categorical forecast' and \
            fc[('P', pid)]['detail'] == 'observed category: %s' % cat
    for pid, w in (('P11.2', 'W4'), ('P12.2', 'W4'), ('P11.3', 'W1'), ('P12.3', 'W1')):
        cf['forecast_%s' % pid] = fc[('P', pid)]['outcome'] == ('hit' if ep[w]['AF_state'] == '甲' else 'miss')
    out['Literals']['forecast_P1_archival_not_scored'] = fc[('P', "P1'")]['outcome'] == 'not scored: archival'
    binary = ('P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P10.2', 'P10.3', 'P11.2', 'P11.3', 'P12.2', 'P12.3',
              'P13', 'P14', 'P15')
    tally = {}
    for pid in binary:
        tally[fc[('P', pid)]['outcome']] = tally.get(fc[('P', pid)]['outcome'], 0) + 1
    cf['forecast_item_counts_17'] = sum(tally.values()) == 17 and \
        fc[('P', 'count')]['outcome'] == '; '.join('%s: %d' % kv for kv in sorted(tally.items()))
    # ---------------------------------------------------------------- separate forecasts A1-C1 and count (257-267)
    vals = {
        'A1': [float(np.mean(ps[s]['r2'])) for s in SEEDS],
        'A2': [float(np.mean([x > 0.9 for x in ps[s]['r2']])) for s in SEEDS],
        'A3': [float(np.mean(ps[s]['hr'])) for s in SEEDS],
        'B1': [], 'B2': [], 'B3': [], 'B4': [], 'B5': [], 'B6': [], 'C1': []}
    rep = [co.meta[w]['L_w'] >= 1 for w in final]
    for p in PAIRS:
        a, b = p
        t1 = RC.spearman(ps[a]['H'][rep], ps[b]['H'][rep])
        v = own168[p]
        vals['B1'].append(t1)
        vals['B2'].append(v['T2|mean'])
        vals['B3'] += [v['T3|st|ratio'], v['T3|ts|ratio']]
        vals['B4'].append(v['T4|same'] / sum(rep))
        vals['B5'] += [v['T4|st|gd_ratio'], v['T4|ts|gd_ratio']]
        vals['B6'] += [own176[p]['T1|r_out'], own176[p]['T1|r_in']]
        vals['C1'].append(None if (t1 is None or v['T2|mean'] is None) else t1 - v['T2|mean'])
    h = m = 0
    for fid, (lo, hi) in F_RANGE.items():
        want = f_outcome(vals[fid], lo, hi)
        got = fc[('F', fid)]['outcome']
        cf['forecast_F_%s' % fid] = got == want if want != 'not applicable' else got.startswith('not applicable')
        h += want == 'hit'
        m += want == 'miss'
    cf['forecast_F_count'] = fc[('F', 'count')]['outcome'] == '%d hit, %d missed, %d not scorable' % (h, m, 10 - h - m)
    return out
