"""Finding 15. Made-up errors whose right answer is known for every time, tier and prediction: does profile39 put each under its own name,
and does the acceptance see two cells that change places?"""
import copy
import sys
from pathlib import Path

import numpy as np

CODE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
sys.path.insert(0, str(CODE))
import check_records42 as K
import profile39 as P
from types import SimpleNamespace as NS

n, seed = 270, 20261006
M = np.random.default_rng(1).integers(0, n, size=(20000, n)).astype(np.int16)
right = lambda label, t, i, k: 100 * (1 + label) + 10 * t + i + .1 * k      # prediction, time, speed tier, a0 tier: all different
# through window(): one window per (speed tier, a0 tier) that the program itself sorts, truth at x = 0 at every time
speeds, tiers = {}, {}
for v in np.arange(0, 40, .05):
    speeds.setdefault(int(P.cl240_core.speed_tier(float(v))), float(v))
seen = np.ones(21, bool)
for a in np.arange(-6, 6, .05):
    tau = .1 * (np.arange(21) - 20)
    x = np.column_stack([10 * tau + .5 * a * tau ** 2, 0 * tau])
    k = int(P.cl247_core.a0_tier(P.cl247_core.a0_est(x[:, 0], seen)))
    tiers.setdefault(k, x)
print('speed tiers', sorted(speeds), 'a0 tiers', sorted(tiers))


def rows(shift):
    out = []
    for w in range(n):
        i, k = w % 3, (w // 3) % 3
        hist = dict(s0_obj_trajs=np.zeros((32, 21, 39)), s0_obj_trajs_mask=np.ones((32, 21), bool))
        hist['s0_obj_trajs'][0, :, :2] = tiers[k]
        y = np.zeros((30, 2))
        q = np.zeros((1, 64, 30, 2))
        for j, t in enumerate(P.TIMES):
            q[0, :, t, 0] = right(0, j, i, k) + shift            # all 64 paths alike: their mean is this
            y[t, 0] = 0
        top = q[0, :1].copy()
        for j, t in enumerate(P.TIMES):
            top[0, t, 0] = right(1, j, i, k) + 2 * shift
        a = NS(p=np.full((1, 64), 1 / 64), q=q, Y=top)
        out.append(P.window(a, y, hist, speeds[i]))
    return out


f, c = NS(rows=rows(0.), failure=None), NS(rows=rows(.5), failure=None)
F, C = P.seed(seed, n, f, M), P.seed(seed, n, c, M, 'C', f.rows)
assert F['status'] == C['status'] == 'complete', (F['failure'], C['failure'])
wrong = 0
for l, label in enumerate(P.LABELS[:2]):
    for j, t in enumerate(P.TIMES):
        for i in range(3):
            for k in range(3):
                name = '%s_%d_p%da%d' % (label, t + 1, i, k)
                wrong += abs(F['cells'][name]['mean_m'] - right(l, j, i, k)) > 1e-9 or abs(C['C_minus_F'][name]['mean_m'] - (.5, 1.)[l]) > 1e-9
            want = np.mean([right(l, j, i, k) for k in range(3)])
            wrong += abs(F['cells']['%s_%d_p%d' % (label, t + 1, i)]['mean_m'] - want) > 1e-9
        want = np.mean([right(l, j, i, k) for i in range(3) for k in range(3)])
        wrong += abs(F['cells']['%s_%d_all' % (label, t + 1)]['mean_m'] - want) > 1e-9
print('cells of mean64 and top1 that do not hold their known answer:', wrong, 'of', 2 * 3 * 13)


def told(F, C):
    bad, held = [], []
    K.profile('F', F, n, seed, bad, held)
    K.profile('C', C, n, seed, bad, held)
    both = list(bad)
    K.difference(C, F, n, both, held)
    return bad, both


def swapped(doc, parts, a='mean64_10_all', b='mean64_30_all'):
    doc = copy.deepcopy(doc)
    for p in parts:
        doc[p][a], doc[p][b] = doc[p][b], doc[p][a]
    return doc


print('nothing changed                                 ', told(F, C))
print('1 s and 3 s change places in F_profile alone    ', told(swapped(F, ['cells']), C))
print('the same in F_profile and C_profile             ', told(swapped(F, ['cells']), swapped(C, ['cells', 'C_minus_F'])))
print('F_profile alone, seed without C (first list)    ', told(swapped(F, ['cells']), C)[0])
print('two speed tiers of equal size change places in F', told(swapped(F, ['cells'], 'top1_20_p0', 'top1_20_p2'), C)[0])
