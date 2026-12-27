"""From the 5-second record of GPU1 (GPU1_5S_241.txt): the lows and highs of the other users' memory, in seconds.
A line is written when a process comes, goes or changes by 64 MiB or more, so the state between two lines is that of the first one (to 64 MiB per process).
good = 32150 - others >= 22928, the same derivation as hold_period.py.  Printed: every stretch; the longest low that has a high on both sides; starts that a hold of H seconds would give."""
import re
from datetime import datetime
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'records'
CARD, NEED = 32150, 22928
v, end = [], None
for line in (R / 'GPU1_5S_241.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) free (\d+) \| (.*)', line)
    if m:
        p = re.findall(r'(\d+) (\S*) +(\d+) ;', m.group(3))
        v.append((datetime.fromisoformat(m.group(1)), sum(int(x) for _, u, x in p if not u.startswith('thsxw')), int(m.group(2))))
    m = re.match(r'END (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)', line)
    if m:
        end = datetime.fromisoformat(m.group(1))
print('lines', len(v), 'from', v[0][0], 'to', end)
print('others MiB min %d max %d' % (min(o for _, o, _ in v), max(o for _, o, _ in v)))
runs = []
for i, (t, o, _) in enumerate(v):
    g = CARD - o >= NEED
    if not runs or runs[-1][0] != g:
        runs.append([g, t, None, o, o])
    runs[-1][3], runs[-1][4] = min(runs[-1][3], o), max(runs[-1][4], o)
for a, b in zip(runs, runs[1:]):
    a[2] = b[1]
runs[-1][2] = end
for g, a, b, lo, hi in runs:
    print('good' if g else 'high', a.strftime('%H:%M:%S'), b.strftime('%H:%M:%S'), '%d s' % (b - a).total_seconds(), 'others', lo, hi)
inner = [(b - a).total_seconds() for g, a, b, _, _ in runs[1:-1] if g]
print('lows between two highs: %d, longest %s s' % (len(inner), max(inner) if inner else 'none'))
for H in (30, 60, 120, 180, 300, 600):
    print('hold %3d s: lows between two highs that would have been taken for a start: %d of %d' % (H, sum(x >= H for x in inner), len(inner)))
