"""Area F: check_records42.py:424 with the registered draws. n = 5858 made-up heavy-tailed window values, no label, no ledger."""
import sys
import numpy as np
n = 5858
g = np.random.Generator(np.random.PCG64(20261115))
C = np.zeros((2000, n), np.int16)
for k in range(0, 2000, 100):
    r = g.integers(0, n, size=(100, n))
    for j in range(100): C[k + j] = np.bincount(r[j], minlength=n)
m, s = C.mean(0), C.std(0)
print('one window alone: |mean of its multiplicity - 1| at most %.4f, SD from %.4f to %.4f (allowed .2 and .8 to 1.2)' % (abs(m - 1).max(), s.min(), s.max()))
h = np.random.default_rng(3)
worst = [0., 1., 1.]
F = C.astype(np.float32)
for name, make in (('normal', lambda: h.normal(size=n)), ('lognormal 2', lambda: np.exp(2 * h.normal(size=n))), ('cauchy', lambda: h.standard_cauchy(n)),
                   ('5 windows', lambda: np.where(np.arange(n) < 5, h.exponential(size=n), 0.)[h.permutation(n)]), ('20 windows', lambda: np.where(np.arange(n) < 20, h.standard_cauchy(n), 0.)[h.permutation(n)])):
    X = np.stack([make() for _ in range(400)], 1)
    R = F.astype(np.float64) @ X / n
    p, se = X.mean(0), X.std(0, ddof=1) / np.sqrt(n)
    a, b = abs(R.mean(0) - p) / se, R.std(0) / se
    print('%-12s 400 columns: |mean - point| / se at most %.4f; SD / se from %.4f to %.4f' % (name, a.max(), b.min(), b.max()))
