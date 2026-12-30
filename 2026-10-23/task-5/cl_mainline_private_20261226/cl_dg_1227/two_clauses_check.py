"""Independent check of the two clauses Codex asks to sign with the sixteenth edition. Made-up numbers only; numpy, exact fractions for the proofs. Needs debt_ledger_check.py, feasible_direction_check.py, menu_worlds.py and prior_share.py beside it.
1  The scale grid of the first reads: ratios that are equal as the grid is written and unequal as stored doubles.
2  Own scoring prior and direct correction are one field times two scales. Best error when the pair is taken as one column, and when both stored columns are kept, each with a proof from below; the weights the second needs; how the difference falls with the number of frames.
3  Folds with 0.1 over 0.5 and folds with 0.3 over 1.5: one ratio on paper, two in store.
4  Windows without a donor: what is left can be above zero although both menus agree wherever there are two; the ceiling that does hold.
5  Mean length of the student's miss of the conditional mean, in the four batches of last_edition_check.py, held between two independent estimates.
python two_clauses_check.py A B: A redraws for the direction, B for the two estimates"""
import os
import sys
from fractions import Fraction as Q
from itertools import product
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import feasible_direction_check as V
fit, bound, L = V.fit, V.bound, V.L
GRID = ('0.1', '0.2', '0.3', '0.5', '0.7', '1.0', '1.5', '2.0'); e = np.eye(2)


def tail(S, G, a, b):
    """a*S - b*G without rounding (80-bit), scaled by a power of two: with G it spans what S and G span as stored"""
    d = np.longdouble(a) * S.astype(np.longdouble) - np.longdouble(b) * G.astype(np.longdouble); k = 2. ** (50 - np.floor(np.log2(np.abs(G).max()))); out = (d * k).astype(float); i = np.linspace(0, d.size - 1, 200).astype(int)
    assert all(Q(float(o)) == (a * Q(float(s)) - b * Q(float(g))) * Q(k) for o, s, g in zip(out.ravel()[i], S.ravel()[i], G.ravel()[i])); return out, k


def pair(u, G, S, a, b, other, prove=False):
    ax = lambda q: [q * e[0], q * e[1]]; D, k = tail(S, G, a, b); X3, X5 = np.stack(ax(G) + [other], 1), np.stack(ax(G) + ax(D) + [other], 1); w3, v3 = fit(u, X3, nonneg=(2,))[:2]; w5, v5 = fit(u, X5, nonneg=(4,), w=np.array([w3[0], w3[1], 0, 0, w3[2]]))[:2]
    lo = [float(bound(u, X, nn, w)[0]) / len(u) for X, nn, w in ((X3, (2,), w3), (X5, (4,), w5))] if prove else [np.nan] * 2; return v3, v5, lo, np.abs(w5[2:4]).max() * k * a


def miss(job):
    i, A, B = job; import menu_worlds as M, prior_share as P
    w = P.world(1000 + i, own=.3); z, u, S, fo, rr = (w[k] for k in ('z', 'u', 's', 'fold', 'rr')); n = len(fo); f = np.empty_like(S); learn = P.learner(z, i)
    for a in range(5): tr, te = np.flatnonzero(fo != a), np.flatnonzero(fo == a); f[te] = learn((S / rr[:, None, None]).reshape(n, -1), tr, fo[tr], te)[0].reshape(-1, 6, 2) * rr[te][:, None, None]
    p = (w['prior'] * np.array(M.LAMS)[w['rule'][fo, 0].astype(int)][:, None, None]).astype(np.float32); cut = w['rule'][fo, 1].astype(np.float32); l0 = L(p).mean(1); g = np.random.default_rng([i, 20261228, 55]); st = M.ST.astype(np.float32); r32 = rr.astype(np.float32)

    def mean(m):
        tot = np.zeros((n, 2)); sq = np.zeros(n)
        for _ in range(m):
            x = .05 * g.standard_normal((n, 8, 2), np.float32); x[:, :, 0] += .27 * g.standard_normal((n, 1), np.float32); x *= r32[:, None, None]; s = np.zeros((n, 8), np.float32)
            for t in range(6): s += np.sqrt((p[:, t, 0, None] - st[t] * x[:, :, 0]) ** 2 + (p[:, t, 1, None] - st[t] * x[:, :, 1]) ** 2)
            s = l0[:, None] - s / 6; j = s.argmax(1); k = np.arange(n); y = x[k, j] * (s[k, j] > cut)[:, None]; tot += y; sq += (y.astype(float) ** 2).sum(1)
        return tot / m, sq / m
    a, b = mean(A), mean(B); R = lambda q: M.prof(q[0]) - f; d = M.unit(R(a)); lo, hi = M.dot(d, R(b)).mean(1), L(R(b)).mean(1); v = (7 / 12) ** 2 * b[1] / B  # each estimate's own variance is at most this
    return lo.mean(), hi.mean(), v.sum() / n ** 2, (M.err(u - f) - M.err(u - S)).mean(), (hi - lo).mean()


