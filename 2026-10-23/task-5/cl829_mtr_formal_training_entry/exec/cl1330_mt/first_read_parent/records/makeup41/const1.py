"""const1.py: columns of the made design that are constant in a training set but for rounding: standard deviation above 0 and below 1e-12."""
import sys
from itertools import combinations
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Q / 'rehearsal'))
import makeup41 as M
import numpy as np
from fit29 import main, native, independent, three_r3
d, lib = M.d, main.library()
fold = np.array([independent.fold(k) for k in d.ids])
print('folds', [np.flatnonzero(fold == f).tolist() for f in range(5)])
def look(name, rows):
    X = np.stack([native.reduce_window(lib, 'MTR', m, a, y, cv, o, (8., 15.), i).X for i, (m, a, y, cv, o) in enumerate(rows)])
    L = np.array([len(m.outs) for m, *_ in rows])
    hit = {}
    for s in [(), *[(a,) for a in range(5)], *combinations(range(5), 2)]:
        sd = X[(L > 0) & ~np.isin(fold, s)].std(0)
        c = np.flatnonzero((sd > 0) & (sd < 1e-12)).tolist()
        if c: hit[s] = [lib.features.REP_NAMES[k] for k in c]
    print(name, hit or 'none')
for seed in M.SEEDS:
    look('%d d.window(), 2 large' % seed, [d.window(seed, i, 2, True) for i in range(d.n)])
    look('%d d.window(), 6 large' % seed, [d.window(seed, i, 6, True) for i in range(d.n)])
for kinds in ((), ('menus',), ('top1',), ('flat',), ('six',), ('still',)):
    made = M.Made(kinds)
    look('makeup41 %s' % (kinds,), [(r.m, r.F, r.y, r.cv, r.order) for r in made.rows(M.SEEDS[0])])
