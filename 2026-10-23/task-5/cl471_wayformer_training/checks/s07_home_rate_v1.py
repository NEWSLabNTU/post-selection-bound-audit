"""CL471 start: /home's rate between the state readings given as record names (each has NOW and AVAIL /home), rounded outward."""
import datetime
import math
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
rows = []
for name in sys.argv[1:]:
    t = (H / 'records' / name).read_text(encoding='utf-8', errors='replace')
    rows.append((datetime.datetime.fromisoformat(re.search(r'^NOW (\S+)', t, re.M).group(1)),
                 int(re.search(r'^AVAIL /home (\d+)', t, re.M).group(1)), name))
rows.sort()
for (t0, v0, n0), (t1, v1, n1) in zip(rows, rows[1:]):
    h = (t1 - t0).total_seconds() / 3600
    r = (v0 - v1) / h / 1e9
    line = '%s %d -> %s %d: %.2f GB/h over %.3f h' % (t0.isoformat(), v0, t1.isoformat(), v1, r, h)
    if r > 0:
        line += '; if it continued: below 82 GB in %d min, empty in %d min (inference)' % (math.floor((v1 - 82e9) / 1e9 / r * 60), math.floor(v1 / 1e9 / r * 60))
    print(line)
