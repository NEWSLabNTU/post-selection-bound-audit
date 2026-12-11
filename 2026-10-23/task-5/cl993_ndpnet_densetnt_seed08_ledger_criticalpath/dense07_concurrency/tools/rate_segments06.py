"""Rate of the DenseTNT 06 ledger over its segments, from saved readings only (no server access).
Points: launch (launch.json time, 0 rows); the 00:17 full count (retry_r2/progress_20261207.txt); the snapshots of
the given read133 records; the end (finished_at.txt, all rows). Rows/s per segment and over the whole run.
Usage: python -B rate_segments06.py <read133 record> ... (the last one must show 06 finished)"""
import datetime
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402
recs = [rd.load(p) for p in sys.argv[1:]]
last = recs[-1]['ledgers']['20261006']
pts = [(rd.ts(last['launch']['time']), 0, 'launch')]
old = json.loads((rd.R2 / 'progress_20261207.txt').read_text().splitlines()[-1])
pts.append((rd.ts(old['time']), old['committed_rows'], 'retry_r2/progress_20261207.txt'))
for p, r in zip(sys.argv[1:], recs[:-1]):
    s = r['ledgers']['20261006']['snapshot']
    pts.append((rd.ts(s['time']), s['rows'], Path(p).name))
pts.append((datetime.datetime.fromisoformat(last['finished_at.txt']), last['snapshot']['rows'], 'finished_at.txt'))
pts.sort()
for (t0, r0, n0), (t1, r1, n1) in zip(pts, pts[1:]):
    s = (t1 - t0).total_seconds()
    print(f'{t0.isoformat(timespec="seconds")} -> {t1.isoformat(timespec="seconds")} ({n0} -> {n1}): '
          f'{r1 - r0:,} rows / {s:,.0f} s = {(r1 - r0) / s:.2f} rows/s')
s = (pts[-1][0] - pts[0][0]).total_seconds()
print(f'whole run: {pts[-1][1]:,} rows / {s:,.0f} s = {pts[-1][1] / s:.2f} rows/s')
