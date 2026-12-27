"""Checks behind supplement 03, eighth edition. Synthetic numbers only, numpy only.
1  Codex's two counterexamples to the halving rule, recomputed by another route.
2  The accounting inequality: gain <= the opponent's own gap + aim of the swap at the best opponent.
3  Hand examples for the properties, each with the version that must fail.
4  Cells of realistic size: the opponent's true debt, what tuning on the answers wins back, what is left of a gain.
5  Swaps that are direct corrections in disguise: the gain can pass, nothing may be left over.
6  The lower end: every re-tuned opponent has to be beaten by its own paired band.
Residual = target minus prediction; lengths in mm; every error is a mean over frames."""
import itertools, sys, time
from math import exp, lgamma, log
import numpy as np

t0 = time.time()
length = lambda e: np.sqrt((e * e).sum(-1))
move = lambda X, w: np.einsum('mjd,j->md', X, np.asarray(w, float))


def fit(u, X, nonneg=(), w=None, c=None, eps=1e-3):
    """weights with the smallest mean length of u - Xw. rows u [m,2], X [m,p,2], row weights c; columns listed in nonneg stay >= 0.
    Newton steps on lengths smoothed by eps, projected, with step halving; returns weights and the unsmoothed mean"""
    m, p = X.shape[:2]; c = np.full(m, 1 / m) if c is None else c / c.sum(); w = np.zeros(p) if w is None else np.array(w, float); pos = np.isin(np.arange(p), nonneg)
    f = lambda v: c @ np.sqrt(((u - move(X, v)) ** 2).sum(-1) + eps ** 2)
    fw = f(w)
    for _ in range(100):
        e = u - move(X, w); r = np.sqrt((e * e).sum(-1) + eps ** 2); q = np.einsum('mjd,md->mj', X, e / r[:, None]); g = -c @ q
        Y = X * np.sqrt(c / r)[:, None, None]; H = np.einsum('mjd,mkd->jk', Y, Y) - (q * (c / r)[:, None]).T @ q; free = ~(pos & (w <= 0) & (g > 0)); mu, done = 1e-10, not free.any()
        if done: break
        while mu < 1e8 and not done:
            step = np.zeros(p); A = H[np.ix_(free, free)]; step[free] = np.linalg.lstsq(A + mu * np.diag(np.diag(A) + 1e-12), -g[free], rcond=None)[0]; s = 1.
            while s > 1e-6:
                v = w + s * step; v[pos] = np.maximum(v[pos], 0.); fv = f(v)
                if fv <= fw + 1e-4 * g @ (v - w): done = True; break
                s *= .4
            mu *= 100
        if not done: break
        gain, w, fw = fw - fv, v, fv
        if gain <= 1e-13 * fw: break
    return w, c @ length(u - move(X, w))


print(sys.version.split()[0], np.__version__)
print('1. halving rule: two worlds in which the swap has no direction at the best direct correction')
U, X, S = np.zeros((4, 30, 2)), np.zeros((4, 30, 3, 2)), np.zeros((4, 30, 2))
for k, (T, W) in enumerate(itertools.product((1, -1), (1, -1))):
    """Codex's first world: hidden sign T, visible sign W; all four model versions identical"""
    U[k, :26] = [300 * T, .1]; U[k, 26] = [0, 1]; U[k, 27] = [0, 100]; U[k, 28:] = [100, 0]; X[k, :26, 0] = [100, 0]; X[k, 26, 0] = [.5, 0]; X[k, 28, 1] = [0, 100]; X[k, 28, 2] = [0, 30]; X[k, 29, 2] = [0, 100]; S[k, 26] = [0, -60]; S[k, 27] = [0, 60 + 6 * W]; S[k, 28] = [0, 100]


