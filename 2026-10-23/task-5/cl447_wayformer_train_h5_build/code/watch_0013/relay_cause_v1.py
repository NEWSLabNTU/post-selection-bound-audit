#!/usr/bin/env python3
"""CL447: is a slow relay explained by 243's disk or by CL447's lanes?  Descriptive; reads saved files only.

  W  for each saved disk series: device utilisation and read rate, CL447's own read+write, and the seconds of the relay
     chunks whose midpoint falls inside that window (CL471's chunk ledger has the finish time of every chunk)
  N  batch 0011's relay spans v3g's start: chunks before it (no CL447 shell at all) against chunks after (two lanes)
  L  batch 0012's relay: the CL447 shells running during it, from the saved event list
The 243 clock offset is measured here, from the watch's file name (local) and the time inside it (243).
relay_dd in the series misses reads of a dd that exited inside a sample, so it is not used.
argv: <watch state .txt> <cl471 raw/xfer dir> <disk series .txt>...
"""
import datetime as dt
import glob
import json
import os
import re
import statistics as st
import sys

sys.dont_write_bytecode = True
state, xfer = sys.argv[1:3]
t = open(state, encoding='utf-8', errors='replace').read().replace('\r', '')
local = dt.datetime.strptime(re.search(r'state_(\d{8}T\d{6})', state).group(1), '%Y%m%dT%H%M%S')
remote = dt.datetime.strptime(re.search(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\+08:00$', t, re.M).group(1), '%Y-%m-%dT%H:%M:%S')
offset = local - remote
print('243 clock offset: local - 243 = %d s' % offset.total_seconds())
chunks = {}
for p in sorted(glob.glob(os.path.join(xfer, '*', 'ledger.jsonl'))):
    name = os.path.basename(os.path.dirname(p))
    for line in open(p, encoding='utf-8'):
        d = json.loads(line)
        if d.get('status') == 'ok' and d['raw'] == 1 << 30:
            end = dt.datetime.fromisoformat(d['t']).replace(tzinfo=None)
            s = float(d['secs'])
            chunks.setdefault(name, []).append((end - dt.timedelta(seconds=s / 2), s, int(d['cbytes'])))


def line(label, cs):
    if not cs:
        return '%s: no chunk' % label
    return '%s: chunks=%d median=%.2fs compressed=%.2fMB/s' % (
        label, len(cs), st.median([c[1] for c in cs]), sum(c[2] for c in cs) / sum(c[1] for c in cs) / 1e6)


day = local.date()
cur = chunks.get('train-s02-batch-0013-wayformer-full', [])
for p in sys.argv[3:]:
    rows = []
    for ln in open(p, encoding='utf-8', errors='replace'):
        f = ln.split()
        if len(f) == 10 and re.match(r'^\d\d:\d\d:\d\d$', f[0]):
            rows.append((dt.datetime.combine(day, dt.time.fromisoformat(f[0])) + offset, [float(x) for x in f[1:]]))
    a, b = rows[0][0] - dt.timedelta(seconds=10), rows[-1][0]
    mean = lambda i: sum(r[1][i] for r in rows) / len(rows)
    print('W %s local %s..%s util=%.1f%% sda_read=%.1fMB/s cl447_xcheck=%.1f cl447_write_proc_read=%.1f'
          % (os.path.basename(p), a.time(), b.time(), mean(2), mean(1), mean(4), mean(7)))
    print('  ' + line('relay in window', [c for c in cur if a <= c[0] <= b]))
m = re.search(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\+0800 +driver_start', t, re.M)
start = dt.datetime.strptime(m.group(1), '%Y-%m-%dT%H:%M:%S') + offset
c11 = chunks.get('train-s02-batch-0011-wayformer-full-a3', [])
print('N v3g start local %s' % start.time())
print('  ' + line('0011 before: no CL447 shell', [c for c in c11 if c[0] < start]))
print('  ' + line('0011 after: two lanes', [c for c in c11 if c[0] >= start]))
c12 = chunks.get('train-s02-batch-0012-wayformer-full', [])
if c12:
    a, b = min(c[0] for c in c12) - offset, max(c[0] for c in c12) - offset
    opened = {}
    for when, batch, kind, role in re.findall(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\+0800 (\d{4}) shell_(start|end) (\w+)', t, re.M):
        ts = dt.datetime.strptime(when, '%Y-%m-%dT%H:%M:%S')
        key = (batch, role)
        if kind == 'start':
            opened[key] = [ts, None]
        elif key in opened:
            opened[key][1] = ts
    during = sorted('%s %s' % k for k, (s, e) in opened.items() if s <= b and (e is None or e >= a))
    print('L 0012 relay 243-clock %s..%s CL447 shells: %s' % (a.time(), b.time(), during))
    print('  ' + line('0012', c12))
