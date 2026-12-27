"""Checks behind supplement 03, ninth edition. Synthetic numbers only, numpy only. Needs debt_ledger_check.py beside it (solver and cells are taken from there, unchanged).
1  Codex's tie in property 27.
2  Codex's list example (2,003 opponents pass, a mixture of two does not): with 400,000 draws the mixture passes too, so its sign was the noise of 2,000 draws.
3  The chain: left over <= aim <= new move, and left over >= aim - remainder, with solved optima; hand example.
4  The signed inheritance rule (training gain <= 1e-6 mm keeps the base) removes rounding passes when the swap is a mixture of direct corrections.
5  Cells of realistic size: lowest lower end over the whole family against a list of 60 re-tuned opponents, with cells that the list alone would let through.
6  Time of one descent at the size of a real cell.
Residual = target minus prediction; lengths in mm; every error is a mean over frames."""
import hashlib, itertools, os, sys, time
import numpy as np

here = os.path.dirname(os.path.abspath(__file__)); raw = open(os.path.join(here, 'debt_ledger_check.py'), 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'
old = raw.decode('utf8').splitlines(); exec('\n'.join(old[8:38] + old[99:131]))  # length, move, fit, cell, flat, errs, trained, retuned
t0 = time.time(); Z95 = 1.96
low = lambda a: a.mean() - Z95 * a.std() / np.sqrt(len(a))


def descent(err, tune, V, w, n, tol=1e-6, steps=200):
    """lowest lower end over all weight sets, from one start. mean - 1.96 se equals the smallest reweighted mean when scene weights move inside a ball,
    so take the scene weights that favour the opponent most, re-tune it for them, repeat until the lower end stops falling"""
    f, k = low(err(w) - V), 0
    for k in range(steps):
        a = err(w) - V; c = np.maximum(1 - Z95 / np.sqrt(n) * (a - a.mean()) / (a.std() + 1e-300), 0.); new = tune(c, w); fn = low(err(new) - V)
        if fn > f - tol: break
        f, w = fn, new
    return f, w, k


print(sys.version.split()[0], np.__version__)
print('1. tie: opponent re-tuned on the first window drawn twice, weight 2 on the direct correction, any weight on the base; error on the draw is 1 for each')
for beta in (0., .1, 1.): print('   weight on base %.1f: back on both windows %.5f' % (beta, (1 + np.hypot(2 + 2 * beta, 1)) / 2 - np.sqrt(1.25)))
u = np.array([[2., 1.], [0., 1.]]); one = np.array([[1., 0.], [1., 0.]]); base = np.array([[0., 0.], [2., 0.]]); part = one.copy(); d = np.array([[0., .5], [0., .5]]); C = np.stack([one, base, part], 1); V = length(u - part - d)

print('2. 3,200 scenes of 32 types, 18 weights; gain set to +0.0094014 mm as in his file')
rng = np.random.default_rng(270812); n = 3200; S = np.array([[(-1) ** (bin(i & j).count('1')) for j in range(1, 10)] for i in range(16)])[None].repeat(2, 0)
draws = rng.multinomial(n, np.full(32, 1 / 32), size=2000).reshape(2000, 2, 16); gain = .009401401910577437


def best_shift(c):
    p = (c[:, :, None] * (S > 0)).sum(1) / c.sum(1, keepdims=True); lo, hi = -np.ones_like(p), np.ones_like(p)
    for _ in range(60): m = (lo + hi) / 2; g = p * (m - 1) / np.hypot(m - 1, 1) + (1 - p) * (m + 1) / np.hypot(m + 1, 1); lo, hi = np.where(g < 0, m, lo), np.where(g < 0, hi, m)
    return (lo + hi) / 2


loss = lambda t: ((np.hypot(S - t[:, None, :], 1) - np.sqrt(2)).sum(-1) * 10).ravel(); drawn = lambda t: np.quantile(draws.reshape(2000, -1) @ loss(t) / n, .025) + gain
sets = [best_shift(x.astype(float)) for x in draws] + [np.zeros((2, 9))]; ends = np.array([drawn(t) for t in sets]); probe = sets[311] * .5; t = sets[ends.argmin()]; f = np.inf
for _ in range(400):
    x = loss(t); fn = x.mean() - Z95 * x.std() / np.sqrt(n)
    if fn > f - 1e-12: break
    f = fn; keep = t; t = best_shift(np.maximum(1 - Z95 / np.sqrt(n) * (x - x.mean()) / x.std(), 0).reshape(2, 16))
fresh = np.random.default_rng(1); many = lambda t: np.mean([np.quantile(fresh.multinomial(n, np.full(32, 1 / 32), size=50000) @ loss(t) / n, .025) for _ in range(8)]) + gain
for name, t in (('lowest on the list', sets[ends.argmin()]), ('his mixture', probe), ('lowest of the family by the formula', keep)): print('   %-36s 2,000 draws %+.6f, 400,000 draws %+.6f, formula %+.6f' % (name, drawn(t), many(t), loss(t).mean() - Z95 * loss(t).std() / np.sqrt(n) + gain))

print('3. the chain, optimum solved, opponent with three free columns and two kept >= 0')
b1 = fit(u, C, nonneg=(1, 2)); e = u - move(C, b1[0]); z = e / length(e)[:, None]; v = part + d; h = v - move(C, b1[0]); far = lambda y, X, nn: fit(y, X, nonneg=nn)[1]
print('   hand example of property 25: left over %.5f <= aim %.5f <= new move %.5f; swap (0.5,0) instead: left over %.5f, new move %.5f; swap reversed: aim %.5f' % (b1[1] - V.mean(), (z * h).sum(-1).mean(), far(v, C, (1, 2)), b1[1] - length(u - part - [.5, 0]).mean(), far(part + [.5, 0], C, (1, 2)), (z * (part - d - move(C, b1[0]))).sum(-1).mean()))
rng = np.random.default_rng(9); worst = np.full(3, -1e9); share = []
for _ in range(2000):
    m = 150; X = rng.normal(size=(m, 3, 2)) * rng.choice([20., 60., 150.]); X = np.concatenate([X, np.stack([move(X, rng.normal(size=3)) * rng.choice([1., .5], m)[:, None] for _ in range(2)], 1)], 1); u = move(X, np.r_[rng.normal(size=3) * .5, 0, 0]) + rng.normal(size=(m, 2)) * rng.choice([30., 100., 300.])
    w, R = fit(u, X, nonneg=(3, 4)); e = u - move(X, w); r = np.sqrt((e * e).sum(-1) + 1e-6); z = e / r[:, None]; v = X[:, 4] + rng.normal(size=(m, 2)) * rng.choice([2., 10., 40.]) + z * rng.choice([0., 4., 15.]); h = v - move(X, w); left = R - length(u - v).mean()
    aim = (z * h).sum(-1).mean(); new = fit(v, X, nonneg=(3, 4))[1]; q = length(h); rest = np.minimum(q * q / (2 * r), 2 * q).mean(); worst = np.maximum(worst, [left - aim, aim - new, aim - rest - left]); share.append(left / new)
print('   2,000 problems: largest violation of left <= aim %.4f, aim <= new move %.4f, aim - remainder <= left %.4f mm (negative = holds with room)' % tuple(worst))


def cellrun(seed, k, kind, listed=60):
    u, Q, fold, grp = cell(seed, k, kind); n, F = u.shape[:2]; B, V, P, Z = trained(u, Q, fold, grp); plain = low(B - V); D = np.zeros((n, F, 2))
    for a, s in itertools.product(range(5), (0, 1)):  # the signed rule: keep the base when training gains at most 1e-6 mm
        tr, sc = np.flatnonzero((fold != a) & (grp == s)), np.flatnonzero((fold == a) & (grp == s)); wb = fit(flat(u, tr), flat(Q[:, :, :3], tr), nonneg=(0, 1, 2))[0]; wv = fit(flat(u, tr), flat(Q, tr), nonneg=(0, 1, 2, 3), w=np.r_[wb, 0.])[0]
        if (errs(u, Q, tr, wb) - errs(u, Q, tr, wv)).mean() <= 1e-6: V[sc] = B[sc]; Z[sc, :, 4] = Z[sc, :, 3]; wv = np.r_[wb, 0.]
        D[sc] = wv[3] * Q[sc][:, :, 3]
    tune = lambda c, w: retuned(u, Z, grp, w, c)[1]; err = lambda w: sum((np.bincount(np.flatnonzero(grp == s), errs(u, Z, np.flatnonzero(grp == s), w[s]), n) for s in (0, 1))); start = [np.r_[0, 0, 0, 1., 0]] * 2; w = tune(None, start); R = err(w); draw = np.random.default_rng(seed)
    pool = [tune(draw.multinomial(n, np.full(n, 1 / n)).astype(float), w) for _ in range(listed)]; low60 = min([low(R - V), low(B - V)] + [low(err(x) - V) for x in pool]) if listed else np.nan
    fam = min(descent(err, tune, V, s, n)[0] for s in [w, start, [np.r_[0, 0, 0, 0, 1.]] * 2] + pool[:10]); new = sum(fit(flat(Z[:, :, 4] + D, i), flat(Z, i), nonneg=(3, 4), w=[0, 0, 0, 0, 1.])[1] * len(i) for i in (np.flatnonzero(grp == s) for s in (0, 1))) / n
    aim = sum((lambda e, h: ((e / np.sqrt((e * e).sum(-1) + 1e-6)[:, None]) * h).sum() / F)(flat(u, i) - move(flat(Z, i), w[s]), flat(Z[:, :, 4] + D, i) - move(flat(Z, i), w[s])) for s, i in ((s, np.flatnonzero(grp == s)) for s in (0, 1))) / n
    return [(B - V).mean(), low(B - V), (R - V).mean(), low60, fam, plain, aim, new]


print('4. swap = first direct correction + half the third')
r = np.array([cellrun(20000 + i, 0., 'copy', 0) for i in range(40)]); print('   40 cells: band above zero without the signed rule %d, with it %d; new move %.6f mm' % ((r[:, 5] > 0).sum(), (r[:, 1] > 0).sum(), r[:, 7].max()))
print('5. lower end over the whole family (13 starts) against a list of 60 re-tuned opponents')
for name, k, kind, cells in (('no own-window signal', 0., 'signal', 6), ('flat valley, no direction', 0., 'valley', 10), ('own-window signal 0.20', .2, 'signal', 15), ('own-window signal 0.30', .3, 'signal', 6)):
    r = np.array([cellrun(30000 + i, k, kind) for i in range(cells)]); print('   %s, %d cells: gain passes %d, left over positive among them %d; lower end above zero: list %d, family %d; family lower than the list by %.3f on average, %.3f at most; means: left over %.3f <= aim %.3f <= new move %.3f' % (name, cells, (r[:, 1] > 0).sum(), ((r[:, 1] > 0) & (r[:, 2] > 0)).sum(), (r[:, 3] > 0).sum(), (r[:, 4] > 0).sum(), (r[:, 3] - r[:, 4]).mean(), (r[:, 3] - r[:, 4]).max(), r[:, 2].mean(), r[:, 6].mean(), r[:, 7].mean()), flush=True)
    for i in np.flatnonzero((r[:, 3] > 0) & (r[:, 4] <= 0)): print('      cell %d: the list alone lets it through, lowest %+.4f; the family does not, %+.4f' % (30000 + i, r[i, 3], r[i, 4]))

print('6. time at the size of a real cell: 3,247 windows, 30 frames, three seeds, two speed groups, five columns')
r = np.random.default_rng(3); n, F, G = 3247, 30, 3; st = np.linspace(1 / F, 1, F); size = np.exp(r.normal(np.log(170), .9, n)); g = r.normal(size=n); v = np.stack([r.normal(size=n), .5 * r.normal(size=n)], -1); v[:, 0] += .1 * g; v /= length(v)[:, None]; grp = (r.random(n) < .3).astype(int); K = [np.flatnonzero(grp == s) for s in (0, 1)]
col = lambda a, ax: np.eye(2)[ax][None, None] * (a * size)[:, None, None] * st[None, :, None]; U, Z = [], []
for s in range(G):
    q = np.random.default_rng(s); U.append((size * np.abs(q.normal(1, .25, n)))[:, None, None] * (st[None, :, None] * v[:, None] + q.normal(size=(n, 1, 2)) * .35 * np.linspace(-1, 1, F)[None, :, None])); X = np.stack([col(.08 * g + .02 * q.normal(size=n), 0), col(.03 * q.normal(size=n), 1), col(.06 * np.sign(g) * (np.abs(g) > 1), 0)], 2); fo = q.integers(0, 5, n)
    Z.append(np.concatenate([X] + [np.einsum('nfjd,nj->nfd', X, (m + .3 * q.normal(size=(5, 3)))[fo])[:, :, None] for m in (1., .9)], 2))
V = np.mean([length(U[s] - Z[s][:, :, 4] - col(.05 * g, 0)).mean(1) for s in range(G)], 0); PU = [[flat(U[s], i) for i in K] for s in range(G)]; PZ = [[flat(Z[s], i) for i in K] for s in range(G)]
tune = lambda c, w: [[fit(PU[s][j], PZ[s][j], nonneg=(3, 4), w=w[s][j], c=None if c is None else np.repeat(c[K[j]], F))[0] for j in (0, 1)] for s in range(G)]


def err(w):
    e = np.zeros(n)
    for s, j in itertools.product(range(G), (0, 1)): e[K[j]] += length(PU[s][j] - move(PZ[s][j], w[s][j])).reshape(-1, F).mean(1) / G
    return e


t = time.time(); w = tune(None, [[np.r_[0, 0, 0, 1., 0]] * 2] * G); t1 = time.time() - t; t = time.time(); out = [descent(err, tune, V, s, n) for s in (w, [[np.r_[0, 0, 0, 1., 0]] * 2] * G, [[np.r_[0, 0, 0, 0, 1.]] * 2] * G)]
print('   one re-tuning %.1f s; three descents %.1f s in all, %s steps, ends %s' % (t1, time.time() - t, [o[2] for o in out], ['%.4f' % o[0] for o in out]))
print('done in %d s' % (time.time() - t0))
