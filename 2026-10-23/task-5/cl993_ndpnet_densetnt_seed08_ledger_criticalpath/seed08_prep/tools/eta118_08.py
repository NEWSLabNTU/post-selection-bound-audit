"""End estimates for NDPNet seed 20261008 on 118 GPU1, from saved status_ndp08 records only (no server access).

Usage: python -B eta118_08.py <record> [<record> ...]   (records under seed08_prep/records, oldest first)
Start = the waiter's STARTED event time in the first record. From each record: the mtime of 20261008.log and the
largest "updates" value of an ADAMW_UPDATED line (lines are written at update 1 and every 1000 updates, so the log
mtime is the time of that line when it is the last line written). Total = 32 epochs x 12,122 updates = 387,904
(seed 06: SEED_COMPLETE global_step 387904). Prints, for each rate basis, the rate and the end time if that rate holds.
No slowdown or speed-up factor is applied. Estimates only.
"""
import datetime
import json
import re
import sys
from pathlib import Path

REC = Path(__file__).resolve().parent.parent / 'records'
TOTAL = 32 * 12122
assert TOTAL == 387904

points = []
start = None
for name in sys.argv[1:]:
    text = (REC / name).read_text(encoding='utf-8')
    if start is None:
        ev = [json.loads(x) for x in text.splitlines() if x.startswith('{') and '"event": "STARTED"' in x]
        start = datetime.datetime.fromisoformat(ev[0]['supervisor']['time'])
    m = re.search(r'^\S+\s+\d+\s+\S+\s+\S+\s+\d+\s+(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)\.\d+ (\+\d{4}) 20261008\.log$',
                  text, re.M)
    t = datetime.datetime.strptime(m.group(1) + ' ' + m.group(2), '%Y-%m-%d %H:%M:%S %z')
    u = max(int(x) for x in re.findall(r'ADAMW_UPDATED \{"seed": 20261008, "pid": \d+, "updates": (\d+)', text))
    points.append((name, t, u))

print('start', start.isoformat(timespec='seconds'), 'total updates', TOTAL)
for name, t, u in points:
    print(f'{name}: update {u} at {t.isoformat(timespec="seconds")}')


def show(label, t0, u0, t1, u1):
    rate = (u1 - u0) / ((t1 - t0).total_seconds() / 3600)
    end = t1 + datetime.timedelta(hours=(TOTAL - u1) / rate)
    print(f'{label}: {rate:,.0f} updates/h; epoch {12122 / rate:.3f} h; '
          f'epoch 1 end {(start + datetime.timedelta(hours=12122 / rate)).isoformat(timespec="minutes")} '
          f'(from start at this rate); run end {end.isoformat(timespec="minutes")}')


for name, t, u in points:
    show(f'since start -> {name}', start, 0, t, u)
for (n0, t0, u0), (n1, t1, u1) in zip(points, points[1:]):
    show(f'{n0} -> {n1} (no start-up)', t0, u0, t1, u1)
