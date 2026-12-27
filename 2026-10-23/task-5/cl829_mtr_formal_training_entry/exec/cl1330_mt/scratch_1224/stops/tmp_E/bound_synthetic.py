"""Synthetic numbers only: no ledger, no label, no part of the program is started. Two questions for area E.
1. how close can rounding come to the tolerance of the remainder bound (projection39.py:142-149); the two packaged cores are imported,
   window() and the lines of the check are copied here
2. are the two ways of forming the S0 error (three_r3.py:38 and native.losses) the same to the last bit"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_s_donor/code/projection_sign')
sys.path[:0] = [str(V / 'frozen'), str(V / 'cl298')]
import numpy as np
import cl485_core as K
rng = np.random.Generator(np.random.PCG64(20261225))
eps = np.finfo(np.float64).eps
worst = {}
second = 0
seen = 0


def check(name, q, y, keep):
    global second, seen
    r = np.arange(len(q))
    ade = K.ref.C.ade_mm(q, y)
    kept = np.take_along_axis(ade, keep, axis=1)
    best = np.where(kept == kept.min(1)[:, None], keep, q.shape[1]).min(1)
    for k in (best, np.zeros(len(q), int)):
        x = q[r, k]
        d, delta, e = (ade[0, k[0]] - ade[r, k])[1:], (x - x[0])[1:], x[0] - y
        g = K.ref.project(delta, K.ref.unit(e))
        b = K.remainder(e, delta)
        violation = np.maximum(g - b - d, d - g)
        scale = 1000. * (np.linalg.norm(e, axis=-1).mean() + np.linalg.norm(delta, axis=-1).mean(axis=1))
        tol = 128 * eps * np.maximum(1., scale)
        worst[name] = max(worst.get(name, -np.inf), float((violation / tol).max()))
        assert np.isfinite(b).all()
        second += int(np.any((d > 1) & (g <= 0)))
        seen += len(d)


def ids(n, m):
    return np.stack([rng.permutation(m)[:6] for _ in range(n)])


for t in range(6000):
    n, m = 33, 8
    base = np.cumsum(rng.normal(0, rng.choice([.01, .3, 3.]), (30, 2)), 0) + rng.normal(0, rng.choice([0., 100., 5000.]), 2)
    y = base.copy() if t % 7 == 0 else base + rng.normal(0, rng.choice([1e-9, 1e-5, 1e-2, 1., 30.]), (30, 2))
    kind = t % 5
    if kind == 0:                                       # small differences between the inputs
        q = base + rng.normal(0, 10. ** rng.integers(-12, 1), (n, m, 30, 2))
        name = 'close inputs'
    elif kind == 1:                                     # the shift lies along the error, forwards and back: the bound is tight
        e = base - y
        q = base + e * rng.normal(0, 10. ** rng.integers(-9, 2), (n, m, 1, 1))
        name = 'shift along the error'
    elif kind == 2:                                     # single precision, as the ledgers store them
        q = (base + rng.normal(0, 10. ** rng.integers(-4, 2), (n, m, 30, 2))).astype(np.float32).astype(np.float64)
        name = 'float32 forecasts'
    elif kind == 3:                                     # identical inputs and identical paths
        q = np.repeat((base + rng.normal(0, 1., (1, m, 30, 2))), n, 0)
        q[:, 1::2] = q[:, ::2]
        name = 'duplicates'
    else:                                               # y on one path of S0 in some frames: zero error there
        q = base + rng.normal(0, 1., (n, m, 30, 2))
        y = q[0, 0].copy()
        y[::3] += rng.normal(0, 1., (10, 2))
        name = 'zero error in most frames'
    check(name, q, y, ids(n, m))
print('actions checked', seen)
for k, v in worst.items():
    print('%-28s largest excess over the bound as a share of the tolerance %.4f' % (k, v))
print('windows where the 1 mm check alone would fire', second)
odd = 0
for t in range(400):
    a = rng.normal(0, 30, (int(rng.integers(1, 200)), 64, 30, 2))
    y = rng.normal(0, 30, (30, 2))
    k = int(rng.integers(64))
    one = float(1000 * np.linalg.norm(np.asarray(a[0, k, :30, :2], np.float64) - y, axis=1).mean())
    two = 1000 * np.linalg.norm(a - y, axis=-1).mean(axis=-1)
    odd += one != float(two[0, k])
print('S0 error, two ways, not the same bit for bit:', odd, 'of 400; numpy', np.__version__)
