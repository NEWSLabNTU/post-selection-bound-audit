"""Time and memory of the two analyses at the size of the real set: 5,858 windows, 31 deletions each (the most there
can be), 20 donors, 20,000 draws. Random displacements, no trajectories, no files. Usage: run_scale32.py"""
import sys
import time
from types import SimpleNamespace as NS

import made32 as d
import numpy as np
import projection32
import profile32

n, m = 5858, 31
K = projection32.ready()
rng = np.random.default_rng(1)
held, bias = projection32.Held(K), profile32.Held()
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
x = projection32.seed(K, 20261006, ids, held, pairs, projection32.C.donor_sequence_sha256(ids, pairs))
print('projection %s %s in %.0f s' % (x['status'], x['failure'], time.time() - t), flush=True)
draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n))
t = time.time()
y = profile32.seed(20261006, n, bias, draws)
print('item 12b %s %s in %.0f s' % (y['status'], y['failure'], time.time() - t))
d.check('both complete', (x['status'], y['status']), ('complete', 'complete'))
sys.exit(d.done())
