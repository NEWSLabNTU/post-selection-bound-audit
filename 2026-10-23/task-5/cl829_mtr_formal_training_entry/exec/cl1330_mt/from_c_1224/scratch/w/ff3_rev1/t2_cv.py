"""Reviewer's check 2: the constant-velocity prediction of the usability gate (dev35 reference_predictors, called by
womdr/scoring.cv_ade) against the one of registered item 12b (cl247_core.cv_pred, dev35 item12.py:144)."""
import sys
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
S = Path('D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/scorer')
sys.path[:0] = [str(F), str(S)]
import made32 as d
import numpy as np
import profile32
import reference_predictors as RP
from fit29 import cl247_core
from types import SimpleNamespace as NS

tau = .1 * (np.arange(21) - 20)
rng = np.random.default_rng(3)
for label, off in (('all 21 frames valid', []), ('frame 19 missing', [19]), ('frame 18 missing', [18]), ('only frames 18 and 20 valid', [k for k in range(21) if k not in (18, 20)])):
    h = np.zeros((32, 21, 39))
    h[0, :, 0] = 12 * tau + .5 * 2. * tau ** 2 + rng.normal(scale=.02, size=21)
    seen = np.ones((32, 21), bool)
    seen[0, off] = False
    a = cl247_core.cv_pred(h[0, :, :2], seen[0])
    r = RP.references(h[0, :, :2], seen[0])
    g = r['cv'] if r['available'] else None
    t = [9, 19, 29]
    print('%-30s 12b program x at 1,2,3 s: %s | gate program: %s' % (label, None if a is None else a[t, 0].round(3), None if g is None else g[t, 0].round(3)))
    A = NS(p=np.full((1, 64), 1 / 64), q=np.zeros((1, 64, 30, 2)), Y=np.zeros((1, 30, 2)))
    y = np.zeros((30, 2))
    w = profile32.window(A, y, g, dict(s0_obj_trajs=h, s0_obj_trajs_mask=seen), 12.)
    print('%30s profile32 CV error given the gate CV: %s, a0 tier %s' % ('', w[2][2].round(3), w[1]))
