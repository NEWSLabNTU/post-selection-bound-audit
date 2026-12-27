"""Does F_pick say anything about the truth that the F journal does not? One window without neighbours and candidates (journal: three losses and the
constant-velocity loss) gets another truth with the same four numbers. The journal, the draws, C-eval and F_gain stay; F_pick is asked again."""
import math
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code')
import kept43
from fit29 import cl240_core, native

rng, n, t = np.random.default_rng(5), 40, .1 * np.arange(1, 31)
direction = rng.normal(size=(6, 30, 2)).cumsum(1) * .05
rows = []
for i in range(n):
    L = 0 if i == 7 else 2
    m = 0 if i == 7 else 31
    kind = np.array([0] + [1] * m + [2] * (m * L))
    s0 = np.column_stack((8 * t, .2 * rng.normal() * t))
    Y = s0 + np.einsum('ak,ktc->atc', rng.normal(size=(len(kind), 6)) * .6, direction)
    Y[0] = s0
    y = s0 - np.einsum('k,ktc->tc', rng.normal(size=6), direction) * 1.2 - rng.normal(size=(30, 2)) * .02
    rows.append(NS(key='w%02d' % i, lex=i, L=L, v=8. + i * .01, kind=kind, Y=Y.astype(np.float32).astype(float), M6=Y[:1].repeat(6, 0), y=y))
w = rows[7]
q = (w.Y[0] + np.einsum('ak,ktc->atc', rng.normal(size=(64, 6)), direction)).astype(np.float32).astype(float)
q[11] = w.Y[0]
p = rng.random(64)
p[11] = 1.5
p /= p.sum()
six = np.array([11, 3, 20, 41, 50, 63])
cv = w.Y[0] + .3


def told(y):                                             # what the F journal holds of this window
    a = NS(q=q[None], p=p[None], k=six[None], win=np.array([11]), ix=np.arange(1), Y=q[None, 11])
    b = native.losses(a, y)
    return np.array([b.J[0], b.weighted[0], b.minimum[0], 1000 * np.linalg.norm(cv - y, axis=1).mean()])


def slope(y):
    unit = lambda x: 1000 * (y - x) / np.linalg.norm(y - x, axis=-1, keepdims=True) / 30
    j = 1000 * np.linalg.norm(q - y, axis=-1).mean(1)
    best = six[j[six].argmin()]
    return np.stack([unit(q[11]), np.einsum('a,atc->tc', p, unit(q)), unit(q[best]), unit(cv)]).reshape(4, 60)


want, y = told(w.y), w.y.copy()
way = rng.normal(size=60)
for step in range(400):                                  # along the surface on which the four numbers stay
    A = slope(y)
    d = way - np.linalg.pinv(A) @ (A @ way)
    y = y + .02 * (d / np.linalg.norm(d)).reshape(30, 2)
    for _ in range(4):
        y = y - (np.linalg.pinv(slope(y)) @ (told(y) - want)).reshape(30, 2)
print('journal numbers of the window, first truth ', want)
print('                              second truth', told(y), ' the two truths are %.2f m apart on average' % np.linalg.norm(y - w.y, axis=1).mean())

lib = NS(c240=cl240_core)
gate = {'pass': True, 'n': n, 'point': -1., 'low': -2., 'high': -.5}


def picks(y7):
    w.y = y7
    z = NS(placebo=native.placebo(lib, rows, 20261006), fixed_menu=[(r.key, 0, 0, 0) for r in rows])
    out = NS(receipts={'F': 'ab' * 32}, index='cd' * 32, product=NS(gate=gate))
    E = np.stack([r.Y[0] - r.y for r in rows])
    return z.placebo[1], kept43.picks(out, z, dict(E=E, acts={i: dict(Y=r.Y, kind=r.kind) for i, r in enumerate(rows) if r.L}))[1]['pick']


first = w.y
(da, a), (db, b) = picks(first), picks(y)
where = np.argwhere(a != b)
print('same draws', da == db, '| window 7 was drawn', sum(d.count(7) for d in da), 'times | other places in F_pick:', len(where),
      '| all of them draws of window 7:', all(da[i][r] == 7 for i, r in where))
