"""Codex's first no-direction world (fixed S, h = 0.1), on his own random stream, in closed form. numpy, no other files.
Three ways to read the slope of S, all pooled over 5 folds x 2 speed groups:
  hindsight  : direct weights fitted on the scored windows themselves (supplement 03, fifth edition)
  as it is   : direct weights fitted on the other four folds, slope of S (Codex, cross-fitted)
  gives way  : direct weights AND the response eta = H^-1 h fitted on the other four folds, slope of S - X eta (sixth edition)
World, per window, three segments of ten frames, mm:  u = (200+100T, 10), (100, 200), (200, 100);  X1 = (200, 0), X2 = (0, 200), X3 = (200, 0),
each on its own segment;  S = (120, 60), (-v, 0), (0, 0);  T = +1 or -1 with equal chance;  v = 60h/sqrt(1+h^2).
With the first weight at (200+100d)/200 the residual of segment 1 is 100(T-d, h); segments 2 and 3 keep residuals (100, 0) and (0, 100).
"""
import math
import sys

import numpy as np

H = 0.1
V = 60 * H / math.hypot(1, H)
N, TRIALS, DRAWS, SEED = 3250, 300, 2000, 27122755


def best_d(p):
    """minimiser of p*|(1-d,h)| + (1-p)*|(-1-d,h)|, by bisection on its increasing derivative"""
    lo, hi = np.full_like(p, -1.5), np.full_like(p, 1.5)
    for _ in range(60):
        d = (lo + hi) / 2
        g = -p * (1 - d) / np.hypot(1 - d, H) + (1 - p) * (1 + d) / np.hypot(1 + d, H)
        lo, hi = np.where(g < 0, d, lo), np.where(g < 0, hi, d)
    return (lo + hi) / 2


def slope(p_eval, d, s1):
    """mean over the three segments of unit residual times displacement; s1 = horizontal part of S left on segment 1"""
    qp, qm = np.hypot(1 - d, H), np.hypot(1 + d, H)
    ex = p_eval * (1 - d) / qp - (1 - p_eval) * (1 + d) / qm
    ey = H * (p_eval / qp + (1 - p_eval) / qm)
    return (ex * s1 + ey * 60) / 3 - V / 3


def left_after_giving_way(p_fit, d):
    """120 - 200*eta, with eta = H11^-1 h1S computed on the fitting windows"""
    qp3, qm3 = np.hypot(1 - d, H) ** 3, np.hypot(1 + d, H) ** 3
    a = p_fit / qp3 + (1 - p_fit) / qm3
    b = p_fit * (1 - d) / qp3 - (1 - p_fit) * (1 + d) / qm3
    return 60 * b / (H * a)


def loss(p, d):
    return (100 * (p * np.hypot(1 - d, H) + (1 - p) * np.hypot(1 + d, H)) + 200) / 3


def count(name, x):
    a, lo, hi = x[:, 0], *np.quantile(x[:, 1:], [.025, .975], axis=1)
    print(f"{name:32s} mean {a.mean():7.3f}  sd {a.std():6.3f} | one band above 0: {int((lo > 0).sum()):3d}/{TRIALS} | two bands above 0: {int(((lo > 0) & (2 * a - hi > 0)).sum()):3d}/{TRIALS} | band below 0: {int((hi < 0).sum()):3d}/{TRIALS}")
    return lo


print(sys.version.split()[0], np.__version__)
rng = np.random.default_rng(SEED)
C = np.empty((TRIALS, DRAWS + 1, 40), np.int32)
for t in range(TRIALS):
    f = rng.multinomial(N, np.ones(40) / 40)
    C[t, 0], C[t, 1:] = f, rng.multinomial(N, f / N, DRAWS)
C = C.reshape(TRIALS, DRAWS + 1, 5, 2, 4)                      # fold, speed group, (T, W)
n, k = C.sum(-1).astype(float), C[..., 2:].sum(-1).astype(float)  # windows, windows with T = +1
ntr, ktr = n.sum(2, keepdims=True) - n, k.sum(2, keepdims=True) - k
p, ptr = k / n, ktr / ntr
d_own, d_tr = best_d(p), best_d(ptr)
pool = lambda x: (x * n).sum((2, 3)) / N

count("hindsight", pool(slope(p, d_own, 120.)))
count("cross-fitted, S as it is", pool(slope(p, d_tr, 120.)))
lo = count("cross-fitted, gives way", pool(slope(p, d_tr, left_after_giving_way(ptr, d_tr))))
d0, s0 = d_tr[:, :1], left_after_giving_way(ptr[:, :1], d_tr[:, :1])
count("  same, weights fixed in draws", pool(slope(p, np.broadcast_to(d0, p.shape), np.broadcast_to(s0, p.shape))))
for c in (-.5, 1.5, 3., 6.):                                     # moving segment 2 of S shifts every slope by c
    print(f"  true slope {c:+.1f}: gives-way band above 0 in {int((lo + c > 0).sum())}/{TRIALS}")

Bc, RF = pool(loss(p, d_tr))[:, 0], pool(loss(p, d_own))[:, 0]
true_misfit = ((loss(.5, d_tr[:, 0]) - loss(.5, np.zeros_like(d_tr[:, 0]))) * n[:, 0]).sum((1, 2)) / N
print(f"direct weights: real misfit {true_misfit.mean():.4f} mm; recoverable with the answers in view {(Bc - RF).mean():.4f}; one fifth of it {(Bc - RF).mean() / 5:.4f}")

# endless new windows, training block of 1,300, every count of T = +1 enumerated with its binomial chance
m = 1300
j = np.arange(m + 1)
w = np.exp(np.array([math.lgamma(m + 1) - math.lgamma(i + 1) - math.lgamma(m - i + 1) for i in j]) - m * math.log(2))
u = w > 1e-14
q, w = j[u] / m, w[u] / w[u].sum()
d = best_d(q)
print("endless new windows, mean slope: S as it is %.3f | coefficient 0.6 fixed in advance %.3f | response learned on the training block %.3f"
      % tuple((w * slope(.5, d, s)).sum() for s in (120., 0., left_after_giving_way(q, d))))