def path_slope(share):
    """weights learned when a share of the training windows has T = +1; slope along the learned give-way, scored on the population"""
    p = np.array([share, share, 1 - share, 1 - share]) / 2; lo, hi = -4., 4.
    for _ in range(100):
        w = (lo + hi) / 2; e = U - w * X[:, :, 0]; lo, hi = (w, hi) if (p[:, None] * (e * X[:, :, 0]).sum(-1) / length(e)).sum() > 0 else (lo, w)
    w = np.array([0. if share == .5 else (lo + hi) / 2, 0., 0.]); e = U - np.einsum('kfjd,j->kfd', X, w); r = length(e); z = e / r[..., None]
    q = np.einsum('kfjd,kfd->kfj', X, z); qs = (S * z).sum(-1); c = p[:, None] / r
    H = np.einsum('kf,kfjd,kfld->jl', c, X, X) - np.einsum('kf,kfj,kfl->jl', c, q, q); h = np.einsum('kf,kfjd,kfd->j', c, X, S) - np.einsum('kf,kfj,kf->j', c, q, qs)
    eta = np.linalg.solve(H, h); return (qs - q @ eta).mean(), w, eta


def average_slope(n):
    P = [exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) - n * log(2)) for k in range(n + 1)]
    return sum(P[k] * path_slope(k / n)[0] for k in range(n + 1) if P[k] > 1e-13)


pop = lambda w, t: length(U - np.einsum('kfjd,j->kfd', X, w) - t * S).mean()
z650, z1300 = average_slope(650), average_slope(1300); s, w, eta = path_slope(651 / 1300)
print('   identical versions: slope %.6f at 1300 training windows, %.6f at 650 -> halving rule %.6f, truth 0' % (z1300, z650, 2 * z1300 - z650))
print('   651 against 649 windows: weight %.5f, slope %.5f, that opponent is %.5f mm from the best; gain along the path %.5f at a tenth of the swap, %.5f at the whole swap' % (w[0], s, pop(w, 0) - pop(0 * w, 0), pop(w, 0) - pop(w - .1 * eta, .1), pop(w, 0) - pop(w - eta, 1.)))
print('   versions differ: halving rule %.6f with endless windows, truth 0' % (-2 * 10 * (3 / np.sqrt(17) - 1) / 6))

print('2. gain <= own gap of the opponent + aim of the swap at the best opponent')
rng = np.random.default_rng(8); tried = broken = larger = aimless = 0; tight = 1e9
for _ in range(400):
    m, p = 120, 3; Xr = rng.normal(size=(m, p, 2)) * rng.choice([20., 60., 150.]); u = move(Xr, rng.normal(size=p) * .5) + rng.normal(size=(m, 2)) * rng.choice([30., 100., 300.]); best, R = fit(u, Xr); e = u - move(Xr, best); z = e / length(e)[:, None]
    for _ in range(25):
        b = best + rng.normal(size=p) * rng.choice([.02, .2, .6]); v = best + rng.normal(size=p) * rng.choice([.02, .2, .6]); d = rng.normal(size=(m, 2)) * rng.choice([5., 40.]) + z * rng.choice([0., 5., 20.])
        B, V = length(u - move(Xr, b)).mean(), length(u - move(Xr, v) - d).mean(); gap, aim = B - R, (z * d).sum(-1).mean(); tried += 1; broken += B - V > gap + aim + 1e-6; tight = min(tight, gap + aim - (B - V))
        if B - V > gap: larger += 1; aimless += aim <= 0
print('   %d combinations, broken %d times (closest %.4f mm); gain larger than the gap in %d, the swap without aim in %d of those' % (tried, broken, tight, larger, aimless))
u = rng.normal(size=(500, 2)) * 100; d = .3 * u + rng.normal(size=(500, 2)) * 30; print('   opponent that does nothing: gain %.4f <= aim %.4f, the frozen inequality' % (length(u).mean() - length(u - d).mean(), (u / length(u)[:, None] * d).sum(-1).mean()))

