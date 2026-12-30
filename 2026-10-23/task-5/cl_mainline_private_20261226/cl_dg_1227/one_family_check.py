"""Checks behind supplement 03, thirteenth edition. Synthetic numbers only, numpy only. Needs debt_ledger_check.py, split_and_certify_check.py and raw_column_bound_check.py beside it.
1  Codex's cases against the twelfth edition: a mixture column that was rounded when it was stored, three columns of which one is nearly the sum of the others, two columns apart in the last digit, a column in extreme units.
2  The bound with a verified inverse in place of a computed eigenvalue, on random problems; the short bound for two axes that never overlap.
3  Two losses that both pass and a draw-wise minimum that does not; which rule keeps its level.
4  Cases in which own beats each of two substitutes but not a fixed mixture of them: one opponent that holds both sees it.
5  Three worlds with gates picked on the training folds, with that opponent.
6  Aim: a direction that is not exactly allowed, with the charge that covers it. Width with row weights.
7  Time at the size of a real cell.
Residual = target minus calibrated output; lengths in mm; every error is a mean over frames."""
import hashlib, itertools, os, sys, time
from fractions import Fraction as Q
import numpy as np

here = os.path.dirname(os.path.abspath(__file__)); text = {}
for name, sha in (('debt_ledger_check.py', '79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'), ('split_and_certify_check.py', 'bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75'), ('raw_column_bound_check.py', '18ec31e76ad098b7abdba5dd3d5f852a0bc8800a48d2dcbc6e001acdcf337967')):
    raw = open(os.path.join(here, name), 'rb').read(); assert hashlib.sha256(raw).hexdigest() == sha, name; text[name] = raw.decode('utf8').splitlines()
exec('\n'.join(text['debt_ledger_check.py'][8:38]))  # length, move, fit


def taken(name, file='split_and_certify_check.py'):  # one function of an earlier script, as it stands
    ls = text[file]; i = next(k for k, l in enumerate(ls) if l.startswith('def %s(' % name)); return '\n'.join(ls[i:next((k for k in range(i + 1, len(ls)) if ls[k] and ls[k][0] not in ' '), len(ls))])


q025 = lambda x: np.quantile(x, .025); psum = lambda a: np.add.reduce(np.ascontiguousarray(a).ravel()); exec(taken('floor_of').replace('def floor_of', 'def edition11')); exec(taken('certify', 'raw_column_bound_check.py').replace('def certify', 'def edition12')); t0 = time.time(); print(sys.version.split()[0], np.__version__); line = lambda a: np.column_stack([a, np.zeros_like(a)])


