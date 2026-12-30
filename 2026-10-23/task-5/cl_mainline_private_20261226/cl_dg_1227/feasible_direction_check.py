"""An independent check of Codex's lower bound that needs no smallest eigenvalue. Made-up numbers only; numpy for the trial solution, exact fractions for the proof. Needs debt_ledger_check.py beside it.
Any z with |z| <= 1 in every frame, exactly orthogonal to the free columns and with no positive moment on the columns that may not go negative, gives: weighted error of every allowed fit >= sum c <z, u>.
From a trial direction q (the residual divided by its smoothed length, the same smoothing as in the trial fit): solve G h = m exactly on the free columns (a solution exists even when G is singular), add a non-negative column when its moment comes out positive, and shrink (q - X h) by 1 + sqrt(h'm).
1  Codex's three rows with both axes of the own scoring prior kept.
2  The own scoring prior and the direct correction are the same field times 1.5 and 0.7, each rounded when stored: as stored, neither bound is of use; taken as the multiple it is by its settings, it is.
3  Random small problems, a third of them with columns that depend on each other exactly as stored: never above any fit found, and how far below.
4  A column that only a few scenes tell apart from the others: how often a resample loses them all.
5  The hand case of property 25 with the sum of its first two columns sent as one more: the sign that column may take decides the answer.
python feasible_direction_check.py"""
import hashlib
import os
from fractions import Fraction as Q
from math import isqrt
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); raw = open(os.path.join(here, 'debt_ledger_check.py'), 'rb').read(); assert hashlib.sha256(raw).hexdigest() == '79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'; exec('\n'.join(raw.decode('utf8').splitlines()[8:38]))  # length, move, fit
L = lambda x: np.sqrt((x ** 2).sum(-1))


