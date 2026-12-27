"""Random numbers of the full size (5,858 windows): time and memory of what is new, without score_ext. No study data."""
import time
import tracemalloc

from setup_test import *
import decision41
from fit29 import cl244_core, cl248_core

n, rng = 5858, np.random.default_rng(1)
v = np.abs(rng.normal(8, 5, n))
fold = rng.integers(0, 5, n)
dev = d.NS(n=n, v0=v, fold=fold, repl=rng.random(n) > .05)
X, E = rng.normal(size=(n, 36)), np.cumsum(rng.normal(size=(n, 30, 2)), axis=1) * .05
alphas = (.1, 10., 1e3, 1e5, 1e7)
BASEB = {al: {a: rng.normal(size=(n, 30, 2)) for a in range(5)} for al in alphas[:2]}
r_idx = np.flatnonzero(dev.repl)
pos = np.full(n, -1)
pos[r_idx] = np.arange(len(r_idx))
cache, n6 = {a: dict(ip=rng.normal(size=len(r_idx)), has=np.ones(len(r_idx), bool)) for a in range(5)}, {}
for a in range(5):
    te = np.flatnonzero((fold == a) & dev.repl)
    n6[a] = dict(ch=dict(alpha=.1, p=.5, tau=.3), te=te, pte=pos[te], sc=np.abs(cache[a]['ip'][pos[te]]))
fit = d.NS(per_fold={'N6|F0': [dict(outer_fold=a, chosen=n6[a]['ch']) for a in range(5)], 'S|F0': [dict(outer_fold=a, chosen=dict(alpha=10., lam=1.)) for a in range(5)]})
tracemalloc.start()
t = time.time()
box = decision41.take(dict(n6=n6, BASEB=BASEB, fields=lambda arm, a, al: cache[a]), fit, dev, X, E)
t = time.time() - t
now, peak = tracemalloc.get_traced_memory()
print('take with second(): %.1f s, peak %.1f MB above what was there, %.2f MB stay' % (t, peak / 2 ** 20, now / 2 ** 20))
print('one BASEB %.1f MB for 25 fields; one fcache entry of N1/N3/N4/N6 %.1f MB' % (25 * n * 480 / 2 ** 20, len(r_idx) * 480 / 2 ** 20))
print('record: %.2f MB' % (8 * n * 8 / 2 ** 20))