def certify(u, X, w, nonneg=(), c=None, v=None, eps=1e-3):
    """a lower bound on the smallest mean length of u - Xw over all allowed weights, or 0 when none can be certified. The arrays are taken as exact binary numbers; no column is dropped but a zero one or an exact copy.
    For any z with |z| <= 1 and any allowed w: mean|u - Xw| >= <z,u> - sum_j w_j <z,X_j>. The products are measured on the columns as handed in, with a rounding allowance, and charged at the largest weights that a best w can have:
    it moves the output by at most 2 mean|u|, hence |weights| <= 2 mean|u| / sqrt(smallest row weight * smallest eigenvalue). With R near the inverse of the Gram matrix G and e = |I - RG| + allowance < 1 (row sums), that eigenvalue is at least (1 - e)/|R|."""
    m, p = X.shape[:2]; c = np.full(m, 1 / m) if c is None else c / c.sum(); on = c > 0; u, X, c = u[on], X[on], c[on]; m = len(u); size = psum(c * length(u)); free = ~np.isin(np.arange(p), nonneg); top = np.abs(X).max((0, 2)); use = []
    for j in np.argsort(~free, kind='stable'):
        if top[j] > 0 and not any(np.array_equal(X[:, j], X[:, k]) for k in use): use.append(j)
    out = dict(low=0., eigen=np.nan, charge=np.inf, aim=np.nan, aim_slack=np.inf, weight=0.); r = np.sqrt(c)[:, None]; e = u - move(X, w); z = z0 = (e / np.sqrt((e * e).sum(-1) + eps ** 2)[:, None] * r).ravel(); k = len(use); cost = 0.
    if k:
        Y = [np.ldexp(X[:, j], -np.frexp(top[j])[1]) for j in use]; s = [np.sqrt(psum(c[:, None] * y * y)) for y in Y]; Y = [y / a for y, a in zip(Y, s)]; pos = ~free[use]; A = np.stack([(y * r).ravel() for y in Y], 1); G = np.array([[psum(A[:, i] * A[:, j]) for j in range(k)] for i in range(k)]); out['weight'] = max(abs(w[j]) * a * 2. ** np.frexp(top[j])[1] for j, a in zip(use, s)) / max(size, 1e-300)
        try: R = np.linalg.inv(G)
        except np.linalg.LinAlgError: return out
        big = np.abs(R).sum(1).max(); err = np.abs(np.eye(k) - R @ G).sum(1).max() + big * (k * 1e-14 + k * k * 1e-15)
        if not err < .5: return out
        out['eigen'] = lam = (1 - err) / big; act = ~pos
        for _ in range(k + 1):
            z = z0.copy()
            if act.any():
                for _ in range(2): z -= A[:, act] @ np.linalg.solve(G[np.ix_(act, act)], A[:, act].T @ z)
            more = pos & ~act & (A.T @ z > 1e-12)
            if not more.any(): break
            act = act | more
    z = z.reshape(m, 2) / r; z /= max(1., length(z).max()) * (1 + 1e-14)
    if k: b = np.array([psum(c[:, None] * y * z) for y in Y]); slack = 1e-14 * np.array([psum(c[:, None] * np.abs(y * z)) for y in Y]); b = np.where(pos, np.maximum(b + slack, 0.), np.abs(b) + slack); cost = np.sqrt((b * b).sum()) * 2 / np.sqrt(c.min() * lam) * (1 + 1e-12)
    out['charge'] = cost * size; out['low'] = max(0., psum(c[:, None] * z * u) - 1e-14 * size - cost * size)
    if v is not None: out['aim'] = psum(c[:, None] * z * v[on]); out['aim_slack'] = (cost + 1e-14) * psum(c * length(v[on]))
    return out


def two_axes(u, X, w, c=None, eps=1e-3):
    """the same for two columns that never share a frame's direction (one only along, one only across). With s_j = mean|X_j| and a = |(<z,X_j>/s_j)|: |(s_j w_j)| <= mean|Xw| <= mean|u| + error(w), so every w has error >= (<z,u> - a mean|u|)/(1 + a). No largest weight, no eigenvalue."""
    assert not (X[:, 0] * X[:, 1]).any(); m = len(u); c = np.full(m, 1 / m) if c is None else c / c.sum(); e = u - move(X, w); z = e / np.sqrt((e * e).sum(-1) + eps ** 2)[:, None]; top = np.abs(X).max((0, 2)); a = 0.
    for j in (0, 1):
        if top[j] == 0: continue
        x = np.ldexp(X[:, j], -np.frexp(top[j])[1]); s = psum(c * np.abs(x).sum(1)); z = z - (psum(c[:, None] * x * z) / s) * np.sign(x)  # the product with this axis becomes zero up to rounding
    z /= max(1., length(z).max()) * (1 + 1e-14)
    for j in (0, 1):
        if top[j] > 0: x = np.ldexp(X[:, j], -np.frexp(top[j])[1]); a += ((abs(psum(c[:, None] * x * z)) + 1e-14 * psum(c[:, None] * np.abs(x * z))) / psum(c * np.abs(x).sum(1))) ** 2
    a = np.sqrt(a) * (1 + 1e-12); size = psum(c * length(u)); return max(0., (psum(c[:, None] * z * u) - 1e-14 * size - a * size) / (1 + a))


