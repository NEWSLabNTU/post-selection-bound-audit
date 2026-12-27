"""Checks behind supplement 03, eleventh edition. Synthetic numbers only, numpy only. Needs debt_ledger_check.py beside it (its solver is used unchanged).
The gain of adding the swap is split as: won back by re-weighting + won back by one more move where the direct corrections stood still + left over there + left over where they had moved.
1  Codex's two counterexamples to the tenth edition, under the new split.
2  Aim: the swapped move projected on one feasible direction, with the width left open by frames that the best correction hits exactly.
3  Certified lower ends: near-parallel columns, a solver that always stops half a step short, the earlier counterexample, and three states for a sign.
4  Worlds whose gates are picked on the training folds, generator included, with the swap rule also run on another window's menu; the first batches of the table in section five come out again from their seeds.
5  Time at the size of a real cell.
Residual = target minus calibrated output; lengths in mm; every error is a mean over frames."""
import hashlib, itertools, os, sys, time
import numpy as np

here = os.path.dirname(os.path.abspath(__file__)); raw = open(os.path.join(here, 'debt_ledger_check.py'), 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'
exec('\n'.join(raw.decode('utf8').splitlines()[8:38]))  # length, move, fit
t0 = time.time(); q025 = lambda x: np.quantile(x, .025); print(sys.version.split()[0], np.__version__)


def floor_of(u, X, w, nonneg=(), c=None, eps=1e-3, v=None):
    """a lower bound on the smallest mean length that holds for every allowed weight; with v, also the mean projection of v on the direction that gives it. rows u [m,2], X [m,p,2], row weights c.
    direction per row no longer than one; free columns made orthonormal before they are projected out; an optimum is on average no longer than twice the target, so what rounding leaves of the inner products can be charged in full"""
    m, p = X.shape[:2]; c = np.full(m, 1 / m) if c is None else c / c.sum(); on = c > 0; u, X, c = u[on], X[on], c[on]; m = len(u); r = np.sqrt(c)[:, None]; e = u - move(X, w); z0 = (e / np.sqrt((e * e).sum(-1) + eps ** 2)[:, None] * r).ravel(); Y = (X * r[:, None]).transpose(0, 2, 1).reshape(2 * m, p); pos = np.isin(np.arange(p), nonneg); use = ~pos; left = 0.
    for _ in range(p + 1):
        z = z0.copy(); left = 0.
        if use.any():
            q, _ = np.linalg.qr(Y[:, use] / np.maximum(np.linalg.norm(Y[:, use], axis=0), 1e-300))
            for _ in range(2): z -= q @ (q.T @ z)
            left = np.abs(q.T @ z).sum()
        more = pos & ~use & (Y.T @ z > 0)
        if not more.any(): break
        use |= more
    size = length(z.reshape(m, 2) / r).max(); z /= max(1., size); low = z @ (u * r).ravel() - left * 2 * (c * length(u)).sum() / np.sqrt(c.min()); return low if v is None else (low, z @ (v[on] * r).ravel())


def width(e, h, hit=.01):
    """how far the aim can move without the best correction changing: on a frame hit exactly any direction is allowed"""
    return 2 * (length(h) * (length(e) < hit)).mean()


line = lambda *a: np.array([[x, 0.] for x in a], float)
print("1. Codex's two worlds, one axis, windows equally frequent")
for name, u, G, N, C, S, base, comb in (('A', (3, 4, 0), (3, 3, 0), (0, 1, 1), (3, 3, 1), (0, 1, 0), (1, 0), (1, 0)), ('B', (2, 1, 0, 0), (2, 0, 0, 0), (1, 0, 0, 0), (2, 1, 1, 1), (2, 1, 0, 0), (1, 0), (0, 0))):
    u, G, N, C, S = map(lambda a: line(*a), (u, G, N, C, S)); b, part = base[0] * G + base[1] * N, comb[0] * G + comb[1] * N; v = part + S; still = (G[:, 0] == 0) & (N[:, 0] == 0); K = np.stack([G, N, b, part], 1); err = lambda w, X: length(u - move(X, w))
    w = min((fit(u, K, nonneg=(2, 3), w=s) for s in np.eye(4)), key=lambda q: q[1])[0]; e1 = err(w, K); all7 = min((fit(u, np.concatenate([K, C[:, None]], 1), nonneg=(2, 3), w=s)[1] for s in np.eye(5))); O = ((length(u) - length(u - v)) * still).mean()
    P = (length(u) * still).mean() - (min(fit(u[still], C[still][:, None])[1], length(u[still]).mean()) * still.mean() if still.any() else 0.); print('   %s: gain %.4f = re-weighting %.4f + one more move where they stood still %.4f + left over there %.4f + left over where they had moved %.4f | gain made where they stood still %.4f | tenth edition, ungated column everywhere: left over %.4f' % (name, (length(u - b) - length(u - v)).mean(), length(u - b).mean() - e1.mean(), P, O - P, ((e1 - length(u - v)) * ~still).mean(), O, all7 - length(u - v).mean()))

print('2. aim')
u, g, v = line(1, 1, 1), line(1, 1, 0), line(1.5, .5, 1); w, R = fit(u, g[:, None]); x = move(g[:, None], w); low, aim = floor_of(u, g[:, None], w, v=v); print('   two directions, both feasible and both without a gap: aims %.4f and %.4f; the direction built here: gap %.1e, aim %.4f, width left open %.4f; left over %.4f; new move %.4f' % ((-1.5 + .5 + 1) / 3, (1.5 - .5 + 1) / 3, R - low, aim, width(u - x, v - x), R - length(u - v).mean(), fit(v, g[:, None])[1]))
u = np.array([[2., 1.], [0., 1.]]); K = np.stack([np.array([[1., 0.], [1., 0.]]), np.array([[0., 0.], [2., 0.]]), np.array([[1., 0.], [1., 0.]])], 1); v = np.array([[1., .5], [1., .5]]); w, R = fit(u, K, nonneg=(1, 2)); low, aim = floor_of(u, K, w, (1, 2), v=v); print('   hand example of property 25: left over %.5f <= aim %.5f + gap %.1e, aim <= new move %.5f, width %.1e; swap reversed: aim %.5f' % (R - length(u - v).mean(), aim, R - low, fit(v, K, nonneg=(1, 2))[1], width(u - move(K, w), v - move(K, w)), floor_of(u, K, w, (1, 2), v=np.array([[1., -.5], [1., -.5]]))[1]))
rng = np.random.default_rng(11); worst, seen = np.full(3, -1e9), 0
for _ in range(2000):
    m = 150; X = rng.normal(size=(m, 3, 2)) * rng.choice([20., 60., 150.]); X = np.concatenate([X, np.stack([move(X, rng.normal(size=3)) * rng.choice([1., .5], m)[:, None] for _ in range(2)], 1)], 1); u = move(X, np.r_[rng.normal(size=3) * .5, 0, 0]) + rng.normal(size=(m, 2)) * rng.choice([30., 100., 300.]); w, R = fit(u, X, nonneg=(3, 4)); x = move(X, w); v = X[:, 4] + rng.normal(size=(m, 2)) * rng.choice([2., 10., 40.]) + (u - x) / length(u - x)[:, None] * rng.choice([0., 4., 15.])
    low, a = floor_of(u, X, w, (3, 4), v=v); seen += width(u - x, v - x) > 0; worst = np.maximum(worst, [R - length(u - v).mean() - a - (R - low), a - fit(v, X, nonneg=(3, 4))[1], R - low])
print('   2,000 problems of 150 frames: left over - aim - gap at most %.1e, aim - new move at most %.1e, gap at most %.1e mm; %d had a frame hit exactly' % (*worst, seen))

print('3. certified lower ends')
for eps in (1e-5, 1e-8, 1e-10):
    u = np.tile([0., 1.], (10, 1)); X = np.zeros((10, 5, 2)); X[:, 0, 0] = 1.; X[:, 2] = [1., eps]; w, p = fit(u, X, nonneg=(3, 4), w=[0, 0, 0, 1., 0]); print('   columns (1,0) and (1,%g), target (0,1), smallest error 0: solver returns %.6f, bound %.1e' % (eps, p, floor_of(u, X, w, (3, 4))))
n = 200; u = np.zeros((n, 2)); u[:160, 0] = -1; X = np.zeros((n, 1, 2)); X[:, 0, 0] = 1.; V = np.abs(u[:, 0] + 1); d = np.random.default_rng(271210).multinomial(n, np.full(n, 1 / n), size=2000).astype(float); stop = np.array([-.9999]); print('   opponent can draw level on every draw, solver always stops at -0.9999: left end from the stopping value %+.6f, right end %+.6f, certified left end %+.6f' % (q025(d @ (length(u - move(X, stop)) - V) / n), q025(d @ (length(u - move(X, stop)) - V) / n), q025([floor_of(u, X, stop, c=c) - c @ V / n for c in d])))
N, k0 = 3247, np.random.default_rng(12).binomial(3247, 8 / 3247, 2000); U2 = np.zeros((60, 2)); X2 = np.zeros((60, 1, 2)); U2[30:45, 0] = 646.65; X2[:15, 0, 0] = 2.75; X2[30:45, 0, 0] = 646.65; U2[15:30, 1] = .025; U2[45:, 1] = .023; own = U2.copy(); own[:, 0] = 0.; Vk = length(U2 - own).reshape(2, 30).mean(1); seen = {}
for k in sorted(set(k0)): c = np.repeat([N - k, k], 30).astype(float); w = fit(U2, X2, c=c)[0]; seen[k] = (floor_of(U2, X2, w, c=c) - ([N - k, k] @ Vk) / N, w)
for add in (0., .025): lo = np.array([seen[k][0] for k in k0]) + add; hi = min(q025([([N - k, k] @ (length(U2 - move(X2, w)).reshape(2, 30).mean(1) - Vk)) / N + add for k in k0]) for _, w in seen.values()); print('   counterexample to the ninth edition, every gap raised by %.3f: left %+.6f, right %+.6f' % (add, q025(lo), hi))

print('4. gates picked on the training folds. windows 3,247, 6 frames, 60 prior features, eight candidate swaps a window')
F, DIM, st = 6, 60, np.linspace(1 / 6, 1, 6)


def picked(seed, own, prior, size, n=3247, al=1000., grid=(0., .2, .4, .6, .8, .95)):
    p = np.random.default_rng([seed, 99]).permutation(n); other = np.empty(n, int); other[p] = np.roll(p, 1); r = np.random.default_rng(seed); beta = np.random.default_rng(4242).normal(size=DIM); beta /= np.linalg.norm(beta); z = r.normal(size=(n, DIM)); g = z @ beta; g2 = r.normal(size=n); rr = np.exp(r.normal(np.log(170), .9, n)); v = np.stack([r.normal(size=n), .5 * r.normal(size=n)], -1); v[:, 0] += prior * g + own * g2; v /= np.linalg.norm(v, axis=-1, keepdims=True); bend = r.normal(size=(n, 1, 2)) * .35 * (np.linspace(-1, 1, F)[None, :, None]); u = (rr * np.abs(r.normal(1, .25, n)))[:, None, None] * (st[None, :, None] * v[:, None, :] + bend)
    cand = (rr[:, None] * np.ones(8))[..., None] * (size * r.normal(size=(n, 8, 2)) + np.stack([own * .9 * g2, np.zeros(n)], -1)[:, None, :]); far = cand[other] / rr[other][:, None, None] * rr[:, None, None]; fo = r.integers(0, 5, n); gr = (r.random(n) < .3).astype(int); L = lambda x: length(x).mean(1)

    def ridge(k): m = z[k].mean(0); y = u[k].reshape(k.sum(), -1); A = z[k] - m; return np.linalg.solve(A.T @ A + al * np.eye(DIM), A.T @ (y - y.mean(0))), m, y.mean(0)

    def moves(mod, i, menu): B, m, ym = mod; ph = ((z[i] - m) @ B + ym).reshape(-1, F, 2); a = (ph * st[None, :, None]).sum(1) / (st ** 2).sum(); sc = np.einsum('nmd,nd->nm', menu[i], a); j = sc.argmax(1); k = np.arange(len(j)); return ph, L(ph), np.sign(a[:, 0]), menu[i][k, j][:, None, :] * st[None, :, None], sc[k, j] / rr[i]
    Xe, Xt = np.zeros((n, F, 7, 2)), {}
    for a in range(5):
        mods = {b: ridge((fo != a) & (fo != b)) for b in range(5) if b != a}; mod = ridge(fo != a); own_, far_ = ({b: moves(mods[b], fo == b, menu) for b in mods} for menu in (cand, far)); ut = np.concatenate([u[fo == b] for b in mods])

        def threshold(tr, k):  # share shut that gives this rule its largest gain on the training folds, ties to the tighter gate
            x, sc = (np.concatenate([tr[b][q] for b in tr]) for q in k); gain = L(ut) - L(ut - x); share = max(((gain * (sc > np.quantile(sc, p) if p else 1)).mean(), p) for p in grid)[1]; return np.quantile(sc, share) if share else -1e9
        tq, tz, tf = threshold(own_, (0, 1)), threshold(own_, (3, 4)), threshold(far_, (3, 4))

        def columns(x, y, i): ph, q, sg, sw, sc = x; on = q > tq; X = np.zeros((len(q), F, 7, 2)); X[:, :, 6] = y[3] * (y[4] > tf)[:, None, None]; X[:, :, 0, 0] = ph[..., 0] * on[:, None]; X[:, :, 1, 1] = ph[..., 1] * on[:, None]; X[:, :, 2, 0] = sg[:, None] * (.06 * rr[i])[:, None] * st[None] * on[:, None]; X[:, :, 3] = sw * (sc > tz)[:, None, None]; X[:, :, 4, 0] = ph[..., 0] * ~on[:, None]; X[:, :, 5, 1] = ph[..., 1] * ~on[:, None]; return X
        for b in mods: Xt[a, b] = columns(own_[b], far_[b], fo == b)
        Xe[fo == a] = columns(moves(mod, fo == a, cand), moves(mod, fo == a, far), fo == a)
    return u, Xt, Xe, fo, gr


def account(u, Xt, Xe, fo, gr, draws):
    n = len(u); flat = lambda a: a.reshape((-1,) + a.shape[2:]); X = np.zeros((n, F, 7, 2)); X[:, :, :3] = Xe[:, :, :3]; X[:, :, 5:] = Xe[:, :, 4:6]; D, Y = np.zeros((2, n, F, 2))
    for a, s in itertools.product(range(5), (0, 1)):
        sc = np.flatnonzero((fo == a) & (gr == s)); ut = np.concatenate([u[(fo == b) & (gr == s)] for b in range(5) if b != a]); xt = np.concatenate([Xt[a, b][gr[fo == b] == s] for b in range(5) if b != a]); wb, eb = fit(flat(ut), flat(xt[:, :, :3]), nonneg=(0, 1, 2)); wv, ev = fit(flat(ut), flat(xt[:, :, :4]), nonneg=(0, 1, 2, 3), w=np.r_[wb, 0.])
        if eb - ev <= 1e-6: wv = np.r_[wb, 0.]
        wo, eo = fit(flat(ut), flat(xt[:, :, [0, 1, 2, 6]]), nonneg=(0, 1, 2, 3), w=np.r_[wb, 0.]); wo = wo if eb - eo > 1e-6 else np.r_[wb, 0.]; Y[sc] = np.einsum('nfjd,j->nfd', Xe[sc][:, :, [0, 1, 2, 6]], wo)
        X[sc, :, 3] = np.einsum('nfjd,j->nfd', Xe[sc][:, :, :3], wb); X[sc, :, 4] = np.einsum('nfjd,j->nfd', Xe[sc][:, :, :3], wv[:3]); D[sc] = wv[3] * Xe[sc][:, :, 3]
    L = lambda x: length(x).mean(1); V = L(u - X[:, :, 4] - D); B = L(u - X[:, :, 3]); W = L(u - Y); still = length(X[:, :, :3]).sum((1, 2)) == 0; parts = [(~still & (gr == s), slice(0, 5), (3, 4)) for s in (0, 1)] + [(still & (gr == s), slice(5, 7), ()) for s in (0, 1)]; best, certified = [], np.zeros((2, len(draws)))
    for k, (rows, cols, nn) in enumerate(parts):
        a, b = flat(u[rows]), flat(X[rows][:, :, cols]); w, x = min((fit(a, b, nonneg=nn, w=s) for s in (np.eye(5)[3:] if nn else [np.zeros(2)])), key=lambda q: q[1]); best.append(x * rows.sum() / n)
        for j, c in enumerate(draws): cc = np.repeat(c[rows], F); wj = fit(a, b, nonneg=nn, w=w, c=cc)[0]; certified[k // 2, j] += floor_of(a, b, wj, nn, cc) * c[rows].sum() / n
    lo = certified - np.stack([draws @ (V * ~still), draws @ (V * still)]) / n; moved = best[0] + best[1] - (V * ~still).mean(); there = best[2] + best[3] - (V * still).mean(); O = ((L(u) - V) * still).mean(); return [(B - V).mean(), q025(draws @ (B - V) / n), (B * ~still).mean() - best[0] - best[1], O - there, there, moved, O, q025(lo.sum(0)), q025(lo[0]), ((W - V) * still).mean(), q025(draws @ ((W - V) * still) / n), ((W - V) * ~still).mean()]


for name, own, prior, size, s0 in (('nothing of its own, larger swap', 0., .5, .1, 600), ('own-window signal 0.2', .2, .5, .05, 800)):
    r = np.array([account(*picked(s0 + i, own, prior, size), np.random.default_rng([i, 7]).multinomial(3247, np.full(3247, 1 / 3247), size=100).astype(float)) for i in range(3)])
    for i, x in enumerate(r): print('   %s, batch %d: gain %.3f (lower end %.3f) = re-weighting %.3f + one more move %.3f + left over where they stood still %.3f + where they had moved %.3f; gain made where they stood still %.3f; 100 draws, certified lower end of what is left over %.3f, of its moved part %.3f; borrowed menu minus own, where they stood still %.3f (lower end %.3f), where they had moved %.3f' % ((name, s0 + i) + tuple(x)), flush=True)

print('5. time at the size of a real cell: 3,247 windows, 30 frames, three seeds, two speed groups')
r = np.random.default_rng(3); n, F = 3247, 30; a, b = r.normal(size=(n * F, 2)) * 100, r.normal(size=(n * F, 7, 2)) * 20; grp = r.random(n) < .3; still = r.random(n) < .5; t = time.time(); reps = 4
for _ in range(reps):
    c = r.multinomial(n, np.full(n, 1 / n)).astype(float)
    for s in (0, 1):
        for rows, cols, nn in ((~still & (grp == s), slice(0, 5), (3, 4)), (still & (grp == s), slice(5, 7), ())): i = np.repeat(rows, F); cc = np.repeat(c[rows], F); w = fit(a[i], b[i][:, cols], nonneg=nn, c=cc)[0]; floor_of(a[i], b[i][:, cols], w, nn, cc)
dt = (time.time() - t) / reps * 3; print('   one draw, solved and certified, %.2f s; 2,000 draws %.0f min on one core' % (dt, dt * 2000 / 60)); print('done in %d s' % (time.time() - t0))
