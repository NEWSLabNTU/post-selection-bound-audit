"""Finding 4, on: how many windows share the largest shift decides whether the bound sees moved menus whose paths are centimetres apart. Made-up windows only. Usage: v5_share.py"""
import json, sys
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
BASE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path.insert(0, str(BASE / 'first_read_two_kept/code'))
import check_records42 as K, kept43, staged_r11 as S
from fit29 import cl244_core as Q
gate = dict(n=1000, point=-1., low=-2., high=-.5, **{'pass': True})
t = np.arange(1, 31)[:, None] / 30.
for share in (1, 5, 20, 100):
    for spread in (.01, .03, .1, .3):
        seen = 0
        for rep in range(10):
            rng = np.random.default_rng([share, int(spread * 100), rep]); n = 1000; f, shift, ids, E, acts = [], [], [], [], {}
            for i in range(n):
                L = int(rng.integers(0, 3)); m = 15; k = 1 + m + m * L
                Y = (t * 20 * [1, 0] + t * rng.normal(size=(k, 1, 2)) * spread).astype(np.float32).astype(float)
                y = Y[0] + t * rng.normal(size=2) * 2.
                c = t * [1.2, .1] * (1. if i < share else .3)
                J = 1000 * np.linalg.norm(Y - y, axis=-1).mean(-1)
                f.append((dict(rows=k, order_rows=m), np.column_stack([J] * 3 + [J[0] - J] * 3))); ids.append('w%d' % i); shift.append(c); E.append(Y[0] - y)
                if L:
                    acts[i] = dict(Y=Y, kind=np.r_[kept43.C.A_S0, np.full(m, kept43.C.A_DEL), np.full(m * L, kept43.C.A_REP)])
            shift, E = np.stack(shift), np.stack(E)
            out = NS(receipts=dict(F='a1' * 32), index='b1' * 32, product=NS(gate=gate)); z = NS(fit=NS(calibration=shift), fixed_menu=[(k, 0, 0, 0) for k in ids])
            h, v = kept43.gains(out, z, dict(E=E, acts=acts)); h = json.loads(S.wire(h))
            size = v['replacements'].astype(int); first = np.cumsum(size) - size
            rolled = np.concatenate([np.roll(v['gain'][a:a + b], 1) for a, b in zip(first, size)])
            got = dict(F_product=(dict(gate=h['gate'], eps=1e-7), dict(errors=np.array([x[0, 0] for _, x in f]), W1=np.zeros(n))), F_statistics=(dict(gate=h['gate']), dict(baseline=Q.corr_gain(E, shift), S_choice=np.full(n, -1.))))
            bad = []; K.every_gain(h, dict(v, gain=v['gain']), got, ids, f, bad); assert not bad, bad
            bad = []; K.every_gain(h, dict(v, gain=rolled), got, ids, f, bad); seen += bool(bad)
        print('windows with the largest shift %3d of 1000, paths of a menu %3.0f cm apart at the end: moved menus named in %2d of 10 made-up sets' % (share, spread * 100, seen), flush=True)
