"""Checks behind supplement 03, twelfth edition. Synthetic numbers only, numpy only. Needs debt_ledger_check.py and split_and_certify_check.py beside it (the solver, the old bound and the worlds are used unchanged).
1  Codex's case against the eleventh edition: two columns that differ in the last digit of ten frames. The old bound certifies a loss that is not there; the bound below, checked on the columns themselves, does not.
2  Two corrections that agree to 1, 2, ... 16 digits: where the old bound starts to fail, where the new one stops certifying.
3  2,000 random problems: how much the new bound gives away.
4  Codex's eight classes: own swap = a rule on the prior. What each statistic says, and the smaller of the two losses.
5  Width of the aim when the best correction is only approximately known.
6  Three windows that tell two gate flags apart; repeated columns; a base column that is a sum of others.
7  Worlds whose gates are picked on the training folds; in the last one the menu shows nothing that the prior does not hold.
8  Time at the size of a real cell.
Residual = target minus calibrated output; lengths in mm; every error is a mean over frames."""
import hashlib, itertools, os, sys, time
import numpy as np

here = os.path.dirname(os.path.abspath(__file__)); text = {}
for name, sha in (('debt_ledger_check.py', '79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'), ('split_and_certify_check.py', 'bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75')):
    raw = open(os.path.join(here, name), 'rb').read(); assert hashlib.sha256(raw).hexdigest() == sha, name; text[name] = raw.decode('utf8').splitlines()
exec('\n'.join(text['debt_ledger_check.py'][8:38]))  # length, move, fit
def taken(name):  # one function of the eleventh edition's script, as it stands
    ls = text['split_and_certify_check.py']; i = next(k for k, l in enumerate(ls) if l.startswith('def %s(' % name)); return '\n'.join(ls[i:next((k for k in range(i + 1, len(ls)) if ls[k] and ls[k][0] not in ' '), len(ls))])
exec(taken('floor_of')); q025 = lambda x: np.quantile(x, .025)
t0 = time.time(); print(sys.version.split()[0], np.__version__)
psum = lambda a: np.add.reduce(np.ascontiguousarray(a).ravel())  # pairwise summation: rounding below 1e-14 of the sum of sizes


def certify(u, X, w, nonneg=(), c=None, v=None, eps=1e-3, floor=1e-12):
    """a lower bound on the smallest mean length of u - Xw over all allowed weights, or 0 when none can be certified. rows u [m,2], X [m,p,2], row weights c.
    For any directions z with |z| <= 1 and any allowed w: mean|u - Xw| >= <z,u> - sum_j w_j <z,X_j>. The products <z,X_j> are measured on the columns as handed in, with a rounding allowance.
    A best w moves the output by at most 2 mean|u| on average, so its weights cannot exceed 2 mean|u| / sqrt(smallest row weight * smallest eigenvalue of the columns' Gram matrix). Products times that size are charged in full."""
    m, p = X.shape[:2]; c = np.full(m, 1 / m) if c is None else c / c.sum(); on = c > 0; u, X, c = u[on], X[on], c[on]; m = len(u); size = psum(c * length(u)); free = ~np.isin(np.arange(p), nonneg); s = np.array([np.sqrt(psum(c[:, None] * X[:, j] ** 2)) for j in range(p)]); use = []
    for j in np.argsort(~free, kind='stable'):  # free columns first; a zero column or an exact copy adds nothing
        if s[j] > 0 and not any(np.array_equal(X[:, j], X[:, k]) for k in use): use.append(j)
    out = dict(low=0., aim=np.nan, eigen=np.nan, charge=np.inf, weight=0. if not use else max(abs(w[j]) * s[j] for j in use) / max(size, 1e-300))
    r = np.sqrt(c)[:, None]; e = u - move(X, w); z0 = (e / np.sqrt((e * e).sum(-1) + eps ** 2)[:, None] * r).ravel(); pos = ~free[use]; Y = [X[:, j] / s[j] for j in use]
    if use:
        A = np.stack([(y * r).ravel() for y in Y], 1); G = np.array([[psum(A[:, i] * A[:, j]) for j in range(len(use))] for i in range(len(use))]); out['eigen'] = lam = np.linalg.eigvalsh(G)[0] - 1e-13
        if lam <= floor: return out
    act = ~pos if use else np.zeros(0, bool)
    for _ in range(len(use) + 1):
        z = z0.copy()
        if act.any():
            for _ in range(2): z -= A[:, act] @ np.linalg.solve(G[np.ix_(act, act)], A[:, act].T @ z)
        more = pos & ~act & (A.T @ z > 1e-12) if use else act
        if not more.any(): break
        act = act | more
    z = z.reshape(m, 2) / r; z /= max(1., length(z).max()) * (1 + 1e-15); b = np.array([psum(c[:, None] * y * z) for y in Y]); slack = 1e-14 * np.array([psum(c[:, None] * np.abs(y * z)) for y in Y]); b = np.where(pos, np.maximum(b + slack, 0.), np.abs(b) + slack) if use else np.zeros(1)
    out['charge'] = np.sqrt((b * b).sum()) * 2 * size / np.sqrt(c.min() * lam) if use else 0.; out['low'] = max(0., psum(c[:, None] * z * u) - 1e-14 * size - out['charge']); out['aim'] = np.nan if v is None else psum(c[:, None] * z * v[on]); return out


