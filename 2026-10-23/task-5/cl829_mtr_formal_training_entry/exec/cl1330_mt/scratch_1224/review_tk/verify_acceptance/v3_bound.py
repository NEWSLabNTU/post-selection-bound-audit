"""Finding 4. every_gain where S acted in no window: when does the bound by the shift alone see menus moved by one place. Made-up menus at two sizes, and the records of plain_06.
Usage: v3_bound.py"""
import sys
from pathlib import Path
from types import SimpleNamespace as NS
import json
import numpy as np
BASE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
sys.path.insert(0, str(BASE / 'first_read_two_kept/code'))
import check_records42 as K
import kept43
import staged_r11 as S
from fit29 import cl244_core as Q

print('--- plain_06 with S_choice put to -1 everywhere')
for seed in (20261006, 20261007, 20261008):
    src = RUN / ('records_%d' % seed) / 'stage_01'
    rec = {a: K.record((src / a).read_bytes()) for a in ('F_gain', 'F_product', 'F_statistics')}
    bad = []; h, rows = K.journal((src / 'F').read_bytes(), bad, 'F')
    ids = [r['sid'] for r, _ in rows]
    hg, vg = rec['F_gain']
    size = vg['replacements'].astype(int); first = np.cumsum(size) - size
    rolled = np.concatenate([np.roll(vg['gain'][a:a + b], 1) for a, b in zip(first, size)])
    hs, vs = rec['F_statistics']
    got = dict(F_product=rec['F_product'], F_statistics=(hs, dict(vs, S_choice=np.full(len(vs['S_choice']), -1.))))
    for name, g in (('right', vg['gain']), ('moved', rolled)):
        bad = []; K.every_gain(hg, dict(vg, gain=g), got, ids, rows, bad)
        print(seed, name, 'largest shift %.0f mm' % hg['largest_shift_mm'], bad)
        assert name != 'right' or not bad

print('--- made-up menus: n windows, spread = typical end distance of a replacement path from S0 (heavy tail: lognormal times it), shift 0.15 m typical, one tier 0.6 m')
gate = dict(n=300, point=-1., low=-2., high=-.5, **{'pass': True})
for tail in (0., 1.):
    for spread in (.03, .1, .3, 1., 3.):
        rng = np.random.default_rng(int(spread * 100) + int(tail))
        n = 300; f, shift, ids, E, acts = [], [], [], [], {}
        t = np.arange(1, 31)[:, None] / 30.
        for i in range(n):
            L = int(rng.integers(0, 5)); m = 31; k = 1 + m + m * L
            Y = (t * 20 * [1, 0] + t * rng.normal(size=(k, 1, 2)) * spread * np.exp(tail * rng.normal(size=(k, 1, 1)))).astype(np.float32).astype(float)
            y = Y[0] + t * rng.normal(size=2) * 2.
            c = t * [1., .1] * (.6 if i % 10 == 0 else .15) * 2
            J = 1000 * np.linalg.norm(Y - y, axis=-1).mean(-1)
            f.append((dict(rows=k, order_rows=m), np.column_stack([J] * 3 + [J[0] - J] * 3))); ids.append('w%d' % i); shift.append(c); E.append(Y[0] - y)
            if L:
                acts[i] = dict(Y=Y, kind=np.r_[kept43.C.A_S0, np.full(31, kept43.C.A_DEL), np.full(31 * L, kept43.C.A_REP)])
        shift, E = np.stack(shift), np.stack(E)
        out = NS(receipts=dict(F='a1' * 32), index='b1' * 32, product=NS(gate=gate))
        z = NS(fit=NS(calibration=shift), fixed_menu=[(k, 0, 0, 0) for k in ids])
        h, v = kept43.gains(out, z, dict(E=E, acts=acts)); h = json.loads(S.wire(h))
        size = v['replacements'].astype(int); first = np.cumsum(size) - size
        rolled = np.concatenate([np.roll(v['gain'][a:a + b], 1) for a, b in zip(first, size)])
        errors = np.array([x[0, 0] for _, x in f]); base = Q.corr_gain(E, shift)
        got = dict(F_product=(dict(gate=h['gate'], eps=1e-7), dict(errors=errors, W1=np.zeros(n))), F_statistics=(dict(gate=h['gate']), dict(baseline=base, S_choice=np.full(n, -1.))))
        said = []
        for g in (v['gain'], rolled):
            bad = []; K.every_gain(h, dict(v, gain=g), got, ids, f, bad); said.append(bool(bad))
        own = np.concatenate([x[1 + r['order_rows']:, 0] for r, x in f])
        steps = [abs(np.diff(own[a:a + b])).max() for a, b in zip(first, size) if b > 1]
        print('tail %.0f spread %5.2f m | largest shift %.0f mm | largest step between neighbours of a menu %6.0f mm | right named %s, moved named %s' % (tail, spread, h['largest_shift_mm'], max(steps), *said))
