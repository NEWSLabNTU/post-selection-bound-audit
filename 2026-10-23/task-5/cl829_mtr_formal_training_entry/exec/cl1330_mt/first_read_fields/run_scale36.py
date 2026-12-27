"""Time and memory of the two analyses at the size of the real set: 5,858 windows, 31 deletions each (the most there
can be), 20 donors, 20,000 draws. Random displacements, no trajectories, no files. Usage: run_scale36.py"""
import ctypes
import sys
import time
from types import SimpleNamespace as NS

import made35 as d
import numpy as np
import projection33
import profile33
import endpoint36

n, m = 5858, 31
K = projection33.ready()
rng = np.random.default_rng(1)
held, bias = projection33.Held(K), profile33.Held(None)
ids = ['w%05d' % i for i in range(n)]
t = time.time()
for i in range(n):
    s = np.arange(1, 31)[None, :, None] / 30
    fields = {}
    for k in ('top1', 'min6'):
        e = rng.normal(size=(30, 2))
        delta = .1 * rng.normal(size=(m, 1, 2)) * s
        gain = 1000 * (np.linalg.norm(e, axis=-1) - np.linalg.norm(e + delta, axis=-1)).mean(1)
        fields[k] = NS(d=gain, delta=delta, switched=rng.random(m) < .2, error=e)
    held.rows.append(NS(id=ids[i], outside=2, fields=fields, entered=rng.random(m) < .1, left=rng.random(m) < .1,
                        top_outside=rng.random(m + 1) < .05))
    bias.rows.append((i % 3, i % 4 - 1, rng.normal(size=(3, 3))))
size = sum(f.delta.nbytes + f.error.nbytes + f.d.nbytes for r in held.rows for f in r.fields.values())
print('made in %.0f s; held arrays %.0f MB' % (time.time() - t, size / 1e6), flush=True)
pairs = [tuple(rng.integers(0, n, 20)) for _ in range(n)]
t = time.time()
x = projection33.seed(K, 20261006, ids, held, pairs, projection33.C.donor_sequence_sha256(ids, pairs))
print('projection %s %s in %.0f s' % (x['status'], x['failure'], time.time() - t), flush=True)
draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n))
t = time.time()
y = profile33.seed(20261006, n, bias, draws)
print('item 12b, arm F %s %s in %.0f s' % (y['status'], y['failure'], time.time() - t), flush=True)
other = profile33.Held(None)
other.rows = [(a, b, np.vstack([e[:2] + .002 * rng.normal(size=(2, 3)), e[2]])) for a, b, e in bias.rows]
t = time.time()
y = profile33.seed(20261006, n, other, draws, 'C', bias.rows)
print('item 12b, arm C and C minus F %s %s in %.0f s' % (y['status'], y['failure'], time.time() - t))
m, raw, w, cv, _ = d.window(d.SEEDS[0], 0, 6, True)
from fit29 import native
a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
p, q, u = projection33.Held(K), profile33.Held(profile33.window), profile33.Held(endpoint36.window)
t = time.time()
for _ in range(50):
    p.add(m, a, w)
    q.add(a, w, m.history, 1.)
    u.add(m, a, w)
print('in the stream: %.2f ms per window, %.0f s for %d windows' % (20 * (time.time() - t), 117.16 * (time.time() - t), n))
ends = profile33.Held(None)
ends.rows = [((1000., 10., 5.), rng.normal(size=2), rng.normal(size=(62, 2))) for _ in range(n)]
fit = NS(calibration=.01 * rng.normal(size=(n, 30, 2)), n6_fixed=.01 * rng.normal(size=(n, 30, 2)), s_choice=np.arange(n) % 62,
         acted={'S|F0': np.ones(n, bool), 'N6|F0': np.ones(n, bool)})
t = time.time()
z = endpoint36.seed(20261006, n, ends, draws, fit)
print('endpoint aggregates %s %s in %.1f s' % (z['status'], z['failure'], time.time() - t))
# The acceptance program walks both journals of a seed. 2,000 windows of 440 inputs here; the time grows in proportion.
import check_records36
from staged_r7 import wire
one = np.zeros((440, 6)).tobytes() + np.zeros((31, 2)).tobytes()
row = wire(dict(sid='w', ix=0, slots=[1] * 32, outs=[1] * 12, rows=440, order_rows=31, cv_mm=1., selected=None, fixed=None)) + one
top = wire(dict.fromkeys(check_records36.HEAD, 0) | dict(version=2, arm='F', columns=check_records36.COLUMNS, order_columns=['ADE', 'gain_ADE'],
                                                         fixed_columns=['C_eval', 'N6', 'S', 'S0', 'C_train']))
bad = []
t = time.time()
got = len(check_records36.journal(top + row * 2000, bad, 'F')[1])
print('journal of 2,000 windows, %.0f MB: %d windows read, %s, %.1f s' % (len(row) * 2000 / 1e6, got, bad, time.time() - t))
counters = (ctypes.c_size_t * 10)()
ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(-1), ctypes.byref(counters), ctypes.sizeof(counters))
print('peak working set %.0f MB, of which the shared draw matrix %.0f MB' % (counters[1] / 1e6, draws.nbytes / 1e6))
d.check('all complete', (x['status'], y['status'], z['status']), ('complete',) * 3)
sys.exit(d.done())
