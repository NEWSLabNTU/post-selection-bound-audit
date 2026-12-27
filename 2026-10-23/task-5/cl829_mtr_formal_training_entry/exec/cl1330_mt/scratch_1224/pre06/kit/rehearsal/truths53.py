"""Two made-up truths for the run before 06 (mainline's note 6bcb8c2f, section 2): one with planted signals, one without, and the same noise in both. No label is opened: everything
is made from what is stored of the forecasts, the past the model was fed and the name of the window.
  y = S0 + noise(window)                       the one without a signal
  y = S0 + noise(window) + A(window) + B(window)      the one with signals; A and B only in windows that have a replacement
A  what one forward correction can find. A drift of one fixed size and one fixed shape along one axis; only its side, plus or minus, changes from window to window, and the side can
   be told from the 36 numbers of the first forward pass the arms are given. N6 moves the path by a fixed shape with a side read off the same 36 numbers.
B  what only a replacement can find. The truth moves to where one replacement of the menu of this very window puts the path: the one that comes nearest to S0 pushed along the OTHER
   axis, to a side that can also be told from the 36 numbers. N6 cannot go there, for its shape lies along the first axis; S can, for that path stands in its menu.
The side: the 36 numbers, each as a distance from its mean in standard deviations and cut at three, are added with weights drawn once by name; above the median of the windows of
the same speed layer it is plus, else minus. Without the layers C-eval, a median per speed layer, would take a part of the signal away.
Noise: a drift and a bend in a direction of its own, larger along the axis of A than across it, its size drawn from window to window."""
import math
from hashlib import sha256

import numpy as np

T = np.arange(1, 31) / 30.
SHAPE = (T + T ** 2) / (T + T ** 2).mean()               # its mean over the thirty frames is one: a size in mm is then a mean distance over the frames
AXIS = dict(along=np.array([1., 0.]), across=np.array([0., 1.]))
OTHER = dict(along='across', across='along')


def stream(*name):
    return np.random.Generator(np.random.PCG64(int(sha256('|'.join(map(str, name)).encode()).hexdigest()[:16], 16)))


def noise(name, sid, metres, axis):
    """metres: half of the windows end less than about this far off after three seconds."""
    r = stream(name, 'noise', sid)
    a, b, w, size = r.uniform(0, 2 * math.pi), r.uniform(0, 2 * math.pi), r.uniform(.2, .8), metres * math.exp(r.normal(0, .6))
    main, side = AXIS[axis], AXIS[OTHER[axis]]
    u, v = (math.cos(x) * main + .4 * math.sin(x) * side for x in (a, b))
    return size * (w * T[:, None] * u + (1 - w) * T[:, None] ** 2 * v) + r.normal(0, .01, (30, 2))


def sides(name, X, speed, can):
    """(n,) of +1 and -1 for the windows with a replacement, 0 for the others. Only the first forward pass and the past are looked at."""
    out, x = np.zeros(len(X)), X[can]
    sd = x.std(0)
    z = np.clip((x[:, sd > 0] - x.mean(0)[sd > 0]) / sd[sd > 0], -3, 3)
    score = z @ stream(name, 'weights').standard_normal(z.shape[1])
    layer = np.searchsorted(np.quantile(speed[can], np.arange(1, 10) / 10), speed[can], side='right')
    s = np.empty(len(x))
    for k in np.unique(layer):
        m = layer == k
        s[m] = np.where(score[m] > np.median(score[m]), 1., -1.)
    out[can] = s
    return out


def nearest(menu, s0, side, push, axis):
    """Place in the menu of the replacement nearest to S0 pushed by side * push (m, mean over the frames) along axis; the first of equal ones."""
    want = s0 + side * push * SHAPE[:, None] * AXIS[axis]
    return int(np.linalg.norm(menu - want, axis=2).mean(1).argmin())


def signals(name, axis, size_a, push_b, X, speed, S0, menus):
    """(A, B, place): the two planted displacements (n, 30, 2) in m, and which replacement B leads to, -1 without one. menus[i]: (k, 30, 2), empty where there is none."""
    can = np.array([len(m) > 0 for m in menus])
    A, B, place = np.zeros_like(S0), np.zeros_like(S0), np.full(len(S0), -1)
    a, b = sides(name + '|A', X, speed, can), sides(name + '|B', X, speed, can)
    for i in np.flatnonzero(can):
        A[i] = a[i] * size_a * SHAPE[:, None] * AXIS[axis]
        place[i] = nearest(menus[i], S0[i], b[i], push_b, OTHER[axis])
        B[i] = menus[i][place[i]] - S0[i]
    return A, B, place


def rounded(y):
    return np.array(y, np.float32).astype(np.float64)    # as the labels are