if __name__ == '__main__':
    same = lambda c: Q(c[0]) * Q(c[3]) == Q(c[1]) * Q(c[2]); st = lambda c: Q(float(c[0])) * Q(float(c[3])) == Q(float(c[1])) * Q(float(c[2])); P2 = [c for c in product(GRID, repeat=4) if (c[0], c[1]) < (c[2], c[3])]; eq = [c for c in P2 if same(c)]; bad = [c for c in eq if not st(c)]
    print('1. two folds, scale of the own scoring prior over scale of the direct correction, eight by eight: %d pairs of folds with one ratio as the grid is written; %d of them have two ratios as stored doubles, such as %s; equal as stored but not as written: %d' % (len(eq), len(bad), '; '.join('%s/%s and %s/%s' % c for c in bad if c in (('0.1', '0.5', '0.3', '1.5'), ('0.2', '0.3', '1.0', '1.5'))), sum(st(c) and not same(c) for c in P2)))
    r = np.random.default_rng(1228)
    for n in (90, 1500):
        p = r.normal(size=(n, 2)) * 170; u = p * .4 + r.normal(size=(n, 2)) * 90; other = r.normal(size=(n, 2)) * 60; v3, v5, lo, big = pair(u, .7 * p, 1.5 * p, 7, 15, other, True); print('2. %d frames, the field of feasible_direction_check.py: one column for the pair, best error between %.4f and %.4f mm; both stored columns, between %.4f and %.4f mm; difference %.4f mm, with weights near %.0e' % (n, lo[0], v3, lo[1], v5, v3 - v5, big), flush=True)
    for m in (3, 50, 200, 800, 3200):
        q = []
        for s in range(20):
            r = np.random.default_rng([s, m]); T = np.linspace(1 / 30, 1, 30)[None, :, None]; way = lambda k: (r.normal(size=(m, 1, 2)) * k * T).reshape(-1, 2); p = way(300) + r.normal(size=(30 * m, 2)) * 5; u = p * .4 + way(160); q.append(np.subtract(*pair(u, .7 * p, 1.5 * p, 7, 15, way(100))[:2]))
        print('2. windows of 30 frames, the miss shared within a window, %d windows, 20 sets: difference %.4f mm on average, %.4f at most' % (m, np.mean(q), max(q)), flush=True)
    for m in (50, 800, 3200):
        q = []
        for s in range(10):
            r = np.random.default_rng([s, m, 3]); p = r.normal(size=(30 * m, 2)) * 170; k = np.repeat(np.arange(m) % 5 < 3, 30)[:, None]; u = p * .4 + r.normal(size=(30 * m, 2)) * 90; q.append(np.subtract(*pair(u, np.where(k, .5, 1.5) * p, np.where(k, .1, .3) * p, 5, 1, r.normal(size=(30 * m, 2)) * 60)[:2]))
        print('3. three folds at 0.1/0.5, two at 0.3/1.5, the prior\'s best share .4 in all five, %d windows, 10 sets: keeping both stored columns wins %.3f mm on average, %.3f to %.3f' % (m, np.mean(q), min(q), max(q)), flush=True)
    g = np.linspace(-3, 3, 601); a, b = np.meshgrid(g, g[g >= 0], indexing='ij'); print('4. two windows, own move = target = 1, 2; a donor in the first only, its menu the same: change of menu where there is a donor 0; whole slice, no donor = no move, %.2f; what is left %.2f; donors in both: %.2f' % ((0 + 2) / 2, ((np.abs(1 - a - b) + np.abs(2 - a)) / 2).min(), ((np.abs(1 - a - b) + np.abs(2 - a - 2 * b)) / 2).min()))
    r = np.random.default_rng(5); over, masked, worst = 0, 0, 0.
    for _ in range(400):
        n = 40; has = r.random(n) < .7; X = r.normal(size=(n, 2, 2)) * 10; S = r.normal(size=(n, 2)) * 10; T = np.where((has & (r.random(n) < .6))[:, None], S, r.normal(size=(n, 2)) * 10) * has[:, None]; base = X[:, 0] * .3; Vv = base + S; u = Vv + r.normal(size=(n, 2)) * r.choice([1., 6.]); D = np.stack([X[:, 0], X[:, 1], T], 1); left = fit(u, D, nonneg=(2,), w=np.array([.3, 0, 1.]))[1] - L(u - Vv).mean(); d = L(u - base - T) - L(u - Vv); over += left > d.mean() + 1e-6; masked += left > (d * has).mean() + 1e-3; worst = max(worst, left - (d * has).mean())
    print('4. 400 random slices of 40 windows, three in ten without a donor: what is left above the change of menu over the whole slice %d times; above the change counted where there is a donor %d times, by up to %.2f mm' % (over, masked, worst), flush=True)
    from multiprocessing import Pool
    A, B = int(sys.argv[1]), int(sys.argv[2])
    with Pool(4) as pool: o = np.array(pool.map(miss, [(i, A, B) for i in range(4)]))
    lo, hi, var, gap, _ = o.mean(0); m = np.sqrt(79 * o[:, 2].sum() / 16); print('5. same four batches, %d and %d redraws a window: advantage over the student %.4f mm; mean length of the miss of the conditional mean between %.4f and %.4f mm, noise allowance %.4f: from %.3f to %.3f mm, 97.5%% for the redraws alone; by batch %s' % (A, B, gap, lo, hi, m, lo - m, hi + m, ', '.join('%.2f to %.2f' % (x[0], x[1]) for x in o)))
    print('done')