print('3. hand examples: two folds, one window each, targets (2,1) and (0,1), direct correction (1,0)')
u = np.array([[2., 1.], [0., 1.]]); one = np.array([[1., 0.], [1., 0.]]); base = np.array([[0., 0.], [2., 0.]]); part = one; d = np.array([[0., .5], [0., .5]]); cols = lambda *c: np.stack(c, 1)
B, V = length(u - base).mean(), length(u - part - d).mean(); w, R = fit(u, cols(one, base, part), nonneg=(1, 2)); R2 = fit(u, cols(one, base, part))[1]; RF = np.mean([fit(u[i:i + 1], cols(one)[i:i + 1])[1] for i in (0, 1)]); e = u - one
print('   B %.5f, V %.5f, gain %.5f = won back %.5f + left over %.5f; aim of the swap at the best opponent %.5f' % (B, V, B - V, B - R, R - V, (e / length(e)[:, None] * d).sum(-1).mean()))
print('   must fail, trained base allowed a negative weight: left over %.5f, the same as one weight per fold %.5f' % (R2 - V, RF - V))
lucky = np.array([[2., 0.], [0., 0.]]); V0 = length(u - lucky).mean(); print('   swap set to zero, direct part (2,0) and (0,0): left over %.5f; must fail, that part not given to the opponent: %.5f' % (fit(u, cols(one, base, lucky), nonneg=(1, 2))[1] - V0, fit(u, cols(one, base), nonneg=(1,))[1] - V0))
again = fit(u[[0, 0]], cols(one, base, part)[[0, 0]], nonneg=(1, 2))[0]; diff = length(u - move(cols(one, base, part), again)) - length(u - part - d)
print('   opponent re-tuned on a draw with the first window twice, brought back to both windows: %.5f; must fail, scored on the draw %.5f, not re-tuned %.5f' % (diff.mean(), diff[0], R - V))
line = np.array([[0., 0.], [0., 0.], [3., 0.]]); step = np.ones((3, 1, 2)) * [1., 0.]; square = np.array([line[:, 0].mean()])
print('   order: base left alone %.5f, best %.5f; must fail, squared error %.5f, third window counted three times %.5f' % (length(line).mean(), fit(line, step)[1], length(line - move(step, square)).mean(), length(line - move(step, fit(line, step, c=np.array([1., 1., 3.]))[0])).mean()))
amp, share = np.array([.6, .6, .6, 1., 1.]), np.array([2 / 3, 1 / 3, 1., 1.])  # Codex's five folds: the swap repeats the first correction at a steady scale
rows = lambda a, k: np.array([[a, 0.], [0., 0.], [0., 0.]]) if k == 0 else np.array([[0., 0.], [a if k == 1 else 0., 0.], [a if k == 2 else 0., 0.]])
sw = np.array([[1., 0.], [0., 0.], [0., 0.]]); tar = np.tile([1., .1], (3, 1)); tr = [np.stack([rows(a, 0), rows(.98, 1), rows(.98, 2), sw], 1) for a in (.6, 1.)]; ev = [np.stack([rows(a, 0), rows(1., 1), rows(1., 2), sw], 1) for a in amp]
ut, Xt, ct = np.concatenate([tar, tar]), np.concatenate(tr), np.repeat([2 / 3, 1 / 3], 3); wb = fit(ut, Xt[:, :3], nonneg=(0, 1, 2), c=ct)[0]; wv = fit(ut, Xt, nonneg=(0, 1, 2, 3), c=ct, w=[0., 1., 1., 1.])[0]; ue, Xe = np.tile(tar, (5, 1)), np.concatenate(ev)
B, V = length(ue - move(Xe[:, :3], wb)).mean(), length(ue - move(Xe, wv)).mean(); Z = np.concatenate([Xe[:, :3], np.stack([move(Xe[:, :3], wb), move(Xe[:, :3], wv[:3])], 1)], 1); RF = np.mean([fit(tar, x[:, :3])[1] for x in ev])
print("   Codex's five folds: gain %.5f, left over against one common set %.5f, against one set per fold %.5f" % (B - V, fit(ue, Z, nonneg=(3, 4))[1] - V, RF - V))


