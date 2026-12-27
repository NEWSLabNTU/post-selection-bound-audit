"""Peak memory of one registered fit with and without the port, in a process of its own. peak.py <package> on|off <windows>"""
import sys, time, contextlib
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
pkg = Path(sys.argv[1]).resolve(); sys.path[:0] = [str(pkg / 'code')]
import common41, decision42
from fit29 import cl298_core, native, features, main
lib = main.library(); C = lib.c240; n = int(sys.argv[3]); g = np.random.default_rng(1); t = time.time()
ids = ['w%05d' % i for i in range(n)]; fold = np.array([features.scenario_fold(k) for k in ids]); ix = np.arange(n)
speed = np.where(g.random(n) < .25, g.random(n) * .4, g.gamma(2., 4., n)); L = g.choice([0, 1, 1, 2, 3], n); T = np.arange(1, 31)[:, None] / 30
X = g.normal(size=(n, 36)); X[:, 19] = L / 100; X[:, 18] = (31 + L) / 100; X[:, 20] = speed
E = (speed[:, None, None] / 10 + .05) * (g.standard_t(4, (n, 1, 2)) * .5 + X[:, None, :2] * .5) * T ** 2 + g.normal(size=(n, 30, 2)) * .01
Y0 = np.cumsum(np.stack([np.repeat(speed[:, None] * .1, 30, 1), np.zeros((n, 30))], -1), 1); acts = {}
for i in np.flatnonzero(L):
    kind = np.r_[C.A_S0, np.full(31, 1 if C.A_REP != 1 and C.A_S0 != 1 else 3), np.full(31 * L[i], C.A_REP)]
    Y = Y0[i] + g.normal(size=(len(kind), 1, 2)) * T ** 2 * (speed[i] / 10 + .1); Y[0] = Y0[i]
    acts[int(i)] = dict(Y=Y, kind=kind, M6=Y0[i] + g.normal(size=(6, 1, 2)) * T * (np.arange(6) > 0)[:, None, None], k0=0)
dev = NS(n=n, day=ix, rec=ix, v0=speed, fold=fold, L=L, repl=L >= 1, window_id=ids, superset_index=ix)
donor = lib.c259.first_donor(lib.c243.stratum_p3(speed), ix, speed, ids, L >= 1); before = common41.peak_mb()
with (decision42.watch() if sys.argv[2] == 'on' else contextlib.nullcontext({})) as box:
    cl298_core.score_ext(dev, X, Y0, E, acts, donor, native.Grid, native.average, lambda a: fold != a, strict_tables=True, workers=1, log=lambda _: None, n6_1se_units=cl298_core.scenario_units)
print(sys.argv[2], n, 'windows | peak MB before', before, 'after', common41.peak_mb(), '| box', sorted(box)[:2], '| %.0f s' % (time.time() - t))
