"""Arithmetic enclosures for losses measured on the stored ledger coordinates."""
from fractions import Fraction
from math import isfinite, isqrt, nextafter, inf

GRID_BITS = 40
GRID = 1 << GRID_BITS


def exact(value):
    value = float(value)
    if not isfinite(value):
        raise ValueError('cannot enclose a nonfinite input or stored loss')
    return Fraction.from_float(value)


def norm_grid(x, y):
    squared = x * x + y * y
    scaled = squared.numerator << (2 * GRID_BITS)
    lower = isqrt(scaled // squared.denominator)
    exact_on_grid = lower * lower * squared.denominator == scaled
    return lower, lower if exact_on_grid else lower + 1


def ade_interval(trajectory, labels):
    lower = upper = 0
    for (x, y), (gx, gy) in zip(trajectory, labels):
        lo, hi = norm_grid(exact(x) - gx, exact(y) - gy)
        lower += lo
        upper += hi
    scale = Fraction(1000, GRID * len(labels))
    return lower * scale, upper * scale


def upward(value):
    rounded = float(value)
    if not isfinite(rounded):
        raise ValueError('error radius exceeds finite binary64')
    return nextafter(rounded, inf) if Fraction.from_float(rounded) < value else rounded


def radius(center, interval):
    lo, hi = interval
    center = exact(center)
    return upward(max(abs(lo - center), abs(hi - center)))


def action_radii(traj, probability, label_xy, losses):
    exact_labels = [(exact(x), exact(y)) for x, y in label_xy]
    mode_bounds = [ade_interval(t, exact_labels) for t in traj]
    weights = [exact(p) for p in probability]
    best = losses['top1']
    minimum = tuple(min(interval[i] for interval in mode_bounds) for i in range(2))
    weighted = tuple(sum(w * interval[i] for w, interval in zip(weights, mode_bounds)) for i in range(2))
    return dict(top1_ade_mm=radius(losses['top1_ade_mm'], mode_bounds[best]),
                minade_mm=radius(losses['minade_mm'], minimum),
                weighted_ade_mm=radius(losses['weighted_ade_mm'], weighted),
                per_mode_ade_mm=[radius(j, r) for j, r in zip(losses['per_mode_ade_mm'], mode_bounds)])
