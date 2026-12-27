"""18 context columns and speed: fit29.features against ledger41.context on random tracks of real size and every kind of mask."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'code')]
import numpy as np
import common41 as c, ledger41
from fit29 import main, independent, cl247_core
r = np.random.default_rng(7)
worst, unequal, refused = 0., 0, []
for t in range(3000):
    scale = 10. ** r.uniform(-1, 4)
    h = np.zeros((32, 21, 39), np.float32)
    v = r.normal(scale=15, size=(32, 1, 2)) * (r.random((32, 1, 1)) > .3)
    h[:, :, :2] = r.normal(scale=scale, size=(32, 1, 2)) + v * .1 * np.arange(-20, 1)[:, None] + r.normal(scale=.02, size=(32, 21, 2))
    h[0, :, :2] -= h[0, 20, :2]
    h[:, :, 33:35] = r.normal(size=(32, 21, 2)); h[:, :, 35:37] = r.normal(scale=15, size=(32, 21, 2))
    h[np.arange(32), :, 6 + r.integers(0, 3, 32)] = 1
    seen = r.random((32, 21)) < r.random((32, 1))
    one = r.random(32) < .1
    seen[one] = False; seen[one, r.integers(0, 21, one.sum())] = True       # one valid frame, mostly not the current one
    seen[~seen.any(1), r.integers(0, 21)] = True
    seen[0, 20] = True
    if t % 5 == 0: seen[0, :20] = False                                     # ego only at the current frame
    if t % 5 == 1: seen[0, 19] = False
    L = [0, 1, 2, 33, 239][t % 5]
    m = NS(history=dict(s0_obj_trajs=h, s0_obj_trajs_mask=seen), outs=['x'] * L)
    common, ctx = main.features.history_columns(m.history, 31 + L, L)
    other, speed = ledger41.context(m)
    worst = max(worst, float(np.abs(other - (np.zeros(18) if ctx is None else ctx)).max()))
    unequal += speed != common[4]
print('3000 windows, largest difference of a context column %.3g, speeds unequal %d' % (worst, unequal))
for n in (25, 1001):
    a = c.registered(n)
    b = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n))
    independent.compare_indices(a, n)
    print('draws n=%d: blocks of 100 equal one call: %s' % (n, np.array_equal(a, b)))
# constant velocity: the rule of the reviewed chain is the same function
print('last_two_valid is cl247_core.cv_pred:', ledger41.RULES['last_two_valid'] is cl247_core.cv_pred)
import importlib
sys.path[:0] = [str(Q.parent / 'first_read_fields')]
d = importlib.import_module('made35')
bad = 0
for t in range(3000):
    xy = np.cumsum(r.normal(size=(21, 2)), 0).astype(np.float32).astype(float); s = r.random(21) < r.random(); s[20] = True
    if t % 7 == 0: s[:20] = False
    if t % 7 == 1: s[19] = False
    x, y = ledger41.latest_pair(xy, s), d.gate_cv(xy, s)
    bad += (x is None) != (y is None) or x is not None and not np.array_equal(x, y)
print('latest_consecutive_pair against made35.gate_cv, 3000 tracks, unequal:', bad)
