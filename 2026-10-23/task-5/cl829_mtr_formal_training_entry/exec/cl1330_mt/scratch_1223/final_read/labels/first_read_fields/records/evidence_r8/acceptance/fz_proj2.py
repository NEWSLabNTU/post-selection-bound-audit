"""Random kinds of windows through the registered projection33.seed; each complete record through unknown(), projection() of check_records38.
Usage: fz_proj.py <start> <number>"""
from common import *
import time
from types import SimpleNamespace as NS
import projection33 as P
KK = P.ready(); a, m = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
top = dict(version=1, seed=20261006, arm='F_projection', arrays=[], source='a' * 64, index='b' * 64, formal='c' * 64)
count = dict(complete=0, refused=0, held=0, notdone=0); why = {}; seen = set()
for k in range(a, a + m):
    r = np.random.default_rng([77, k]); n = int(r.choice([5, 6, 8, 12, 25, 60, 200]))
    size = 10. ** r.uniform(-4, 1.5); pz = r.choice([0, .3, .9, 1.]); pz = min(pz, .97); psw = r.choice([0, .05, .5, 1.]); pempty = r.choice([0, .1, .9, 1.]); pL = r.choice([0, .05, .5, 1.])
    sign = r.choice([0, 1, -1]); mode = r.choice(['any', 'few', 'const', 'zeroerr']); held = P.Held(KK); ids = ['w%04d' % i for i in range(n)]
    s = np.arange(1, 31)[None, :, None] / 30
    for i in range(n):
        d = int(r.integers(0, 32)) if mode != 'few' else int(r.integers(0, 3))
        f = {}
        for q in ('top1', 'min6'):
            e = (r.normal(size=(1, 2)) * s[0] * size * 3) if mode != 'zeroerr' or r.random() < .5 else np.zeros((30, 2))
            step = size * r.normal(size=(d, 1, 2)) * s
            if sign and d: step = sign * np.abs(r.random((d, 1, 1))) * e[None]          # every deletion on one side
            if mode == 'const' and d: step = np.repeat(step[:1], d, 0)
            step[r.random(d) < pz] = 0
            g = 1000 * (np.linalg.norm(e, axis=-1) - np.linalg.norm(e + step, axis=-1)).mean(1)
            f[q] = NS(d=g, delta=step, switched=r.random(d) < psw, error=e)
        held.rows.append(NS(id=ids[i], outside=int(r.random() < pL), fields=f, entered=r.random(d) < psw / 4, left=r.random(d) < psw / 4, top_outside=r.random(d + 1) < .05))
    pairs = [() if r.random() < pempty else tuple(r.integers(0, n, 20)) for _ in range(n)]
    x = P.seed(KK, 20261006, ids, held, pairs, P.C.donor_sequence_sha256(ids, pairs))
    if x['status'] != 'complete': count['notdone'] += 1; why['seed: ' + str(x['failure'])] = k; continue
    h = json.loads(wire(dict(top, document=x))); bad, hold = K.unknown('F_projection', h), []
    try: K.projection(h['document'], n, 20261006, bad, hold)
    except Exception as z: bad.append('raised %s %s' % (type(z).__name__, z))
    count['complete'] += 1; count['refused'] += bool(bad); count['held'] += len(hold)
    for b in bad: why.setdefault(b, []).append(k)
print(count, '%.0f s' % (time.time() - t0)); print(list(why.items())[:12])
