"""Supplement 03, seventh edition. Splits the held-out slope of S into "new direction" and "tuning relief" by halving the training windows.
numpy only, no other files, everything synthetic, one process, about two minutes.
 1  exact enumeration in Codex's second world (training and scoring rows alike; at the best direct correction S has slope zero in every window)
 2  the same world on Codex's own random stream (seed 27122762): the slope of edition six and its two parts, 2,000 paired draws, all refitted
 3  Codex's nested-feature example: the same models on both sides, against the deployed model on the scored side
 4  the hand example of property 28
 5  the ceiling: for any direct weights w and any share t >= 0 of S, gain over the best direct correction <= t x slope of S at that best correction
World of 1 and 2, per window, three segments of ten frames, mm:  X = (200, 0), u = (200+100T, 100), S = (60T, -60+tau W);  T, W fair signs.
With weight w = 1 + d/2 the residual is 100 (T-d, 1).
"""
import itertools
import math
import sys
import time

import numpy as np

T0 = time.time()
print(sys.version.split()[0], np.__version__)


def best_d(p):
    """minimiser of p |(1-d,1)| + (1-p) |(1+d,1)|"""
    lo, hi = np.full_like(p, -1.), np.full_like(p, 1.)
    for _ in range(60):
        d = (lo + hi) / 2
        g = p * (1 - d) / np.hypot(1 - d, 1) - (1 - p) * (1 + d) / np.hypot(1 + d, 1)
        lo, hi = np.where(g > 0, d, lo), np.where(g > 0, hi, d)
    return (lo + hi) / 2


# ---------------------------------------------------------------- 1
def exact(n):
    """expected slope of S after the direct weight has given way; training block of n windows, every count of T = +1 enumerated"""
    p = np.arange(n + 1) / n
    q = np.array([math.comb(n, i) / 2 ** n for i in range(n + 1)])
    d = best_d(p)
    a, b = 1 - d, -1 - d
    ra, rb = np.hypot(a, 1), np.hypot(b, 1)
    eta200 = (p * (60 + 60 * a) / ra ** 3 + (1 - p) * (-60 + 60 * b) / rb ** 3) / (p / ra ** 3 + (1 - p) / rb ** 3)
    return float(q @ (.5 * ((a * (60 - eta200) - 60) / ra + (b * (-60 - eta200) - 60) / rb)))


print("1. exact enumeration, endless new windows; true slope at the best direct correction = 0")
E = {n: exact(n) for n in (325, 650, 1300, 2600, 5200)}
for n in (650, 1300, 2600, 5200):
    print(f"   training windows {n:4d}: slope {E[n]:.6f} | at half the windows {E[n // 2]:.6f} | new direction = 2 x full - half = {2 * E[n] - E[n // 2]:+.6f}")

