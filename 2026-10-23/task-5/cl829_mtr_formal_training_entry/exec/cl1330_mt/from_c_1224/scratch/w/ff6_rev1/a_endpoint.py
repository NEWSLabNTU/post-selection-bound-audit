"""Reviewer's own calculation of the five endpoint aggregates, plain loops, against the sealed made-up seeds.
Truth and forecasts come from the generator (made35.window). Corrections, acts and choices come from test_only.json and
are themselves checked: at all 30 frames they must give back the sealed ADE W4 and W2 of F_product, window by window."""
import json, math, sys
from pathlib import Path
HERE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
FF6 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
sys.path.insert(0, str(HERE))
import made35 as d
import numpy as np


def unpack(path):
    b = path.read_bytes()
    line, _, rest = b.partition(b'\n')
    h = json.loads(line)
    v = {}
    for k, shape in h['arrays']:
        size = 8 * math.prod(shape)
        v[k] = np.frombuffer(rest[:size], '<f8').reshape(shape)
        rest = rest[size:]
    assert not rest
    return h, v


def dist(a, b):
    return 1000 * math.sqrt((float(a[0]) - float(b[0])) ** 2 + (float(a[1]) - float(b[1])) ** 2)


def ade(p, y):
    return sum(dist(p[t], y[t]) for t in range(30)) / 30


def top1(p):
    best, arg = -1., None
    for k in range(64):
        if p[k] > best:
            best, arg = p[k], k
    return arg


def quant(xs, q):
    xs = sorted(xs)
    v = q * (len(xs) - 1)
    lo = int(v)
    return xs[lo] + (v - lo) * (xs[min(lo + 1, len(xs) - 1)] - xs[lo])


means = {}
for folder, seed, good, passed in (('s06', 20261006, True, True), ('s07', 20261007, True, True), ('s08', 20261008, True, True),
                                   ('s07_refused', 20261007, False, False)):
    t = json.loads((FF6 / folder / 'test_only.json').read_text('utf-8'))
    doc = unpack(FF6 / folder / 'F_endpoint')[0]['document']
    prod, pv = unpack(FF6 / folder / 'F_product')
    rows, w4a, w2a, stat = [], [], [], dict(L0=0, S=0, N6=0, S_noN6=0, N6_noS=0, neither=0, H0=0, Hdel0=0, tied_top1=0, adeWinnerDiffers=0,
                                            delAdeDiffers=0, L0_would=0)
    for i in range(d.n):
        m, raw, y, cv, o = d.window(seed, i, 6, good, 'raw')
        path = [raw['traj'][a, top1(raw['probs'][a])].astype(float) for a in range(len(raw['probs']))]
        stat['tied_top1'] += int(sum(raw['probs'][0] == raw['probs'][0].max()) > 1)
        fde = [dist(p[29], y[29]) for p in path]
        kinds = raw['a_type']
        swaps = [a for a, k in enumerate(kinds) if k == 2]
        dels = [a for a, k in enumerate(kinds) if k == 1]
        H = max([0.] + [fde[0] - fde[a] for a in swaps])
        HdelAll = max([0.] + [fde[0] - fde[a] for a in dels])
        Hdel = HdelAll if len(m.outs) >= 1 else 0.
        stat['L0'] += len(m.outs) == 0
        stat['L0_would'] += len(m.outs) == 0 and HdelAll > 0
        stat['H0'] += H == 0; stat['Hdel0'] += Hdel == 0
        if swaps:
            A = [ade(p, y) for p in path]
            stat['adeWinnerDiffers'] += min(swaps, key=lambda a: A[a]) != min(swaps, key=lambda a: fde[a])
            stat['delAdeDiffers'] += min(dels, key=lambda a: A[a]) != min(dels, key=lambda a: fde[a])
        row = [fde[0], H, Hdel]
        if passed:
            c, q = np.array(t['calibration'][i]), np.array(t['n6'][i])
            S, N = t['acted']['S'][i], t['acted']['N6'][i]
            stat['S'] += S; stat['N6'] += N; stat['S_noN6'] += S and not N; stat['N6_noS'] += N and not S; stat['neither'] += not S and not N
            ce = path[0] - c
            n6 = ce - q if N else ce
            s = path[swaps[t['s_choice'][i]]] - c if S else ce
            row += [dist(ce[29], y[29]) - dist(n6[29], y[29]), dist(n6[29], y[29]) - dist(s[29], y[29])]
            w4a.append(ade(ce, y) - ade(n6, y)); w2a.append(ade(n6, y) - ade(s, y))
        rows.append(row)
    n = len(rows)
    print(folder, 'n', n, stat, 'status', doc['status'], 'windows', doc['windows'], 'columns', doc['columns'])
    if passed:
        print('  corrections give back the sealed ADE W4 and W2: max diff', max(abs(a - b) for a, b in zip(w4a, pv['W4'])),
              max(abs(a - b) for a, b in zip(w2a, pv['W2'])))
        print('  E_FDE - native27.S0_FDE30_mm =', doc['cells']['E_FDE']['point'] - prod['native27']['S0_FDE30_mm'])
    names = ['E_FDE', 'H_FDE', 'Hdel_FDE', 'W4_FDE', 'W2_FDE'][:len(rows[0])]
    assert doc['columns'] == names and set(doc['cells']) == set(names), 'fields'
    worst = 0.
    reps = []
    for r in d.draws[:2000]:
        cols = [0.] * len(names)
        for j in r:
            for k in range(len(names)):
                cols[k] += rows[int(j)][k]
        reps.append([x / n for x in cols])
    means[folder] = (rows, reps, doc)
    for k, name in enumerate(names):
        x = [r[k] for r in rows]
        mu = sum(x) / n
        se = math.sqrt(sum((v - mu) ** 2 for v in x) / (n - 1)) / math.sqrt(n)
        cell = doc['cells'][name]
        rd = max(abs(a[k] - b[k]) for a, b in zip(reps, doc['replicates']))
        print('  %-9s point %14.8f diff %.1e  se %12.8f diff %.1e  support %d  replicates max diff %.1e' % (
            name, mu, cell['point'] - mu, se, cell['se_mm'] - se, cell['support'], rd))
    print('  replicate rows', len(doc['replicates']))

for joint, folders in (('jointA', ('s06', 's07', 's08')), ('jointB', ('s06', 's08'))):
    out = json.loads((FF6 / joint / 'aggregate' / 'MTR_F_ENDPOINT_PRIVATE.json').read_text('utf-8'))
    print(joint, 'status', out['status'], 'passing', out['passing'], 'label', out['label'], 'reason', out['reason'],
          {s: (v['gate'], sorted(v['cells'])) for s, v in out['seeds'].items()})
    for k, name in enumerate(['E_FDE', 'H_FDE', 'Hdel_FDE', 'W4_FDE', 'W2_FDE']):
        pt = sum(sum(r[k] for r in means[f][0]) / d.n for f in folders) / len(folders)
        dr = [sum(means[f][1][b][k] for f in folders) / len(folders) for b in range(2000)]
        lo, hi = quant(dr, .025), quant(dr, .975)
        c = out['pooled'][name]
        print('  %-9s point %14.8f diff %.1e band [%.6f, %.6f] diff %.1e %.1e keys %s' % (
            name, pt, c['point'] - pt, lo, hi, c['ci95'][0] - lo, c['ci95'][1] - hi, sorted(c)))
