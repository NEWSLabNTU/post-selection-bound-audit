"""CL1329 candidate, research 11. Signed executed-window share of W2, in mm.
In-memory arithmetic only: no file, score, fit, bootstrap, gate or access control.

D = L(N6) - L(S) per window, the existing same-window W2 pair. A = 1 where S actually
adopted a legal replacement (empty menu and non-empty abstention are 0; a replacement
with zero displacement or zero gain is still 1). D_A = sum_i w_i A_i D_i over ALL
windows with the full original weights. Never renormalise by executed windows.
The result is a separate signed field. It is not one of the four non-negative totals
and never enters their fixed tuples.
"""
from math import fsum, isfinite
from numbers import Real

SEEDS = (20261006, 20261007, 20261008)
ROW = ('D_A', 'D_off', 'N_A_vs_C', 'acted', 'windows')
THREE = ('ARM', 'Q6', 'WF-plan', 'MTR-plan')


class Mismatch(ValueError):
    pass


def need(ok, why='identity'):
    if not ok:
        raise Mismatch(why)


def number(v):
    need(isinstance(v, Real) and not isinstance(v, bool) and isfinite(v), 'number')
    return float(v)


def flags(acted):
    """None when the execution flag is absent for any window: the cell stays empty."""
    if acted is None:
        return None
    out = []
    for a in acted:
        if a is None:
            return None
        need(type(a) is bool, 'flag type')
        out.append(a)
    return out


def one(w1, w2, acted, weight, eps, second=None, count=None):
    """Direct sums for one seed. w1 = S against C, w2 = S against N6, same windows, same order."""
    a = flags(acted)
    if a is None:
        return None
    x = [number(v) for v in w1]
    d = [number(v) for v in w2]
    w = [number(v) for v in weight]
    tol = max(number(eps), 1e-9)
    need(len(x) == len(d) == len(a) == len(w) > 0, 'length')
    need(all(v > 0 for v in w) and abs(fsum(w) - 1.) <= 1e-12, 'weights')
    if count is not None:
        need(sum(a) == count, 'execution count')
    on = fsum(wi * di for wi, di, ai in zip(w, d, a) if ai)
    off = fsum(wi * di for wi, di, ai in zip(w, d, a) if not ai)
    borrowed = fsum(wi * (xi - di if ai else xi) for wi, xi, di, ai in zip(w, x, d, a))
    total = fsum(wi * di for wi, di in zip(w, d))
    first = fsum(wi * xi for wi, xi in zip(w, x))
    need(abs(on + off - total) <= tol and abs(first - on - borrowed) <= tol, 'partition')
    if not any(a):
        need(on == 0., 'all abstain')
    if second is not None:
        e = [number(v) for v in second]
        need(len(e) == len(d), 'independent length')
        again = fsum(wi * ei for wi, ei, ai in zip(w, e, a) if ai)
        need(abs(again - on) <= tol, 'independent recomputation')
    return dict(D_A=on, off_direct=off, borrowed_direct=borrowed, W2_direct=total,
                W1_direct=first, acted=sum(a), windows=len(a))


def close(cell, w1_point, w2_point, eps):
    """Bind the direct sums to the original unrounded points. Table values are
    D_off = W2 - D_A and N_A_vs_C = W1 - D_A, each checked against its direct sum."""
    if cell is None or 'absent' in cell:
        return None
    tol = max(number(eps), 1e-9)
    first, total = number(w1_point), number(w2_point)
    need(abs(cell['W2_direct'] - total) <= tol and abs(cell['W1_direct'] - first) <= tol,
         'original point')
    off = total - cell['D_A']
    borrowed = first - cell['D_A']
    need(abs(off - cell['off_direct']) <= tol and abs(borrowed - cell['borrowed_direct']) <= tol,
         'direct complement')
    return dict(D_A=cell['D_A'], D_off=off, N_A_vs_C=borrowed,
                acted=cell['acted'], windows=cell['windows'])


def layout(line, passing, per):
    """Rows keyed like the existing supplement: (line, members, 'mm', D_A, D_off,
    N_A_vs_C, acted, windows). Seeds first, then the equal-seed mean under the original rule."""
    passing = tuple(passing)
    need(tuple(s for s in SEEDS if s in passing) == passing and set(per) <= set(passing), 'keys')
    rows = []
    for s in passing:
        c = per.get(s)
        rows.append((line, (s,), 'mm') + ((None,) * 5 if c is None else tuple(c[k] for k in ROW)))
    if len(passing) >= (3 if line in THREE else 2):
        cells = [per.get(s) for s in passing]
        if any(c is None for c in cells):
            rows.append((line, passing, 'mm') + (None,) * 5)
        else:
            n = len(cells)
            rows.append((line, passing, 'mm')
                        + tuple(fsum(c[k] for c in cells) / n for k in ROW[:3])
                        + (sum(c['acted'] for c in cells), sum(c['windows'] for c in cells)))
    return tuple(rows)


def seed(w1, w2, acted, second, count, eps):
    """MTR formal F, one seed, inside the reader while the flag and W2 are in the same order."""
    n = len(w2)
    need(len(acted) == n > 0, 'flag length')
    return one(w1, w2, [bool(v) for v in acted], [1. / n] * n, eps, second=second, count=count)


def attach(side, line, passing, cells, points, eps):
    """After the joint step. Adds one separate key beside the existing supplement mapping.
    A defect here empties this field only; the original tuples are returned untouched."""
    if side is None:
        return None
    out = dict(side)
    passing = tuple(passing)
    try:
        why = [str(cells[s]['absent']) for s in passing if cells.get(s) is not None
               and 'absent' in cells[s]]
        per = {s: close(cells.get(s), points[s][0], points[s][1], eps[s]) for s in passing}
        out['executed_mm'] = layout(line, passing, per)
        if all(per[s] is not None for s in passing):
            out['executed_status'] = 'same_read'
        else:
            out['executed_status'] = 'absent:' + (why[0] if why else 'execution flag')
    except (Mismatch, KeyError, TypeError, IndexError) as e:
        out['executed_mm'] = None
        out['executed_status'] = 'absent:' + (str(e) or type(e).__name__)
    return out
