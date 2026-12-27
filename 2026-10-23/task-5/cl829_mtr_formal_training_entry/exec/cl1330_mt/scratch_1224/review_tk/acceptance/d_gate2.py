"""Seeds whose gate failed, in every form fields31.gate can write; and a seed in which S acted nowhere. Usage: d_gate.py <new folder>"""
import sys, json, shutil
from types import SimpleNamespace as NS
from pathlib import Path
import numpy as np
W = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code')
RUN = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\w\run41\v2\plain_06\root')
sys.path.insert(0, str(W))
import check_records42 as K
import staged_r11 as S
import kept43, projection39, fields31
from fit29 import items18_k31
OUT = Path(sys.argv[1]); OUT.mkdir()


class Plain:
    def __init__(self, folder): self.folder = folder
    def begin_exclusive(self, seed, arm):
        f = open(self.folder / arm, 'xb')
        return NS(write=f.write, seal_and_verify=lambda t: (f.close(), t)[1])
    def failed(self, *a): print('failed', a)


seed = 20261006
src = RUN / ('records_%d' % seed) / 'stage_01'
hF = json.loads((src / 'F').read_bytes().partition(b'\n')[0])
hp, vp = K.record((src / 'F_product').read_bytes())
pinF = K.sha((src / 'F').read_bytes())
stats = {'above zero': dict(model_minus_CV=dict(n=23, mean=1.5, ci95=[-1., 2.])), 'four windows': dict(model_minus_CV=dict(n=4, mean=-3., ci95=[-4., 2.])),
         'no constant velocity at all': dict(model_minus_CV=dict(n=0, mean=None, ci95=None)), 'no limits': dict(model_minus_CV=dict(n=23, mean=-1., ci95=None)),
         'limits not finite': dict(model_minus_CV=dict(n=23, mean=-1., ci95=[float('nan'), float('nan')])), 'no such row': {}}
for k, (name, t) in enumerate(stats.items()):
    g = items18_k31.usability_gate(t)
    x = OUT / ('g%d' % k); x.mkdir()
    shutil.copy(src / 'F', x / 'F')
    out = NS(seed=seed, receipts=dict(F=pinF), unrecorded={}, index=hF['index'], product=NS(gate=g), errors=vp['errors'], gate={})
    p = Plain(x)
    S.keep(out, p, 'F_product', lambda: S.product_record(out, None))
    S.keep(out, p, 'F_acted', lambda: S.acted_record(out, None))
    menus = {}
    S.loose(out, p, None, menus)
    code, f, state, c, held, line = K.verdict(x)
    print('%-30s gate %s | written %s | not %s\n      about the two: %s' % (name, fields31.gate(g), sorted(q.name for q in x.iterdir()), out.unrecorded, [q for q in held if 'F_gain' in q or 'F_pick' in q]))
    print('      with a failed gate and arrays:', end=' ')
    hg, vg = K.record((src / 'F_gain').read_bytes())
    y = OUT / ('h%d' % k); y.mkdir()
    for q in ('F', 'F_product', 'F_acted', 'F_pick'):
        shutil.copy(x / q, y / q)
    shutil.copy(src / 'F_gain', y / 'F_gain')
    print([q for q in K.verdict(y)[4] if 'F_gain' in q or 'F_pick' in q][:3])
x = OUT / 'p'; x.mkdir()
for q in src.iterdir():
    shutil.copy(q if q.name not in ('F_gain', 'F_pick') else OUT / 'g0' / q.name, x / q.name)
print('gate passed, the two say it failed:', [q for q in K.verdict(x)[4] if 'F_gain' in q or 'F_pick' in q])

# S acted nowhere: every menu moved by one place, paths of one menu a few centimetres apart
print('---- S acted nowhere')
rng = np.random.default_rng(3)
n = 200
rows, f, shift, ids = [], [], [], []
for i in range(n):
    L = int(rng.integers(0, 4)); m = 31; k = 1 + m + m * L
    t = np.arange(1, 31)[:, None] / 30.
    Y = (t * 20 * [1, 0] + t * rng.normal(size=(k, 1, 2)) * .03).astype(np.float32).astype(float)
    y = Y[0] + t * rng.normal(size=2) * 2.
    c = t * [.6, .1] * (3. if i == 0 else 1.)
    rows.append((Y, y, L)); shift.append(c); ids.append('w%d' % i)
    J = 1000 * np.linalg.norm(Y - y, axis=-1).mean(-1)
    f.append((dict(rows=k, order_rows=m), np.column_stack([J] * 3 + [J[0] - J] * 3)))
shift = np.stack(shift); E = np.stack([Y[0] - y for Y, y, _ in rows])
acts = {i: dict(Y=Y, kind=np.r_[0, np.ones(31, int), np.full(31 * L, 2)]) for i, (Y, y, L) in enumerate(rows) if L}
gate = dict(n=n, point=-1., low=-2., high=-.5, **{'pass': True})
out = NS(receipts=dict(F='a1' * 32), index='b1' * 32, product=NS(gate=gate))
z = NS(fit=NS(calibration=shift), fixed_menu=[(k, 0, 0, 0) for k in ids])
h, v = kept43.gains(out, z, dict(E=E, acts=acts))
h, base = json.loads(S.wire(h)), K.np.array([0.] * n)
from fit29 import cl244_core as Q
base = Q.corr_gain(E, shift)
errors = np.array([x[0, 0] for _, x in f])
size = v['replacements'].astype(int); first = np.cumsum(size) - size
rolled = np.concatenate([np.roll(v['gain'][a:a + b], 1) for a, b in zip(first, size)])
for acted in (0, 1, 5):
    j, W1 = np.full(n, -1.), np.zeros(n)
    for i in np.flatnonzero(size > 0)[:acted]:
        j[i], W1[i] = 3, v['gain'][first[i] + 3]
    got = dict(F_product=(dict(gate=gate, eps=1e-7), dict(errors=errors, W1=W1)), F_statistics=(dict(gate=gate), dict(baseline=base, S_choice=j)))
    for what, g in (('right', v['gain']), ('moved by one place', rolled)):
        bad = []
        K.every_gain(h, dict(v, gain=g), got, ids, f, bad)
        print('S acted in %d windows, menus %s, %d of %d values more than 1 mm off: %s' % (acted, what, (abs(g - v['gain']) > 1).sum(), len(g), bad))