def solve(G, m, E):
    """one exact solution of G h = m on the columns E; zero pivots are left at zero, and the row must then vanish too"""
    A = [[G[i][j] for j in E] + [m[i]] for i in E]; n = len(E); piv = []; r = 0
    for k in range(n):
        p = next((i for i in range(r, n) if A[i][k] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; A[r] = [v / A[r][k] for v in A[r]]
        for i in range(n):
            if i != r and A[i][k] != 0: f = A[i][k]; A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        piv.append(k); r += 1
    assert all(row[-1] == 0 for row in A[r:]); h = [Q(0)] * len(m)
    for i, k in enumerate(piv): h[E[k]] = A[i][-1]
    return h, len(piv)


def bound(u, X, nonneg, w, c=None, eps=1e-3):
    """u [n,2], X [n,p,2], whole counts c, trial weights w: exact lower bound on the weighted sum of errors, and the rank met on the free columns"""
    n, p = X.shape[:2]; c = np.ones(n, int) if c is None else c; on = np.flatnonzero(c); r = u - np.einsum('npd,p->nd', X, w); q = r / np.sqrt((r ** 2).sum(1) + eps ** 2)[:, None] * (1 - 2. ** -40); Z = [[Q(int(v * 2 ** 30), 2 ** 30) for v in q[i]] for i in on]; assert all(a * a + b * b <= 1 for a, b in Z)
    x = [[[Q(float(X[i, j, d])) for d in (0, 1)] for j in range(p)] for i in on]; uu = [[Q(float(v)) for v in u[i]] for i in on]; C = [int(c[i]) for i in on]; mom = lambda z: [sum(ci * (xi[j][0] * zi[0] + xi[j][1] * zi[1]) for ci, xi, zi in zip(C, x, z)) for j in range(p)]
    G = [[sum(ci * (xi[a][0] * xi[b][0] + xi[a][1] * xi[b][1]) for ci, xi in zip(C, x)) for b in range(p)] for a in range(p)]; m = mom(Z); E = [j for j in range(p) if j not in nonneg]
    while True:
        h, rank = solve(G, m, E) if E else ([Q(0)] * p, 0); left = [m[j] - sum(G[j][k] * h[k] for k in range(p)) for j in range(p)]; bad = [j for j in range(p) if j not in E and left[j] > 0]
        if not bad: break
        E = sorted(E + bad)
    assert all(left[j] == 0 for j in range(p) if j not in nonneg) and all(left[j] <= 0 for j in nonneg); s2 = sum(a * b for a, b in zip(h, m)); assert s2 >= 0; big = 10 ** 24; s = Q(isqrt(s2.numerator * big // s2.denominator) + 1, isqrt(big)) if s2 else Q(0)
    z = [[(zi[d] - sum(xi[j][d] * h[j] for j in range(p))) / (1 + s) for d in (0, 1)] for xi, zi in zip(x, Z)]; assert all(a * a + b * b <= 1 for a, b in z); low = sum(ci * (zi[0] * ui[0] + zi[1] * ui[1]) for ci, zi, ui in zip(C, z, uu)); return max(low, Q(0)), rank


if __name__ == '__main__':
    r = np.random.default_rng(1228)
    G = np.array([[2., 2.], [0, 1.], [0, .5]]); S = G / 2; CG = G * np.array([1., 0, 0])[:, None]; e = np.eye(2); X = np.stack([CG * e[0], CG * e[1], np.tile(e[1], (3, 1)), S * e[0], S * e[1]], 1)
    u = S + np.array([[0, 0], [0, 0], [.25, 0]]); w = np.array([0, 0, 0, 1., 1.]); b, rank = bound(u, X, (), w); print('1. three rows, both axes kept, five columns of rank %d; target = own move plus .25 along in the third row, which no column can give: least error .25 in the sum, bound %.9f' % (np.linalg.matrix_rank(X.transpose(0, 2, 1).reshape(6, 5)), float(b)))

    for n in (90, 1500):
        p = r.normal(size=(n, 2)) * 170; u = p * .4 + r.normal(size=(n, 2)) * 90; other = r.normal(size=(n, 2)) * 60; X = np.stack([.7 * p * e[0], .7 * p * e[1], 1.5 * p * e[0], 1.5 * p * e[1], other], 1); A = X / np.sqrt((X ** 2).sum((0, 2)))[None, :, None]; lam = np.linalg.eigvalsh(np.einsum('nad,nbd->ab', A, A))[0]
        w3, v3 = fit(u, X[:, [0, 1, 4]], nonneg=(2,))[:2]; b5, rank = bound(u, X, (4,), np.array([w3[0], w3[1], 0, 0, w3[2]])); b3, _ = bound(u, X[:, [0, 1, 4]], (2,), w3)
        print('2. same field times .7 and 1.5, %d frames: stored pairs that keep the exact ratio %.0f%%, smallest eigenvalue %.0e; best error %.4f mm; bound with the second pair as stored %.4f mm; bound with the second pair taken as the multiple it is %.4f mm' % (n, 100 * (X[:, 2, 0] == 1.5 / .7 * X[:, 0, 0]).mean(), lam, v3, float(b5) / n, float(b3) / n), flush=True)

    first, gap, over, sing = [], [], 0, 0
    for t in range(300):
        n, k = 24, 5; X = np.round(r.normal(size=(n, k, 2)) * 20 * 2 ** 20) / 2 ** 20; dep = t % 3 == 0  # on a grid, so that sums are stored without rounding
        if dep: X[:, 3] = X[:, 0] * 2 - X[:, 1]; X[:, 4] = X[:, 2] * .5
        u = r.normal(size=(n, 2)) * 60 + X[:, 0] * r.normal(); c = r.multinomial(n, np.full(n, 1 / n)); nn = (2, 4); keep = [0, 1, 2] if dep else list(range(5)); val, b, tries = np.inf, 0., []
        for st in [np.zeros(len(keep))] + [r.random(len(keep)) for _ in range(12)]:
            wk = fit(u, X[:, keep], nonneg=(2,) if dep else nn, c=c.astype(float), w=st)[0]; w = np.zeros(k); w[keep] = wk; v = (c * L(u - np.einsum('nkd,k->nd', X, w))).sum(); val = min(val, v); b = max(b, float(bound(u, X, nn, w, c)[0])); tries.append(val - b)
            if val - b <= 1e-3 * c.sum(): break
        for _ in range(50): w2 = w + r.normal(size=k) * r.choice([.001, .1, 1.]); w2[list(nn)] = np.maximum(w2[list(nn)], 0); over += (c * L(u - np.einsum('nkd,k->nd', X, w2))).sum() < b
        over += val < b - 1e-9; sing += dep; first.append(tries[0] / c.sum()); gap.append(tries[-1] / c.sum())
    first, gap = np.array(first), np.array(gap); print('3. 300 random problems, %d with dependent columns: bound above a fit found %d times; more than .001 mm between fit and bound after one start %d, after up to 13 starts %d; largest then %.1e mm' % (sing, over, (first > 1e-3).sum(), (gap > 1e-3).sum(), gap.max()))
    u = np.array([[2., 1.], [0, 1.]]); x, B = np.array([[1., 0], [1., 0]]), np.array([[0., 0], [2., 0]]); X = np.stack([x, B, x, x + B], 1); a = [fit(u, X[:, [0, 1, 3]], nonneg=nn_)[:2] for nn_ in ((1, 2), (1,))]; got = [bound(u, X, nn_, np.array([w_[0], w_[1], 0, w_[2]]))[0] for nn_, (w_, _) in zip(((1, 3), (1,)), a)]
    five = ('5. target (2,1), (0,1); columns x, base, x again, x + base; the sum column not below zero: least error %.6f, bound %.6f; the sum column free: least error %.6f, bound %.6f' % (a[0][1], float(got[0]) / 2, a[1][1], float(got[1]) / 2))
    print('4. 2,000 resamples of 3,247 scenes, a column told apart by m scenes only; expected resamples that lose them all: ' + ', '.join('m=%d: %.0f' % (m, 2000 * (1 - m / 3247) ** 3247) for m in (1, 2, 3, 4, 6, 8)) + '; more than 50 of them move the 2.5% end'); print(five); print('done')
