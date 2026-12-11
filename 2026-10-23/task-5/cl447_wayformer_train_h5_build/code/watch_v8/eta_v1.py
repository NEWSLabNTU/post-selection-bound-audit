#!/usr/bin/env python3
"""CL447 watch v8: an INFERENCE of when 0019's WRITE ends and whether 0020's could end first.  Not a check.

Seconds per target of each stage are taken from 0013-0016 in one stored poll; the two lanes and the serial lock
(EXPECT, XCHECK; first ready, first served) are replayed for 0017-0020.  Every stage of every batch takes either the
smallest or the largest of those four rates ("corners"); the count of corners is not a probability.
argv: <poll prefix> <config v5g>"""
import base64
import datetime as dt
import heapq
import io
import itertools
import json
import re
import sys
import tarfile

sys.dont_write_bytecode = True
P, CFG = sys.argv[1:3]
n = {b['batch_id'][-4:]: b['targets'] for b in json.load(open(CFG, encoding='utf-8'))['batches']}
when = lambda s: dt.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S').timestamp()
t = {}
for x in open(P + '.txt', encoding='utf-8').read().split('\n'):
    m = re.match(r'(\S{19})\S* (00\d\d) shell_(start|end) (WRITE|EXPECT|VERIFY|XCHECK)', x)
    if m:
        t[m.group(2), m.group(3), m.group(4)] = when(m.group(1))
blob = base64.b64decode(max(open(P + '.b64', 'rb').read().splitlines(), key=len))
for x in tarfile.open(fileobj=io.BytesIO(blob)).extractfile('runtime/progress.jsonl').read().decode().splitlines():
    r = json.loads(x)
    if r.get('status') == 'PASS':
        t[r['batch'][-4:], 'pass', ''] = when(r['t'])
STAGES = ('WRITE', 'EXPECT', 'VERIFY', 'XCHECK', 'TAIL')
rate = {}
for s in STAGES:
    v = [((t[b, 'pass', ''] - t[b, 'end', 'XCHECK']) if s == 'TAIL' else (t[b, 'end', s] - t[b, 'start', s])) / n[b]
         for b in ('0013', '0014', '0015', '0016')]
    rate[s] = (min(v), max(v))
    print('RATE %-7s seconds/target %.4f .. %.4f' % (s, rate[s][0], rate[s][1]))


def replay(pick):
    ready, free, queue, end = [(t[b, 'start', 'WRITE'], b, 0) for b in ('0017', '0018')], 0.0, ['0019', '0020'], {}
    heapq.heapify(ready)
    while ready:
        at, b, i = heapq.heappop(ready)
        s = STAGES[i]
        lock = s in ('EXPECT', 'XCHECK')
        done = (max(at, free) if lock else at) + n[b] * rate[s][pick(b, s)]
        if lock:
            free = done
        end[b, s] = done
        if i + 1 < len(STAGES):
            heapq.heappush(ready, (done, b, i + 1))
        elif queue:
            heapq.heappush(ready, (done, queue.pop(0), 0))
    return end


matter = [(b, s) for b in ('0017', '0018') for s in STAGES] + [('0019', 'WRITE'), ('0020', 'WRITE')]
first20, ends, passes, total = 0, [], [], 0
for corner in itertools.product((0, 1), repeat=len(matter)):
    chosen = dict(zip(matter, corner))
    for rest in (0, 1):
        e = replay(lambda b, s: chosen.get((b, s), rest))
        total += 1
        first20 += e['0020', 'WRITE'] < e['0019', 'WRITE']
        ends.append(e['0019', 'WRITE'])
        passes.append(max(e['0019', 'TAIL'], e['0020', 'TAIL']))
show = lambda x: dt.datetime.fromtimestamp(x).strftime('%m-%d %H:%M')
print('0019 WRITE ends (243 clock): %s .. %s' % (show(min(ends)), show(max(ends))))
print('20th PASS (243 clock): %s .. %s' % (show(min(passes)), show(max(passes))))
print('corners in which 0020 ends WRITE before 0019: %d of %d' % (first20, total))
