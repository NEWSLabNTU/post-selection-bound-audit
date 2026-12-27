"""CL1329 candidate r2, research 11. Executed-window share of W2 and the not-executed
absolute difference, in mm. In-memory arithmetic only: no file, score, fit, bootstrap,
gate or access control. Supersedes ..\\executed29.py (53669d72...), whose complement
check added X in the not-executed rows as well and therefore passed for any mask.

Per window, same order, same support: X = S against C (W1), Y = N6 against C (W4),
D = X - Y (W2). A = 1 where S actually adopted a legal replacement. Empty menu and
non-empty abstention are 0. A replacement with zero gain or zero displacement is 1.
A is never inferred from the menu, from a non-zero gain or from a non-zero displacement:
the original flag must agree, window by window, with the original action index.

Carried to the table: D_A = sum w A D (signed) and T_off = sum w (1-A) |D| (non-negative),
both over ALL windows with the full original weights, never renormalised. They are
separate fields and never enter the four non-negative totals or their fixed tuples.
"""
from math import fsum, isfinite
from numbers import Integral, Real

SEEDS = (20261006, 20261007, 20261008)
ROW = ('D_A', 'T_off', 'N_A_vs_C', 'acted', 'empty', 'windows')
THREE = ('ARM', 'Q6', 'WF-plan', 'MTR-plan')
CAUGHT = (ValueError, KeyError, TypeError, IndexError, AttributeError)


class Mismatch(ValueError):
    pass


def need(ok, why='identity'):
    if not ok:
        raise Mismatch(why)


def number(v):
    need(isinstance(v, Real) and not isinstance(v, bool) and isfinite(v), 'number')
    return float(v)


def flags(values, why='flag type'):
    """Booleans only, checked before any conversion. None anywhere means the flag is
    absent and the caller leaves the cell empty: an absent flag is never an abstention."""
    if values is None:
        return None
    out = []
    for v in values:
        if v is None:
            return None
        need(type(v) is bool or type(v).__name__ in ('bool_', 'bool'), why)
        out.append(bool(v))
    return out


def vector(values, n, why):
    out = [number(v) for v in values]
    need(len(out) == n, why)
    return out


def one(x, y, d, acted, action, weight, eps, empty=None, second=None, count=None):
    """Direct sums for one seed.
    acted  original execution flag per window.
    action independent evidence per window that a legal replacement index was recorded.
    empty  optional per-window flag of an empty replacement menu.
    second optional mapping with independently recomputed W1, W4, W2 vectors.
    count  optional execution count already kept by the original reader.
    """
    a = flags(acted)
    if a is None:
        return None
    n = len(a)
    need(n > 0, 'length')
    act = flags(action, 'action evidence')
    need(act is not None and len(act) == n, 'action evidence')
    need(a == act, 'flag and action disagree')
    xs, ys, ds = (vector(v, n, 'length') for v in (x, y, d))
    w = vector(weight, n, 'length')
    tol = max(number(eps), 1e-9)
    need(all(v > 0 for v in w) and abs(fsum(w) - 1.) <= 1e-12, 'weights')
    if count is not None:
        need(isinstance(count, Integral) and not isinstance(count, bool) and sum(a) == count,
             'execution count')
    for xi, yi, di, ai in zip(xs, ys, ds, a):
        need(abs(xi - yi - di) <= tol, 'paired arms')
        # An abstaining S keeps the calibrated output, so its gain against C is zero.
        need(ai or abs(xi) <= tol, 'abstention with non-zero S gain')
    fallback = None
    if empty is not None:
        e = flags(empty, 'empty flag')
        need(e is not None and len(e) == n, 'empty flag')
        need(not any(ei and ai for ei, ai in zip(e, a)), 'executed on an empty menu')
        # Under the original convention both arms fall back on an empty menu. Where
        # that does not hold the count is left empty; D_A and T_off do not depend on it.
        if all(abs(yi) <= tol for yi, ei in zip(ys, e) if ei):
            fallback = sum(e)
    on = fsum(wi * di for wi, di, ai in zip(w, ds, a) if ai)
    off = fsum(wi * di for wi, di, ai in zip(w, ds, a) if not ai)
    t_off = fsum(wi * abs(di) for wi, di, ai in zip(w, ds, a) if not ai)
    n_a = fsum(wi * yi for wi, yi, ai in zip(w, ys, a) if ai)
    u = fsum(wi * max(yi, 0.) for wi, yi, ai in zip(w, ys, a) if not ai)
    v = fsum(wi * max(-yi, 0.) for wi, yi, ai in zip(w, ys, a) if not ai)
    first = fsum(wi * xi for wi, xi in zip(w, xs))
    total = fsum(wi * di for wi, di in zip(w, ds))
    need(abs(on + off - total) <= tol, 'partition')
    # N6 against C inside the executed windows, summed from Y itself.
    need(abs(n_a - (first - on)) <= tol, 'executed N6 share')
    need(abs(t_off - (u + v)) <= tol and abs(off - (v - u)) <= tol, 'not-executed parts')
    if not any(a):
        need(on == 0. and n_a == 0., 'all abstain')
    if second is not None:
        if second.get('W2') is not None:
            e2 = vector(second['W2'], n, 'independent length')
            need(abs(fsum(wi * ei for wi, ei, ai in zip(w, e2, a) if ai) - on) <= tol
                 and abs(fsum(wi * abs(ei) for wi, ei, ai in zip(w, e2, a) if not ai) - t_off) <= tol,
                 'independent W2')
        if second.get('W4') is not None:
            e4 = vector(second['W4'], n, 'independent length')
            need(abs(fsum(wi * ei for wi, ei, ai in zip(w, e4, a) if ai) - n_a) <= tol,
                 'independent W4')
        if second.get('W1') is not None:
            e1 = vector(second['W1'], n, 'independent length')
            need(all(ai or abs(ei) <= tol for ei, ai in zip(e1, a)), 'independent W1')
    return dict(D_A=on, T_off=t_off, N_A=n_a, off_direct=off, u_direct=u, v_direct=v,
                W1_direct=first, W2_direct=total, acted=sum(a), empty=fallback, windows=n)


