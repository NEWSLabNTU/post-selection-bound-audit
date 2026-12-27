"""Random rows through the registered profile33.seed (F and C), endpoint36.seed and cl197_bootstrap; each record through check_records38."""
from common import *
import time
from types import SimpleNamespace as NS
import profile33 as P2, endpoint36 as P4, projection33 as P, fields31
t0 = time.time(); why = {}; cnt = {}
def note(kind, k, bad, held): 
    cnt.setdefault(kind, [0, 0, 0]); cnt[kind][0] += 1; cnt[kind][1] += bool(bad); cnt[kind][2] += len(held)
    for b in bad: why.setdefault(b, []).append(k)
top = lambda arm: dict(version=1, seed=20261006, arm=arm, arrays=[], source='a' * 64, index='b' * 64, formal='c' * 64)
for k in range(int(sys.argv[1]), int(sys.argv[1]) + int(sys.argv[2])):
    r = np.random.default_rng([78, k]); n = int(r.choice([5, 7, 12, 40, 200, 700])); M = r.integers(0, n, (2000, n)); s = 10. ** r.uniform(-6, 3)
    p = r.dirichlet([.3] * 3); q = r.dirichlet([.3] * 4); sp = r.choice(3, n, p=p); a0 = r.choice([-1, 0, 1, 2], n, p=q); cvm = r.random(n) < r.choice([0, .01, .6, 1.])
    rows = []
    for i in range(n):
        e = s * r.standard_t(2, (3, 3)); e[2] = np.nan if cvm[i] else e[2]; rows.append((int(sp[i]), int(a0[i]), e))
    fh = NS(rows=rows, failure=None); ch = NS(rows=[(a, b, np.vstack([e[:2] + s * .002 * r.normal(size=(2, 3)), e[2]])) for a, b, e in rows], failure=None)
    f = P2.seed(20261006, n, fh, M); c = P2.seed(20261006, n, ch, M, 'C', rows)
    bad, held = [], []
    if f['status'] != 'complete' or c['status'] != 'complete': bad.append('seed failed %s %s' % (f['failure'], c['failure']))
    else:
        f, c = (json.loads(wire(x)) for x in (f, c))
        bad += K.unknown('F_profile', dict(top('F_profile'), document=f)) + K.unknown('C_profile', dict(top('C_profile'), document=c))
        try: K.profile('F', f, n, 20261006, bad, held); K.profile('C', c, n, 20261006, bad, held); K.difference(c, f, n, bad, held)
        except Exception as z: bad.append('raised ' + type(z).__name__ + str(z))
    note('profile', k, bad, held)
    # endpoints: few windows that differ from zero, heavy tails, everything zero
    few = r.choice([0, 1, 2, 10, n], p=[.1, .2, .2, .2, .3]); on = np.zeros(n, bool); on[r.choice(n, min(few, n), replace=False)] = True
    E = s * np.exp(2 * r.normal(size=n)); g = E * r.random(n) * on; g2 = E * r.random(n) * on
    fit = NS(calibration=np.zeros((n, 30, 2)), n6_fixed=np.zeros((n, 30, 2)), s_choice=np.where(on, 0, -1), acted={'S|F0': on, 'N6|F0': np.zeros(n, bool)})
    er = [((E[i], g[i], g2[i]), np.array([E[i], 0]) / 1000, np.array([[(E[i] - g[i]) / 1000, 0]])) for i in range(n)]
    d = P4.seed(20261006, n, NS(rows=er, failure=None), M, fit); bad, held = [], []
    if d['status'] != 'complete': bad.append('endpoint ' + str(d['failure']))
    else:
        d = json.loads(wire(d)); bad += K.unknown('F_endpoint', dict(top('F_endpoint'), document=d)); K.endpoint(d, n, 20261006, True, dict(S0_FDE30_mm=float(np.sum(E) / n) if s < 1 else __import__('math').fsum(E) / n), bad, held)
    note('endpoint few=%d' % (few if few < n else 99), k, bad, held)
print(cnt, '%.0f s' % (time.time() - t0)); print([(a, len(b), b[:6]) for a, b in why.items()][:14])
