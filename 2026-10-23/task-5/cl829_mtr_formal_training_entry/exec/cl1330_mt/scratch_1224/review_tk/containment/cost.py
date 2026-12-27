"""Time and extra memory of kept43.gains and kept43.picks on made-up menus of the size of the real ledger, per action; no data is read."""
import os
import sys
import time
import tracemalloc
from pathlib import Path
from types import SimpleNamespace as NS

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[2] / 'first_read_two_kept/code')]
import numpy as np
import kept43
from fit29 import cl240_core as C

rng = np.random.Generator(np.random.PCG64(1))
n, reps = 120, 511
truth = rng.normal(size=(n, 30, 2)).cumsum(1)
E, acts, pairs, cell = np.zeros((n, 30, 2)), {}, [], np.zeros(n)
for i in range(n):
    m = reps if i else 31 * 33
    Y = truth[i] + rng.normal(size=(32 + m, 30, 2)).astype(np.float32).astype(float) * .3
    acts[i] = dict(Y=Y, kind=np.r_[0, np.ones(31, int), np.full(m, 2)])
    E[i] = Y[0] - truth[i]
    pairs.append(tuple(int(x) for x in rng.integers(0, n, 20)))
size = 1000 * np.linalg.norm(E, axis=-1).mean(1)
for i in range(n):
    d = C.gains(acts[i]['Y'], 0, acts[i]['Y'][0] - C.scaled_donor_fields(E[np.array(pairs[i])], size[i]))
    cell[i] = np.mean(C.window_hw(d, acts[i]['kind'], 1)[0])
z = NS(fit=NS(calibration=np.zeros((n, 30, 2))), placebo=({('swap', 'donor'): cell}, pairs), fixed_menu=[('w%d' % i,) for i in range(n)])
out = NS(receipts=dict(F='a' * 64), index='b' * 64, product=NS(gate={'pass': True, 'n': n, 'point': -1., 'low': -1., 'high': -1.}))
total = sum(len(a['Y']) for a in acts.values())
for k, f in kept43.BUILD.items():
    t = time.time()
    h, v = f(out, z, dict(E=E, acts=acts))
    s = time.time() - t
    tracemalloc.start()
    f(out, z, dict(E=E, acts=acts))
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    print(k, 'actions', total, 'seconds %.2f' % s, '-> %.0f s for 3150786 actions' % (s / total * 3150786), 'temporary memory %.0f MB' % (peak / 2 ** 20), h.get('item_12a'))
print('held menus: %.2f GB for 3150786 actions' % (3150786 * 480 / 1e9), '| F_gain at most %.0f MB, F_pick %.1f MB' % (3150786 * 8 / 1e6, 5858 * 21 * 8 / 1e6))