def close(cell, w1_point, w2_point, eps, desc=None):
    """Bind the direct sums to the original unrounded points.
    desc = (a, p, q) of the same seed from the original supplement, when it exists:
    |D_off| <= T_off <= min(2(p-a)+D_off, 2q-D_off)."""
    if cell is None or 'absent' in cell:
        return None
    tol = max(number(eps), 1e-9)
    first, total = number(w1_point), number(w2_point)
    need(abs(cell['W2_direct'] - total) <= tol and abs(cell['W1_direct'] - first) <= tol,
         'original point')
    off = total - cell['D_A']
    need(abs(off - cell['off_direct']) <= tol, 'direct complement')
    need(abs((first - cell['D_A']) - cell['N_A']) <= tol, 'executed N6 share')
    t = cell['T_off']
    need(t >= 0. and abs(off) <= t + 2 * tol, 'T_off below |D_off|')
    if desc is not None and all(v is not None for v in desc):
        a, p, q = (number(v) for v in desc)
        need(t <= min(2 * (p - a) + off, 2 * q - off) + 4 * tol, 'T_off above its bound')
    return dict(D_A=cell['D_A'], T_off=t, N_A_vs_C=first - cell['D_A'], acted=cell['acted'],
                empty=cell['empty'], windows=cell['windows'])


def layout(line, passing, per):
    """Rows keyed like the existing supplement: (line, members, 'mm', D_A, T_off,
    N_A_vs_C, acted, empty, windows). Seeds first, then the equal-seed mean under the
    original rule. An empty seed empties the mean; the pooled set itself never changes."""
    passing = tuple(passing)
    need(tuple(s for s in SEEDS if s in passing) == passing and set(per) <= set(passing), 'keys')
    blank = (None,) * len(ROW)
    rows = []
    for s in passing:
        c = per.get(s)
        rows.append((line, (s,), 'mm') + (blank if c is None else tuple(c[k] for k in ROW)))
    if len(passing) >= (3 if line in THREE else 2):
        cells = [per.get(s) for s in passing]
        if any(c is None for c in cells):
            rows.append((line, passing, 'mm') + blank)
        else:
            n = len(cells)
            none = any(c['empty'] is None for c in cells)
            rows.append((line, passing, 'mm')
                        + tuple(fsum(c[k] for c in cells) / n for k in ROW[:3])
                        + (sum(c['acted'] for c in cells),
                           None if none else sum(c['empty'] for c in cells),
                           sum(c['windows'] for c in cells)))
    return tuple(rows)


def described(side, passing):
    """(a, p, q) per seed from the original supplement rows, or None where it is empty."""
    out = {}
    main = {tuple(r[1]): r for r in side['W2_side_mm']}
    app = {tuple(r[1]): r for r in side['gain_appendix_mm']}
    for s in passing:
        m, a = main.get((s,)), app.get((s,))
        out[s] = None if m is None or a is None else (m[4], a[5], a[6])
    return out


def seed(w1, w4, w2, acted, choice, lengths, second, count, eps):
    """MTR formal F, one seed, inside the reader while the flag, the original choice index
    and the three gain vectors are in the same order. Types are checked before conversion."""
    a = flags(acted)
    if a is None:
        return None
    n = len(a)
    need(len(choice) == len(lengths) == n > 0, 'flag length')
    action, empty = [], []
    for j, size in zip(choice, lengths):
        need(isinstance(j, Integral) and not isinstance(j, bool) and j >= -1, 'choice index')
        need(isinstance(size, Integral) and not isinstance(size, bool) and size >= 0, 'menu size')
        action.append(j >= 0)
        empty.append(size == 0)
    return one(w1, w4, w2, a, action, [1. / n] * n, eps, empty=empty, second=second, count=count)


def attach(side, line, passing, cells, points, eps):
    """After the joint step. Adds two keys beside the existing supplement mapping.
    A defect here empties the affected seed (and the mean) only. The original tuples
    are returned untouched and the pooled set is not changed."""
    if side is None:
        return None
    out = dict(side)
    passing = tuple(passing)
    try:
        desc = described(side, passing)
        per, why = {}, []
        for s in passing:
            c = cells.get(s)
            if c is None:
                per[s] = None
                why.append('execution flag')
            elif 'absent' in c:
                per[s] = None
                why.append(str(c['absent']))
            else:
                try:
                    per[s] = close(c, points[s][0], points[s][1], eps[s], desc[s])
                except CAUGHT as e:
                    per[s] = None
                    why.append(str(e) or type(e).__name__)
        out['executed_mm'] = layout(line, passing, per)
        out['executed_status'] = 'same_read' if not why else 'absent:' + why[0]
    except CAUGHT as e:
        out['executed_mm'] = None
        out['executed_status'] = 'absent:' + (str(e) or type(e).__name__)
    return out