print('1. four cases in which an allowed weight reaches the target exactly, so the smallest error is 0')
g = np.ones(30); g[20:] += 2. ** -52; b = 3 * g; u = b.copy(); u[20:] += 1 / 32; assert all(Q(x) * (-3 * 2 ** 47) + Q(y) * (2 ** 47 + 1) == Q(t) for x, y, t in zip(g, b, u)); X = np.stack([line(g), line(b)], 1)
w1 = fit(line(u), X[:, :1])[0]; print('   mixture 3 x g rounded when stored: twelfth edition drops it (equal fold weights) and certifies %+.5f; kept, %.5f. The rounded part of the mixture is at most %.1e of it' % (edition12(line(u), X[:, :1], w1)['low'], certify(line(u), X, np.array([3., 0.]), (1,))['low'], max(abs(float((Q(y) - 3 * Q(x)) / Q(y))) for x, y in zip(g, b))))
X = np.zeros((30, 3, 2)); X[:, 0, 0] = X[:, 1, 1] = 1; X[:, 2] = 1; X[20::2, 2, 0] += 2. ** -52; X[21::2, 2, 1] += 2. ** -52; u = move(X, [-2. ** 47, -2. ** 47, 2. ** 47]); print('   third column nearly the sum of the first two, no pair closer than cosine 0.71: eleventh edition %+.5f, twelfth %.5f, here %.5f' % (edition11(u, X, np.zeros(3)), edition12(u, X, np.zeros(3))['low'], certify(u, X, np.zeros(3))['low']))
g = np.ones(30); g[20:] += 2. ** -52; X = np.stack([line(np.ones(30)), line(g)], 1); u = move(X, [-2. ** 47, 2. ** 47]); print('   two columns apart in the last digit: eleventh edition %+.5f, twelfth %.5f, here %.5f' % (edition11(u, X, np.zeros(2)), edition12(u, X, np.zeros(2))['low'], certify(u, X, np.zeros(2))['low']))
u, X = line(np.ones(30)), line(np.full(30, 2. ** -600))[:, None]; print('   one column of size 2^-600: twelfth edition %+.5f, here %.5f' % (edition12(u, X, np.zeros(1))['low'], certify(u, X, np.zeros(1))['low']))

print('2. random problems')
rng = np.random.default_rng(11); T = []
for _ in range(2000):
    m = 150; X = rng.normal(size=(m, 3, 2)) * rng.choice([20., 60., 150.]); X = np.concatenate([X, np.stack([move(X, rng.normal(size=3)) * rng.choice([1., .5], m)[:, None] for _ in range(2)], 1)], 1); u = move(X, np.r_[rng.normal(size=3) * .5, 0, 0]) + rng.normal(size=(m, 2)) * rng.choice([30., 100., 300.]); w, p = fit(u, X, nonneg=(3, 4)); f = certify(u, X, w, (3, 4)); T.append((p - f['low'], f['charge'], f['eigen'], abs(f['low'] - edition12(u, X, w, (3, 4))['low'])))
T = np.array(T); print('   2,000 of 150 frames, five columns: solver minus bound between %.1e and %.1e mm, charge at most %.1e mm, not certified %d, away from the twelfth edition by at most %.1e mm' % (T[:, 0].min(), T[:, 0].max(), T[:, 1].max(), np.isinf(T[:, 1]).sum(), T[:, 3].max())); T = []
for _ in range(2000):
    m = 150; X = np.zeros((m, 2, 2)); X[:, 0, 0] = rng.normal(size=m) * 10. ** rng.uniform(-9, 3); X[:, 1, 1] = rng.normal(size=m) * 10. ** rng.uniform(-9, 3); u = rng.normal(size=(m, 2)) * rng.choice([30., 300.]) + move(X / np.abs(X).max((0, 2))[None, :, None], rng.normal(size=2) * 50); X = X / np.abs(X).max((0, 2))[None, :, None] * 10. ** rng.uniform(-3, 3, 2)[None, :, None]; w, p = fit(u, X); T.append((p - two_axes(u, X, w), p - certify(u, X, w)['low']))
T = np.array(T); print('   2,000 with two axes that never overlap: solver minus the short bound between %.1e and %.1e mm, minus the general one between %.1e and %.1e mm' % (T[:, 0].min(), T[:, 0].max(), T[:, 1].min(), T[:, 1].max()))

print('3. two losses against two substitutes, 100 scenes, the same 2,000 draws')
q = np.random.default_rng(270013).binomial(100, .5, 2000); s = 2 * q / 100 - 1; a, b = .21 + s, .21 - s; print("   Codex's case: lower ends %.2f and %.2f, the smaller of these %.2f; lower end of the draw-wise minimum %.2f" % (q025(a), q025(b), min(q025(a), q025(b)), q025(np.minimum(a, b))))
r = np.random.default_rng(5)
for corr in (.9, 0., -.9):
    for name, th in (('both zero', (0, 0)), ('one zero, one large', (0, 9)), ('both 3', (3, 3))):
        L = np.array([[corr, np.sqrt(1 - corr ** 2)]]); say = []
        for _ in range(4000):
            x, d = r.normal(size=2), r.normal(size=(2, 1000)); x = np.array([x[0], L[0] @ x]) + th; d = np.stack([d[0], L[0] @ d]) + x[:, None]; say.append((min(q025(d[0]), q025(d[1])) > 0, q025(d.min(0)) > 0))
        print('   correlation %+.1f, true losses %s: says "better than both" %.3f with two separate ends, %.3f with the draw-wise minimum' % ((corr, name) + tuple(np.mean(say, 0))))

