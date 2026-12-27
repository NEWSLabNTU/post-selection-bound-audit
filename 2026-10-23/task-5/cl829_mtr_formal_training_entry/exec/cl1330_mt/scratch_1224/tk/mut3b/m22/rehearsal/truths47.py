"""Stand-in truths for the checks of 2026-12-25. Every one is made from forecasts, the stored past and the name of the window alone; no label is
opened. Two kinds. LIKE: errors that grow with time and differ in size from window to window, as those of real cars do. HARD: extremes that real
labels do not reach, to see what gives way first. one(name, sid, s0, menu, six, cv) -> (30, 2) in metres, float64 rounded to float32 as labels are."""
import math
from hashlib import sha256

import numpy as np

T = np.arange(1, 31) / 30.
LIKE = ('toward_other', 'grow_1', 'grow_2', 'grow_3', 'grow_4', 'heavy_1', 'heavy_2', 'planted', 'cv_near')
HARD = ('ten_times', 'hundred_metres', 'stands_still', 'exact_cv', 'half_exact_s0', 'exact_replacement')
ALL = LIKE + HARD


def draw(name, sid):
    return np.random.Generator(np.random.PCG64(int(sha256((name + '|' + sid).encode()).hexdigest()[:16], 16)))


def grown(r, metres):
    """A drift and a bend in a direction of its own; metres: its size after three seconds."""
    a, b, w = r.uniform(0, 2 * math.pi), r.uniform(0, 2 * math.pi), r.uniform(.2, .8)
    u, v = (np.array([math.cos(x), .4 * math.sin(x)]) for x in (a, b))       # along the road more than across
    return metres * (w * T[:, None] * u + (1 - w) * T[:, None] ** 2 * v) + r.normal(0, .01, (30, 2))


def one(name, sid, s0, menu, six, cv):
    r, base = draw(name, sid), np.asarray(s0, np.float64)
    c = base if cv is None else np.asarray(cv, np.float64)
    if name == 'toward_other':
        far = max(range(len(six)), key=lambda k: float(np.abs(six[k] - base).sum()))
        y = base + .7 * (six[far] - base)
    elif name.startswith('grow_'):
        y = base + grown(r, .9 * math.exp(r.normal(0, .9)))
    elif name.startswith('heavy_'):
        y = base + grown(r, .3 * abs(r.standard_t(2)))
    elif name == 'planted':                              # a replacement is right by half, in windows that have one
        y = base + grown(r, .5) if not len(menu) else base + .5 * (menu[r.integers(len(menu))] - base) + grown(r, .3)
    elif name == 'cv_near':
        y = .5 * (base + c) + grown(r, .5)
    elif name == 'ten_times':
        y = base + grown(r, 10 * math.exp(r.normal(0, .9)))
    elif name == 'hundred_metres':
        y = base + 100 + grown(r, 1.)
    elif name == 'stands_still':
        y = np.zeros((30, 2))
    elif name == 'exact_cv':
        y = c
    elif name == 'half_exact_s0':
        y = base if r.integers(2) else base + grown(r, .9)
    elif name == 'exact_replacement':
        y = base + grown(r, .5) if not len(menu) else menu[r.integers(len(menu))]
    else:
        raise ValueError(name)
    return np.array(y, np.float32).astype(np.float64)
