"""General made-up data (own retained raw IDs, ties, Top-1 outside the six) against the independent program
reference32/reference32.py, written from the registered text by a session that did not see projection32 or profile32.
Then the wrong ways of item 12b, which must not agree. Usage: run_reference32.py <folder written by run_seed32.py, kind raw>"""
import json
import math
import sys
from pathlib import Path

import made32 as d
import numpy as np
sys.path.insert(0, str(d.HERE / 'reference32'))
import reference32

folder = Path(sys.argv[1])
seed, large, good, kind = json.loads((folder / 'receipts.json').read_bytes())['args']
pairs = [tuple(p) for p in json.loads((folder / 'test_only.json').read_bytes())['pairs']]
body = lambda arm: json.loads((folder / arm).read_bytes().split(b'\n', 1)[0])['document']
windows, gains = [], []
for i in range(d.n):
    m, raw, y, cv, _ = d.window(seed, i, large, good == 'good', kind)
    on = [j for j, t in enumerate(m.physical) if t[0] != 2]
    h = m.history
    windows.append(dict(id=m.sid, L=len(m.outs), traj=raw['traj'][on].astype(np.float64), probs=raw['probs'][on],
                        kept=raw['kept_ids'][on], y=y, cv=cv, speed=float(h['s0_obj_trajs'][0, 20, 35]),
                        hist_xy=h['s0_obj_trajs'][0, :, :2], mask=h['s0_obj_trajs_mask'][0]))
want, got = reference32.projection(windows, pairs), body('F_projection')
d.check('complete', (got['status'], got['failure']), ('complete', None))
near = lambda a, b: (a is None and b is None) or (a is not None and b is not None and math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9))
p, compared, blank = got['point'], 0, 0
for cell in ('primary', 'switch', 'stay', 'top1'):
    a, b = p['primary'] if cell == 'primary' else p['variants'][cell], want['cells'][cell]
    bad = []
    for k in b:
        part = 'L' if k in ('L', 'loss_hits', 'losses') else 'Kp'
        if 'point/%s/%s' % (cell, part) in got['suppressed']:
            blank += 1
            bad += [k] if a[k] is not None else []
        else:
            compared += 1
            bad += [] if (a[k] == b[k] if isinstance(b[k], int) else near(a[k], b[k])) else [(k, a[k], b[k])]
    d.check(cell + ': L, K, p and their counts', bad, [])
    print('      ', {k: b[k] for k in b if isinstance(b[k], int)})
for side in ('own', 'donor'):
    a, b = p['donor'][side], want['donor'][side]
    d.check('donor table, %s direction' % side, (a['gain_sign_counts'], a['loss_sign_counts'], near(a['TV'], b['TV']),
            all(near(x, y) for x, y in zip(a['delta'], b['differences']))),
            (list(b['gains']), list(b['losses']), True, True))
d.check('windows, empty pools, contributing windows, zero counts',
        [p[k] for k in ('windows', 'empty_pool_windows', 'contributing_windows', 'g_zero', 'zero_error_time_pairs')],
        [want[k] for k in ('windows', 'empty_pool_windows', 'contributing_windows', 'g_zero', 'zero_error_time_pairs')])
for a, b in ((p['band_D_mm'], want['band']['D']), (p['B_mm'], want['B_summary'])):
    d.check('distribution of %s values' % b['n'], a['n'] == b['n'] and all(near(a[k], b[k]) for k in b if k != 'n'), True)
raw, ident = got['raw_id'], want['identity']
names = dict(switched='switched', entered='entered', left='left', either='either',
             deletion_top1_outside_its_six='deletion_top1_outside')
small = lambda c: dict(windows=c['windows'], actions=c['actions'] if c['windows'] > 4 else None)
d.check('raw-ID changes', {k: raw[k] for k in names}, {k: small(ident[v]) for k, v in names.items()})
s0 = ident['S0_top1_outside_windows']
d.check('windows whose Top-1 is outside its six are counted, and all windows are in', (raw['S0_top1_outside_its_six']['windows'], s0 > 0, p['windows']),
        (s0, True, d.n))
a, b = np.array(got['replicates'], float), np.asarray(want['replicates'], float)
hidden = [j for j in range(5) if np.isnan(a[:, j]).all() and not np.isnan(b[:, j]).all()]
use = [j for j in range(5) if j not in hidden]
d.check('1000 replicates of site 7', bool(np.array_equal(np.isnan(a[:, use]), np.isnan(b[:, use]))
        and np.nanmax(abs(a[:, use] - b[:, use])) <= 1e-12), True)
d.check('no replicate column held back', hidden, [])
d.check('intervals', [k for k, v in want['intervals'].items() if not (
    (v is None) == (got['intervals'][k]['interval'] is None) and (v is None or all(map(near, got['intervals'][k]['interval'], v))))], [])
print('       numbers compared in the cells: %d, held back: %d' % (compared, blank))

want, got = reference32.profile(windows, d.draws), body('F_profile')
d.check('12b complete, %d cells' % len(want), (got['status'], sorted(got['cells'])), ('complete', sorted(want)))
bad = []
for k, b in want.items():
    a = got['cells'][k]
    if set(a) != set(b) or a['n'] != b['n']:
        bad.append(k)
    elif a['n'] > 4 and not (near(a['mean_m'], b['mean_m']) and near(a['median_m'], b['median_m']) and a['undefined'] == b['undefined']
                             and ((a['A95'] is None) == (b['A95'] is None)) and (a['A95'] is None or all(map(near, a['A95'], b['A95'])))):
        bad.append(k)
d.check('12b: every cell', bad, [])
print('       cells with values: %d, count only: %d, band undefined: %d' % (
    sum(v['n'] > 4 for v in want.values()), sum(v['n'] <= 4 for v in want.values()),
    sum(v['n'] > 4 and v['A95'] is None for v in want.values())))

# The wrong ways: the mean over all windows at 3 s, against the stored one.
stored = got['cells']['mean64_30_all']['mean_m']
x = [(w['probs'][0], w['traj'][0][:, 29, 0], w['traj'][0][:, 29], w['kept'][0], w['y'][29]) for w in windows]
ways = {'right: coordinates first, all 64': np.mean([p @ q - y[0] for p, q, _, k, y in x]),
        'signed errors first, all 64 (same by algebra)': np.mean([p @ (q - y[0]) for p, q, _, k, y in x]),
        'absolute errors first, then weighted': np.mean([p @ abs(q - y[0]) for p, q, _, k, y in x]),
        'distances first, then weighted': np.mean([p @ np.hypot(*(z - y).T) for p, _, z, k, y in x]),
        'retained six, weights not renormalised': np.mean([p[k] @ q[k] - y[0] for p, q, _, k, y in x]),
        'retained six, renormalised': np.mean([p[k] @ q[k] / p[k].sum() - y[0] for p, q, _, k, y in x])}
d.check('12b: which ways agree with the stored number', {k: bool(abs(v - stored) < 1e-9) for k, v in ways.items()},
        {k: j < 2 for j, k in enumerate(ways)})
print('      ', {k: float(v) for k, v in ways.items()}, 'stored', stored)
sys.exit(d.done())
