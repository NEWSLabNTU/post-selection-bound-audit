"""How far can the student's miss of the conditional mean be bounded without labels? numpy only, made-up data only.
S: the swap that was carried out; X: everything known before the query; m(X) = E[S | X]; f(X): the student, fitted elsewhere; e = S - f.
If the menu holds nothing about the target beyond X, then (loss with f in place of S) - (loss with S) <= E|m - f|. Lengths: one frame, the plane."""
import numpy as np
r = np.random.default_rng(20261228); L = lambda x: np.sqrt((x ** 2).sum(-1)); N = 3247


def miss(e, x, groups=40, seed=0):
    """square of the student's miss, bounded by its own residuals: windows that share X are paired, E<e_i, e_j> = |m - f|^2; a window without a twin is charged its whole residual. Returns the value and its upper 97.5% end (delete-a-group jackknife)"""
    def val(k):
        ee, xx = e[k], x[k]; o = np.argsort(xx, kind='stable'); ee, xx = ee[o], xx[o]; st = np.flatnonzero(np.r_[True, xx[1:] != xx[:-1]]); c = np.diff(np.r_[st, len(xx)]); s = np.add.reduceat(ee, st); q = np.add.reduceat((ee ** 2).sum(-1), st)
        return np.where(c > 1, ((s ** 2).sum(-1) - q) / np.maximum(c - 1, 1), q).sum() / len(xx)
    g = np.random.default_rng(seed).integers(0, groups, len(x)); v = val(np.ones(len(x), bool)); j = np.array([val(g != b) for b in range(groups)]); return v, v + 1.96 * np.sqrt((groups - 1) / groups * ((j - j.mean()) ** 2).sum())


def loss_gap(u, S, f): d = L(u - f) - L(u - S); return d.mean(), d.mean() - 1.96 * d.std() / np.sqrt(len(d))


def report(name, make, B=400):
    out = np.array([(lambda u, S, f, x, t: (*loss_gap(u, S, f), *np.sqrt(np.maximum(miss(S - f, x), 0)), L(S - f).mean(), t))(*make()) for _ in range(B)]); say = (out[:, 1] > out[:, 3]).mean()
    print('   %-62s loss gap %.3f; bound on the miss %.3f, upper end %.3f (true %.3f; charge with no pairing %.3f); says "something beyond the prior" in %3.0f%% of %d batches' % (name, out[:, 0].mean(), out[:, 2].mean(), out[:, 3].mean(), out[:, 5].mean(), out[:, 4].mean(), 100 * say, B), flush=True)


def codex4(inside):
    def make():
        x, y, h = r.choice([-1., 1.], (3, N)); s = x * y if inside else h; S = np.stack([np.ones(N), s], 1); return S.copy(), S, np.stack([np.ones(N), np.zeros(N)], 1), (x > 0) * 2 + (y > 0), 1. if inside else 0.
    return make


def states(K, inside, vals=None):
    """K prior states; inside: the side is a fixed function of the state; else drawn afresh"""
    def make():
        x = r.integers(0, K, N) if K else np.arange(N); v = vals if vals is not None else None
        if v is None: s = (np.random.default_rng(r.integers(1 << 62)).choice([-1., 1.], K)[x] if K else r.choice([-1., 1.], N)) if inside else r.choice([-1., 1.], N)
        else: s = v[x] if inside else r.choice(v, N)
        S = np.stack([np.ones(N), s], 1); return S.copy(), S, np.stack([np.ones(N), np.zeros(N)], 1), x, np.abs(v).mean() if inside and v is not None else (1. if inside else 0.)
    return make


def codex256():
    """the 256-state function that is orthogonal to the student's own features, built as in student_pair.py"""
    g = np.random.default_rng(6122801); n = 256; X = g.standard_normal((n, 6)); X = (X - X.mean(0)) / X.std(0); ds = np.linalg.norm(X[:, None] - X[None], axis=-1); w0 = np.median(ds[np.triu_indices(n, 1)])
    fe = [np.cos(X @ g.normal(size=(6, 24)) / (h * w0) + g.uniform(0, 2 * np.pi, 24)) for h in (.5, 1., 2.)]; F = np.column_stack([X] + fe); C = F[:n // 2] - F[n // 2:]; Q = np.linalg.qr(C)[0]; c = g.normal(size=n // 2); c = c - Q @ (Q.T @ c); return np.r_[c, -c] / np.abs(c).max()


if __name__ == '__main__':
    print('1. the two worlds of four prior states, %d windows' % N); report('side is the product of two prior signs', codex4(True)); report('side is not in the prior', codex4(False))
    v = codex256(); print('2. the two worlds of 256 prior states, function hidden from the student: mean size %.4f, root mean square %.4f' % (np.abs(v).mean(), np.sqrt((v ** 2).mean()))); report('hidden function of the prior', states(256, True, v)); report('same values, drawn afresh', states(256, False, v))
    print('3. more prior states, same number of windows; a side of size one')
    for K in (4096, 65536, 1048576, 0):
        for ins in (True, False): report('%s states, %s' % (K or 'no two windows alike,', 'in the prior' if ins else 'not in the prior'), states(K, ins), 200)
    print('4. pairing near neighbours instead of twins: prior is two numbers on a unit square, side flips on a board of squares')
    for cells in (2, 8, 32, 128):
        q = []
        for b in range(40):
            z = r.random((N, 2)); s = np.where((np.floor(z * cells).sum(1) % 2) > 0, 1., -1.); d = ((z[:, None] - z[None]) ** 2).sum(-1); np.fill_diagonal(d, 9); j = d.argmin(1); q.append((s * s[j]).mean())
        print('   %3d squares a side: true square of the miss 1.000, nearest-neighbour pairing says %+.3f' % (cells, np.mean(q)))
    print('5. nothing beyond the prior, 10,000 random finite worlds: residual covariance equals the product of the two misses')
    bad = worst = 0.
    for _ in range(10000):
        K, A, Bn = 5, 4, 3; p = r.dirichlet(np.ones(K)); pa, pb = r.dirichlet(np.ones(A), K), r.dirichlet(np.ones(Bn), K); S = r.normal(size=(K, A, 2)); Rr = r.normal(size=(K, Bn, 2)); Rr /= L(Rr)[..., None]; f, h = r.normal(size=(2, K, 2)); mS, mR = np.einsum('ka,kad->kd', pa, S), np.einsum('kb,kbd->kd', pb, Rr)
        lhs = np.einsum('k,ka,kb,kbd,kad->', p, pa, pb, Rr - h[:, None], S - f[:, None]); rhs = (p * ((mR - h) * (mS - f)).sum(-1)).sum(); bad = max(bad, abs(lhs - rhs)); worst = max(worst, abs(lhs) - np.sqrt((p * ((mR - h) ** 2).sum(-1)).sum() * (p * ((mS - f) ** 2).sum(-1)).sum()))
    print('   identity off by at most %.1e; covariance above the product of the root mean square misses by at most %.1e' % (bad, worst)); print('done')
