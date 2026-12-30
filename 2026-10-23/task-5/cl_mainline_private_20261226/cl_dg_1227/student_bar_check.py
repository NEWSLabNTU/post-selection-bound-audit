"""The student's entry test: worlds in which the swap is a fixed function of the prior, so nothing is new. Made-up data only, numpy only.
Swap S = r * .27 * f(z) along the axis; the target leans the same way. f: 'step' a hard gate on one feature; 'step x linear' the gate times a linear mix of the others; 'product' of two features.
Base = out-of-fold ridge field, two axes. Base + swap and base + student: weights by mean length on the other four folds, new weight not below zero, student predictions for those folds made without them (25 fits). One speed group. Student: random-feature ridge, squared loss, width and penalty by a held-out training fold.
Dense: every feature looks at all 36 inputs; few: at one to three of them. Both also carry the inputs themselves.
Reports the share of the swap's gain the student recovers (first over the base), the share of its movement it explains, and how often the paired band says the swap still beats the student.
python student_bar_check.py N"""
import os, sys
os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np
from multiprocessing import Pool
L = lambda x: np.sqrt((x ** 2).sum(-1)); err = lambda x: L(x).mean(1); F, DIM, n = 6, 36, 3247; ST = np.linspace(1 / 6, 1, F); prof = lambda m: m[:, None] * ST[None, :, None]

def fit(u, X, pos):  # iteratively reweighted least squares for the mean length, last column >= 0 where pos
    A = X.transpose(0, 2, 3, 1).reshape(-1, X.shape[1]); t = u.reshape(-1); w = np.zeros(A.shape[1])
    def go(A, w):
        for _ in range(60):
            r = (t - A @ w).reshape(-1, 2); k = np.repeat(1 / np.sqrt((r ** 2).sum(1) + 1e-6), 2); v = np.linalg.solve(A.T @ (k[:, None] * A) + 1e-12 * np.eye(A.shape[1]), A.T @ (k * t)); d = np.abs(v - w).max(); w = v
            if d < 1e-8: break
        return w
    w = go(A, w)
    if pos and w[-1] < 0: w = np.r_[go(A[:, :-1], w[:-1]), 0.]
    return w

def maps(kind, D, z, g):
    sd = np.median(L(z[g.choice(n, 300)] - z[g.choice(n, 300)])); W = g.normal(size=(DIM, D)); 
    if kind == 'few':  # each feature looks at one, two or three inputs, chosen at random
        q = g.integers(1, 4, D); M = np.zeros((DIM, D))
        for j in range(D): M[g.choice(DIM, q[j], False), j] = 1
        W = W * M * np.sqrt(DIM / q)
    b = g.uniform(0, 2 * np.pi, D); return [np.c_[z, np.sqrt(2 / D) * np.cos(z @ W / (h * sd) + b) * np.sqrt(DIM)] for h in (.5, 1., 2.)]

def ridge(P, y, a, b, als):
    m, ym = P[a].mean(0), y[a].mean(0); A = P[a] - m; G = A.T @ A; c = A.T @ (y[a] - ym); B = P[b] - m; return [B @ np.linalg.solve(G + al * np.eye(len(G)), c) + ym for al in als]

def learn(PH, y, tr, fo, te, als=(3., 30., 300., 3000.)):
    h = fo[tr] == fo[tr].max(); a, v = tr[~h], tr[h]; s = [(((p - y[v]) ** 2).sum(), i, al) for i, P in enumerate(PH) for al, p in zip(als, ridge(P, y, a, v, als))]; _, i, al = min(s); return ridge(PH[i], y, tr, te, [al])[0]

