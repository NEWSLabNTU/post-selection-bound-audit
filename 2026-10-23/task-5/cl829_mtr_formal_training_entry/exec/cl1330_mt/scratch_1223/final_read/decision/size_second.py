"""second() against the registered functions at full size, on made-up numbers; the features are nearly dependent, as real ones can be.
Prints the largest difference per alpha. No study data."""
import time

from setup_test import *
import decision41
from fit29 import analysis_core as AC, cl243_core as P, cl244_core as Q4, cl245_core as Z, cl248_core as W, cl259_core as K9

n, rng = 5858, np.random.default_rng(7)
v = np.abs(rng.normal(8, 6, n)) * (rng.random(n) > .1)
fold, day = rng.integers(0, 5, n), np.arange(n)
repl = rng.random(n) > .03
dev = d.NS(n=n, v0=v, fold=fold, day=day, rec=day, repl=repl)
base = rng.normal(size=(n, 10))
X = base @ rng.normal(size=(10, 36)) + 1e-6 * rng.normal(size=(n, 36))
X[:, 20] = v
X[:, 21] = 3.
T = (np.arange(1, 31) / 30)[None, :, None]
E = (base[:, :2, None].transpose(0, 2, 1) * T ** 2 * 2 + rng.normal(size=(n, 1, 2)) * T * 3 + .1 * rng.normal(size=(n, 30, 2)))
keys = [k for k in Z.all_keys(2) if len(k)]
elig = {k: repl & ~np.isin(fold, sorted(k)) for k in keys}
t = time.time()
tables = AC.correction_tables(dev, E, keys, elig, True)
for al in decision41.cl298_core.K9.ALPHAS:
    want = np.zeros((n, 3))
    for a in range(5):
        k = frozenset({a})
        r = np.stack([E[i] - tables[Z.resid_key(k, fold[i])][i] for i in range(n)])
        te = np.flatnonzero(repl & (fold == a))
        hat = Q4.Ridge(X[elig[k]], r[elig[k]].reshape(-1, 60), al).predict(X[te]).reshape(-1, 30, 2)
        z = P.build_prior(E, v, day, day, elig[k], 'P10')['strata']
        V, mk, has = K9.n6_lookup(K9.n6_fit(r[elig[k]], z[elig[k]]), z[te])
        want[te, 0], want[te, 1] = K9.n6_inner(hat, V), W.gate_score(hat)
    want[:, 2] = want[:, 1]
    got = decision41.second(dev, X, E, [(al, al)] * 5)
    diff = np.abs(got - want).max(0)
    print('alpha %-10g largest difference: projection %.1e (values up to %.2f), length %.1e mm (up to %.0f)' % (al, diff[0], np.abs(want[:, 0]).max(), diff[1], want[:, 1].max()), flush=True)
print('seconds %.0f' % (time.time() - t))
