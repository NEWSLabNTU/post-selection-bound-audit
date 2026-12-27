"""Review only. Reads plain_03 and plain_04 (made-up data) and the new code; writes nothing. Part 1: bytes and verdicts. Part 2: a made-up fit with the edge cases."""
import os
for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[k] = '1'
import json, sys, time, warnings
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS
B = Path(__file__).resolve().parents[3]
CODE = B / 'first_read_s_donor/code'
sys.path.insert(0, str(CODE))
import numpy as np
import check_records42 as K
import staged_r11 as staged
import fields31
from fit29 import native, main, features, cl298_core, cl259_core, cl243_core, cl240_core

W = B / 'scratch_1224/w/run41/v2'
A, C = W / 'plain_03/root', W / 'plain_04/root'
print('== part 1')
for s in (20261006, 20261007, 20261008):
    a, c = (sorted((r / ('records_%d/stage_01' % s)).iterdir()) for r in (A, C))
    print(s, 'same names', [p.name for p in a] == [p.name for p in c], 'other bytes', [p.name for p, q in zip(a, c) if p.read_bytes() != q.read_bytes()])
    (h, v), (g, w) = (K.record((r / ('records_%d/stage_01/F_statistics' % s)).read_bytes()) for r in (A, C))
    print('   header differs in', [k for k in set(h) | set(g) if h.get(k) != g.get(k)], 'more', sorted(set(w) - set(v)), 'old arrays same', all(v[k].tobytes() == w[k].tobytes() for k in v), 'column', w['Sdonor_choice'].astype(int).tolist())
    for name, r in (('old record', A), ('new record', C)):
        x = K.verdict(r / ('records_%d/stage_01' % s))
        print('   new acceptance on the', name, x[0], x[1], x[2], x[3])
a, c = (sorted((r / 'joint/a01').iterdir()) for r in (A, C))
print('joint same names', [p.name for p in a] == [p.name for p in c], 'other bytes', [p.name for p, q in zip(a, c) if p.read_bytes() != q.read_bytes()])
P = [{k: v for k, v in json.loads((r / ('admin/PRELABEL_%d.json' % s)).read_bytes()).items()} for s in (20261006,) for r in (A, C)]
print('prelabel receipt differs in', [k for k in set(P[0]) | set(P[1]) if P[0].get(k) != P[1].get(k)])

print('== part 2')
t0 = time.time()
rng = np.random.default_rng(5)
n = 300
ids = ['w%04d' % i for i in range(n)]
fold = np.array([features.scenario_fold(k) for k in ids])
speed = rng.uniform(.6, 20., n)
L = rng.integers(0, 4, n)
alone, big, nan_, inf_ = 0, 1, 2, 3
speed[alone], L[alone] = .2, 2                          # the only window of the lowest tier: no donor
L[big] = 239
L[nan_] = L[inf_] = 2
T = np.arange(1, 31)[:, None] / 30.
X = rng.normal(size=(n, 36))
turn = X[:, 0]
E = (np.stack([np.cos(turn), np.sin(turn)], 1)[:, None] * (1.5 * T)) + rng.normal(size=(n, 30, 2)) * .02
Y0 = rng.normal(size=(n, 1, 2)) + np.array([10., 0.]) * T
rows, acts, menus = [], {}, []
for i in range(n):
    m = 31 if L[i] else 5
    slots = ['a%d_%d' % (i, j) for j in range(m + 1)] + [None] * (31 - m)
    outs = ['o%d_%d' % (i, j) for j in range(L[i])]
    menu = native.menu(slots, outs)
    kind = np.array([t[0] for t in menu])
    ang = rng.uniform(-np.pi, np.pi, len(menu))
    Y = Y0[i] + np.stack([np.cos(ang), np.sin(ang)], 1)[:, None] * T * rng.uniform(.2, 1.5, (len(menu), 1, 1))
    Y[0] = Y0[i]
    sw = np.flatnonzero(kind == 2)
    if L[i] and i % 3 == 0:                              # every replacement twice: exact ties
        Y[sw[1::2]] = Y[sw[0::2]][:len(sw[1::2])]
    if i == nan_: Y[sw[4]] = np.nan
    if i == inf_: Y[sw] = 1e200
    menus.append((ids[i], tuple(slots), tuple(outs), None))
    rows.append((dict(sid=ids[i], rows=len(menu), order_rows=m), None))
    if L[i]:
        acts[i] = dict(Y=Y, kind=kind, M6=Y0[i] + rng.normal(size=(6, 1, 2)) * T, k0=0)
