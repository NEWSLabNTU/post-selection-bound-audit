"""Arithmetic enclosures for losses measured on the stored ledger coordinates, MTR form.

The enclosure is the registered one (wfledger/radii.py: every point distance is enclosed on the 2^-40 grid by an integer square root).  Two
changes for 64 queries: float32 coordinates are handled as integers on the 2^-149 grid, on which every float32 is exact, instead of as
Fraction objects (same integers come out, test_radii_equal in the rehearsal), and minADE runs over the six kept queries."""
from fractions import Fraction
from math import inf, isfinite, isqrt, nextafter

import numpy as np

GRID_BITS = 40
GRID = 1 << GRID_BITS
FINE = 149                         # every finite float32 is an integer multiple of 2^-149
SHIFT = 2 * FINE - 2 * GRID_BITS


def fine(value):
    """Exact integer value * 2^149 of a float32 (held in binary64)."""
    n, d = float(value).as_integer_ratio()
    scaled = n << FINE
    if scaled % d:
        raise ValueError('coordinate is not a float32 value')
    return scaled // d


def exact(value):
    value = float(value)
    if not isfinite(value):
        raise ValueError('cannot enclose a nonfinite input or stored loss')
    return Fraction.from_float(value)


def ade_grid(trajectory, labels):
    lower = upper = 0
    for (x, y), (gx, gy) in zip(trajectory, labels):
        dx, dy = x - gx, y - gy
        squared = dx * dx + dy * dy
        low = isqrt(squared >> SHIFT)
        lower += low
        upper += low if (low * low) << SHIFT == squared else low + 1
    return lower, upper


def upward(value):
    rounded = float(value)
    if not isfinite(rounded):
        raise ValueError('error radius exceeds finite binary64')
    return nextafter(rounded, inf) if Fraction.from_float(rounded) < value else rounded


def radius(center, interval):
    lo, hi = interval
    center = exact(center)
    return upward(max(abs(lo - center), abs(hi - center)))


def fine_rows(array):
    flat = np.asarray(array, dtype=np.float64).reshape(-1).tolist()
    values = [fine(v) for v in flat]
    return list(zip(values[0::2], values[1::2]))


def action_radii(traj, probability, label_xy, losses, kept, native_winner):
    labels = fine_rows(label_xy)
    n = len(labels)
    points = fine_rows(traj)
    grids = [ade_grid(points[m * n:(m + 1) * n], labels) for m in range(len(traj))]
    scale = Fraction(1000, GRID * n)
    interval = lambda m: (grids[m][0] * scale, grids[m][1] * scale)
    weights = [fine(p) for p in np.asarray(probability, dtype=np.float64).tolist()]
    weighted = tuple(Fraction(sum(w * g[i] for w, g in zip(weights, grids)), 1 << FINE) * scale for i in (0, 1))
    minimum = tuple(min(grids[int(m)][i] for m in kept) * scale for i in (0, 1))
    out = dict(top1_ade_mm=radius(losses['top1_ade_mm'], interval(losses['top1'])), minade_mm=radius(losses['minade_mm'], minimum),
               weighted_ade_mm=radius(losses['weighted_ade_mm'], weighted))
    if 'native_winner_ade_mm' in losses:
        out['native_winner_ade_mm'] = radius(losses['native_winner_ade_mm'], interval(native_winner))
    return out
