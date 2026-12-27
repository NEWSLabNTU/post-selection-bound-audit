"""Finding 6. Made-up histories and differences only: which pair the constant velocity takes, and what the gate says on both sides of zero;
its two ends against independent.cv_gate (in the code, called by nobody) and against a loop over the draws."""
import math
import sys
from pathlib import Path

import numpy as np

CODE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
sys.path.insert(0, str(CODE))
import ledger41
from fit29 import independent, items18_k31

r = np.random.default_rng(6)
bad = []


def ok(name, x):
    print('ok  ' if x else 'FAIL', name)
    bad.append(not x)


# ------------------------------------------------------------------------------------------------ the pair
def by_hand(xy, seen):
    pairs = [(j - 1, j) for j in range(1, 21) if seen[j - 1] and seen[j]]
    if not pairs:
        return None
    i, j = pairs[-1]
    return np.array([xy[20] + 10 * (xy[j] - xy[i]) * .1 * t for t in range(1, 31)])


same, none, gap, finite = True, 0, 0, True
for k in range(4000):
    xy = np.cumsum(r.normal(size=(21, 2)), 0)
    seen = r.random(21) < (.15, .5, .9)[k % 3]
    seen[20] = True
    if k % 5 == 0:
        seen[19] = False
    a, b = ledger41.latest_pair(xy, seen), by_hand(xy, seen)
    none += a is None
    gap += a is not None and not seen[19]
    same &= (a is None) == (b is None) and (a is None or np.abs(a - b).max() < 1e-9)
    finite &= a is None or a.shape == (30, 2) and np.isfinite(a).all()
ok('4000 histories with gaps: the pair of the rule, %d without a pair give None, %d with frame 19 missing' % (none, gap), same and finite)


# ------------------------------------------------------------------------------------------------ the gate
def through(d, M):
    """The table of the program, its gate; the ends by independent.cv_gate and by a loop."""
    E = 1000 + r.random(len(d))
    rows = [dict(E=float(e), H=1., Hcomb=1., Hdel=1., W=1., model_minus_CV=None if x is None else float(x)) for e, x in zip(E, d)]
    t = items18_k31.cl197_bootstrap(rows, M)
    g = items18_k31.usability_gate(t)
    x = np.array([np.nan if v is None else v for v in d])
    loop = [x[m][np.isfinite(x[m])].mean() for m in M]
    return g, independent.cv_gate(d, M), np.quantile(loop, [.025, .975])


n = 800
M = np.random.default_rng(1).integers(0, n, size=(2000, n))
base = r.normal(size=n) * 300 - 5
g, _, _ = through(list(base), M)
far = 0.
print('     the upper end of made-up differences is moved to a place, then the gate is asked')
for goal in (-1e3, -1., -1e-6, -1e-9, 1e-9, 1e-6, 1., 1e3):
    for lost in (0, 40):
        d = list(base)
        for j in r.choice(n, lost, replace=False):
            d[j] = None
        first, _, _ = through(d, M)
        e = [None if x is None else x - first['high'] + goal for x in d]
        g, two, loop = through(e, M)
        far = max(far, abs(g['high'] - two[2][2]), abs(g['low'] - two[2][1]), abs(g['high'] - loop[1]), abs(g['low'] - loop[0]))
        right = g['pass'] is (g['high'] < 0) and two[1] is g['pass'] and g['n'] == n - lost and (g['pass'] is (goal < 0) or abs(goal) < 1e-8)
        ok('upper end to %-7g with %2d windows without a constant velocity: %.3g -> %s' % (goal, lost, g['high'], 'pass' if g['pass'] else 'fail'), right)
print('     ends: program, the uncalled function and the loop at most %.1e mm apart' % far)
ok('ends agree to 1e-9 mm', far < 1e-9)
for name, d, want in (('constant velocity as good as the model everywhere, all differences exactly 0', [0.] * n, False),
                      ('no window has a constant velocity', [None] * n, False),
                      ('one window has one', [None] * (n - 1) + [-5.], True),
                      ('constant velocity hits the truth, the model does not', list(np.abs(base) + 1), False),
                      ('the model hits, constant velocity 100 m off', list(-1e5 - np.abs(base)), True)):
    try:
        E = [dict(E=1., H=1., Hcomb=1., Hdel=1., W=1., model_minus_CV=x) for x in d]
        g = items18_k31.usability_gate(items18_k31.cl197_bootstrap(E, M))
        ok('%s: %s, no exception' % (name, g), g['pass'] is want)
    except Exception as e:
        ok('%s: %s' % (name, type(e).__name__), False)
print('failed=%d' % sum(bad))
