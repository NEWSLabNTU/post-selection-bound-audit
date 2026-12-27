"""PC, research 11, 2026-12-21. Summarises the group-time lines of one saved pace241_a03_01.sh record (ssh_log stdout.txt).
Prints the count, the first and last group times, min / max / mean seconds, and the min and max with their group numbers.
Usage: python -I -B groupsum_a03_01.py <stdout.txt>"""
import re, sys
from pathlib import Path

rows = [(int(a), b, float(c)) for a, b, c in
        re.findall(r'^GROUP (\d+) (\d\d-\d\d \d\d:\d\d:\d\d) seconds ([0-9.]+)$', Path(sys.argv[1]).read_text(encoding='utf-8'), re.M)]
assert [r[0] for r in rows] == list(range(1, len(rows) + 1)), 'group numbers not 1..n'
s = [r[2] for r in rows]
lo, hi = min(rows, key=lambda r: r[2]), max(rows, key=lambda r: r[2])
print('GROUPS', len(rows))
print('FIRST', rows[0][1], 'LAST', rows[-1][1])
print('MIN %.1f (group %d) MAX %.1f (group %d) MEAN %.1f SUM %.1f' % (lo[2], lo[0], hi[2], hi[0], sum(s) / len(s), sum(s)))
print('OVER_1650', sum(1 for x in s if x > 1650))
