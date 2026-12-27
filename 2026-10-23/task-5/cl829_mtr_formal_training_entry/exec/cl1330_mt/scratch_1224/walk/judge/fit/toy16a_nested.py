"""Finding 16, first half. Can N6-1se act in a window where N6 does not? The program's own grid, choice of N6 and one-standard-error choice on made-up scores."""
import math
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

CODE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
sys.path.insert(0, str(CODE))
from fit29 import cl245_core as K5, cl248_core as W, cl259_core as K9, cl298_core as A, native

PC = NS(grid_thresholds=native.Grid.grid_thresholds, agg3=native.average)
r = np.random.default_rng(16)
beyond = other = equal = 0
seen = {}
for t in range(6000):
    n = int(r.integers(20, 200))
    fold = r.integers(0, 5, n)
    keep, can = fold != 0, r.random(n) < .6
    ip = r.normal(size=n) * 10 ** r.uniform(-6, 2)
    if t % 3 == 0:
        ip = np.round(ip, 1)                             # many equal scores, some exactly 0
    _, size, ok = K9.n6_corr(ip, np.zeros((n, 30, 2)), np.ones(n), r.random(n) < .97, 1.)
    score = K9.gate_nan(size, ok)
    gain = r.normal(size=n) * 100 + r.uniform(-60, 60) + (np.nan_to_num(score) > np.nanmedian(score) if np.isfinite(score).any() else 0) * r.uniform(0, 80)
    tr = np.flatnonzero(can & keep)
    if len(tr) < 2:
        continue
    rows = K5.grid_candidates(PC, NS(n=n), score[tr], gain[tr], tr, keep)
    six = K9.select_step([dict(c, p=1., alpha=1.) for c in rows], native.Grid.SEL_TOL_MM)
    z = np.zeros(n)
    z[tr] = W.gated(gain[tr], score[tr], six['tau'])[0]
    se = float(np.std(z[keep], ddof=1) / math.sqrt(keep.sum()))
    one = A.select_1se(rows, six['U'], se)
    a, b = (W.gated(gain, np.where(can, score, np.nan), x['tau'])[1] for x in (one, six))      # every window, the held-out fold included
    beyond += int((a & ~b).sum())
    other += bool((a != b).any())
    equal += one['tau'] < six['tau']
print('made-up fits with another set of windows', other, '| fits where the threshold of N6-1se is the lower one', equal, '| windows where N6-1se acts and N6 does not', beyond)
