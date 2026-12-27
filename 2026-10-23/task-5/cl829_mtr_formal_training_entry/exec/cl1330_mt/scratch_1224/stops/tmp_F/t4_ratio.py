"""Area F: check_records42.py:325 (mean of the 1000 replicates against the point, one SD) searched over few and heavy windows. The bootstrap stream of S7
(cl485_core.py:192), n = 5858; hits and denominators made up."""
import numpy as np
n = 5858
g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261122, 35, 7])))
C = np.stack([np.bincount(g.integers(0, n, size=n, dtype=np.int64), minlength=n) for _ in range(1000)]).astype(float)
h = np.random.default_rng(5)
worst, over, tried, skipped = (0., None), 0, 0, 0
for t in range(200000):
    k = int(h.integers(5, 13))
    at = h.choice(n, k, replace=False)
    den = np.ceil(np.exp(h.uniform(0, 4) * h.normal(size=k)) * h.choice([1, 3])).clip(1, 32 * 31)
    hit = np.where(h.random(k) < h.random(), den, 0) if t % 2 else np.floor(den * h.random(k))
    A, B = C[:, at] @ hit, C[:, at] @ den
    if (B == 0).any(): skipped += 1; continue
    r = A / B; p = hit.sum() / den.sum(); tried += 1
    d, s = abs(r.mean() - p), r.std()
    over += d > s + 1e-12
    if s > 0 and d / s > worst[0]: worst = d / s, (k, sorted(den.tolist(), reverse=True)[:4])
print('tried', tried, 'with an undefined draw (check left out)', skipped, 'refused', over, 'largest |mean - point| / SD', worst)
