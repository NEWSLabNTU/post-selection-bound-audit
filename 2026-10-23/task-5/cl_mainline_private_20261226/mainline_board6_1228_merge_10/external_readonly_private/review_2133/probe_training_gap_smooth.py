"""Probe of the shipped training-gap check on smooth synthetic data. Reads no label and no real score.

Usage: python -I -B probe_training_gap_smooth.py <T5 root>
Imports the shipped modules unchanged (digests printed below must match):
  training_j.py 3eaf56ed1680941c133bfb099ef8bfdd9d28024adf0e58e3cbc7420d513c8c2a
  plane_29d.py  76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555
  weights_i.py  08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906
For each synthetic world it (1) fits the five arms with the shipped weights_i.fit, (2) runs the shipped
training_j._decide on those weights, (3) re-solves the same unsmoothed objective by projected Newton
("polished" weights) and runs the shipped _decide again, (4) prints how much the objective itself fell.
No residual in these worlds is exactly zero. Everything printed is synthetic.
"""
import sys, time, hashlib, os
import numpy as np

T5 = sys.argv[1].rstrip('/') + '/'
A = T5 + 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/'
DIRS = [A + 'aim_31f/cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p',
        A + 'ready_31f/cl1329_keyan11/primary_29a/p12_29h/link_h/29i',
        A + 'ready_31f/cl1329_keyan11/primary_29a/plane_29d_r2',
        A + 'ready_31f/cl1329_keyan11/mechanism_common_r16_synth_1228',
        A + 'ready_31f/cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c']
for d in DIRS:
    sys.path.insert(0, d)
sys.dont_write_bytecode = True
import training_j as tj, plane_29d as plane, weights_i as original

for m in (tj, plane, original):
    print(os.path.basename(m.__file__), hashlib.sha256(open(m.__file__, 'rb').read()).hexdigest())


def world(n, rng, corr=0.5, act=0.3, scale=800.):
    """Smooth error tracks in mm; corrections partly aligned with the error; three arms act in a share of windows."""
    t = np.linspace(0.1, 3.0, 30)[None, :, None]
    d = rng.normal(size=(n, 1, 2)); a = rng.normal(size=(n, 1, 2))
    u = scale * (d * t / 3 + 0.5 * a * (t / 3) ** 2) + rng.normal(scale=5., size=(n, 30, 2))
    def col(k, frac):
        on = (rng.random(n) < frac)[:, None, None]
        base = k * (corr * u + (1 - corr) * scale * rng.normal(size=(n, 1, 2)) * t / 3) + rng.normal(scale=3., size=(n, 30, 2))
        return np.where(on, base, 0.)
    cg = col(0.5, 1.0); n6 = col(0.3, act); s = col(0.4, act); donor = col(0.4, act)
    q = s + np.where(np.abs(s).sum((1, 2), keepdims=True) > 0, rng.normal(scale=20., size=(n, 30, 2)), 0.)
    speed = rng.integers(0, 10, size=n); train = rng.random(n) < 0.8
    return u, cg, n6, s, donor, q, speed, train


def polish(y, X, w0, iters=60):
    """Projected Newton on the same objective (mean per-frame length), weights >= 0."""
    w = np.maximum(np.asarray(w0, float).copy(), 0.)
    size = y.shape[0] * y.shape[1]
    def f(v):
        dd = np.einsum('ntdk,k->ntd', X, v) - y
        return np.hypot(dd[..., 0], dd[..., 1]).mean()
    for _ in range(iters):
        dd = np.einsum('ntdk,k->ntd', X, w) - y
        L = np.hypot(dd[..., 0], dd[..., 1]); ok = L > 0
        nn = np.where(ok[..., None], dd / np.where(ok, L, 1.)[..., None], 0.)
        g = np.einsum('ntdk,ntd->k', X, nn) / size
        Xn = np.einsum('ntdk,ntd->ntk', X, nn)
        invL = np.where(ok, 1. / np.where(ok, L, 1.), 0.)
        H = (np.einsum('ntdk,ntdl,nt->kl', X, X, invL) - np.einsum('ntk,ntl,nt->kl', Xn, Xn, invL)) / size
        free = ~((w <= 0) & (g > 0))
        if not free.any():
            break
        step = np.zeros_like(w)
        step[free] = -np.linalg.lstsq(H[np.ix_(free, free)], g[free], rcond=None)[0]
        f0 = f(w); t = 1.0
        while t > 1e-12:
            cand = np.maximum(w + t * step, 0.)
            if f(cand) <= f0:
                break
            t /= 2
        if t <= 1e-12 or np.array_equal(cand, w):
            break
        w = cand
    return w


def audit(u, cols, speed, train, weights, parts):
    r = tj._decide(u, cols, speed, train, weights, parts)
    return {arm: (float(p.initial_bounds[1]), float(p.gap_bounds[1]), p.within, float(p.upper)) for arm, p in r.items()}


def experiment(n, seed, scale, corr=0.5, act=0.3):
    rng = np.random.default_rng(seed)
    u, cg, n6, s, donor, q, speed, train = world(n, rng, corr=corr, act=act, scale=scale)
    assert (np.hypot(u[..., 0], u[..., 1]) > 0).all()
    cols = tj.split(cg, n6, s, donor, q)
    base, _ = original.fit(u, cg, n6, s, donor, q, speed, train)
    g2 = tj.groups(speed, 2)
    shipped = audit(u, cols, speed, train, base, 2)
    extra = {a: e for a, e, _ in tj.ARMS}
    pol = {}; drop = {}
    for arm in base:
        X = np.stack([cols[k] for k in ('x', 'y', 'n') + extra[arm]], axis=-1)
        w = np.zeros_like(base[arm])
        for j in (0, 1):
            m = train & (g2 == j)
            w[j] = polish(u[m], X[m], base[arm][j]) if m.any() else base[arm][j]
        pol[arm] = w
        e = lambda ww: np.hypot(*np.moveaxis(np.einsum('ntdk,nk->ntd', X, ww[g2]) - u, -1, 0))[train].mean()
        drop[arm] = e(base[arm]) - e(w)
    polished = audit(u, cols, speed, train, pol, 2)
    return shipped, polished, drop


if __name__ == '__main__':
    print('limit', float(plane.LIMIT), 'mm; columns: n, scale, corr, objective, shipped worst gap, shipped failing of 5, '
          'polished worst gap, polished failing of 5, largest drop of the objective from polishing')
    for n, seed, scale, corr in ((320, 21, 800., 0.5), (320, 22, 1600., 0.5), (320, 23, 3200., 0.5), (320, 24, 6400., 0.5),
                                 (320, 25, 800., 0.9), (320, 26, 3200., 0.9), (640, 27, 3200., 0.5), (640, 28, 3200., 0.9)):
        t0 = time.time()
        sh, po, dr = experiment(n, seed, scale, corr)
        print(n, scale, corr, '%.2f' % max(v[3] for v in sh.values()),
              '%.3e' % max(v[1] for v in sh.values()), sum(1 for v in sh.values() if not v[2]),
              '%.3e' % max(v[1] for v in po.values()), sum(1 for v in po.values() if not v[2]),
              '%.3e' % max(dr.values()), '%.0fs' % (time.time() - t0), flush=True)
