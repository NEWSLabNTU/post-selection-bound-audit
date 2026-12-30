"""Checks behind supplement 03, sixteenth edition. Made-up numbers only, numpy only. Needs prior_share.py and menu_worlds.py beside it.
1  Codex's three rows: leaving out both axes of the swap's own prior changes the opponent; going axis by axis, and leaving out only an axis that is the same multiple of a column already there in every row, does not.
2  Twins: if every window had m windows with the very same prior, how small could a bound on the prior's share of the gain get? World 'own .3' with the real swap rule.
3  Pairs of windows: the common part and the part that needs the direction to change, taken together, on random vectors.
4  Coverage of the upper end in fit_bound.py when the student is almost right.
5  The needed share counts a fixed lean of the prior too.
6  Windows without a donor: both sides of the split must use the same windows.
python last_edition_check.py N: N batches in part 2"""
import os
import sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import prior_share as P
L = lambda x: np.sqrt((x ** 2).sum(-1))

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    print('1. three rows, one frame: ungated prior (2,2), (0,1), (0,.5); own scoring prior half of it; direct correction fires on the first only; the other correction gives (0,1) on all')
    G = np.array([[2., 2.], [0, 1.], [0, .5]]); S = G / 2; CG = G * np.array([1., 0, 0])[:, None]; ex, ey = np.eye(2); col = lambda v, e: ((v @ e)[:, None] * e).ravel(); base = [col(CG, ex), col(CG, ey), np.tile(ey, 3)]
    t = np.linspace(0, 1, 100001); red = (np.abs(.5 - t) + np.abs(.25 - t)).min() / 3; stack = lambda c: np.stack(c, 1); best = lambda c: L((S.ravel() - stack(c) @ np.linalg.lstsq(stack(c), S.ravel(), rcond=None)[0]).reshape(-1, 2)).mean()
    same = lambda e: bool((S @ e * 2 == CG @ e).all())  # this axis is the same multiple of the direct correction's column in every row
    axis = base + [col(S, e) for e in (ex, ey) if not same(e)]; whole = base + [col(S, ex), col(S, ey)]
    print('   both axes left out: least error %.5f; both axes kept: rank %d of %d columns, error %.5f' % (red, np.linalg.matrix_rank(stack(whole)), len(whole), best(whole)))
    print('   axis by axis: along is the same multiple in every row %s, across %s; along left out, across kept: rank %d of %d columns, error %.5f' % (same(ex), same(ey), np.linalg.matrix_rank(stack(axis)), len(axis), best(axis)))

    print('2. twins with the very same prior, world own .3, %d batches: mean length of the average of m residuals of the student, mm' % N)
    ms = (1, 2, 4, 8, 32, 128, 1024); out = []
    src = open(P.__file__).read(); a = "    R = 80;"; assert src.count(a) == 1
    b = "    got = {}; acc = np.zeros_like(S)\n    for q in range(1, 1025):\n        acc += redraw() - f\n        if q in (1, 2, 4, 8, 32, 128, 1024): got[q] = err(acc / q).mean()\n    return dict(gap=(err(u - f) - err(u - S)).mean(), charge=err(S - f).mean(), **{'m%d' % k: v for k, v in got.items()})\n" + a
    i = src.index("        rh[te] = fit("); j = src.index("\n", i); src = src[:i] + "pass" + src[j:]
    k = src.index("        for b in range(5):"); k2 = src.index("        pass" if "        pass" in src else "pass", k); src = src[:k] + src[k2:]
    src = src.replace("; ft = np.zeros_like(S)\n", "\n", 1); src = src.replace("\npass\n", "\n", 1); W = {'__name__': 'tw', '__file__': P.__file__}; exec(compile(src.replace(a, b, 1), 'tw', 'exec'), W)
    for n in range(N): out.append(W['one'](('own .3', n)))
    m = lambda key: np.mean([o[key] for o in out])
    print('   gain of the swap over its student %.2f; its own length %.2f; average of 1, 2, 4, 8, 32, 128, 1024 twins: %s' % (m('gap'), m('charge'), ', '.join('%.2f' % m('m%d' % q) for q in ms)))

    r = np.random.default_rng(16); print('3. two windows, 200,000 random frames: directions b1, b2 inside the unit disc, moves R1, R2')
    b1, b2 = (lambda v: v / np.maximum(L(v), 1)[..., None])(r.normal(size=(2, 200000, 2))); R1, R2 = r.normal(size=(2, 200000, 2)) * np.exp(r.normal(size=(2, 200000, 1))); lhs = (b1 * R1).sum(-1) + (b2 * R2).sum(-1); A, B, d = L(R1 + R2), L(R1 - R2), L(b1 - b2); th = np.minimum(np.arctan2(B, A), np.arcsin(np.minimum(d / 2, 1))); both = A * np.cos(th) + B * np.sin(th); sep = A + B * d / 2
    print('   added up as if apart: over by none %s; at the best angle: over by none %s, and never above the first %s; mean of the two bounds %.3f, %.3f' % ((lhs <= sep + 1e-12).all(), (lhs <= both + 1e-12).all(), (both <= sep + 1e-12).all(), sep.mean(), both.mean()))

    print('4. one prior state, sides +1 with chance .51, 20,000 batches of 3,247: true miss .02'); n = 3247; gr = np.random.default_rng(0).integers(0, 40, n); z = np.bincount(gr, minlength=40); K = 20000; s = 2 * r.binomial(z, .51, (K, 40)) - z; T = s.sum(1); v = (T ** 2 - n) / (n * (n - 1)); rest = n - z; jk = ((T[:, None] - s) ** 2 - rest) / (rest * (rest - 1)); up = np.sqrt(np.maximum(v + 1.96 * np.sqrt(39) * jk.std(1), 0)); lo = T / n - 1.96 * np.sqrt((1 - (T / n) ** 2) / n)
    print('   upper end below the true miss in %.1f%%; calls something new in %d' % (100 * (up < .02).mean(), (lo > up).sum()))

    R = np.r_[np.ones(6), -np.ones(4)]; print('5. a prior that is the same everywhere, target always +1, moves +1 and -1 six to four: needed share %.2f; share of the moves it explains %.2f, of the direction 1.00' % (R.mean() / np.sqrt((R ** 2).mean()), R.mean() ** 2))
    V, F, W2, I = np.zeros(2), np.zeros(2), np.array([0., 1.]), np.array([1., 0.]); print('6. two windows, donor in the first only: menu change on donor windows %.2f; student split over all windows %.2f, over donor windows %.2f' % ((I * (W2 - V)).mean(), (W2 - F).mean() + (F - V).mean(), (I * (W2 - F)).mean() + (I * (F - V)).mean())); print('done')
