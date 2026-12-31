"""P12 fast30p. Import before business input, in the original 29K CPU path order
with fast30p first (then efficiency_pool, efficiency_join, p12_exact_band_k,
block_29g and mechanism_common_r16_synth_1228).

In the import-safe upstream main, enter prestart(workers=n) BEFORE reading,
or enter attached(channels) with independently preloaded worker processes.
Inside either scope call paired(cell, rows, ids) once per world with the
same supplied full-axis ids. Without a scope the call is entirely inline.
"""
from collections import Counter
from dataclasses import replace
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

import numpy as np
import blocks_29g as blocks
import reduce_29g as reduce
from band_k import make_band
from blocks_29g import check, plane
from paired_pool import METRICS, N, lengths as _fraction_lengths, q025, schedule, schedule_ok
from parts_30p import attached, prestart, resolve, worker


def _lift(values):
    """Represent a frozen binary column exactly. Other inputs keep the old path."""
    d = max((x.denominator for x in values), default=1)
    if d & (d - 1) or any(d % x.denominator for x in values):
        return None
    return tuple(x.numerator * (d // x.denominator) for x in values), d


def _geometry(b):
    return _lift(b.y), tuple(_lift(c) for c in b.columns)


def _root_ticks(square, side):
    """plane.root(square / d**2)[side] in units of 1 / (d * 2**112)."""
    if not square:
        return 0
    # Cancelling powers of two leaves the difference of the two bit lengths
    # unchanged. The exponent used by root is log2(d) + 112 - half.
    half = square.bit_length() // 2
    shift = 2 * (112 - half)
    n = isqrt(square << shift if shift >= 0 else square >> -shift)
    ticks = n << half
    if side and ticks * ticks != square << 224:
        ticks += 1 << half
    return ticks


def lengths(b, w, side, *, lifted=None):
    """Exact 30-frame means, forming one Fraction per window instead of per product."""
    target, columns = _geometry(b) if lifted is None else lifted
    columns = columns[:len(b.columns)]
    if (target is None or any(c is None for c in columns) or len(w) != len(columns)
            or any(q.denominator & (q.denominator - 1) for q in w)):
        return _fraction_lengths(b, w, side)
    y, dy = target
    terms = [(q.numerator, q.denominator * dc, c)
             for q, (c, dc) in zip(w, columns) if q]
    den = max(dy, max((h for _, h, _ in terms), default=1))
    scale = den // dy
    r = y if scale == 1 else [v * scale for v in y]
    for num, h, c in terms:
        factor = num * (den // h)
        r = [v - factor * t for v, t in zip(r, c)]
    divisor = (den << 112) * 30
    means = []
    for start in range(0, len(r), 60):
        total = 0
        for j in range(start, start + 60, 2):
            x, y = r[j], r[j+1]
            total += _root_ticks(x*x + y*y, side)
        means.append(Q(total, divisor))
    return tuple(means)


def _baseline(f):
    if f.key[-1] == 'on':
        return None
    # Unweighted empty prediction: both enclosures use the same frame roots.
    roots = plane.norms(f.b2.y)
    return tuple(tuple(sum((p[side] for p in roots[i:i+30]), Q(0)) / 30
                       for i in range(0, len(roots), 30)) for side in (0, 1))


def _take(layout, baseline, counts, replies, routes):
    parts = []
    b1 = Q(0)
    for i, (p, paths) in enumerate(replies):
        parts.append(p)
        routes.update(paths)
        if p.key[-1] == 'on':
            b1 += p.contribution(2)
        else:
            positions = layout.blocks[i].positions
            b1 += sum((x * counts[k] for x, k in zip(baseline[i][0], positions)
                       if counts[k]), Q(0)) - p.v
    d = reduce.Draw(tuple(parts), 3 * sum(counts))
    check(len(parts) == len(layout.blocks) and
          sum(p.mass for p in parts) == d.denominator, 'support-count')
    if not d.denominator:
        return d, None
    values = (b1 / d.denominator,) + tuple(d.difference(step, cut)
        for step in (2, 3) for cut in (None, 'off', 'on'))
    check(values[1] == values[2] + values[3] and
          values[4] == values[5] + values[6], 'cuts')
    return d, values


def _brackets(layout, rows, baseline, freqs, point, draws, left):
    book = {(r.seed, r.scene): r for r in rows}
    fixed_v = []
    for f in layout.blocks:
        block = [book[f.key[0], layout.scenes[i]] for i in f.positions]
        executed = plane.frames(np.stack([r.direct + r.alpha*r.s for r in block]), len(block))
        residual = tuple(y - x for y, x in zip(f.b2.y, executed))
        # The fixed upper endpoint subtracts a lower enclosure of V.
        fixed_v.append(lengths(replace(f.b2, y=residual, columns=()), (), 0))

    @lru_cache(maxsize=len(layout.blocks))
    def geometry(i):
        # blocks._one binds b2 to the exact prefix of b3 in this frozen block.
        # The integer columns live only for the current world's fixed endpoint.
        f = layout.blocks[i]
        check(f.b2.y == f.b3.y, 'response')
        return _geometry(f.b3)

    @lru_cache(maxsize=2 * len(layout.blocks))
    def fixed_loss(i, step, weights):
        f = layout.blocks[i]
        if step == 1 and f.key[-1] == 'off':
            return baseline[i][1]
        return lengths(f.b3 if step == 3 else f.b2, weights, 1, lifted=geometry(i))

    band = make_band(freqs, q025)

    def evaluate(step, signature):
        v = [Q(0)] * len(layout.scenes)
        for i, weights in signature:
            loss = fixed_loss(i, step, weights)
            for k, x, y in zip(layout.blocks[i].positions, loss, fixed_v[i]):
                v[k] += x - y
        return band(tuple(v))

    brackets = {}
    for j, name in enumerate(METRICS):
        step = 1 if j == 0 else 2 if j <= 3 else 3
        cut = {2:'off', 3:'on', 5:'off', 6:'on'}.get(j)
        z = [a[j] for a in left]
        idx = sorted(range(N), key=z.__getitem__)[:60]
        lower = q025(z)
        # The point and all 60 draws retain their slots, including ties. Cache
        # only one scalar per identical block-weight sequence in this metric.
        memo = {}
        upper = None
        candidates = (point,) + tuple(draws[k] for k in idx)
        for d in candidates:
            signature = tuple((i, () if step == 1 and p.key[-1] == 'off'
                               else p.point_weights[int(step == 3)])
                              for i, p in enumerate(d.parts)
                              if cut is None or p.key[-1] == cut)
            if signature not in memo:
                memo[signature] = evaluate(step, signature)
            u = memo[signature]
            if upper is None or u < upper:
                upper = u
        check(lower <= upper, 'bracket')
        brackets[name] = (lower, upper, sum(y > 0 for y in z), tuple(idx), len(candidates))
    return brackets


def paired(cell, rows, ids, *, meter=None, original=None):
    """Same six outputs as paired_h. No process creation or sampling in this call."""
    n = len(cell.keys)
    schedule_ok(ids, n)
    layout = blocks.prepare(rows)
    check(layout.scenes == tuple(cell.keys[i] for i in cell.live), 'live-axis')
    live = np.asarray(cell.live, dtype=np.intp)
    check(live.ndim == 1 and live.min() >= 0 and live.max() < n, 'live-index')
    # Sample positions are on the complete axis. Project after counting, with
    # no renormalization, replacements or redraws for inactive positions.
    freqs = [tuple(np.bincount(sampled, minlength=n)[live].tolist()) for sampled in ids]
    points, ordered = resolve(layout, freqs, meter, original=original)
    baseline = tuple(_baseline(f) for f in layout.blocks)
    point, pv = _take(layout, baseline, (1,) * len(live), points, Counter())
    draws, left, paths = [], [], Counter()
    for c, replies in zip(freqs, zip(*ordered)):
        d, values = _take(layout, baseline, c, replies, paths)
        draws.append(d)
        left.append(values)
    del ordered, points
    check(len(draws) == N, 'draw-count')
    layout.unchanged(rows)
    stats = reduce.summarize(draws)
    stats.update(routes=dict(paths), undefined=sum(v is None for v in left))
    brackets = None if stats['undefined'] else _brackets(
        layout, rows, baseline, freqs, point, draws, left)
    return point, pv, draws, left, stats, brackets
