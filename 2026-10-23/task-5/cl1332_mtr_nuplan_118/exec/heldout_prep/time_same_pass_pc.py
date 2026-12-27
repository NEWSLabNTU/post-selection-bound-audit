"""PC timing, one process, constructed numbers at the held-out sizes: what the same-pass extra readings would add to the label join.
Sizes: 4,817 windows of which 4,081 hold replacements, 4,975,485 actions per seed, three seeds, 20 donor draws."""
import time
from math import fsum
import numpy as np
rng = np.random.default_rng(1)
WIN, POOL, ACT, SEEDS, DRAWS = 4817, 4081, 4975485, 3, 20
R = round((ACT - 32 * POOL - (WIN - POOL) * 20) / POOL)           # replacements per window that holds any
y = np.cumsum(rng.normal(size=(30, 2)), 0)
top = np.cumsum(rng.normal(size=(R + 32, 30, 2)), 1)
corr, field = rng.normal(size=(30, 2)), rng.normal(size=(DRAWS, 30, 2))


def ade(t, target):
    return np.linalg.norm(t - target, axis=-1).mean(-1) * 1000


def clock(f, n=5):
    f()
    a = time.perf_counter()
    for _ in range(n):
        f()
    return (time.perf_counter() - a) / n


def donor():                                                      # 20 pseudo targets: best replacement, its key, with and without staying
    c = top - corr
    for u in field:
        g = ade(c[0], c[0] - u) - ade(c[1:R + 1], c[0] - u)
        j = int(g.argmax())
        max(0., g[j]), g[j], j


def transfer():                                                   # one ordered pair of seeds: fixed winners of both seeds, two crossed errors
    for a in (3, 7):
        ade(top[a] - top[0] + top[1], y)


def fde():
    1000 * np.linalg.norm(top[:, 29] - y[29], axis=-1)


def arms():                                                       # six arms, three more metrics over 64 queries
    q = np.zeros((64, 30, 2))
    for _ in range(6):
        per = [1000 * fsum(r) / 30 for r in np.linalg.norm(q - y, axis=2).tolist()]
        min(per[:6]), fsum(per)


rows = [('per-action 3 s endpoint error', clock(fde) * WIN * SEEDS), ('donor redraw at the calibrated start, forced swap and winner keys', clock(donor) * POOL * SEEDS),
        ('same at the native start, winner keys', clock(donor) * POOL * SEEDS), ('six arms in the other metrics', clock(arms) * WIN * SEEDS), ('two crossed errors, six ordered pairs', clock(transfer) * WIN * 6)]
for name, s in rows:
    print('%s: %.1f min' % (name, s / 60))
print('replacements per window %d; one ledger set, one process: %.1f min; both packings %.1f min' % (R, sum(s for _, s in rows) / 60, 2 * sum(s for _, s in rows) / 60))