# ---------------------------------------------------------------- 2
N, TRIALS, DRAWS, SEED = 3250, 300, 2000, 27122762
walsh = np.array([[1 - 2 * (bin(j & k).count("1") % 2) for k in range(1, 11)] for j in range(16)])
TT, WW = walsh[:, :9], walsh[:, 9:10]                       # nine responses (3 seeds x 3 segments), one common W
SUMS = np.c_[(1 + TT) // 2, WW * ((1 + TT) // 2), WW * ((1 - TT) // 2)].astype(np.int64)
GRID = np.linspace(0, 1, 400001)
TAB = best_d(GRID)
TAUS = (0., 3., 10.)


def slopes(z):
    """z [draws, 5 folds, 2 speed groups, 16 window types] -> [tau, (four folds, mean of the six pairs), draws]"""
    n = z.sum(-1).astype(float)
    s = (z @ SUMS).astype(float)
    k, wp, wm = s[..., :9], s[..., 9:18], s[..., 18:]
    out = np.zeros((len(TAUS), 2, len(z)))
    for a in range(5):
        rest = [b for b in range(5) if b != a]
        for S, share, which in [(rest, 1., 0)] + [(list(c), 1 / 6, 1) for c in itertools.combinations(rest, 2)]:
            m = n[:, S].sum(1)[..., None]
            kt, wpt, wmt = k[:, S].sum(1), wp[:, S].sum(1), wm[:, S].sum(1)
            d = np.interp(kt / m, GRID, TAB)
            x, y = 1 - d, -1 - d
            rx, ry = np.hypot(x, 1), np.hypot(y, 1)
            den = kt / rx ** 3 + (m - kt) / ry ** 3
            e0 = (kt * (60 + 60 * x) / rx ** 3 + (m - kt) * (-60 + 60 * y) / ry ** 3) / den
            e1 = -(wpt * x / rx ** 3 + wmt * y / ry ** 3) / den
            na = n[:, a][..., None]
            along = k[:, a] * x / rx + (na - k[:, a]) * y / ry
            base = k[:, a] * (60 * x - 60) / rx + (na - k[:, a]) * (-60 * y - 60) / ry
            noise = wp[:, a] / rx + wm[:, a] / ry
            for i, tau in enumerate(TAUS):
                out[i, which] += share * (base + tau * noise - (e0 + tau * e1) * along).sum((1, 2)) / (9 * N)
    return out


rng = np.random.default_rng(SEED)
res = np.empty((TRIALS, len(TAUS), 3, 3))                   # point, lower, upper of: slope, new direction, tuning relief
for t in range(TRIALS):
    f = rng.multinomial(N, np.full(160, 1 / 160))
    z = np.concatenate([f[None], rng.multinomial(N, f / N, size=DRAWS)]).reshape(DRAWS + 1, 5, 2, 16)
    o = slopes(z)
    for i in range(len(TAUS)):
        for j, v in enumerate((o[i, 0], 2 * o[i, 0] - o[i, 1], o[i, 1] - o[i, 0])):
            res[t, i, j] = v[0], *np.quantile(v[1:], [.025, .975])
print(f"2. Codex's stream, {TRIALS} batches of {N} windows, one 95% percentile band each")
for i, tau in enumerate(TAUS):
    c = [(int((res[:, i, j, 1] > 0).sum()), int((res[:, i, j, 2] < 0).sum()), res[:, i, j, 0].mean()) for j in range(3)]
    print(f"   tau {tau:4.0f} | slope of edition six: band above 0 in {c[0][0]:3d}, mean {c[0][2]:+.4f} | new direction: above {c[1][0]:3d}, below {c[1][1]:d}, mean {c[1][2]:+.4f} | tuning relief: above {c[2][0]:3d}, mean {c[2][2]:+.4f}")

# ---------------------------------------------------------------- 3
print("3. nested-feature example: one live segment of three, 100 mm across; target 100+25T, S = target+2W")
T, U, V, Wd = np.array(list(itertools.product([-1., 1.], repeat=4))).T
target, S = 100 + 25 * T, 100 + 25 * T + 2 * Wd


def fit(x, u):
    lo, hi = -5., 5.
    for _ in range(100):
        a = (lo + hi) / 2
        e = u - a * x
        lo, hi = (a, hi) if (x * e / np.hypot(e, 100)).mean() > 0 else (lo, a)
    return (lo + hi) / 2


def give_way(x, s, w):
    r = np.hypot(target - w * x, 100) ** 3
    return (x * s / r).mean() / (x * x / r).mean()


def slope(x, s, w, eta):
    e = target - w * x
    return (e / np.hypot(e, 100) * (s - eta * x)).mean() / 3


def best_loss(x, t):
    u = target - t * S
    return (np.hypot(u - fit(x, u) * x, 100).mean() + 200) / 3


xt, xd, xs = 100 + 25 * U, target, 100 + 25 * V            # training rows; scored rows by the deployed model; scored rows by the same model as the training rows
w = fit(xt, target)
eta = give_way(xt, S, w)
print(f"   weight {w:.6f}, give-way {eta:.6f} | scored by the deployed model {slope(xd, S, w, eta):+.6f} (true slope there {(best_loss(xd, 0) - best_loss(xd, 1e-4)) / 1e-4:+.6f})")
print(f"   scored by the same model {slope(xs, S, w, eta):+.6f} (true slope there {(best_loss(xs, 0) - best_loss(xs, 1e-4)) / 1e-4:+.6f}, by a step of 1e-4)")
for deg in (60, 45, 30, 20):
    x = 100 + 25 * (math.cos(math.radians(deg)) * T + math.sin(math.radians(deg)) * U)
    w = fit(x, target)
    print(f"   if the two versions of the column correlate {math.cos(math.radians(deg)):.2f}: deployed-model slope {slope(xd, S, w, give_way(x, S, w)):+.6f}")

# ---------------------------------------------------------------- 4
print("4. hand example: one window a fold, residuals (-3,4) (-1,4) (1,4) (3,4), scored window (1,1); X = (1,0), S = (1,-1) everywhere")
R = np.array([[-3., 4.], [-1., 4.], [1., 4.], [3., 4.]])


def hand(rows, scored=np.array([1., 1.])):
    w = float(np.mean(R[rows, 0]))                          # equal heights in symmetric pairs: the best weight is the middle
    e = R[rows] - [w, 0]
    r = np.hypot(*e.T)
    u = e / r[:, None]
    eta = ((1 - u[:, 0] * (u[:, 0] - u[:, 1])) / r).sum() / ((1 - u[:, 0] ** 2) / r).sum()
    g = scored - [w, 0]
    return float(g @ (np.array([1., -1.]) - [eta, 0]) / np.hypot(*g))


z4 = hand([0, 1, 2, 3])
z2 = float(np.mean([hand(list(c)) for c in itertools.combinations(range(4), 2)]))
print(f"   four folds {z4:+.5f}, six pairs {z2:+.5f} -> new direction {2 * z4 - z2:+.5f}, tuning relief {z2 - z4:+.5f}")
print(f"   must fail: taken the other way round {2 * z2 - z4:+.5f}; only the two complementary halves (first two, last two) {2 * z4 - (hand([0, 1]) + hand([2, 3])) / 2:+.5f}; summed instead of averaged {2 * z4 - 6 * z2:+.5f}")

# ---------------------------------------------------------------- 5
print("5. the ceiling, random populations of 40 window types x 3 frames, three direct columns")
g = np.random.default_rng(3)
worst, bad, tried, gain = -np.inf, 0, 0, 0
for _ in range(60):
    u = 200 * g.normal(size=(120, 2))
    X = 60 * g.normal(size=(120, 3, 2)) + .3 * u[:, None]
    s = 60 * g.normal(size=(120, 2)) + .1 * g.normal() * u
    w = np.zeros(3)
    for _ in range(60):
        e = u - np.einsum("j,njk->nk", w, X)
        r = np.linalg.norm(e, axis=1)
        d = np.einsum("nk,njk->nj", e / r[:, None], X)
        Hm = (np.einsum("nik,njk->nij", X, X) - d[:, :, None] * d[:, None, :]) / r[:, None, None]
        step = np.linalg.solve(Hm.mean(0), d.mean(0))
        while np.linalg.norm(u - np.einsum("j,njk->nk", w + step, X), axis=1).mean() > r.mean() and np.abs(step).max() > 1e-13:
            step = step / 2
        w = w + step
    e = u - np.einsum("j,njk->nk", w, X)
    r = np.linalg.norm(e, axis=1)
    sig = float((e / r[:, None] * s).sum(1).mean())
    for _ in range(400):
        t = float(g.exponential(.5))
        v = w + g.normal(size=3) * g.choice([.01, .1, 1.])
        D = r.mean() - np.linalg.norm(u - np.einsum("j,njk->nk", v, X) - t * s, axis=1).mean()
        tried += 1
        gain += D > 0
        worst = max(worst, D - t * sig)
        bad += D > t * sig + 1e-9
print(f"   {tried} combinations tried, {gain} of them beat the best direct correction, ceiling broken {bad} times, largest gain minus ceiling {worst:.2e} mm")
print(f"done in {time.time() - T0:.0f} s")
