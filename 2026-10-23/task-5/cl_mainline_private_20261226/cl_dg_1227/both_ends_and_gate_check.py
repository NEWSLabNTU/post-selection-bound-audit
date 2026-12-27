"""Checks behind supplement 03, tenth edition. Synthetic numbers only, numpy only. Needs debt_ledger_check.py beside it (solver and cells are taken from there, unchanged).
1  Codex's counterexample to the ninth edition: the weight set that is worst for "mean - 1.96 se" is not the one that is worst for the 2.5% percentile of the draws.
2  Both ends. Left: on every draw the opponent is re-tuned to the optimum of that draw. Right: the lowest lower end among fixed opponents found. The family's true lowest lies between them.
3  The gate. A swap that knows nothing the prior does not know, but fires more often. An opponent that may only change its weights is left behind; one that also holds the ungated full correction is not.
4  The chain with a direction that truly meets the constraints: left over <= aim + solver gap, aim <= new move; and the new move cannot be lowered for all targets: the gain comes up to it as the target nears the swapped forecast.
5  Time at the size of a real cell, five and seven columns.
Residual = target minus calibrated output; lengths in mm; every error is a mean over frames."""
import hashlib, itertools, os, sys, time
import numpy as np

here = os.path.dirname(os.path.abspath(__file__)); raw = open(os.path.join(here, 'debt_ledger_check.py'), 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'
old = raw.decode('utf8').splitlines(); exec('\n'.join(old[8:38] + old[99:131]))  # length, move, fit, cell, flat, errs, trained, retuned
t0 = time.time(); Z95 = 1.96; quarter = lambda x: np.quantile(x, .025)
print(sys.version.split()[0], np.__version__)

print('1. counterexample: 3,247 scenes, 8 rare; one direct column that matters; the swap matches its half of the frames exactly')
n = 3247; U = np.zeros((2, 30, 2)); X = np.zeros((2, 30, 1, 2)); D = np.zeros((2, 30, 2)); U[:, :15, 0] = [[0.], [646.65]]; X[:, :15, 0, 0] = [[2.75], [646.65]]; U[:, 15:, 1] = D[:, 15:, 1] = [[.025], [.023]]  # row 0 ordinary, row 1 rare
gap = lambda w: length(U - w * X[:, :, 0]).mean(1) - length(U - D).mean(1); best = {}


def on_draw(k):
    """lowest mean gap any weight reaches when the rare scenes are drawn k times, and that weight"""
    if k not in best: w = fit(U.reshape(-1, 2), X.reshape(-1, 1, 2), c=np.repeat([n - k, float(k)], 30))[0][0]; best[k] = (([n - k, k] @ gap(w)) / n, w)
    return best[k]


counts = np.random.default_rng(12).binomial(n, 8 / n, 2000); mix = lambda w, k: ((n - k) * gap(w)[0] + k * gap(w)[1]) / n; formula = lambda w: mix(w, 8) - Z95 * abs(gap(w)[1] - gap(w)[0]) * np.sqrt(8 / n * (1 - 8 / n) / n)
for w in (0., 1.): print('   weight %.0f: mean %+.6f, mean - 1.96 se %+.6f, percentile of 2,000 draws %+.6f' % (w, mix(w, 8), formula(w), quarter(mix(w, counts))))
diag = np.array([on_draw(k)[0] for k in counts]); fixed = min(quarter(mix(on_draw(k)[1], counts)) for k in set(counts)); print('   both ends: left %+.6f, right %+.6f; the opponent draws level or wins in %.1f%% of the draws -> not written as "no weight set catches up"' % (quarter(diag), fixed, 100 * (diag <= 0).mean()))


def both(u, Z, grp, V, draws, plus):
    """plus: append the ungated full correction (last columns of Z). returns point, left end, right end, weights"""
    m, F = u.shape[:2]; cols = list(range(5)) + (list(range(5, Z.shape[2])) if plus else []); K = [np.flatnonzero(grp == s) for s in (0, 1)]; P = [(flat(u, i), flat(Z[:, :, cols], i)) for i in K]
    w = [min((fit(a, b, nonneg=(3, 4), w=[float(q == j) for q in range(len(cols))]) for j in (3, 4)), key=lambda q: q[1])[0] for a, b in P]
    err = lambda ws: sum((np.bincount(i, length(a - move(b, x)).reshape(-1, F).mean(1), m) for (a, b), i, x in zip(P, K, ws)))
    low, sets = [], []
    for c in draws:
        x = [fit(a, b, nonneg=(3, 4), w=y, c=np.repeat(c[i], F)) for (a, b), i, y in zip(P, K, w)]; low.append(sum(q[1] * c[i].sum() for q, i in zip(x, K)) / m - c @ V / m); sets.append([q[0] for q in x])
    low = np.array(low); near = np.argsort(low)[:40]; right = min(quarter(draws @ (err(x) - V) / m) for x in [w] + [sets[j] for j in near]); return (err(w) - V).mean(), quarter(low), right, w


print('2. cell 30011 of the ninth edition (own-window signal 0.20), 1,000 draws')
u, Q, fold, grp = cell(30011, .20, 'signal'); B, V, P, Z = trained(u, Q, fold, grp); draws = np.random.default_rng(30011).multinomial(len(u), np.full(len(u), 1 / len(u)), size=1000).astype(float); t = time.time(); r = both(u, Z, grp, V, draws, False)
print('   left over %.4f, left end %+.4f, right end %+.4f; ninth edition: list +0.0180, formula -0.0066; %.0f s' % (r[0], r[1], r[2], time.time() - t))

print('3. the gate')
hu = np.array([[1., 0.], [1., 0.]]); gated = np.array([[1., 0.], [0., 0.]]); opened = np.array([[1., 0.], [1., 0.]]); swap = np.array([[0., 0.], [1., 0.]]); five = np.stack([gated, gated, gated], 1); seven = np.stack([gated, gated, gated, opened], 1)
print('   hand example: two windows, target (1,0) in both; the correction fires in the first only, the swap in the second: weights only %.5f left over, with the ungated correction %.5f; new move %.5f and %.5f' % (fit(hu, five, nonneg=(1, 2))[1], fit(hu, seven, nonneg=(1, 2))[1], fit(gated + swap, five, nonneg=(1, 2))[1], fit(gated + swap, seven, nonneg=(1, 2))[1]))


def gatecell(seed, k, n=3247, F=3):
    """prior signal g, own-window signal g2 of strength k. direct corrections fire when |g| > 1.3; the swap steps along g plus what it knows of g2, in every window. columns: along, across, fixed step, swap, ungated along, ungated across"""
    r = np.random.default_rng(seed); st = np.linspace(1 / F, 1, F); size = np.exp(r.normal(np.log(170), .9, n)); g, g2, lat = r.normal(size=(3, n)); v = np.stack([r.normal(size=n), .5 * r.normal(size=n)], -1); v[:, 0] += .25 * g + k * g2; v /= length(v)[:, None]
    u = (size * np.abs(r.normal(1, .25, n)))[:, None, None] * (st[None, :, None] * v[:, None] + r.normal(size=(n, 1, 2)) * .35 * np.linspace(-1, 1, F)[None, :, None]); on = np.abs(g) > 1.3; col = lambda a, ax: np.eye(2)[ax][None, None] * (a * size)[:, None, None] * st[None, :, None]
    along, across, step = .12 * g, .03 * lat, .06 * np.sign(g); return u, np.stack([col(along * on, 0), col(across * on, 1), col(step * on, 0), col(.10 * g + k * .9 * g2 + .05 * r.normal(size=n), 0)], 2), np.stack([col(along, 0), col(across, 1)], 2), r.integers(0, 5, n), (r.random(n) < .3).astype(int)


for k in (0., .3):
    out = []
    for i in range(4):
        u, Q, C, fold, grp = gatecell(500 + i, k); B, V, P, Z = trained(u, Q, fold, grp); Z = np.concatenate([Z, C], 2); draws = np.random.default_rng(i).multinomial(len(u), np.full(len(u), 1 / len(u)), size=200).astype(float); out.append([(B - V).mean(), quarter(draws @ (B - V) / len(u))] + list(both(u, Z, grp, V, draws, False)[:3]) + list(both(u, Z, grp, V, draws, True)[:3]))
    o = np.array(out); print('   own-window signal %.1f, 4 cells, 200 draws: gain %.2f, passes %d | weights only: left over %.2f, left end above zero %d | ungated correction added: left over %.2f, left end above zero %d; largest distance between the two ends %.3f' % (k, o[:, 0].mean(), (o[:, 1] > 0).sum(), o[:, 2].mean(), (o[:, 3] > 0).sum(), o[:, 5].mean(), (o[:, 6] > 0).sum(), max((o[:, 4] - o[:, 3]).max(), (o[:, 7] - o[:, 6]).max())), flush=True)

print('4. the chain with a direction that meets the constraints')


def direction(e, X, nonneg, eps=1e-3):
    """unit-or-shorter direction per row, orthogonal to the free columns, inner product <= 0 with the columns kept >= 0"""
    z0 = e / np.sqrt((e * e).sum(-1) + eps ** 2)[:, None]; pos = np.isin(np.arange(X.shape[1]), nonneg); on = ~pos
    for _ in range(X.shape[1] + 1):
        z = z0.copy()
        if on.any(): Y = X[:, on]; z -= move(Y, np.linalg.lstsq(np.einsum('mjd,mkd->jk', Y, Y), np.einsum('mjd,md->j', Y, z0), rcond=None)[0])
        bad = pos & ~on & (np.einsum('mjd,md->j', X, z) > 1e-12)
        if not bad.any(): break
        on |= bad
    return z / max(1., length(z).max())


rng = np.random.default_rng(10); worst = np.full(4, -1e9); gaps = []
for _ in range(2000):
    m = 150; X = rng.normal(size=(m, 3, 2)) * rng.choice([20., 60., 150.]); X = np.concatenate([X, np.stack([move(X, rng.normal(size=3)) * rng.choice([1., .5], m)[:, None] for _ in range(2)], 1)], 1); u = move(X, np.r_[rng.normal(size=3) * .5, 0, 0]) + rng.normal(size=(m, 2)) * rng.choice([30., 100., 300.])
    w, R = fit(u, X, nonneg=(3, 4)); z = direction(u - move(X, w), X, (3, 4)); delta = R - (z * u).sum(-1).mean(); v = X[:, 4] + rng.normal(size=(m, 2)) * rng.choice([2., 10., 40.]) + z * rng.choice([0., 4., 15.]); left = R - length(u - v).mean(); aim = (z * v).sum(-1).mean(); new = fit(v, X, nonneg=(3, 4))[1]
    inner = np.einsum('mjd,md->j', X, z) / m; worst = np.maximum(worst, [left - aim - delta, aim - new, max(np.abs(inner[:3]).max(), inner[3:].max()), length(z).max() - 1]); gaps.append(delta)
print('   2,000 problems: left over - aim - gap at most %.1e, aim - new move at most %.1e; constraints broken by at most %.1e, length over one by at most %.1e; solver gap at most %.1e mm' % (worst[0], worst[1], worst[2], worst[3], max(gaps)))
s = .001 / np.hypot(.001, .001); print('   smoothed direction, one frame, target = swap = (0.001, 0), only "do nothing" to imitate with: gain %.6f, aim %.6f, gap %.6f, aim + gap %.6f' % (.001, .001 * s, .001 - .001 * s, .001))
noise = rng.normal(size=v.shape); print('   last of those problems, target moved towards the swapped forecast: gain over new move ' + ', '.join('%.4f at %g mm' % ((fit(v + t * noise, X, nonneg=(3, 4))[1] - length(t * noise).mean()) / new, t) for t in (1000., 100., 10., 1., .01)))

print('5. time at the size of a real cell: 3,247 windows, 30 frames, three seeds, two speed groups')
r = np.random.default_rng(3); n, F, G = 3247, 30, 3; st = np.linspace(1 / F, 1, F); size = np.exp(r.normal(np.log(170), .9, n)); g = r.normal(size=n); v = np.stack([r.normal(size=n), .5 * r.normal(size=n)], -1); v[:, 0] += .1 * g; v /= length(v)[:, None]; grp = (r.random(n) < .3).astype(int); K = [np.flatnonzero(grp == s) for s in (0, 1)]
col = lambda a, ax: np.eye(2)[ax][None, None] * (a * size)[:, None, None] * st[None, :, None]; U, Z = [], []
for s in range(G):
    q = np.random.default_rng(s); U.append((size * np.abs(q.normal(1, .25, n)))[:, None, None] * (st[None, :, None] * v[:, None] + q.normal(size=(n, 1, 2)) * .35 * np.linspace(-1, 1, F)[None, :, None])); a, b = .08 * g + .02 * q.normal(size=n), .03 * q.normal(size=n); on = np.abs(g) > .8; X = np.stack([col(a * on, 0), col(b * on, 1), col(.06 * np.sign(g) * (np.abs(g) > 1), 0)], 2); fo = q.integers(0, 5, n)
    Z.append(np.concatenate([X] + [np.einsum('nfjd,nj->nfd', X, (m + .3 * q.normal(size=(5, 3)))[fo])[:, :, None] for m in (1., .9)] + [np.stack([col(a, 0), col(b, 1)], 2)], 2))
draws = r.multinomial(n, np.full(n, 1 / n), size=6).astype(float)
for p in (5, 7):
    full = [[fit(flat(U[s], i), flat(Z[s][:, :, :p], i), nonneg=(3, 4))[0] for i in K] for s in range(G)]; data = [[(flat(U[s], i), flat(Z[s][:, :, :p], i)) for i in K] for s in range(G)]; t = time.time()
    for c in draws: [fit(*data[s][j], nonneg=(3, 4), w=full[s][j], c=np.repeat(c[K[j]], F)) for s in range(G) for j in (0, 1)]
    dt = (time.time() - t) / len(draws); print('   %d columns: one draw %.2f s, 2,000 draws %.0f min on one core' % (p, dt, dt * 2000 / 60))
print('done in %d s' % (time.time() - t0))
