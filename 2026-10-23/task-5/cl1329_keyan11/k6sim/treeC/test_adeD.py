"""Research 11, CL1329. Synthetic only. Byte comparison of tree D's ade_mm against the plain
NumPy formula for every call shape gains() can make, and of the cached Draws.counts against
a fresh bincount. Usage: python -I -B test_adeD.py <tree D root>
"""
import sys
from pathlib import Path
import numpy as np

tree = Path(sys.argv[1]).resolve()
dev = tree / 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
sys.path[:0] = [str(dev), str(dev / 'cl298')]
import cl240_core as C
from womdr import draws

print(sys.version.split()[0], np.__version__, C.__file__)


def plain(Y, y):
    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / 30


rng = np.random.default_rng(1329)
cells = fails = 0
for n in (1, 2, 33, 280, 961, 2884):
    Y = rng.normal(scale=40., size=(n, 30, 2))
    Y[0] = 0.
    if n > 2:
        Y[2] = Y[1]                       # identical paths
        Y[-1] *= 1e6                      # very large
    for m in (1, 2, 5, 8, 20, 64):
        y = rng.normal(scale=40., size=(m, 30, 2))
        y[0] = Y[min(1, n - 1)]            # zero distance on one row
        a, b = C.ade_mm(Y[None], y[:, None]), plain(Y[None], y[:, None])
        ok = a.shape == b.shape == (m, n) and a.dtype == b.dtype and a.tobytes() == b.tobytes()
        cells += a.size
        fails += not ok
        g, h = C.gains(Y, 0, y), b[:, 0:1] - b
        fails += not (g.tobytes() == h.tobytes())
    y1 = rng.normal(scale=40., size=(30, 2))
    a, b = C.ade_mm(Y, y1[None]), plain(Y, y1[None])
    ok = a.shape == b.shape == (n,) and a.tobytes() == b.tobytes()
    cells += a.size
    fails += not ok
    g = C.gains(Y, 0, y1)
    fails += not (g.tobytes() == (b[0] - b).tobytes())
    # not contiguous or another dtype: must fall back and still agree
    a, b = C.ade_mm(Y[::-1], y1[None]), plain(Y[::-1], y1[None])
    fails += not (a.tobytes() == b.tobytes())
    a, b = C.ade_mm(Y.astype(np.float32), y1[None].astype(np.float32)), plain(Y.astype(np.float32), y1[None].astype(np.float32))
    fails += not (a.dtype == b.dtype and a.tobytes() == b.tobytes())
print('ade cells compared', cells, 'failed shapes', fails)

n = 977
M = draws.build_matrix(n)
D1, D2 = draws.Draws(M), draws.Draws(M.copy())
bad = 0
for r0 in (0, 500, 19500):
    rows = M[r0:r0 + 500]
    off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]
    fresh = np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)
    first, again, other = D1.counts(r0, r0 + 500), D1.counts(r0, r0 + 500), D2.counts(r0, r0 + 500)
    bad += not (first.tobytes() == fresh.tobytes() and again is first and other is first)
changed = M.copy()
changed[3, 5] = (changed[3, 5] + 1) % n
c = draws.Draws(changed).counts(0, 500)
rows = changed[0:500]
fresh = np.bincount((rows + (np.arange(500, dtype=np.int64) * n)[:, None]).ravel(), minlength=500 * n).reshape(500, n).astype(np.float64)
bad += not (c.tobytes() == fresh.tobytes())
bad += not (draws.Draws(M).counts(0, 500).tobytes() != c.tobytes())
x = rng.normal(size=n)
x[::7] = np.nan
s1 = draws.mean_draws(D1, x, len(M))
draws._COUNTS.clear()
s2 = draws.mean_draws(draws.Draws(M), x, len(M))
bad += not all(u.tobytes() == v.tobytes() for u, v in zip(s1, s2))
print('count cache checks failed', bad)

sys.path.insert(0, str(tree))
from k6r3 import refit19


def cost(delta):
    return 1000 * np.linalg.norm(delta, axis=-1).sum(-1) / 30


menu = 0
for n in (1, 7, 31, 128, 129, 620, 1953):
    take = rng.normal(scale=40., size=(n, 30, 2))
    target = rng.normal(scale=40., size=(8, 30, 2))
    target[3] = take[0]
    a, b = refit19._menu_cost(take, target, cost), cost(take[None] - target[:, None])
    menu += not (a.shape == b.shape == (8, n) and a.dtype == b.dtype and a.tobytes() == b.tobytes())
    a, b = refit19._menu_cost(take[::-1], target, cost), cost(take[::-1][None] - target[:, None])
    menu += not (a.tobytes() == b.tobytes())
print('refit menu cost shapes failed', menu)
fails += menu
print('RESULT', 'PASS' if fails == 0 and bad == 0 else 'FAIL')
sys.exit(0 if fails == 0 and bad == 0 else 1)
