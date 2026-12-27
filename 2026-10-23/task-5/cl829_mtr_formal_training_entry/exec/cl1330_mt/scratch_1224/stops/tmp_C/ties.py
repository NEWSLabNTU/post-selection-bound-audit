"""Own small check with random numbers only (no ledger, no label): pure functions of fit29 against the formulas of independent.py.
1 bitwise equal forecasts in a menu; 2 forecasts one float32 step apart; 3 threshold masks when the scores differ in the last digits."""
import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from fit29 import cl259_core as K9, cl240_core as C, independent as I, native, statistics_core as SC, cl155_posthoc as P5
rng = np.random.default_rng(5)
bad = {'dup': 0, 'near': 0}; n = {'dup': 0, 'near': 0}; gap = []
for t in range(400):
    L = int(rng.integers(1, 12)); m = 31 * L
    base = np.cumsum(rng.normal(.3, .05, (30, 2)), 0)
    Y = np.repeat((base + 30)[None], 1 + 31 + m, 0).astype(np.float32)
    Y += rng.normal(0, .3, (len(Y), 1, 2)).astype(np.float32) * (rng.random(len(Y)) < .5)[:, None, None]
    src = rng.integers(0, len(Y), len(Y)); take = rng.random(len(Y)) < .6
    Y[take] = Y[src[take]]                                  # many bitwise equal rows, some equal to S0
    for kind in ('dup', 'near'):
        A = Y.copy()
        if kind == 'near':
            k = rng.integers(0, len(A), len(A) // 2); f = rng.integers(0, 30, len(k)); d = rng.integers(0, 2, len(k))
            A[k, f, d] = np.nextafter(A[k, f, d], np.float32(1e9))
        A = A.astype(np.float64); y0 = A[0]
        sw = np.zeros(len(A), bool); sw[32:] = True
        r = rng.normal(0, .5, (5, 30, 2)); pri = np.concatenate([l * r for l in (.1, .5, 1., 2.)] * 4)
        s, j = K9.pick_dhat(A, 0, sw, pri)[0]
        for q, p in enumerate(pri):
            p2 = p * (1 + 1e-13 * rng.normal(size=p.shape))         # the second fit differs in the last digits
            g = I.length(y0 - (y0 - p2)) - I.length(A[sw] - (y0 - p2))
            n[kind] += 1; bad[kind] += int(np.argmax(g) != j[q]); gap.append(abs(g.max() - s[q]))
print('choice differs', bad, 'of', n, 'largest score difference mm', max(gap))
diff = tot = 0
for N in list(range(20, 60)) + list(range(2500, 2760)):
    s = np.abs(rng.normal(0, 200, N)) * (rng.random(N) > .1)       # some exact zeros
    u = s * (1 + 1e-13 * rng.normal(size=N))
    a = [s > t for _, t in native.Grid.grid_thresholds(s)]
    mid = np.quantile(u, [1 - x for x in (.01, .02, .05, .1, .15, .25, .35, .5, .75)]).tolist()
    b = [u > t for t in [np.inf, *mid, -np.inf, 0.]]
    for x, z in zip(a, b): tot += 1; diff += int(not np.array_equal(x, z))
print('threshold masks differ', diff, 'of', tot)
w = 0.
for t in range(300):
    L = int(rng.integers(32, 90)); D = rng.normal(-50, 1, (31, L)) * 10 ** rng.uniform(-3, 4)
    D[:, rng.random(L) < .3] = D[:, :1]
    out = SC.candidate_alignment(D, D[:, 0], t)                     # raises if its own check fails
    w = max(w, abs(D).max())
print('candidate_alignment passed 300 menus, largest |gain| mm', w)
