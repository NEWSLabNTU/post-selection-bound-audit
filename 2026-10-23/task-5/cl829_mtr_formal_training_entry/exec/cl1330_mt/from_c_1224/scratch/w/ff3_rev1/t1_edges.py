"""Reviewer's checks 1: frozen core against the repeated add() on windows with 0..31 deletions; movement leak; CV sources."""
import sys
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path[:0] = [str(F)]
import made32 as d
import numpy as np
import projection32 as P
import profile32
from fit29 import cl247_core, native
from types import SimpleNamespace as NS

K = P.ready()
rng = np.random.default_rng(99)
n = 40
MS = [0, 0, 1, 2, 3] + [int(x) for x in rng.integers(4, 32, n - 5)]
OUT = [0 if m < 31 else int(rng.integers(0, 3)) for m in MS]
MS[-1], OUT[-1] = 31, 2
wins = []
for i, m in enumerate(MS):
    y = np.cumsum(rng.normal(.3, .05, (30, 2)), 0)
    na = 1 + m + m * OUT[i]
    kind = np.r_[0, np.ones(m, int), np.full(m * OUT[i], 2)]
    q = y + rng.normal(size=(64, 1, 2)) * np.linspace(.03, 1, 30)[None, :, None] * 1.5
    q = q[None] + .1 * rng.normal(size=(na, 64, 1, 2)) * np.linspace(.03, 1, 30)[None, None, :, None]
    q = q.astype(np.float32).astype(np.float64)
    p = rng.random((na, 64)) * .01
    p[np.arange(na), rng.integers(0, 6, na)] = .9
    p /= p.sum(1)[:, None]
    wins.append((('w%03d' % i), OUT[i], kind, q, p, y))
keep = lambda na: np.tile(np.arange(6), (na, 1))
rows = [P.window(K, s, L, k, q, keep(len(q)), p, y) for s, L, k, q, p, y in wins]
pairs = [tuple(int(v) for v in rng.integers(0, n, 20)) if i % 7 else () for i in range(n)]
away = {m: K.ref.unit(np.array([r.fields[m].error for r in rows])) for m in P.METHODS}
ours, frozen = P.accumulator(K), K.Seed()
for i, ((s, L, k, q, p, y), r) in enumerate(zip(wins, rows)):
    ix = np.asarray(pairs[i], np.int64)
    dirs = {m: v[ix] for m, v in away.items()}
    ours.add(r, dirs)
    frozen.add(s, q[:, :6], p[:, :6], y, k, L, dirs)
a, ta = ours.finish()
b, tb = frozen.finish()
print('deletions per window', sorted(set(MS)), 'outside', sorted(set(OUT)))
print('point equal', repr(a) == repr(b))
diff = []
def walk(x, y, path=''):
    if isinstance(x, dict):
        for k in x:
            walk(x[k], y[k], path + '/' + str(k))
    elif repr(x) != repr(y):
        diff.append((path, x, y))
for m in P.METHODS:
    for g in P.GROUPS:
        walk(ta[m][g], tb[m][g], m + '/' + g)
print('companion differences', [x[0] for x in diff])
print('rows equal', all(np.array_equal(ours.rows[k], frozen.rows[k]) for k in frozen.rows), 'extra', {k: np.array_equal(ours.extra[k], frozen.extra[k]) for k in ours.extra})
held = NS(rows=rows, failure=None)
doc = P.seed(K, 20261006, [r.id for r in rows], held, pairs, P.C.donor_sequence_sha256([r.id for r in rows], pairs))
print('seed()', doc['status'], doc['failure'], 'L', doc['point']['primary']['L'], doc['raw_id'])
# movement leak: random movement instead of zeros
g1, g2 = K.Companion(), K.Companion()
for r in rows:
    f = r.fields['min6']
    alt = np.zeros((len(f.d), 20))
    g = K.ref.project(f.delta, K.ref.unit(f.error))
    g1.add(f.d, g, np.zeros(len(f.d)), f.switched, alt)
    g2.add(f.d, g, rng.random(len(f.d)), f.switched, alt)
x, y = g1.finish(), g2.finish()
print('fields that depend on the movement input', [k for k in x if repr(x[k]) != repr(y[k])], 'with zeros:', x['magnitude_motion'], x['sign_motion'])