def width(r, h, gap, hit=.01, c=None):
    """no two allowed directions whose gap is at most `gap` differ by more than this in their mean projection on the move. r = target minus a correction x at hand, h = move minus x"""
    n = length(r); near = n < hit; H = length(h); return 2 * (near * H).mean() + 2 * np.sqrt(2 * gap * (~near * H ** 2 / np.maximum(n, hit)).mean()) + gap


line = lambda a: np.column_stack([a, np.zeros_like(a)])
print('1. columns 1 and 1, ten frames off by 2^-52; the target is reached exactly with weights +2^47 and -2^47, so the smallest error is 0')
for n in (2, 5):
    g, h = np.ones(30), np.ones(30); g[20::2] += 2. ** -52; h[21::2] += 2. ** -52; X = np.zeros((30, 5, 2)); X[:, 0, 0] = g; X[:, 2, 0] = h; u = line((g - h) * 2. ** 47); assert np.array_equal(move(X, [2. ** 47, 0, -2. ** 47, 0, 0]), u); X, u = np.tile(X, (n, 1, 1)), np.tile(u, (n, 1)); w = fit(u, X, nonneg=(3, 4))[0]; a = certify(u, X, w, (3, 4)); print('   %d windows: eleventh edition %+.5f, here %.5f, smallest eigenvalue %.1e' % (n, floor_of(u, X, w, (3, 4)), a['low'], a['eigen']))

print('2. a second correction that repeats the first to k digits; the target is half their difference blown up, so the smallest error is again 0')
r = np.random.default_rng(3); a, b, lat = (r.normal(size=12000) * 40 for _ in range(3))
for k in (1, 3, 5, 6, 8, 10, 12, 14, 15, 16):
    X = np.zeros((12000, 3, 2)); X[:, 0, 0] = a; X[:, 1, 1] = lat; X[:, 2, 0] = a + 10. ** -k * b; u = line(.5 * (X[:, 2, 0] - X[:, 0, 0]) * 10. ** k); w = fit(u, X)[0]; f = certify(u, X, w); print('   %2d digits: eleventh edition %+.6f mm, here %.1e, smallest eigenvalue %.1e, %s' % (k, floor_of(u, X, w), f['low'], f['eigen'], 'certified' if np.isfinite(f['charge']) else 'not certified, counted as 0'))

print('3. 2,000 random problems of 150 frames')
rng = np.random.default_rng(11); T = []
for _ in range(2000):
    m = 150; X = rng.normal(size=(m, 3, 2)) * rng.choice([20., 60., 150.]); X = np.concatenate([X, np.stack([move(X, rng.normal(size=3)) * rng.choice([1., .5], m)[:, None] for _ in range(2)], 1)], 1); u = move(X, np.r_[rng.normal(size=3) * .5, 0, 0]) + rng.normal(size=(m, 2)) * rng.choice([30., 100., 300.]); w, p = fit(u, X, nonneg=(3, 4)); f = certify(u, X, w, (3, 4)); T.append((p - f['low'], f['charge'], f['eigen']))
T = np.array(T); print('   solver minus bound: between %.1e and %.1e mm; largest charge %.1e mm; smallest eigenvalue %.1e; not certified: %d' % (T[:, 0].min(), T[:, 0].max(), T[:, 1].max(), T[:, 2].min(), np.isinf(T[:, 1]).sum()))

