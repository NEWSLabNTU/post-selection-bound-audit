"""P12 fixed upper-endpoint kernel. No reader, sampler or import of a fit.

At the original paired_h.py lines 114-116, after the no-support return:
    band = lru_cache(maxsize=128)(make_band(freqs, q025))
Keep the original draw list unchanged for the lifetime of the closure.
"""
from fractions import Fraction as Q
from math import lcm
from operator import mul


def make_band(freqs, q025):
    """Reuse the original ordered counts and quantile routine for one world."""
    def direct(v):
        return q025([sum((x*k for x, k in zip(v, c)), Q(0))/(3*sum(c))
                     for c in freqs])

    # The upstream draw loop appends immutable tuples of plain Python ints.
    # Noncanonical inputs keep the original ordering and exception semantics.
    if type(freqs) not in (list, tuple) or not freqs or type(freqs[0]) is not tuple:
        return direct
    width = len(freqs[0])
    rows = []
    for c in freqs:
        if (type(c) is not tuple or len(c) != width or
                any(type(k) is not int or k < 0 for k in c)):
            return direct
        mass = sum(c)
        if not mass:
            return direct
        rows.append((c, 3*mass))
    blocks = tuple(rows[i:i+64] for i in range(0, len(rows), 64))

    def band(v):
        if type(v) is not tuple or len(v) != width:
            return direct(v)
        d = 1
        for x in v:
            if type(x) is not Q:
                return direct(v)
            d = lcm(d, x.denominator)
            if d.bit_length() > 8192:
                # Unexpected denominators: avoid manufacturing a huge vector.
                return direct(v)
        # All products and sums are signed, arbitrary-precision Python ints.
        numerators = tuple(x.numerator*(d//x.denominator) for x in v)
        values = []
        for block in blocks:
            values.extend(Q(sum(map(mul, numerators, c)), d*denom)
                          for c, denom in block)
        return q025(values)

    return band
