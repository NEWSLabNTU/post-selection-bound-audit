"""Forward counts for contract r3 (DenseTNT/NDPNet K31), read from the CL991 count output; N2 without O.

Usage: python -B r3_counts.py <K31_COUNTS.txt> <out.txt>
N2 per epsilon re-runs native, all legal deletions and all legal replacements (noise registration line 55), so O is dropped.
"""
import hashlib
import re
import sys

src, out = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
text = raw.decode('utf-8').replace('\r\n', '\n')
m = re.search(r'^S0 (\d+) D (\d+) R (\d+) O (\d+) total (\d+)$', text, re.M)
S0, D, R, O, main = map(int, m.groups())
assert S0 + D + R + O == main
m2 = re.search(r'^N1 per delta (\d+) N1b per delta (\d+) N2 per eps (\d+)$', text, re.M)
n1, n1b, n2_with_o = map(int, m2.groups())
assert n1 == R and n1b == R and n2_with_o == main
n2 = S0 + D + R
reading = n1 + n1b + 2 * n2
curves = 3 * (n1 + n1b)
total = reading + curves
old_total = 4 * n1 + 4 * n1b + 2 * n2_with_o
lines = [
    f'source {src} sha256 {hashlib.sha256(raw).hexdigest()}',
    f'main ledger per seed {main} (S0 {S0} D {D} R {R} O {O})',
    f'N2 per eps without O {n2} (S0 + D + R); with O was {n2_with_o}; difference {n2_with_o - n2}',
    f'reading subset per seed (N1 0.1, N1b 0.1, N2 0.01 and 0.1, no O) {reading} ratio to main {reading / main:.4f}',
    f'curves per seed (N1, N1b at 0.3/1.0/3.0) {curves} ratio to main {curves / main:.4f}',
    f'all noise per seed without O {total} ratio to main {total / main:.4f}; with O was {old_total}',
    f'three seeds per model: main {3 * main} reading subset {3 * reading} curves {3 * curves}',
]
open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
