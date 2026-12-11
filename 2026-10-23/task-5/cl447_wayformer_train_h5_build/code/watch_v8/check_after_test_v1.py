#!/usr/bin/env python3
"""CL447 watch v8: after the substitute test and before any event.
  E1 the frozen test, pins list and every pinned file have their bytes
  E2 none of the event's real files exists: ack v4, v8, diff, attempt marker
  E3 no real release record (records/watch_v8/event_*) exists
argv: <cl447 dir> <frozen .sha256> <pins .sha256>   exit 0 holds, 1 stop"""
import glob
import hashlib
import os
import sys

sys.dont_write_bytecode = True
B, FROZEN, PINS = sys.argv[1:4]
bad = 0
for name, lst in (('E1 frozen', FROZEN), ('E1 pins', PINS)):
    rows = [x.split(None, 1) for x in open(os.path.join(B, lst), encoding='utf-8').read().splitlines() if x]
    diff = [p for h, p in rows if hashlib.sha256(open(os.path.join(B, p.lstrip('*')), 'rb').read()).hexdigest() != h]
    bad += bool(diff) or not rows
    print('%-12s %s files=%d %s' % (name, 'STOP' if diff or not rows else 'OK', len(rows), diff))
for p in ('records/watch_0019/watch_ack_v4.txt', 'remote/watch_v3g_v8.sh', 'records/watch_0019/watch_v8.diff',
          'records/watch_v8/release_attempt_0019.txt', 'records/watch_0019'):
    there = os.path.lexists(os.path.join(B, p))
    bad += there
    print('E2 %-50s %s' % (p, 'STOP exists' if there else 'OK absent'))
found = glob.glob(os.path.join(glob.escape(os.path.join(B, 'records/watch_v8')), 'event_*'))
bad += bool(found)
print('E3 real release records %s %s' % ('STOP' if found else 'OK', found))
print('AFTER_TEST %s' % ('STOP' if bad else 'CHECKS_PASS'))
sys.exit(1 if bad else 0)
