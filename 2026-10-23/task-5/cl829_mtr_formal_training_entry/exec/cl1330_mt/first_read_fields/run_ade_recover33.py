"""Step 0 of reply 03. Its reason for dropping the per-action FDE is that known predictions plus stored distances give
back the true endpoint. Does the same hold for the stored per-action ADE, which the registration permits? Made-up data.
Unknown: 30 x 2 true coordinates. Known: the predictions, and one ADE per action. Levenberg-Marquardt from the S0 path.
Usage: run_ade_recover33.py"""
import sys

import made32 as d
import numpy as np

for i in (12, 20):
    m, raw, y, cv, _ = d.window(d.SEEDS[0], i, 6, True)
    q = raw['traj'].astype(np.float64)
    Y = q[np.arange(len(q)), raw['top1'].astype(int)]
    stored = 1000 * np.linalg.norm(Y - y, axis=-1).mean(1)          # what the log holds, mm
    x, lam = Y[0] + .01, 1e-3
    r = 1000 * np.linalg.norm(Y - x, axis=-1).mean(1) - stored
    for step in range(3000):
        e = x - Y
        J = (1000 / 30 * e / np.linalg.norm(e, axis=-1, keepdims=True)).reshape(len(Y), -1)
        A = J.T @ J
        dx = np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-12), -J.T @ r).reshape(30, 2)
        new = 1000 * np.linalg.norm(Y - x - dx, axis=-1).mean(1) - stored
        if new @ new < r @ r:
            x, r, lam = x + dx, new, max(lam / 5, 1e-15)
        else:
            lam *= 4
        if abs(r).max() < 1e-9 or lam > 1e12:
            break
    print('window %d: %d actions, steps %d, largest ADE misfit %.1e mm, largest coordinate error %.3g m, S0 error %.3g m' % (
        i, len(Y), step, abs(r).max(), abs(x - y).max(), abs(Y[0] - y).max()))
sys.exit(0)
