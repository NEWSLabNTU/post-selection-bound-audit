"""CL1148: the table computed again from the per-record files by another route (own frame change, sorting, cuts and medians; imports nothing from build_table). Usage: python -B recompute_table.py <model> <seed> <folder of the table> <root> [root ...]
Prints PASS/FAIL only."""
import math, sys
from pathlib import Path

import numpy as np

import ctrain_lib as L

model, seed, folder, roots = sys.argv[1], int(sys.argv[2]), L.data_path(sys.argv[3]), sys.argv[4:]; roots = __import__('ego_arrays').all_roots() if roots == ['all'] else roots
v, err = [], []
for r in roots:
    a = np.load(L.OUT / 'common' / f'{r}.npz'); b = np.load(L.OUT / 'pred' / model / str(seed) / f'{r}.npz')
    where = {(str(s), int(i)): k for k, (s, i) in enumerate(zip(b['scene'], b['sdc']))}; xy, sc = b['xy60'], b['scores']; pose, y, v0 = a['pose'], a['y'], a['v0']; hv, fv = a['hist_valid'], a['future_valid']
    for k, key in enumerate(zip(map(str, a['scene']), map(int, a['sdc']))):
        if not (hv[k, 19] and hv[k, 20] and fv[k, :30].all()) or v0[k] < 0.5: continue
        j = where[key]; s = sc[j].tolist(); m = s.index(max(s)); cs, sn = math.cos(pose[k, 2]), math.sin(pose[k, 2]); rows = []
        for t in range(30):
            dx, dy = float(xy[j, m, t, 0]) - float(pose[k, 0]), float(xy[j, m, t, 1]) - float(pose[k, 1]); rows.append((dx * cs + dy * sn - float(y[k, t, 0]), -dx * sn + dy * cs - float(y[k, t, 1])))
        v.append(float(v0[k])); err.append(rows)
srt = sorted(v); n = len(srt); cuts = []
for q in range(1, 10):                     # numpy's linear quantile: virtual index (n-1)*q, interpolation from the nearer end
    at = (n - 1) * (q / 10); lo = int(math.floor(at)); t = at - lo; x0, x1 = srt[lo], srt[min(lo + 1, n - 1)]; cuts.append(x0 + (x1 - x0) * t if t < 0.5 else x1 - (x1 - x0) * (1 - t))
layers = [[] for _ in range(10)]
for x, rows in zip(v, err): layers[sum(x >= c for c in cuts)].append(rows)
val = np.empty((10, 30, 2))
for k, rows in enumerate(layers):
    for t in range(30):
        for c in range(2):
            s = sorted(r[t][c] for r in rows); h = len(s) // 2; val[k, t, c] = s[h] if len(s) % 2 else (s[h - 1] + s[h]) / 2
z = np.load(folder / f'C_TRAIN_{model}_{seed}.npz'); same = (z['cuts'].tobytes() == np.asarray(cuts).tobytes(), z['values'].tobytes() == val.tobytes())
print('RECOMPUTE', model, seed, 'cuts', 'PASS' if same[0] else 'FAIL', 'values', 'PASS' if same[1] else 'FAIL', 'records', n); sys.exit(0 if all(same) else 1)
