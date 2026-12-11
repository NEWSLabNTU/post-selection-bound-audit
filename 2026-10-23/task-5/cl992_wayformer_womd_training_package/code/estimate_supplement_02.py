"""CL992 supplement 02: serial totals for three seeds at both per-seed paces of ESTIMATE_OUTPUT_02; writes nothing.
usage: python -I -B estimate_supplement_02.py <ESTIMATE_OUTPUT_02.txt>
Reads lines 22 and 23 (per-seed hours at the seed-08 whole-run pace and at the 06/07 concurrent pace).
"""
import sys

rows = open(sys.argv[1], encoding='utf-8').read().splitlines()
for n in (22, 23):
    s = rows[n - 1]
    h = float(s.split()[-1])
    print('ESTIMATE_OUTPUT_02 line', n, 'per-seed hours', h, '| three seeds serial hours', round(3 * h, 1), 'days', round(3 * h / 24, 2), '| A100-hours for three seeds', round(3 * h, 1))
