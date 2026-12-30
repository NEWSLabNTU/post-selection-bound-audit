"""What it would take for the prior alone to explain a swap's advantage over its student. Worlds of menu_worlds.py with the real swap rule; numpy only, made-up data only.
Student: ridge on fixed random cosine features of the prior, three widths, penalty picked inside the training folds, fitted to the executed swap without labels. The same machine is fitted to the direction of the student's error on the training folds.
python prior_share.py N: N batches a world"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menu_worlds as M
src = open(M.__file__).read().replace('return dict(u=u,', 'return dict(z=z, u=u,', 1); W = {'__name__': 'mw', '__file__': M.__file__}; exec(compile(src, 'mw', 'exec'), W); world, score, prof, err, unit, dot = (W[k] for k in ('world', 'score', 'prof', 'err', 'unit', 'dot'))
SET = {'nothing of its own': (200, {}), 'a product of two prior features, .2': (5000, dict(own=.2, product=True)), 'own .1': (1200, dict(own=.1)), 'own .2': (800, dict(own=.2)), 'own .3': (1000, dict(own=.3))}


def learner(z, seed, D=400):
    g = np.random.default_rng([seed, 31]); i = g.choice(len(z), 400, False); ds = np.sqrt(((z[i][:, None] - z[i][None]) ** 2).sum(-1)); w0 = np.median(ds[np.triu_indices(400, 1)]); W0, b = g.normal(size=(z.shape[1], D)), g.uniform(0, 2 * np.pi, D); PH = [np.sqrt(2 / D) * np.cos(z @ W0 / (h * w0) + b) for h in (.5, 1., 2.)]

    def fit(y, tr, inner, te):
        """y on the rows tr; width and penalty by the folds of inner; prediction on te"""
        def solve(P, a, b_, al): m, ym = P[a].mean(0), y[a].mean(0); A = P[a] - m; return (P[b_] - m) @ np.linalg.solve(A.T @ A + al * np.eye(D), A.T @ (y[a] - ym)) + ym
        best = min((sum(((y[tr[inner == k]] - solve(P, tr[inner != k], tr[inner == k], al)) ** 2).sum() for k in np.unique(inner)), w, al) for w, P in enumerate(PH) for al in (.01, .1, 1., 10., 100.)); return solve(PH[best[1]], tr, te, best[2]), best
    return fit


def one(job):
    name, i = job; s0, k = SET[name]; w = world(s0 + i, **k); z, u, S, fo, rr, n = w['z'], w['u'], w['s'], w['fold'], w['rr'][:, None, None], len(w['u']); g = np.random.default_rng([i, 77]); fit = learner(z, i); f, rh = np.zeros_like(S), np.zeros_like(S)
    for a in range(5):
        tr, te = np.flatnonzero(fo != a), np.flatnonzero(fo == a); f[te] = fit((S / rr).reshape(n, -1), tr, fo[tr], te)[0].reshape(-1, *S.shape[1:]) * rr[te]; ft = np.zeros_like(S)
        for b in range(5):
            if b != a: q = tr[fo[tr] != b]; e = tr[fo[tr] == b]; ft[e] = fit((S / rr).reshape(n, -1), q, fo[q], e)[0].reshape(-1, *S.shape[1:]) * rr[e]
        rh[te] = fit(unit(u - ft).reshape(n, -1), tr, fo[tr], te)[0].reshape(-1, *S.shape[1:])
    own, size = k.get('own', 0.), k.get('size', .05); g2 = z[:, 0] * z[:, 1]; lam = np.array(M.LAMS)[w['rule'][:, 0].astype(int)][fo]; tau = w['rule'][:, 1][fo]

    def redraw():
        h = g2 if k.get('product') else g.normal(size=n); mn = rr * (size * g.normal(size=(n, M.M, 2)) + np.stack([own * .9 * h, np.zeros(n)], -1)[:, None]); d = mn[:, :, None] * M.ST[None, None, :, None]; p = lam[:, None, None] * w['prior']; s = M.norm(p).mean(1)[:, None] - M.norm(p[:, None] - d).mean(2); j = s.argmax(1); return prof(mn[np.arange(n), j]) * (s.max(1) > tau)[:, None, None]
    R = 80; m = np.zeros_like(S); v = np.zeros(n); ideal = 0.
    for _ in range(R): x = redraw(); m += x / R; v += (x ** 2).sum(-1).mean(1) / R; ideal += (err(u - x) - err(u - S)).mean() / R
    sq = lambda x: (x ** 2).sum(-1).mean(1); noise = (v - sq(m)) * R / (R - 1); e, r = S - f, unit(u - f); gap = err(u - f) - err(u - S); c0, c1 = dot(r, e).mean(1), dot(r - rh, e).mean(1); se = lambda x: x.std() / np.sqrt(n)
    return dict(budget=err(m - f).mean(), gap=gap.mean(), gap_lo=gap.mean() - 1.96 * se(gap), charge=err(e).mean(), rms=np.sqrt(sq(e).mean()), miss=np.sqrt(max((sq(m - f) - noise / R).mean(), 0)), share=(sq(m - f) - noise / R).mean() / sq(e).mean(), r2=1 - sq(e).mean() / sq(S).mean(), one_sided=max(gap.mean(), 0) ** 2 / sq(e).mean(), rho=c1.mean() / np.sqrt(sq(r - rh).mean() * sq(e).mean()), cov_lo=c1.mean() - 1.96 * se(c1), cov_hi=c1.mean() + 1.96 * se(c1), cov0=c0.mean(), cov1=c1.mean(), move=err(S).mean(), ideal=ideal, r2_dir=1 - sq(r - rh).mean() / sq(r).mean())


if __name__ == '__main__':
    from multiprocessing import Pool
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    with Pool(2) as pool:
        for name in SET:
            q = pool.map(one, [(name, i) for i in range(N)]); a = {k: np.array([o[k] for o in q]) for k in q[0]}; A = {k: v.mean() for k, v in a.items()}
            print('%s: swap moves %.1f mm, student explains %.1f%% of it; loss gap %.2f mm, band above zero %d/%d; most the gap could be if the menu held nothing new: %.1f mm charged without labels, %.1f mm with the student\'s true miss; redrawing the menu given the prior costs %.2f mm\n   share of the student\'s leftover that the prior does explain %.1f%%; share that would be enough to account for the gap %.2f%%; if the student of the error\'s direction counts too, %.1f%% on each side; residual covariance %.2f mm, above zero in %d, below in %d of %d' % (name, A['move'], 100 * A['r2'], A['gap'], (a['gap_lo'] > 0).sum(), N, A['charge'], A['budget'], A['ideal'], 100 * A['share'], 100 * A['one_sided'], 100 * A['rho'], A['cov1'], (a['cov_lo'] > 0).sum(), (a['cov_hi'] < 0).sum(), N), flush=True)
