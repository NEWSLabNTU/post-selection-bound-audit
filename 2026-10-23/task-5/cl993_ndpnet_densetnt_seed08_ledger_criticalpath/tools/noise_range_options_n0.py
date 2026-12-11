"""Hours for the two WOMD noise-range options of the N0 design page (DenseTNT; no server access).

Usage: python -B noise_range_options_n0.py <N0_FORWARDS_20261207.txt> <label=rate> [<label=rate> ...]
Forward counts are parsed from the N0 forwards output (written by noise_forwards_n0.py), not typed.
Option A = reading subset + zero-amplitude gates (delta 0.1 m only for N1/N1b; both eps for N2).
Option B = option A + N1 and N1b at 0.3, 1.0, 3.0 m (the full registered set).
Hours = forwards / rate; days = hours / 24 on one card, no contention, even split (a lower bound on wall time).
"""
import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding='utf-8')


def total(name):
    m = re.search(r'^TOTAL ' + re.escape(name) + r': ([\d,]+) forwards', text, re.M)
    return int(m.group(1).replace(',', ''))


reading = total('reading subset')
gates = total('zero-amplitude gates')
rest = total('remaining amplitudes')
both = total('reading subset + gates')
everything = total('all')
assert both == reading + gates and everything == reading + gates + rest
opt_a, opt_b = both, everything
print(f'per seed forwards: reading {reading:,}; gates {gates:,}; remaining {rest:,}; option A {opt_a:,}; option B {opt_b:,}')
for arg in sys.argv[2:]:
    label, rate = arg.split('=')
    rate = float(rate)
    h = lambda n: n / rate / 3600
    print(f'rate {rate} fwd/s ({label}): per seed gates {h(gates):.1f} h; option A {h(opt_a):.1f} h; option B {h(opt_b):.1f} h; '
          f'difference B-A {h(rest):.1f} h')
    print(f'rate {rate} fwd/s ({label}): three seeds option A {3 * h(opt_a):.1f} h = {3 * h(opt_a) / 24:.1f} d; '
          f'option B {3 * h(opt_b):.1f} h = {3 * h(opt_b) / 24:.1f} d; difference {3 * h(rest):.1f} h = {3 * h(rest) / 24:.1f} d (one card)')