def one(job):
    name, i, KINDS = job; r = np.random.default_rng([i, 91]); z = r.normal(size=(n, DIM)); B = np.random.default_rng(7).normal(size=(2, DIM)); B[:, :3] = 0; B /= L(B)[:, None]; gate = (z[:, 0] > 0) * 1.
    f = {'step': gate * np.sqrt(2), 'step x linear': gate * (z @ B[1]) * np.sqrt(2), 'product': z[:, 0] * z[:, 1]}[name]
    rr = np.exp(r.normal(np.log(170), .9, n)); v = np.stack([r.normal(size=n), .5 * r.normal(size=n)], -1); v[:, 0] += .5 * (z @ B[0]) + .3 * f; v /= L(v)[:, None]; u = (rr * np.abs(r.normal(1, .25, n)))[:, None, None] * (prof(v) + r.normal(size=(n, 1, 2)) * .35 * np.linspace(-1, 1, F)[None, :, None]); S = prof(np.stack([rr * .27 * f, 0 * f], -1)); fo = r.integers(0, 5, n)
    e = np.eye(2); ax = lambda p: np.stack([p * e[0], p * e[1]], 1); base = {}; y = u.reshape(n, -1)
    sets = [(a, b) for a in range(5) for b in range(5)]
    for a, b in sets: tr = np.flatnonzero((fo != a) & (fo != b)); te = np.flatnonzero(fo == b); base[a, b] = ridge(z, y, tr, te, [1000.])[0].reshape(-1, F, 2)
    out = {}; E0, ES = np.zeros(n), np.zeros(n); W0 = {}
    for a in range(5):
        oth = [b for b in range(5) if b != a]; ix = np.concatenate([np.flatnonzero(fo == b) for b in oth]); P = ax(np.concatenate([base[a, b] for b in oth])); te = np.flatnonzero(fo == a); Q = ax(base[a, a]); w = fit(u[ix], P, False); E0[te] = err(u[te] - np.einsum('nkfd,k->nfd', Q, w)); w = fit(u[ix], np.concatenate([P, S[ix][:, None]], 1), True); ES[te] = err(u[te] - np.einsum('nkfd,k->nfd', np.concatenate([Q, S[te][:, None]], 1), w)); W0[a] = (ix, P, Q, te, oth)
    dr = np.random.default_rng([i, 5]).multinomial(n, np.full(n, 1 / n), size=1000) / n; res = []
    for kind, D in KINDS:
        PH = maps(kind, D, z, np.random.default_rng([i, D, len(kind)])); s1 = (S[:, -1, :1] / rr[:, None]); T = {}
        for a, b in sets:
            tr = np.flatnonzero((fo != a) & (fo != b)); te = np.flatnonzero(fo == b); T[a, b] = learn(PH, s1, tr, fo, te)
        lift = lambda q, k: prof(np.c_[q[:, 0] * rr[k], np.zeros(len(k))]); EL = np.zeros(n); pr = np.zeros(n)
        for a in range(5):
            ix, P, Q, te, oth = W0[a]; X = np.concatenate([lift(T[a, b], np.flatnonzero(fo == b)) for b in oth]); w = fit(u[ix], np.concatenate([P, X[:, None]], 1), True); EL[te] = err(u[te] - np.einsum('nkfd,k->nfd', np.concatenate([Q, lift(T[a, a], te)[:, None]], 1), w)); pr[te] = T[a, a][:, 0]
        d = EL - ES; q = np.quantile(dr @ d, [.025, .975]); res.append([(E0 - ES).mean(), (E0 - EL).mean(), 1 - ((pr - s1[:, 0]) ** 2).sum() / (s1[:, 0] ** 2).sum(), d.mean(), q[0] > 0, np.quantile(dr @ (E0 - ES), .025) > 0])
    return res

if __name__ == '__main__':
    N = int(sys.argv[1]); K = [('dense', 400), ('dense', 1200), ('few', 1200)]; print('%d batches a world, %d windows' % (N, n))
    with Pool(4) as pool:
        for name in ('step', 'step x linear', 'product'):
            o = np.array(pool.map(one, [(name, i, K) for i in range(N)], 1), float)
            np.save('student_bar_%s.npy' % name.replace(' ', '_'), o)
            for k, (kind, D) in enumerate(K):
                x = o[:, k]; sh = x[:, 1] / x[:, 0]; print('%-14s %-5s %4d features: gain of the swap over the base %.2f mm (band above zero %d); student recovers %.0f%% of it (batches from %.0f%% to %.0f%%), at least 90%% in %d; explains %.0f%% of the movement; swap still better than the student by %.2f mm, band above zero in %d' % (name, kind, D, x[:, 0].mean(), x[:, 5].sum(), 100 * x[:, 1].mean() / x[:, 0].mean(), 100 * sh.min(), 100 * sh.max(), (sh >= .9).sum(), 100 * x[:, 2].mean(), x[:, 3].mean(), x[:, 4].sum()), flush=True)
    print('done')
