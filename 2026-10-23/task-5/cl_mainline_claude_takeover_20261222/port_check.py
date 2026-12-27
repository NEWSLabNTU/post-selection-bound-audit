"""Synthetic windows only. Fits and scores the same generated windows with one code tree and prints a digest of every arm.
usage: python -B port_check.py <copy of a code tree> <windows> <seed> [shift]   shift moves one target coordinate by 1e-9 m"""
import os, sys, time, json, hashlib
for v in ('MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ[v] = '1'
tree, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
import numpy as np
base = tree + '/cl436_womd_reader_implementation/k31_cl1027/cl1084_g'
sys.path[:0] = [base + '/candidate', base]
import reader_r2 as r
from womdr import common
r.dependencies(); r.cl298_core.RSS_LIMIT_GB = 32.0
g = np.random.default_rng(seed); K = 31; t = np.arange(1, 31) / 10.
rows, acts, tg, sp, X = [], [], [], [], []
for i in range(n):
    L = 0 if g.random() < .42 else int(g.integers(1, 40))
    ident = 'synthetic%05d' % i; v = float(g.gamma(2., 4.))
    s0 = np.c_[v * t, .2 * g.normal() * t**2]; m = 1 + K + K * L
    Y = s0[None] + np.cumsum(g.normal(0, .01, (m, 30, 2)), axis=1); Y[0] = s0
    y = s0 + np.c_[(.3 * g.normal() + .02 * v) * t**1.2 / 2, .1 * g.normal() * t]
    x = np.r_[g.normal(size=18), (K + L) / 100, L / 100, v, s0[[9, 19, 29]].ravel(), g.random(2)]
    rows.append(dict(fold=common.fold_of(ident), outside=list(range(L)), id=ident, index=i))
    acts.append(dict(Y=Y, kind=np.array([0] + [1] * K + [2] * (K * L)), M6=np.stack([s0] * 6) + g.normal(0, .3, (6, 1, 2)), k0=0, row_offset=0))
    tg.append(y); sp.append(v); X.append(x)
if len(sys.argv) > 4: tg[7] = tg[7].copy(); tg[7][3, 0] += 1e-9
t0 = time.perf_counter(); z = r.fit(rows, acts, tg, sp, np.stack(X), None); dt = time.perf_counter() - t0
h = hashlib.sha256()
for d in (z.totals, z.acted):
    for k in sorted(d): h.update(k.encode() + np.asarray(d[k]).tobytes())
h.update(np.asarray(z.s_choice).tobytes() + repr(z.per_fold).encode())
print(json.dumps(dict(windows=n, eligible=sum(bool(x['outside']) for x in rows), seed=seed, shifted=len(sys.argv) > 4, compiled=hasattr(r.C, '_ADE28'), seconds=round(dt, 2), arms=len(z.totals), acted_S=int(z.acted['S|F0'].sum()), numpy=np.__version__, digest=h.hexdigest())))
