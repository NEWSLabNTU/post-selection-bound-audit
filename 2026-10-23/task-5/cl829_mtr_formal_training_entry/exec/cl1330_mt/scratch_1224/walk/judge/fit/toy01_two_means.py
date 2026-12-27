"""Finding 1. Made-up forecasts and made-up truths only. How far apart are the two means of statistics_core.py:54, and when do they reach 1e-9 mm?"""
import math
import sys
from pathlib import Path

import numpy as np

CODE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
sys.path.insert(0, str(CODE))
from fit29 import statistics_core as SC

r = np.random.default_rng(20261224)
T = np.arange(1, 31)[:, None] / 30


def apart(D, index):
    """The lines 45-54 of the program, the difference given back instead of asserted."""
    colmax = D.max(axis=0)
    g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261114, 155, index, 32])))
    maxima = np.array([colmax[g.choice(D.shape[1], 32, replace=False)].max() for _ in range(100)])
    one, _ = SC.C155.sample_curve(colmax, D.min(axis=0), index, 32, reps=100)
    return abs(one - float(np.maximum(maxima, 0).mean()))


def window(L, spread, truth):
    """J of S0 and of 31*L replacements, mm, as native.losses takes them."""
    s0 = np.array([[30., 0.]]) * T * r.uniform(.1, 1)
    q = s0 + spread * r.normal(size=(31 * L, 1, 2)) * T + .1 * spread * r.normal(size=(31 * L, 30, 2))
    q[r.random(31 * L) < .1] = s0                        # exact ties
    if truth == 'hit':
        y = s0.copy()
    elif truth == 'near':
        y = s0 + 1e-9 * r.normal(size=(30, 2))
    elif truth == 'side':
        y = s0 + [1e3, 0]
    elif truth == 'on a replacement':
        y = q[int(r.integers(len(q)))].copy()
    elif truth == 'tail':
        y = s0 + 10 ** r.uniform(-3, 5) * r.normal(size=2) * T
    else:
        y = s0 + 1e5 * r.normal(size=2) * T              # 100 km
    a = 1000 * np.linalg.norm(q - y, axis=-1).mean(-1)
    j0 = 1000 * np.linalg.norm(s0 - y, axis=-1).mean()
    reach = 1000 * np.linalg.norm(q - s0, axis=-1).mean(-1).max()
    return (j0 - a).reshape(31, L), reach


print('A. truths of every size against forecasts that lie up to so far apart: largest difference of the two means, mm')
k = 0
for spread in (1e-6, .01, 1., 10., 100.):
    for truth in ('hit', 'near', 'side', 'on a replacement', 'tail', 'far'):
        worst, top, over = 0., 0., 0
        for _ in range(40):
            D, reach = window(int(r.integers(32, 240)), spread, truth)
            k += 1
            SC.candidate_alignment(D, D[:, 0], k)        # the program itself, with its assertion
            worst, top = max(worst, apart(D, k)), max(top, float(D.max()))
            over += D.max() > reach * (1 + 1e-9) + 1e-3   # 1e-3 mm: rounding of J at 100 km
        print('  forecasts %-7g m apart, truth %-17s largest gain %.3g mm, difference %.2e mm, gains above the distance of the forecasts %d' % (spread, truth, top, worst, over))
print('windows', k, 'assertions raised 0')
print('B. gains of a given size put in directly: difference and its share of the size; the program asserts at 1e-9')
for size in (1e3, 1e4, 1e5, 2e5, 5e5, 1e6, 1e7, 1e8):
    d = []
    for i in range(300):
        L = int(r.integers(32, 240))
        d.append(apart(size * r.random((31, L)) if i % 3 else size * (1 - 1e-3 * r.random((31, L))), i))
    print('  %.0e mm: largest %.2e mm = %.2e of the size, above 1e-9 in %d of 300' % (size, max(d), max(d) / size, sum(x > 1e-9 for x in d)))
