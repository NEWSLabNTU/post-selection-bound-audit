"""General made-up data (own retained raw IDs, ties, Top-1 outside the six) against the independent program
reference32/reference32.py, written from the registered text by a session that did not see projection33 or profile33.
Then the wrong ways of item 12b, which must not agree. Usage: run_reference35.py <folder written by run_seed35.py, kind raw>"""
import json
import math
import sys
from pathlib import Path

import made35 as d
import numpy as np
sys.path.insert(0, str(d.HERE / 'reference32'))
import reference32

folder = Path(sys.argv[1])
seed, large, good, kind = json.loads((folder / 'receipts.json').read_bytes())['args']
pairs = [tuple(p) for p in json.loads((folder / 'test_only.json').read_bytes())['pairs']]
body = lambda arm: json.loads((folder / arm).read_bytes().split(b'\n', 1)[0])['document']
windows, windows_c = [], []
stream_cv = 0
for i in range(d.n):
    m, raw, y, cv, _ = d.window(seed, i, large, good == 'good', kind)
    on = [j for j, t in enumerate(m.physical) if t[0] != 2]
    h = m.history
    # Constant velocity as the text of item 12b gives it: the last two valid frames, written out here on its own.
    xy, seen = h['s0_obj_trajs'][0, :, :2], h['s0_obj_trajs_mask'][0]
    last = [j for j in range(21) if seen[j]][-2:]
    own = None
    if len(last) == 2:
        a, b = last
        own = np.array([[xy[b, k] + (xy[b, k] - xy[a, k]) / (.1 * (b - a)) * (.1 * (20 - b) + .1 * (t + 1)) for k in (0, 1)] for t in range(30)])
    stream_cv += (cv is None) != (own is None) or (own is not None and abs(own - cv).max() > 1e-6)
    for rows, r in ((windows, raw), (windows_c, d.certificate(seed, i, raw))):
        rows.append(dict(id=m.sid, L=len(m.outs), traj=r['traj'][on].astype(np.float64), probs=r['probs'][on],
                         kept=r['kept_ids'][on], y=y, cv=own, speed=float(h['s0_obj_trajs'][0, 20, 35]), hist_xy=xy, mask=seen))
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
small = lambda c: dict(windows=c['windows'], actions=c['actions']) if not 0 < c['windows'] <= 4 else dict(
    windows=c['windows'], actions=None, suppressed_small_cell=True)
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

d.check('12b: windows where the gate and item 12b have different constant velocities', stream_cv, 2)


def differ(got, want):
    bad = sorted(set(got) ^ set(want))
    for k in set(got) & set(want):
        a, b = got[k], want[k]
        if set(a) != set(b) or a['n'] != b['n']:
            bad.append(k)
        elif a['n'] > 4 and not (near(a['mean_m'], b['mean_m']) and near(a['median_m'], b['median_m']) and a['undefined'] == b['undefined']
                                 and ((a['A95'] is None) == (b['A95'] is None)) and (a['A95'] is None or all(map(near, a['A95'], b['A95'])))):
            bad.append(k)
    return bad


other = body('C_profile')
want_c = reference32.profile(windows_c, d.draws)
d.check('12b arm C: status and every one of %d cells' % len(want_c), (other['status'], differ(other['cells'], want_c)), ('complete', []))
# C minus F: the reference program on trajectories whose signed error is the difference: truth 0, path C - F.
gap = []
for f, c in zip(windows, windows_c):
    x = np.zeros((1, 64, 30, 2))
    x[0, 0, :, 0] = c['traj'][0, int(np.argmax(c['probs'][0])), :, 0] - f['traj'][0, int(np.argmax(f['probs'][0])), :, 0]
    x[0, 1, :, 0] = c['probs'][0] @ c['traj'][0, :, :, 0] - f['probs'][0] @ f['traj'][0, :, :, 0]
    gap.append((f, x))
for label, k in (('top1', 0), ('mean64', 1)):
    rows = [dict(f, traj=x[:, [k] * 64], probs=np.eye(1, 64), kept=np.arange(6)[None], y=np.zeros((30, 2)), cv=None) for f, x in gap]
    ref = {q: v for q, v in reference32.profile(rows, d.draws).items() if q.startswith(label)}
    d.check('12b C minus F, %s: %d cells' % (label, len(ref)), differ({q: v for q, v in other['C_minus_F'].items() if q.startswith(label)}, ref), [])
d.check('12b: C is not F', max(abs(other['cells'][k]['mean_m'] - body('F_profile')['cells'][k]['mean_m']) for k in ('mean64_30_all', 'top1_30_all')) > 1e-5, True)
want, got = reference32.profile(windows, d.draws), body('F_profile')
d.check('12b arm F: status and every one of %d cells' % len(want), (got['status'], differ(got['cells'], want)), ('complete', []))
print('       cells with values: %d, count only: %d, band undefined: %d' % (
    sum(v['n'] > 4 for v in want.values()), sum(v['n'] <= 4 for v in want.values()),
    sum(v['n'] > 4 and v['A95'] is None for v in want.values())))

# The wrong ways: the mean over all windows at 3 s, against the stored one.
stored = got['cells']['mean64_30_all']['mean_m']
x = [(w['probs'][0], w['traj'][0][:, 29, 0], w['traj'][0][:, 29], w['kept'][0], w['y'][29]) for w in windows]
signed = np.mean([p @ (q - y[0]) for p, q, _, k, y in x])
ways = {'right: coordinates first, all 64': np.mean([p @ q - y[0] for p, q, _, k, y in x]),
        'all 64, weights renormalised': np.mean([p @ q / p.sum() - y[0] for p, q, _, k, y in x]),
        'absolute errors first, then weighted': np.mean([p @ abs(q - y[0]) for p, q, _, k, y in x]),
        'distances first, then weighted': np.mean([p @ np.hypot(*(z - y).T) for p, _, z, k, y in x]),
        'retained six, weights not renormalised': np.mean([p[k] @ q[k] - y[0] for p, q, _, k, y in x]),
        'retained six, renormalised': np.mean([p[k] @ q[k] / p[k].sum() - y[0] for p, q, _, k, y in x])}
d.check('12b: which ways agree with the stored number', {k: bool(abs(v - stored) < 1e-9) for k, v in ways.items()},
        {k: j == 0 for j, k in enumerate(ways)})
print('       signed errors first, then weighted (withdrawn example): differs by %.1e m, only because the weights do not sum to exactly one' % abs(signed - stored))
print('      ', {k: float(v) for k, v in ways.items()}, 'stored', stored)
sys.exit(d.done())