dev = NS(n=n, day=np.arange(n), rec=np.arange(n), v0=speed, fold=fold, L=L, repl=L >= 1, window_id=ids, superset_index=np.arange(n))
donor = cl259_core.first_donor(cl243_core.stratum_p3(speed), np.arange(n), speed, ids, L >= 1)
print('folds', np.bincount(fold).tolist(), 'replaceable', int((L >= 1).sum()), 'no donor though replaceable', int(((donor < 0) & (L >= 1)).sum()),
      'served by the big menu', np.flatnonzero(donor == big).tolist(), 'by the NaN one', np.flatnonzero(donor == nan_).tolist(), 'by the inf one', np.flatnonzero(donor == inf_).tolist())
with warnings.catch_warnings():
    warnings.simplefilter('ignore')
    fit = cl298_core.score_ext(dev, X, Y0, E, acts, donor, native.Grid, native.average, lambda a: fold != a, strict_tables=True, workers=1, chunk=16, log=lambda _: None,
                               external=None, n6_1se_units=cl298_core.scenario_units)
print('fit %.0f s; S acts %d, S_donor acts %d' % (time.time() - t0, fit.acted['S|F0'].sum(), fit.acted['Sdonor|F0'].sum()))
jD, on = fit.donor_choice, fit.acted['Sdonor|F0']
size = np.array([0 if donor[i] < 0 else 31 * L[donor[i]] for i in range(n)])
print('dtype', jD.dtype, '-1 exactly where it did not act', np.array_equal(jD < 0, ~on), 'only -1 below 0', set(jD[jD < 0].tolist()), 'inside the donor menu', bool((jD < size)[on].all()),
      'larger than the own menu', int((jD >= 31 * L)[on].sum()), 'largest index', int(jD.max()), 'own column of S equal where both act', int((fit.s_choice == jD)[on & fit.acted['S|F0']].sum()), 'of', int((on & fit.acted['S|F0']).sum()))
print('no donor', jD[alone], 'served by NaN', jD[donor == nan_], 'served by inf', jD[donor == inf_], 'served by big', jD[donor == big])
tie = [i for i in np.flatnonzero(on) if donor[i] % 3 == 0]
print('acts with a tied menu', len(tie), 'first of the pair', sum(int(jD[i]) % 2 == 0 for i in tie))

class Mem:
    def __init__(self): self.b, self.log = {}, []
    def begin_exclusive(self, seed, arm):
        self.b[arm] = b''
        def write(x):
            self.b[arm] += x
            return len(x)
        return NS(write=write, seal_and_verify=lambda t: t)
    def failed(self, *a): self.log.append(a)
mem = Mem()
F = sha256(b'F').hexdigest()
gate = {'pass': True, 'n': n, 'low': 1., 'high': 2., 'point': 1.5}
out = NS(seed=20261006, index=sha256(b'i').hexdigest(), receipts={'F': F}, unrecorded={}, gate=None, product=NS(gate=gate))
z = NS(fit=fit, fixed_menu=menus)
print('kept', staged.keep(out, mem, 'F_statistics', lambda: staged.statistics_record(out, z)), staged.keep(out, mem, 'F_acted', lambda: staged.acted_record(out, z)), out.unrecorded)
s, fl = K.record(mem.b['F_statistics']), K.record(mem.b['F_acted'])
print('shape refuses', K.unknown('F_statistics', s[0]), 'names as listed', sorted(s[1]) == sorted(K.ARRAYS['F_statistics']), 'arrays', len(s[0]['arrays']), 'finite', all(np.isfinite(v).all() for v in s[1].values()))
def ask(change=None):
    bad, held, w = [], [], {k: v.copy() for k, v in s[1].items()}
    if change is not None: change(w)
    K.acted(fl[0], fl[1], (s[0], w), None, ids, rows, bad, held)
    return [b for b in bad]
print('acceptance of the right record', ask())
most = max(r['rows'] - 1 - r['order_rows'] for r, _ in rows)
i = int(np.flatnonzero(on)[0])
def put(x):
    def f(w): w['Sdonor_choice'][i] = x
    return f
print('most', most, '| index most-1:', ask(put(most - 1)), '| index most:', ask(put(most)), '| -2:', ask(put(-2)), '| the next one in the menu:', ask(put(jD[i] + 1)))
print('== part 3, 5,858 windows')
n = 5858
rows2 = [(dict(rows=1 + 31 + 31 * k, order_rows=31), None) for k in rng.integers(0, 240, n)] + []
rows2[0] = (dict(rows=7441, order_rows=31), None)
j = np.where(rng.random(n) < .5, rng.integers(0, 7409, n), -1).astype(float)
t0 = time.time()
most = max(r['rows'] - 1 - r['order_rows'] for r, _ in rows2)
print('most', most, bool(np.isin(j, np.arange(-1, most)).all()), '%.4f s' % (time.time() - t0), 'numpy', np.__version__)