def cell(seed, k, kind='signal', n=3247, F=6):
    """prior signal g, own-window signal g2 of strength k that only the swap sees; columns: along the path, across it, a fixed-size step, the swap.
    'copy': the swap is the first direct correction plus half the third; 'reversed': the first correction with its sign turned, where its best weight is below zero;
    'valley': three frame types, the first correction can be moved a long way at almost no cost, the swap has no direction at the best weights"""
    r = np.random.default_rng(seed)
    if kind == 'valley':
        fold, grp = r.integers(0, 5, n), r.integers(0, 2, n); T = r.choice([1, -1], n); u, Q = np.zeros((n, 3, 2)), np.zeros((n, 3, 4, 2)); u[:, 0, 0] = 200 + 100 * T; u[:, 0, 1] = 10; Q[:, 0, 0] = [200, 0]; Q[:, 0, 3] = [120, 60]; u[:, 1] = [100, 200]; Q[:, 1, 1] = [0, 200]; Q[:, 1, 3] = [-6 / np.sqrt(1.01), 0]; u[:, 2] = [200, 100]; Q[:, 2, 2] = [200, 0]
        return u, Q, fold, grp
    st = np.linspace(1 / F, 1, F); size = np.exp(r.normal(np.log(170), .9, n)); g = r.normal(size=n); g2 = r.normal(size=n); v = np.stack([r.normal(size=n), .5 * r.normal(size=n)], -1); v[:, 0] += (-.10 if kind == 'reversed' else .10) * g + k * g2; v /= length(v)[:, None]
    bend = r.normal(size=(n, 1, 2)) * .35 * np.linspace(-1, 1, F)[None, :, None]; u = (size * np.abs(r.normal(1, .25, n)))[:, None, None] * (st[None, :, None] * v[:, None] + bend); col = lambda a, ax: np.eye(2)[ax][None, None] * (a * size)[:, None, None] * st[None, :, None]
    lat, own, gate = r.normal(size=n), r.normal(size=n), r.random(n) < .6; one, two, three = col(.08 * g, 0), col(.03 * lat, 1), col(.06 * np.sign(g) * (np.abs(g) > 1), 0); swap = {'signal': col((.08 * g + k * .9 * g2 + .05 * own) * gate, 0), 'copy': one + .5 * three, 'reversed': -one}[kind]
    return u, np.stack([one, two, three, swap], 2), r.integers(0, 5, n), (r.random(n) < .3).astype(int)


flat = lambda a, i: a[i].reshape((-1,) + a.shape[2:])
errs = lambda u, Z, i, w: length(u[i] - np.einsum('nfjd,j->nfd', Z[i][:, :, :len(w)], w)).mean(1)


def trained(u, Q, fold, grp):
    """out-of-fold errors of the base B and of base plus swap V, the opponent's five columns Z, and the error P of one hindsight set per fold"""
    n, F = u.shape[:2]; B, V, P = np.zeros((3, n)); Z = np.zeros((n, F, 5, 2)); Z[:, :, :3] = Q[:, :, :3]
    for a, s in itertools.product(range(5), (0, 1)):
        tr, sc = np.flatnonzero((fold != a) & (grp == s)), np.flatnonzero((fold == a) & (grp == s)); wb = fit(flat(u, tr), flat(Q[:, :, :3], tr), nonneg=(0, 1, 2))[0]; wv = fit(flat(u, tr), flat(Q, tr), nonneg=(0, 1, 2, 3), w=np.r_[wb, 0.])[0]
        B[sc], V[sc], P[sc] = errs(u, Q, sc, wb), errs(u, Q, sc, wv), errs(u, Q, sc, fit(flat(u, sc), flat(Q[:, :, :3], sc), w=wb)[0]); Z[sc, :, 3] = np.einsum('nfjd,j->nfd', Q[sc][:, :, :3], wb); Z[sc, :, 4] = np.einsum('nfjd,j->nfd', Q[sc][:, :, :3], wv[:3])
    return B, V, P, Z


