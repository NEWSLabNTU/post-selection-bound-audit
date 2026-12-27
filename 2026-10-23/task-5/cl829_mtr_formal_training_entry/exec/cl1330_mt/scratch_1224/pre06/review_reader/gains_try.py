"""gains() of read53.py, taken out of the file, against the tables and the function of the fit, with speeds the small ledger does not have.
And the 1e-9 mm of the two bands at 5,858 windows. Usage: gains_try.py <kit> <kept rows>"""
import ast
import sys
import time
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

kit = Path(sys.argv[1])
sys.path[:0] = [str(kit / 'rehearsal'), str(kit / 'code')]
import common41 as c
import try53
from fit29 import analysis_core as AC
from fit29 import cl240_core as C
from fit29 import cl259_core, dual, joint

src = (kit / 'rehearsal/read53.py').read_text('utf-8')
f = next(x for x in ast.parse(src).body if isinstance(x, ast.FunctionDef) and x.name == 'gains')
space = dict(np=np)
exec(compile(ast.Module([f], []), 'gains', 'exec'), space)

D = try53.load(sys.argv[2])
y = try53.truth(D, 'review', 'along', .1, 80., .1, 'AB')[0]
r = np.random.default_rng(5)


def table(v):
    dev = NS(n=D.n, day=np.arange(D.n), rec=np.arange(D.n), v0=v, fold=D.fold)
    can = D.L >= 1
    keys = [frozenset({a}) for a in range(5)]
    t = AC.correction_tables(dev, D.S0 - y, keys, {k: can & ~np.isin(D.fold, sorted(k)) for k in keys}, True)
    shift = np.stack([t[frozenset({int(D.fold[i])})][i] for i in range(D.n)])
    parts, size = [], np.array([len(m) for m in D.menus])
    for i in np.flatnonzero(can):
        kind = np.r_[0, np.full(len(D.Y[i]) - 1, 2)]
        parts.append(cl259_core.window_realized(D.Y[i], 0, kind == C.A_REP, (D.S0[i] - y[i] - shift[i])[None])[0])
    return np.concatenate(parts), size


def tell(name, v):
    g, size = table(v)
    first = np.cumsum(size) - size
    E = NS(**dict(vars(D), v=v))
    with np.errstate(all='ignore'):
        worst, _ = space['gains'](E, y, g, first, size)
    print(name, '| largest difference reported %.2e mm' % worst, flush=True)
    return E, g, first, size


tell('the speeds as they are', D.v)
v = D.v.copy()
v[r.permutation(D.n)[:120]] = 0.
tell('three tenths of the windows stand still, speed exactly 0', v)

# one value of the speed shared by a whole tenth, and one window of fold 0 just below it: its layer has no window of the other folds
can = np.flatnonzero(D.L >= 1)
v = np.full(D.n, 20.)
t0 = can[D.fold[can] != 0]
order = r.permutation(t0)
k = int((len(t0) - 1) * .1) + 1
v[order[:k]], v[order[k:]] = np.linspace(1, 2, k), 5.
lone = can[D.fold[can] == 0][0]
v[lone] = 4.999
E, g, first, size = tell('a layer without training windows', v)
g = g.copy()
g[first[lone]:first[lone] + size[lone]] += 5.
with np.errstate(all='ignore'):
    print('   the gains of that window all moved by 5 mm | largest difference reported %.2e mm' % space['gains'](E, y, g, first, size)[0])

t = time.time()
M = c.registered(5858)
x = np.column_stack([r.standard_t(2, 5858) * 1000, r.normal(0, 30, 5858), np.where(r.random(5858) < .9, 0, r.normal(0, 200, 5858))])
a, b = dual.second(x, M), np.array([joint.band(x[:, j], M) for j in range(3)])
print('5,858 windows: two bands differ by at most %.2e mm' % np.abs(a - b).max(), '| %.0f s' % (time.time() - t))
