"""Reviewer's own item 12b: arm F, arm C and C minus F, from the generator, against F_profile and C_profile of a seed."""
import json, math, sys
from pathlib import Path
HERE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
FF6 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
sys.path.insert(0, str(HERE))
import made35 as d
import numpy as np


def doc_of(folder, arm):
    line = (FF6 / folder / arm).read_bytes().partition(b'\n')[0]
    return json.loads(line)


def three(raw, y):
    p, q = raw['probs'][0], raw['traj'][0].astype(float)
    best = max(range(64), key=lambda k: (p[k], -k))
    a, b = [], []
    for t in (9, 19, 29):
        a.append(math.fsum(float(p[k]) * float(q[k, t, 0]) for k in range(64)) - float(y[t, 0]))
        b.append(float(q[best, t, 0]) - float(y[t, 0]))
    return [a, b]


def cv(m, y):
    xy, seen = m.history['s0_obj_trajs'][0, :, :2], m.history['s0_obj_trajs_mask'][0]
    v = [k for k in range(21) if seen[k]]
    if len(v) < 2:
        return [math.nan] * 3
    a, b = v[-2:]
    speed = (xy[b, 0] - xy[a, 0]) / (.1 * (b - a))
    return [xy[b, 0] + speed * (.1 * (20 - b) + .1 * (t + 1)) - y[t, 0] for t in (9, 19, 29)]


def tiers(m):
    h, seen = m.history['s0_obj_trajs'][0], m.history['s0_obj_trajs_mask'][0]
    v = h[-1, 35]
    s = 0 if v < .5 else 1 if v < 5 else 2
    if not all(seen[10:21]):
        return s, -1
    a = 2 * np.polyfit(.1 * (np.arange(10, 21) - 20), h[10:21, 0], 2)[0]
    return s, 0 if a < -.5 else 2 if a > .5 else 1


for folder, seed in (('s06', 20261006), ('s07', 20261007), ('s08', 20261008)):
    F, C, T = [], [], []
    for i in range(d.n):
        m, raw, y, _, _ = d.window(seed, i, 6, True, 'raw')
        c = cv(m, y)
        F.append(three(raw, y) + [c]); C.append(three(d.certificate(seed, i, raw), y) + [c]); T.append(tiers(m))
    F, C = np.array(F), np.array(C)
    CELLS = [('all', None, None)] + [('p%d' % i, i, None) for i in range(3)] + [('p%da%d' % (i, k), i, k) for i in range(3) for k in range(3)]
    counts = np.stack([np.bincount(r, minlength=d.n) for r in d.draws]).astype(float)

    def compare(E, cells, labels):
        worst, seen, small, none = 0., set(), 0, 0
        for a, lab in enumerate(labels):
            for j, t in enumerate((10, 20, 30)):
                for cn, si, ai in CELLS:
                    name = '%s_%d_%s' % (lab, t, cn)
                    seen.add(name)
                    on = [i for i in range(d.n) if (si is None or T[i][0] == si) and (ai is None or T[i][1] == ai) and math.isfinite(E[i, a, j])]
                    got = cells[name]
                    assert got['n'] == len(on), (name, got['n'], len(on))
                    if len(on) <= 4:
                        assert set(got) == {'n'}, name
                        small += 1
                        continue
                    x = E[on, a, j]
                    w = counts[:, on]
                    den = w.sum(1)
                    bad = int((den == 0).sum())
                    assert got['undefined'] == bad, (name, got['undefined'], bad)
                    diffs = [got['mean_m'] - math.fsum(x) / len(x), got['median_m'] - sorted(x)[len(x) // 2] if len(x) % 2 else
                             got['median_m'] - (sorted(x)[len(x) // 2 - 1] + sorted(x)[len(x) // 2]) / 2]
                    if bad:
                        assert got['A95'] is None, name
                        none += 1
                    else:
                        b = np.sort(w @ x / den)
                        for g, q in zip(got['A95'], (.025, .975)):
                            v = q * (len(b) - 1); lo = int(v)
                            diffs.append(g - (b[lo] + (v - lo) * (b[lo + 1] - b[lo])))
                    worst = max(worst, max(map(abs, diffs)))
        assert set(cells) == seen, 'cell names'
        return 'cells %d, %d held back, %d without band, largest difference %.1e m' % (len(seen), small, none, worst)
    f, c = doc_of(folder, 'F_profile')['document'], doc_of(folder, 'C_profile')['document']
    print(folder, 'tiers', sorted(set(T)), 'F', f['status'], 'C', c['status'], 'missing a0', f['a0_missing'], c['a0_missing'], 'CV', f['CV_missing'], c['CV_missing'])
    print('  F        ', compare(F, f['cells'], ('mean64', 'top1', 'CV')))
    print('  C        ', compare(C, c['cells'], ('mean64', 'top1', 'CV')))
    print('  C minus F', compare(C[:, :2] - F[:, :2], c['C_minus_F'], ('mean64', 'top1')))
    print('  C against F cells (must differ): largest', max(abs(C[:, :2] - F[:, :2]).ravel()), '| CV equal in both documents',
          all(f['cells'][k] == c['cells'][k] for k in f['cells'] if k.startswith('CV')))
    print('  window 8 and 9 CV against the gate rule', [np.round(np.array(cv(d.window(seed, i, 6, True, 'raw')[0], np.zeros((30, 2)))), 3).tolist() for i in (8, 9)],
          [None if g is None else np.round(g[[9, 19, 29], 0], 3).tolist() for g in (d.window(seed, i, 6, True, 'raw')[3] for i in (8, 9))])