def retuned(u, Z, grp, start, c=None):
    """per-window errors, on the windows as they are, of the opponent tuned on the answers with window weights c; one weight set per speed group"""
    out = np.zeros(len(u)); ws = []
    for s in (0, 1): i = np.flatnonzero(grp == s); ws.append(fit(flat(u, i), flat(Z, i), nonneg=(3, 4), w=start[s], c=None if c is None else np.repeat(c[i], u.shape[1]))[0]); out[i] = errs(u, Z, i, ws[-1])
    return out, ws


low = lambda a: a.mean(-1) - 1.96 * a.std(-1) / np.sqrt(a.shape[-1])


def show(name, k, kind, cells):
    big = [cell(800 + s, k, kind, n=60000) for s in range(3)]; best = np.mean([fit(flat(u, slice(None)), flat(q[:, :, :3], slice(None)), eps=.1)[0] for u, q, _, _ in big], 0); r = []
    for i in range(cells): u, Q, fold, grp = cell(20000 + i, k, kind); B, V, P, Z = trained(u, Q, fold, grp); R = retuned(u, Z, grp, [np.r_[0, 0, 0, 1., 0]] * 2)[0]; r.append([(B - V).mean(), low(B - V), (R - V).mean(), (P - V).mean(), (B - errs(u, Q, slice(None), best)).mean()])
    r = np.array(r); ok = r[:, 1] > 0
    print('   %s, %d cells: mean gain %.3f, band above zero in %d; true debt %.3f; won back by one common set %.3f, by one per fold %.3f; left over positive among the %d: common %d, per fold %d' % (name, cells, r[:, 0].mean(), ok.sum(), r[:, 4].mean(), (r[:, 0] - r[:, 2]).mean(), (r[:, 0] - r[:, 3]).mean(), ok.sum(), (r[ok, 2] > 0).sum(), (r[ok, 3] > 0).sum()), flush=True)


print('4. cells of realistic size: 3247 windows, 6 frames, five folds, two speed groups; trained weights >= 0, learned on the other four folds')
for k in (0., .15, .2): show('own-window signal %.2f' % k, k, 'signal', 40)
print('5. swaps that are direct corrections in disguise')
show('swap = first direct correction + half the third', 0., 'copy', 40); show('swap = first direct correction reversed, its best weight is below zero', 0., 'reversed', 40)
print('6. lower end of what is left over: 60 opponents re-tuned on resampled scenes, plus the best, the base and the direct part')
for name, k, kind, cells in (('flat valley, no direction', 0., 'valley', 60), ('own-window signal 0.20', .2, 'signal', 30), ('own-window signal 0.30', .3, 'signal', 15)):
    r = []
    for i in range(cells):
        u, Q, fold, grp = cell(30000 + i, k, kind); n = len(u); B, V, P, Z = trained(u, Q, fold, grp); R, ws = retuned(u, Z, grp, [np.r_[0, 0, 0, 1., 0]] * 2); draw = np.random.default_rng(i); inside, rows_ = [], [R - V, B - V, errs(u, Z, slice(None), [0, 0, 0, 0, 1.]) - V]
        for _ in range(60): c = draw.multinomial(n, np.full(n, 1 / n)).astype(float); a = retuned(u, Z, grp, ws, c)[0] - V; rows_.append(a); inside.append(c @ a / n)
        r.append([low(B - V), (R - V).mean(), low(R - V), low(np.array(rows_)).min(), np.quantile(inside, .025)])
    r = np.array(r); print('   %s, %d batches: gain passes %d; left over positive %d; lower end above zero: weights kept %d, every opponent beaten %d, quantile of the re-tuned differences %d' % ((name, cells) + tuple((r > 0).sum(0))), flush=True)
print('done in %d s' % (time.time() - t0))