print('4. eight equally frequent classes, one axis. own swap S = a yes-or-no feature of the prior')
u, G, S, D, still = np.array([0, 2, 2, 2, 1, 1, 1, 1.]), np.array([0, 1, 1, 1, 1, 1, 1, 1.]), np.array([0, 1, 1, 1, 0, 0, 0, 0.]), np.array([1, 1, 1, 0, 0, 0, 0, 0.]), np.arange(8) == 0
e = lambda x: np.abs(u - x); best = min(e(w * G).mean() for w in np.unique(np.r_[0, u[G > 0] / G[G > 0]])); V, W, O = e(G + S), e(G + D), ((e(0) - e(G + S)) * still).mean(); Ob = ((e(0) - e(G + D)) * still).mean(); left = best - V.mean(); print('   gain %.3f; borrowed minus own %.3f, of it where the corrections stood still %.3f, where they moved %.3f; there the own swap improves by %.3f and the borrowed one by %.3f; left over %.3f' % (e(G).mean() - V.mean(), (W - V).mean(), ((W - V) * still).mean(), ((W - V) * ~still).mean(), O, Ob, left)); print('   smaller of the two where they stood still %.3f (right: the own swap does nothing there); smaller of the two over all windows %.3f (although S is known from the prior)' % (min(O, ((W - V) * still).mean()), min(left, (W - V).mean())))

print('5. width of the aim')
g = np.r_[1., 1., np.zeros(88)]; u, v, x = np.ones(90), np.r_[1.5, .5, np.zeros(88)], 1.02 * g; gap = np.abs(u - x).mean() - 88 / 90; print('   90 frames, correction 1.02 instead of 1, gap %.6f: eleventh edition %.4f; here %.4f; the two extreme directions give aims %.4f and %.4f' % (gap, 2 * (np.abs(v - x) * (np.abs(u - x) < .01)).mean(), width(line(u - x), line(v - x), gap), (-v[0] + v[1]) / 90, (v[0] - v[1]) / 90))
bad, ratio = 0, []
for _ in range(2000):  # two allowed directions of the same problem, both with their own gaps, on targets that the best correction often hits exactly
    m = 60; X = rng.normal(size=(m, 2, 2)); u = move(X, [.5, -.3]) + rng.normal(size=(m, 2)) * (rng.random(m) < .7)[:, None] * rng.choice([.05, 1.]); v = move(X, [.4, .1]) + rng.normal(size=(m, 2)) * .3; w, p = fit(u, X, eps=1e-4); f = [certify(u, X, w * (1 + d), v=v, eps=q) for d, q in ((0, 1e-4), (rng.normal() * .02, 1e-2))]; gap = p - min(q['low'] for q in f); wd = width(u - move(X, w), v - move(X, w), gap); d = abs(f[0]['aim'] - f[1]['aim']); bad += d > wd; ratio.append(d / wd)
print('   2,000 pairs of directions: %d outside the width; largest share of it used %.2f' % (bad, max(ratio)))

print('6. hand examples')
E = np.array([1., -2., 4.]); cg, n6 = np.array([0, 1, 0]), np.array([0, 0, 1]); print('   three windows (neither fired, only the first, only the second), both corrections without effect: right split %.3f and %.3f; second flag missed %.3f and %.3f; first flag missed %.3f and %.3f; windows chosen by zero gain instead of the flags %.3f and %.3f' % tuple(q for z in ((cg + n6) == 0, cg == 0, n6 == 0, np.ones(3, bool)) for q in ((E * z).mean(), (E * ~z).mean())))
u = np.array([[2., 1.], [0., 1.]]); K = np.stack([np.array([[1., 0.], [1., 0.]]), np.array([[0., 0.], [2., 0.]]), np.array([[1., 0.], [1., 0.]])], 1); w, p = fit(u, K, nonneg=(1, 2)); print('   property 25, first and third column alike: solver %.6f, bound %.6f, columns swapped %.6f, sum of the two columns added %.6f' % (p, certify(u, K, w, (1, 2))['low'], certify(u, K[:, [2, 1, 0]], w[[2, 1, 0]], (0, 1))['low'], certify(u, np.concatenate([K, (K[:, 0] + K[:, 1])[:, None]], 1), np.r_[w, 0.], (1, 2, 3))['low']))

