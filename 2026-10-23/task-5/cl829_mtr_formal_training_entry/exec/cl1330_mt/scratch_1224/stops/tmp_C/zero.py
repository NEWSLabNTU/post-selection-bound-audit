"""Own small check with random numbers only. A replacement whose forecast is bit for bit that of S0 must score exactly 0 in both calculations
(the grid has a threshold 0 and acts only above it), and its realised increment must be exactly 0 in both."""
import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from fit29 import cl259_core as K9, independent as I
rng = np.random.default_rng(11); n = odd = pos = 0
for t in range(1500):
    L = int(rng.integers(1, 100)); m = 31 * L
    base = np.cumsum(rng.normal(.3, .05, (30, 2)), 0) * rng.uniform(.01, 5)
    A = np.repeat(base[None], 32 + m, 0).astype(np.float32).astype(np.float64)
    A[33:] += 50 * (rng.random(len(A) - 33) < .5)[:, None, None]          # others: equal to S0 or far away
    y0 = A[0]; sw = np.zeros(len(A), bool); sw[32:] = True
    pri = rng.normal(0, .5, (12, 30, 2)); res = rng.normal(0, .5, (5, 30, 2))
    s, j = K9.pick_dhat(A, 0, sw, pri)[0]; r = K9.window_realized(A, 0, sw, res)
    for q in range(12):
        g = I.length(y0 - (y0 - pri[q])) - I.length(A[sw] - (y0 - pri[q])); k = int(np.argmax(g))
        n += 1; odd += int(k != j[q] or (g[k] > 0) != (s[q] > 0)); pos += int(s[q] > 0)
        if np.array_equal(A[32 + k], y0): odd += int(s[q] != 0 or g[k] != 0)
    for a in range(5):
        b = I.length(y0 - (y0 - res[a])) - I.length(A[32] - (y0 - res[a])); odd += int(b != 0 or r[a, 0] != 0)
print('numpy', np.__version__, 'cases', n, 'score above 0:', pos, 'different or not exactly 0:', odd)
