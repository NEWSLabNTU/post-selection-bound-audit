"""Supplement 04: the five endpoint aggregates against a second calculation from the generator's own truth, written in
plain loops without endpoint40, womdr or the reader's rule. The wrong ways the supplement names must not agree.
Usage: run_endpoint40.py <folder of the joint members> <06> <07> <08>"""
import json
import math
import sys
from pathlib import Path
from statistics import fmean, stdev

import made38 as d
import numpy as np
import check_records40 as K

joint, folders = Path(sys.argv[1]), [Path(x) for x in sys.argv[2:5]]
J = lambda p: json.loads(Path(p).read_bytes())
member = J(joint / 'MTR_F_ENDPOINT_PRIVATE.json')
far = lambda a, b: float(np.abs(np.array(a) - b).max())
length = lambda v: 1000 * math.hypot(v[0], v[1])
passers, values, boots = [], {}, {}
for folder in folders:
    x = J(folder / 'receipts.json')
    (seed, large, good, kind), passed, saved = x['args'], x['passed'], J(folder / 'test_only.json')
    rows, wrong, paired = [], [], {29: [], 28: [], 'whole 28': [], 'ADE': []}
    outside = replaced = by_ade = 0
    for i in range(d.n):
        m, raw, y, _, _ = d.window(seed, i, large, good == 'good', kind)
        top = [int(np.flatnonzero(p == p.max())[0]) for p in raw['probs']]
        path = [raw['traj'][j, k].astype(float) for j, k in enumerate(top)]
        fde = [length(q[29] - y[29]) for q in path]
        ade = [fmean(length(q[t] - y[t]) for t in range(30)) for q in path]
        swaps, drops = ([j for j, t in enumerate(m.physical) if t[0] == g] for g in (2, 1))
        L = len(m.outs)
        best = lambda js: max([0.] + [fde[0] - fde[j] for j in js])
        rows.append([fde[0], best(swaps), best(drops) if L else 0.])
        old = lambda js: (lambda j: fde[0] - fde[j] if ade[j] < ade[0] else 0.)(min(js, key=lambda j: ade[j])) if js else 0.
        wrong.append([old(swaps), old(drops) if L else 0., best(drops)])
        outside += L == 0
        if passed:
            c, q, act, use = np.array(saved['calibration'][i]), np.array(saved['n6'][i]), saved['acted']['S|F0'][i], saved['acted']['N6|F0'][i]
            chosen = path[swaps[saved['s_choice'][i]]] if act else path[0]
            replaced += act
            three = [path[0] - c, path[0] - c - (q if use else 0), chosen - c]
            for k in (29, 28):                           # k: the row of the corrections, the endpoint stays frame 30
                e = [length(p[29] - y[29]) for p in (path[0] - c[k], path[0] - c[k] - (q[k] if use else 0), chosen - c[k])]
                paired[k].append([e[0] - e[1], e[1] - e[2]])
            e = [length(p[28] - y[28]) for p in three]
            paired['whole 28'].append([e[0] - e[1], e[1] - e[2]])
            e = [fmean(length(p[t] - y[t]) for t in range(30)) for p in three]
            paired['ADE'].append([e[0] - e[1], e[1] - e[2]])
    s = str(seed)
    h, v = K.record((folder / 'F_product').read_bytes())
    doc = json.loads((folder / 'F_endpoint').read_bytes().partition(b'\n')[0])['document']
    X = np.column_stack((rows, paired[29])) if passed else np.array(rows)
    names = K.FIVE[:X.shape[1]]
    if passed:
        passers.append(seed)
        a = np.array(paired['ADE'])
        d.check(s + ': the corrections, acts and choices used here are those of the ADE comparisons W4 and W2, window by window',
                [far(a[:, 0], v['W4']) < 1e-9, far(a[:, 1], v['W2']) < 1e-9], [True, True])
        d.check(s + ': S and N6 act in some windows and not in others', [0 < sum(saved['acted'][k]) < d.n for k in ('S|F0', 'N6|F0')], [True, True])
    d.check(s + ': fields, windows', (sorted(doc['cells']), doc['windows']), (sorted(names), d.n))
    cell = [doc['cells'][k] for k in names]
    d.check(s + ': points and standard errors within 1e-9 mm', (far([fmean(z) for z in X.T], [c['point'] for c in cell]) < 1e-9,
            far([stdev(z) / math.sqrt(d.n) for z in X.T], [c['se_mm'] for c in cell]) < 1e-9), (True, True))
    print('       ' + ', '.join('%s %.3f' % (k, c['point']) for k, c in zip(names, cell)), '| windows with L=0:', outside)
    boots[seed] = np.array([[fmean(z) for z in X[k].T] for k in d.draws[:2000]])
    d.check(s + ': 2,000 replicate means within 1e-9 mm', far(boots[seed], doc['replicates']) < 1e-9, True)
    w = np.mean(wrong, 0)
    d.check(s + ': the ADE winner in place of the FDE winner: H and Hdel do not agree', [abs(w[j] - cell[j + 1]['point']) > 1e-3 for j in (0, 1)], [True, True])
    d.check(s + ': Hdel with the windows of L=0 counted: does not agree', abs(w[2] - cell[2]['point']) > 1e-3, True)
    if passed:
        for k in (28, 'whole 28'):
            z = np.mean(paired[k], 0)
            d.check('%s: %s: W4 and W2 do not agree' % (s, 'corrections of frame 29' if k == 28 else 'everything at frame 29'),
                    [abs(z[j] - cell[j + 3]['point']) > 1e-6 for j in (0, 1)], [True, True])
        d.check(s + ': E_FDE is the S0 FDE of the native totals', abs(cell[0]['point'] - h['native27']['S0_FDE30_mm']) < 1e-9, True)
    values[seed] = [c['point'] for c in cell]
    shown = member['seeds'][s]
    d.check(s + ': the member shows the same cells, marked', (shown['cells'] == doc['cells'], shown['gate'], 'replicates' in shown),
            (True, 'passed' if passed else 'failed: archived, not interpreted', False))
p = member['pooled']
want = np.mean([values[s] for s in passers], 0)
band = np.quantile(np.mean([boots[s] for s in passers], 0), [.025, .975], axis=0).T
d.check('pooled: five fields, mean over the %d passing seeds, windows' % len(passers),
        (sorted(p), far([p[k]['point'] for k in K.FIVE], want) < 1e-9, {p[k]['support'] for k in K.FIVE}), (sorted(K.FIVE), True, {d.n}))
d.check('pooled: band of the scene bootstrap with shared draws', far([p[k]['ci95'] for k in K.FIVE], band) < 1e-9, True)
d.check('label', member['label'], None if len(passers) == 3 else 'two of three registered seeds passed the usability gate')
if len(passers) < 3:
    every = np.mean([values[s][:3] for s in values], 0)
    d.check('a mean that takes the refused seed in: does not agree', bool((abs(every - want[:3]) > 1e-3).all()), True)
sys.exit(d.done())
