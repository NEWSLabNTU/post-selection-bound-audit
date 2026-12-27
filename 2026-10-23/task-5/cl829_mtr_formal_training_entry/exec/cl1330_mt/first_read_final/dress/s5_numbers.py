"""How S5 fared while my programs read, from the logs of the brake (each line gives the share since the line before). Stretches with less than 90 % are printed.
Usage: s5_numbers.py <govern log> [<govern log> ...]"""
import re, sys
from datetime import datetime
from pathlib import Path
F = re.compile(r'^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) S5 .*-> ([\d.]+) MB/s in all \| S5 since the last line: ran or ready (\d+), ran (\d+)')
T = lambda x: datetime.strptime(x, '%Y-%m-%d %H:%M:%S')
for name in sys.argv[1:]:
    rows, before, whole, part, n = [], None, 0., 0., 0
    lines = Path(name).read_text('utf-8').splitlines()
    for l in lines:
        m = F.match(l)
        if not m:
            continue
        t, rate, ready = T(m[1]), float(m[2]), int(m[3])
        if before is not None:
            s = (t - before[0]).total_seconds(); whole += s; part += s * ready; n += 1
            if ready < 90:
                rows.append((before[0], t, ready, before[1]))
        before = t, rate
    print(Path(name).name, 'lines', len(lines), 'read', n + (before is not None), '| S5 ran or ready, over the whole time %.1f %%' % (part / whole) if whole else '| nothing to weigh', '| hours %.2f' % (whole / 3600))
    for a, b, r, v in rows:
        print('  %s to %s: %d %% while I was let read %.1f MB/s' % (a.strftime('%m-%d %H:%M:%S'), b.strftime('%H:%M:%S'), r, v))
    print('  stretches below 90 %%: %d, together %.0f min' % (len(rows), sum((b - a).total_seconds() for a, b, _, _ in rows) / 60))
