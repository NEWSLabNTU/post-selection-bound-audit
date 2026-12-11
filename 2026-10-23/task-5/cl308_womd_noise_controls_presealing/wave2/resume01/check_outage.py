# -*- coding: utf-8 -*-
"""Did the guards and the stage carry on through a connection outage?  Offline, on a saved fetch_outage.py output.

usage: check_outage.py FETCH_OUTPUT FROM TO      times as YYYY-MM-DDTHH:MM:SS, server clock, bracketing the outage
Criteria: guard ticks and monitor lines cover FROM..TO with no gap over 120 s, every one clean, none unchecked;
pos_20261008_N1_1 started, and neither ended nor was followed; no STOP, YIELD, chain end or chain_W2B.out content;
every H5GUARD line zero; 241 did not restart.  Exit 1 on any difference.
"""
import base64
import datetime
import gzip
import json
import pathlib
import re
import sys

R = pathlib.Path(__file__).resolve().parent.parent / 'records'
raw = (R / sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
P = lambda s: datetime.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')
t0, t1 = P(sys.argv[2]), P(sys.argv[3])
results = []


def check(name, got, want):
    results.append(got == want)
    print('%s %s%s' % ('PASS' if got == want else 'DIFFERENT', name, '' if got == want else ' got %r want %r' % (got, want)))


def field(key):
    return re.findall(r'^%s (.*)$' % key, raw, re.M)


def gap(times):
    inside = [t for t in times if t0 <= t <= t1]
    pts = [t0] + inside + [t1]
    return len(inside), max((b - a).total_seconds() for a, b in zip(pts, pts[1:]))


ev = [json.loads(x) for x in gzip.decompress(base64.b64decode(field('GUARD_GZ')[0])).decode().splitlines()]
check('guard: none unchecked since arming', sum(x['event'] == 'guard_not_checked' for x in ev), 0)
ticks = [x for x in ev if x['event'] == 'guard']
check('guard: all clean', sum(bool(x['cl417'] or x['h5_nonzero'] or x['stops']) for x in ticks), 0)
gn, gg = gap([P(x['time']) for x in ticks])
check('guard: no gap over 120 s in the outage', gg <= 120, True)
mon = [x.split(' ') for x in field('MONITOR')]
check('monitor: all without reasons', [len(mon) > 0, sum(x[1] != '[]' for x in mon)], [True, 0])
mn, mg = gap([P(x[0]) for x in mon])
check('monitor: no gap over 120 s in the outage', mg <= 120, True)
st = [x.split(' ')[1:3] for x in field('STAGE')]
check('stages: N1_0 ended, N1_1 started, nothing after', st,
      [['pos_20261008_N1_0', 'start'], ['pos_20261008_N1_0', 'end'], ['pos_20261008_N1_1', 'start']])
check('H5GUARD lines all zero', field('H5_ALL')[0].split(' ')[1], '0')
check('chain_W2B.out empty', field('CHAIN_OUT'), ['0'])
check('STOP / YIELD files', field('STOPS'), ['0'])
check('chain not ended', field('ENDED'), ['absent'])
up = float(field('BOOT')[0])
now = P(field('NOW')[0])
check('241 up since before the outage', now - datetime.timedelta(seconds=up) < t0, True)
print('checks %d, different %d' % (len(results), results.count(False)))
print('values: guard ticks %d, largest gap %.0f s; monitor lines %d, largest gap %.0f s; uptime %.1f days'
      % (gn, gg, mn, mg, up / 86400))
print('not compared: GPU 0 occupants between readings; partition content (its own review follows); the cause of the outage')
sys.exit(0 if all(results) else 1)
