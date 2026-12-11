"""Status numbers for the report, from saved records only: 06 rate between the 00:17 reading and the latest reading,
rows left, estimated end of 06 alone, disk the 06 ledger still needs, and the volume's available bytes over time.
Usage: python -B status_estimate.py <latest solo record> <disk-rate record>
Estimates assume the measured rate and bytes per row hold.
"""
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402

latest = rd.load(sys.argv[1])
old = json.loads((rd.R2 / 'progress_20261207.txt').read_text().splitlines()[-1])
snap = latest['ledgers']['20261006']['snapshot']
t0, t1 = rd.ts(old['time']), rd.ts(snap['time'])
rate = (snap['rows'] - old['committed_rows']) / (t1 - t0).total_seconds()
total = rd.total_rows()
left = total - snap['rows']
(bpr, src), _ = rd.bytes_per_row()
end = t1 + datetime.timedelta(seconds=left / rate)
print(f'06 rate {old["committed_rows"]:,} -> {snap["rows"]:,} rows over {(t1 - t0).total_seconds():.0f} s = {rate:.3f} rows/s')
print(f'06 rows left {left:,} of {total:,}; alone at this rate it ends about {end.isoformat(timespec="minutes")}')
print(f'06 still needs about {left * bpr / 1e9:.1f} GB (bytes/row {bpr:.1f}, {src}); a full 07 ledger about {total * bpr / 1e9:.1f} GB')
pts = [(old['time'], old['available_bytes'])]
for line in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines():
    if line.startswith('{'):
        j = json.loads(line)
        pts.append((j['time'], j['available_bytes']))
pts.append((latest['start'], latest['available_bytes']))
pts.sort()
for t, a in pts:
    print(f'available {t}: {a / 1e9:.2f} GB')
(ta, aa), (tb, ab) = pts[0], pts[-1]
h = (rd.ts(tb) - rd.ts(ta)).total_seconds() / 3600
print(f'available fell {(aa - ab) / 1e9:.1f} GB in {h:.2f} h ({(aa - ab) / 1e9 / h:.1f} GB/h on average, ours included)')
