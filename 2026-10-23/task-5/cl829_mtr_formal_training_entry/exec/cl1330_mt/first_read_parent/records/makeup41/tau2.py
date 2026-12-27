"""tau2.py: where the two N6 thresholds of seed 07 part. Training speeds of every exclusion set: do the two decile computations (cl243_core.DECILES
and independent.fit_view's i/10) give the same bands, on the made speeds and on random ones?"""
import sys
from itertools import combinations
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Q / 'rehearsal'))
import makeup41 as M
import numpy as np
from fit29 import cl243_core as K, independent
d = M.d
v = np.array([float(np.hypot(*f.arrays['s0_obj_trajs'][0, 20, 35:37].astype(float))) for f in M.Made().fixed])
repl = np.array([bool(f.outs) for f in M.Made().fixed])
fold = np.array([independent.fold(k) for k in d.ids])
ten = [i / 10 for i in range(1, 10)]
print('DECILES equal i/10:', [float(a) == b for a, b in zip(np.asarray(K.DECILES), ten)])
def sets(fold):
    return [(), *[(a,) for a in range(5)], *combinations(range(5), 2)]
def count(v, repl, fold):
    out = []
    for s in sets(fold):
        keep = repl & ~np.isin(fold, s)
        a, b = np.quantile(v[keep], K.DECILES), np.quantile(v[keep], ten)
        x, y = np.searchsorted(a, v, side='right'), np.searchsorted(b, v, side='right')
        if (x != y).any(): out.append((s, int(keep.sum()), np.flatnonzero(x != y).tolist(), [float(p - q) for p, q in zip(a, b) if p != q]))
    return out
print('made speeds, exclusion sets whose bands differ:', count(v, repl, fold) or 'none')
rng = np.random.default_rng(1)
bad = 0
for t in range(300):
    n = int(rng.integers(5000, 5900))
    w = rng.uniform(0, 30, n).astype(np.float32).astype(float)
    bad += bool(count(w, rng.random(n) < .55, rng.integers(0, 5, n)))
print('random sets of real size with a differing band: %d of 300' % bad)
