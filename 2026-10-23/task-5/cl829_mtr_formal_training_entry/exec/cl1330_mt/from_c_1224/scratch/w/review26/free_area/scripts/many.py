"""check_records42.decision() on fits of n windows without any fault: does it ever refuse?  many.py <n> <first> <last>"""
import json, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
A = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / 'pkg/code')]
import check_records42 as K, decision42, fields31, staged_r11 as staged
from fit29 import cl298_core, native, features, main
lib = main.library()
C = lib.c240
n, lo, hi = map(int, sys.argv[1:4])
wire = lambda x: json.loads(json.dumps(x, allow_nan=False))
for seed in range(lo, hi):
    t = time.time(); g = np.random.default_rng(seed)
    ids = ['w%05d_%d' % (i, seed) for i in range(n)]
    fold = np.array([features.scenario_fold(k) for k in ids]); assert set(fold) == set(range(5))
    speed = np.where(g.random(n) < .25, g.random(n) * .4, g.gamma(2., 4., n))
    L = g.choice([0, 1, 1, 2, 3], n)
    scale = [1., .05, .3][seed % 3]
    time_ = np.arange(1, 31)[:, None] / 30
    X = g.normal(size=(n, 36)); X[:, 19] = L / 100; X[:, 18] = (31 + L) / 100; X[:, 20] = speed
    E = scale * ((speed[:, None, None] / 10 + .05) * (g.standard_t(4, (n, 1, 2)) * .5 + X[:, None, :2] * [0., .3, 1.][(seed // 3) % 3]) * time_ ** 2 + g.normal(size=(n, 30, 2)) * .01)
    Y0 = np.cumsum(np.stack([np.repeat(speed[:, None] * .1, 30, 1), np.zeros((n, 30))], -1), 1)
    acts, rows = {}, []
    for i in range(n):
        m = 31
        kind = np.r_[C.A_S0, np.full(m, 1 if C.A_REP != 1 and C.A_S0 != 1 else 3), np.full(m * L[i], C.A_REP)]
        Y = Y0[i] + scale * g.normal(size=(len(kind), 1, 2)) * time_ ** 2 * (speed[i] / 10 + .1); Y[0] = Y0[i]
        if L[i]: acts[i] = dict(Y=Y, kind=kind, M6=Y0[i] + scale * g.normal(size=(6, 1, 2)) * time_ * (np.arange(6) > 0)[:, None, None], k0=0)
        rows.append((dict(rows=len(kind), order_rows=m), None))
    ix = np.arange(n)
    dev = NS(n=n, day=ix, rec=ix, v0=speed, fold=fold, L=L, repl=L >= 1, window_id=ids, superset_index=ix)
    donor = lib.c259.first_donor(lib.c243.stratum_p3(speed), ix, speed, ids, L >= 1)
    with decision42.watch() as box:
        fit = cl298_core.score_ext(dev, X, Y0, E, acts, donor, native.Grid, native.average, lambda a: fold != a, strict_tables=True, workers=1, log=lambda _: None, n6_1se_units=cl298_core.scenario_units)
    assert 'fault' not in box, box
    gate = {'pass': True, 'n': n}
    out = NS(receipts=dict(F='a1' * 32), index='b2' * 32, product=NS(gate=gate))
    z = NS(fixed_menu=[(k, None, None, None) for k in ids], fit=fit)
    h, v = decision42.record(out, z, box)
    h = wire(h); v = {k: np.asarray(x, float) for k, x in v.items()}
    s = (dict(gate=h['gate'], choices=wire(fields31.plain(fit.per_fold))), None)
    flags = (dict(gate=h['gate']), {k: np.asarray(x, float) for k, x in fit.acted.items()})
    bad = []
    K.decision(h, v, s, flags, (dict(gate=h['gate']), None), ids, rows, bad)
    full = dict(h, version=1, seed=20261006, arm='F_decision', arrays=[[k, [n]] for k in v])
    ch = {k: [fields31.back(r['chosen']) for r in x] for k, x in s[0]['choices'].items()}
    print(seed, 'refused', bad, 'unknown places', K.unknown('F_decision', full), '| N6 acted %d S %d | alpha N6 %s S %s | tau N6 %s | shared alphas %d | ratio %.3f | %.0f s' % (
        fit.acted['N6|F0'].sum(), fit.acted['S|F0'].sum(), [c['alpha'] for c in ch['N6|F0']], [c['alpha'] for c in ch['S|F0']], ['%.3g' % c['tau'] for c in ch['N6|F0']],
        sum(ch[k][a]['alpha'] in (ch['N6|F0'][a]['alpha'], ch['S|F0'][a]['alpha']) for k in ('N1|F0', 'N2|F0', 'CG|F0') for a in range(5)), np.max(abs(v['projection']) / np.maximum(v['residual_N6_mm'], 1e-300)), time.time() - t), flush=True)