src = taken('picked'); exec(src); F, DIM, st = 6, 60, np.linspace(1 / 6, 1, 6); known = src.replace('g2 = r.normal(size=n)', 'g2 = (r.normal(size=n), z[:, 0] * z[:, 1])[1]').replace('def picked(', 'def picked_known('); assert known.count('z[:, 0] * z[:, 1]') == 1; exec(known)
acc = taken('account').split('    for k, (rows, cols, nn) in enumerate(parts):')[0] + '    return X, D, V, B, W, still, parts\n'; exec(acc.replace('def account(', 'def arms('))
flat = lambda a: a.reshape((-1,) + a.shape[2:]); mean = lambda x: length(x).mean(1)
print('7. worlds, 100 draws a batch')
for name, make, own, size, s0 in (('nothing of its own, larger swap', picked, 0., .1, 600), ('own-window signal 0.2', picked, .2, .05, 800), ('the same signal, but it is a product of two prior features', picked_known, .2, .05, 5000)):
    for i in range(3):
        u, Xt, Xe, fo, gr = make(s0 + i, own, .5, size); n = len(u); X, D, V, B, W, still, parts = arms(u, Xt, Xe, fo, gr, np.zeros((1, n))); draws = np.random.default_rng([i, 7]).multinomial(n, np.full(n, 1 / n), size=100).astype(float); val, lo, log = np.zeros(2), np.zeros((2, 100)), []
        for k, (rows, cols, nn) in enumerate(parts):
            a, b = flat(u[rows]), flat(X[rows][:, :, cols]); w, p = min((fit(a, b, nonneg=nn, w=s) for s in (np.eye(5)[3:] if nn else [np.zeros(2)])), key=lambda q: q[1]); val[k // 2] += p * rows.sum() / n
            for j, c in enumerate(draws): cc = np.repeat(c[rows], F); f = certify(a, b, fit(a, b, nonneg=nn, w=w, c=cc)[0], nn, cc); lo[k // 2, j] += f['low'] * c[rows].sum() / n; log.append((f['eigen'], f['charge'], f['weight']))
        d = lambda x: draws @ x / n; L = lo - np.stack([d(V * ~still), d(V * still)]); bz, ba = (W - V) * still, (W - V) * ~still; R = val - [(V * ~still).mean(), (V * still).mean()]; O, Ob = ((mean(u) - V) * still).mean(), ((mean(u) - W) * still).mean(); log = np.array(log)
        print('   %s, batch %d: gain %.3f; where the corrections stood still, own %.3f, one more move %.3f, borrowed %.3f, so the smaller loss is %.3f (certified lower end %.3f); over all windows left over %.3f, borrowed minus own %.3f, smaller %.3f (lower end %.3f); smallest eigenvalue %.1e, largest charge %.1e mm, largest weight %.1f, not certified %d of %d' % (name, s0 + i, (B - V).mean(), O, O - R[1], Ob, min(R[1], bz.mean()), q025(np.minimum(L[1], d(bz))), R.sum(), (W - V).mean(), min(R.sum(), (W - V).mean()), q025(np.minimum(L.sum(0), d(bz + ba))), log[:, 0].min(), log[:, 1].max(), log[:, 2].max(), np.isinf(log[:, 1]).sum(), len(log)), flush=True)

print('8. time at the size of a real cell: 3,247 windows, 30 frames, three seeds, two speed groups')
r = np.random.default_rng(3); n, F = 3247, 30; a, b = r.normal(size=(n * F, 2)) * 100, r.normal(size=(n * F, 7, 2)) * 20; grp = r.random(n) < .3; still = r.random(n) < .5; tick = np.zeros(2); reps = 4
for _ in range(reps):
    c = r.multinomial(n, np.full(n, 1 / n)).astype(float)
    for s in (0, 1):
        for rows, cols, nn in ((~still & (grp == s), slice(0, 5), (3, 4)), (still & (grp == s), slice(5, 7), ())):
            i = np.repeat(rows, F); cc = np.repeat(c[rows], F); A, Q = a[i], b[i][:, cols]; t = time.time(); w = fit(A, Q, nonneg=nn, c=cc)[0]; tick[0] += time.time() - t; t = time.time(); certify(A, Q, w, nn, cc); tick[1] += time.time() - t
print('   one draw: solving %.2f s, certifying %.2f s; 2,000 draws %.0f min on one core' % (*(tick / reps * 3), tick.sum() / reps * 3 * 2000 / 60)); print('done in %d s' % (time.time() - t0))
