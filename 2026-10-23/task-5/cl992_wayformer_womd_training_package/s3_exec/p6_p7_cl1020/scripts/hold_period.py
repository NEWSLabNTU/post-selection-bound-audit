"""From the idle waiter's readings (one a minute): the memory other users had on GPU1, and what a hold rule would have met.
others = CARD - free - OURS * ours, with CARD 32150 (free on an empty card, records GPU1_OTHERS) and OURS 6280 (our fit's process).
NEED 22928 (threshold), SEG 22670 (segment 1 as a process): a run survives a minute when others <= CARD - SEG.
For each hold H (minutes) and run length L (minutes), over every minute t as the first minute at which the last H readings were all good:
the share of starts whose next L readings all survive.  Also the lengths of the lows."""
import base64
import gzip
import json
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'records'
CARD, OURS, NEED, SEG = 32150, 6280, 22928, 22670
t = (R / 'GPU1_DECISIONS_241.txt').read_text(encoding='utf-8')
rows = [json.loads(x) for x in gzip.decompress(base64.b64decode(t.split('BEGIN\n')[1].split('\nEND')[0])).decode().splitlines()]
v = [(r['time'][11:16], CARD - r['free_mib'] - OURS * r['ours']) for r in rows if r['free_mib'] is not None]
print('readings', len(rows), 'usable', len(v), rows[0]['time'], rows[-1]['time'], 'ours', sorted({r['ours'] for r in rows}))
o = [x for _, x in v]
s = sorted(o)
print('others MiB: min %d  quartiles %d %d %d  p90 %d  p99 %d  max %d' % (s[0], s[len(s) // 4], s[len(s) // 2], s[3 * len(s) // 4], s[int(.9 * len(s))], s[int(.99 * len(s))], s[-1]))
good = [CARD - x >= NEED for x in o]
safe = [x <= CARD - SEG for x in o]
print('minutes at or above the threshold %d of %d; minutes a running segment would survive %d' % (sum(good), len(good), sum(safe)))
runs, a = [], 0
for i in range(1, len(good) + 1):
    if i == len(good) or good[i] != good[a]:
        runs.append((good[a], i - a, v[a][0], min(o[a:i]), max(o[a:i])))
        a = i
print('stretches (good, minutes, from, others min, max):')
for r in runs:
    print('  ', r)
print('rises of others within 1, 5, 15, 30 min, p99 and max:', [(k, sorted(o[i + k] - o[i] for i in range(len(o) - k))[int(.99 * (len(o) - k))], max(o[i + k] - o[i] for i in range(len(o) - k))) for k in (1, 5, 15, 30)])
for L in (15, 30, 60):
    for H in (1, 2, 5, 10, 15, 20, 30, 45):
        at = [i for i in range(H - 1, len(o) - L) if all(good[i - H + 1:i + 1])]
        fine = [i for i in at if all(safe[i + 1:i + 1 + L])]
        print('run %2d min  hold %2d min  starts %3d  survive %3d  %.2f' % (L, H, len(at), len(fine), len(fine) / len(at) if at else float('nan')))
