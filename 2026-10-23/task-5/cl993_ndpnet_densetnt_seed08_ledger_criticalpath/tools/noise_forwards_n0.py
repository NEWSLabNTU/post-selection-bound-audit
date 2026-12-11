"""Forward counts, hours and ledger bytes per seed for the WOMD noise products of N0 (no server access).

Usage: python -B noise_forwards_n0.py <K31_COUNTS.txt> <read133 record with the finished 06 ledger> <rate fwd/s>
Counts are parsed from the cl991 count output, not typed. Products per seed:
  reading subset (A04 searching reading at delta 0.1 m only; retest at eps 0.01 and 0.1 m):
      N1(0.1), N1b(0.1) = replacement count each; N2(0.01), N2(0.1) = main-ledger count each (K2 mapping, S0+D+R+O)
  zero-amplitude gates (noise addendum 01, items R and V; A04 retest step 1):
      R = one zero-amplitude pass over all N1 draws (N1 and N1b share it) = replacement count
      V = one zero-amplitude N2 ledger = main-ledger count
  remaining amplitudes: N1 and N1b at 0.3, 1.0, 3.0 m = 6 x replacement count
Hours = forwards / rate (the rate is an input: a cost equal to a main-ledger forward is the assumption).
Bytes = rows x (06 ledger SQLite bytes / 06 rows), an upper basis for a row format equal to the main ledger's.
"""
import json
import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding='utf-8')
m = re.search(r'^S0 (\d+) D (\d+) R (\d+) O (\d+) total (\d+)$', text, re.M)
s0, d, r, o, main = map(int, m.groups())
assert s0 + d + r + o == main
n1 = int(re.search(r'^N1 per delta (\d+) N1b per delta (\d+) N2 per eps (\d+)$', text, re.M).group(1))
n2 = int(re.search(r'^N1 per delta \d+ N1b per delta \d+ N2 per eps (\d+)$', text, re.M).group(1))
assert n1 == r and n2 == main
rec = [x for x in Path(sys.argv[2]).read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith('{')]
led06 = json.loads(rec[-1])['ledgers']['20261006']
assert led06['snapshot']['rows'] == main
bpr = led06['sqlite_bytes'] / main
rate = float(sys.argv[3])

rows = [
    ('N1 at 0.1 m', n1), ('N1b at 0.1 m', n1), ('N2 at 0.01 m', n2), ('N2 at 0.1 m', n2),
    ('zero-amplitude gate R (N1/N1b, shared)', n1), ('zero-amplitude gate V (N2)', n2),
    ('N1 and N1b at 0.3, 1.0, 3.0 m', 6 * n1),
]
print(f'main ledger {main:,} (S0 {s0:,}, D {d:,}, R {r:,}, O {o:,}); S0+D+R without O {s0 + d + r:,}')
print(f'06 ledger bytes per row {bpr:,.0f}; rate {rate} fwd/s')
for name, n in rows:
    print(f'{name}: {n:,} forwards; {n / rate / 3600:.1f} h; {n * bpr / 1e9:.1f} GB')
reading = 2 * n1 + 2 * n2
gates = n1 + n2
rest = 6 * n1
for name, n in [('reading subset', reading), ('zero-amplitude gates', gates), ('reading subset + gates', reading + gates),
                ('remaining amplitudes', rest), ('all', reading + gates + rest)]:
    print(f'TOTAL {name}: {n:,} forwards = {n / main:.4f} main ledgers; {n / rate / 3600:.1f} h per seed; '
          f'{n * bpr / 1e9:.1f} GB at the main row size')