print('4. own swap against a mixture of the substitutes; O = improvement where no direct correction fired')
def show(name, u, P, D, S, groups=None, note=''):
    groups = np.zeros(len(u), int) if groups is None else groups; J = lambda e: length(e).mean(); O, Ob = J(u) - J(u - S), J(u) - J(u - D); dz = db = 0.
    for k in np.unique(groups): i = groups == k; K = np.concatenate([P[i], D[i][:, None]], 1); n = P.shape[1]; dz += min(fit(u[i], P[i])[1], J(u[i])) * i.mean(); db += min(fit(u[i], K, nonneg=(n,), w=s)[1] for s in (np.zeros(n + 1), np.eye(n + 1)[n])) * i.mean()
    print('   %s: own %.4f, one more move %.4f, borrowed %.4f, smaller of the two losses %+.4f; against one opponent that holds both %+.4f%s' % (name, O, J(u) - dz, Ob, min(dz, J(u - D)) - J(u - S), db - J(u - S), note))
p, own, bor = (line(np.repeat(np.array(x, float), 2)) for x in ((1, 1, .6, .6, 0, 0), (1, 1, 1, 1, 0, 0), (0, 0, 1, 1, 0, 0))); show("Codex's six classes", own, p[:, None], bor, own, note=' (one more move plus 0.4 of the borrowed one is the own swap)')
one = np.ones((4, 1)); show("GPT's two directions", one * [[1., 1.]], (one * [[1., 0.]])[:, None], one * [[0., 1.]], one * [[1.2, .6]])
grp = np.repeat([0, 1], 4); show("Claude's two speed groups", line(np.full(8, 4.)), line(np.where(grp == 0, 4., 0.))[:, None], line(np.where(grp == 1, 4., 0.)), line(np.full(8, 3.)), grp)
h = np.array([1., 0, 0, 0, 0, 0, 0, 0]); show('own swap = a feature of the prior that no substitute carries', line(h), line(np.ones(8))[:, None], line(np.roll(h, 1)), line(h), note=' (still positive: this is not a test of what the prior holds)')

