"""v3: the threshold formula of release CL1020-32 ends with 'rounded up to a multiple of 16'; v2 of this script left that step out and so printed 22932. The record is untouched."""
from pathlib import Path
p = Path(__file__).with_name('seg1_numbers.py')
s = p.read_bytes().decode()
old = "calc = -(-p // 2**20) + thr['context_mib'] + thr['margin_mib']\n"
new = "raw = -(-p // 2**20) + thr['context_mib'] + thr['margin_mib']\ncalc = -(-raw // 16) * 16\nprint('threshold before rounding %d, up to a multiple of 16 %d' % (raw, calc))\n"
assert s.count(old) == 1
p.write_bytes(s.replace(old, new).encode())