src = taken('picked'); exec(src); F, DIM, st = 6, 60, np.linspace(1 / 6, 1, 6); known = src.replace('g2 = r.normal(size=n)', 'g2 = (r.normal(size=n), z[:, 0] * z[:, 1])[1]').replace('def picked(', 'def picked_known('); assert known.count('z[:, 0] * z[:, 1]') == 1; exec(known); exec((taken('account').split('    for k, (rows, cols, nn) in enumerate(parts):')[0] + '    return X, D, V, B, W, Y, still\n').replace('def account(', 'def arms('))
flat = lambda a: a.reshape((-1,) + a.shape[2:]); mean = lambda x: length(x).mean(1)
print('5. worlds, 100 draws a batch. one opponent: direct moves re-tuned, one more move where they stood still, and the arm that borrows another menu, one set of weights per speed group')
for name, make, own_, size, s0 in (('nothing of its own, larger swap', picked, 0., .1, 600), ('own-window signal 0.2', picked, .2, .05, 800), ('the same signal, but it is a product of two prior features', picked_known, .2, .05, 5000)):
    for i in range(2):
        u, Xt, Xe, fo, gr = make(s0 + i, own_, .5, size); n = len(u); X, D, V, B, W, Y, still = arms(u, Xt, Xe, fo, gr, np.zeros((1, n))); X = np.concatenate([X, Y[:, :, None]], 2); draws = np.random.default_rng([i, 7]).multinomial(n, np.full(n, 1 / n), size=100).astype(float); val, lo, log = np.zeros((2, 2)), np.zeros((2, 2, 100)), []
        for h_, (rows, two, three) in enumerate([(~still & (gr == s), ([0, 1, 2, 3, 4], (3, 4)), ([0, 1, 2, 3, 4, 7], (3, 4, 5))) for s in (0, 1)] + [(still & (gr == s), ([5, 6], ()), ([5, 6, 7], (2,))) for s in (0, 1)]):
            for o, (cols, nn) in enumerate((two, three)):
                a, b = flat(u[rows]), flat(X[rows][:, :, cols]); w, x = min((fit(a, b, nonneg=nn, w=s) for s in [np.zeros(len(cols))] + [np.eye(len(cols))[k] for k in nn]), key=lambda q: q[1]); val[o, h_ // 2] += x * rows.sum() / n
                for j, c in enumerate(draws): cc = np.repeat(c[rows], F); f = certify(a, b, fit(a, b, nonneg=nn, w=w, c=cc)[0], nn, cc); lo[o, h_ // 2, j] += f['low'] * c[rows].sum() / n; log.append((f['eigen'], f['charge']))
        d = lambda x: draws @ x / n; Vs = np.stack([V * ~still, V * still]); L = lo - np.stack([d(Vs[0]), d(Vs[1])]); R = val - Vs.mean(1); bz, ba = (W - V) * still, (W - V) * ~still; log = np.array(log)
        print('   %s, batch %d: gain %.3f = re-tuned %.3f + one more move %.3f + borrowed menu %.3f + left over %.3f (lower end %.3f). Where they stood still: left over %.3f (lower end %.3f), smaller of the two losses %.3f (separate ends %.3f and %.3f); smallest eigenvalue %.1e, charge at most %.1e mm, not certified %d of %d' % (name, s0 + i, (B - V).mean(), (B * ~still).mean() - val[0, 0], (mean(u) * still).mean() - val[0, 1], val[0].sum() - val[1].sum(), R[1].sum(), q025(L[1].sum(0)), R[1, 1], q025(L[1, 1]), min(R[0, 1], bz.mean()), q025(L[0, 1]), q025(d(bz)), log[:, 0].min(), log[:, 1].max(), np.isinf(log[:, 1]).sum(), len(log)), flush=True)

print('6. aim')
f = certify(line(np.full(30, 1e-16)), line(np.ones(30))[:, None], np.zeros(1), (0,), v=line(np.full(30, 100.))); print("   Codex's single column, v = 100, distance to the family 0: projection %.1e, charge that covers it %.1e" % (f['aim'], f['aim_slack']))
def width(r, h, gap, hit=.01, c=None): n = length(r); near = n < hit; H = length(h); E = (lambda x: x.mean()) if c is None else (lambda x: c @ x / c.sum()); return 2 * E(near * H) + 2 * np.sqrt(2 * gap * E(~near * H ** 2 / np.maximum(n, hit))) + gap
print('   width with row weights 3 and 1: %.2f (without them %.2f)' % (width(line(np.zeros(2)), line(np.array([1., 0.])), 0., c=np.array([3., 1.])), width(line(np.zeros(2)), line(np.array([1., 0.])), 0.)))

print('7. time at the size of a real cell: 3,247 windows, 30 frames, three seeds, two speed groups')
r = np.random.default_rng(3); n, F = 3247, 30; a, b = r.normal(size=(n * F, 2)) * 100, r.normal(size=(n * F, 8, 2)) * 20; grp = r.random(n) < .3; still = r.random(n) < .5; tick = np.zeros((2, 2)); reps = 3
for _ in range(reps):
    c = r.multinomial(n, np.full(n, 1 / n)).astype(float)
    for s in (0, 1):
        for o, rows, cols, nn in ((0, ~still, [0, 1, 2, 3, 4], (3, 4)), (0, still, [5, 6], ()), (1, ~still, [0, 1, 2, 3, 4, 7], (3, 4, 5)), (1, still, [5, 6, 7], (2,))): i = np.repeat(rows & (grp == s), F); cc = np.repeat(c[rows & (grp == s)], F); A, K = a[i], b[i][:, cols]; t = time.time(); w = fit(A, K, nonneg=nn, c=cc)[0]; tick[o, 0] += time.time() - t; t = time.time(); certify(A, K, w, nn, cc); tick[o, 1] += time.time() - t
tick *= 3 / reps; print('   one draw: without the borrowed column %.2f s (of it certifying %.2f), with it %.2f s (%.2f); 2,000 draws of both %.0f min on one core' % (tick[0].sum(), tick[0, 1], tick[1].sum(), tick[1, 1], tick.sum() * 2000 / 60)); print('done in %d s' % (time.time() - t0))
