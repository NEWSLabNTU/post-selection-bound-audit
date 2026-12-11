#!/usr/bin/env python3
"""CL447 watch v7, ruling 512128de section 2 item 4: what the first real poll says about the gap since the last clean one.

Read from that poll's own files (the complete state, the relay cases, the new flags, the progress inside the .b64):
  the two relay cases' counts, the stage of 0015 and 0016, whether the driver is there, and every event and progress line
  dated after the last clean poll (243's clock on both sides).
Limit: case 1 is the state at this poll; a batch that waited over 2 hours and was verified inside the gap is listed by
its PASS and verified times, not counted.
argv: <poll prefix> <last clean .cases> <pipeline_local.log>
exit 0 written, 1 a part of the poll is absent
"""
import base64
import io
import json
import re
import sys
import tarfile

sys.dont_write_bytecode = True
P, LAST, LOG = sys.argv[1:4]
ROLES = (('run_full_wayformer_h5.py', 'WRITE'), ('corrected_target_gate.py', 'WRITE built-in checker'),
         ('expected_set.py', 'EXPECT'), ('verify_full_h5_wf.py', 'VERIFY'), ('wf_xcheck_v3.py', 'XCHECK'))


def read(path):
    return open(path, encoding='utf-8', errors='replace').read().replace('\r', '')


try:
    state, cases, new = read(P + '.txt'), read(P + '.cases'), read(P + '.new')
    source = read(P + '.source').strip()
    blob = base64.b64decode(max(open(P + '.b64', 'rb').read().splitlines(), key=len), validate=True)
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        progress = [json.loads(x) for x in t.extractfile('runtime/progress.jsonl').read().decode().splitlines() if x.strip()]
    since = re.search(r'now_243=(\S{19})', read(LAST)).group(1)
    now = re.search(r'now_243=(\S{19})', cases).group(1)
    lines = state.split('\n')
    procs = lines[lines.index('=== processes') + 1:lines.index('=== control')]
    events = [x for x in lines[lines.index('=== events') + 1:lines.index('=== progress')] if re.match(r'\d{4}-', x)]
except Exception as exc:
    print('FIRST_POLL_INCOMPLETE %s: %s' % (type(exc).__name__, exc))
    sys.exit(1)
print(source)
print('window 243-clock %s .. %s' % (since, now))
hits = [x for x in cases.split('\n') if x.startswith('HIT ')]
print('relay case 1 (PASS over 2 h, not verified): %d' % sum(x.startswith('HIT NO_VERIFIED_AFTER_2H') for x in hits))
print('relay case 2 (chunk line not ok, whole log): %d' % sum(x.startswith('HIT CHUNK_NOT_OK') for x in hits))
for x in cases.split('\n'):
    if x.startswith(('HIT ', 'WAITING ', 'SUMMARY ')):
        print('  ' + x)
print('driver wf_driver_v3g present: %s' % any('wf_driver_v3g.py' in x for x in procs))
for batch in ('0015', '0016'):
    running = sorted({role for x in procs for key, role in ROLES if key in x and 'batch-' + batch in x})
    last = [x for x in events if re.match(r'\S+ %s ' % batch, x)]
    final = [r for r in progress if r.get('batch') == 'train-s02-batch-' + batch]
    print('batch %s: running=%s | last event: %s | progress: %s'
          % (batch, running or 'none', last[-1].strip() if last else 'none',
             [(r['attempt'], r['status'], r['t']) for r in final] or 'none'))
inside = [x for x in events if x[:19] > since]
print('events inside the window: %d' % len(inside))
for x in inside:
    print('  ' + x.strip())
rows = [r for r in progress if r.get('t', '')[:19] > since]
print('progress lines inside the window: %d' % len(rows))
for r in rows:
    print('  ' + json.dumps(r, sort_keys=True))
verified = [x for x in read(LOG).split('\n') if re.match(r'^=== \S+ verified ', x) and x.split()[-1][:19] > since]
print('relay "verified" lines dated inside the window (local clock): %d' % len(verified))
for x in verified:
    print('  ' + x)
flags = [x for x in new.split('\n') if x]
print('flag lines not acknowledged: %d' % len(flags))
for x in flags:
    print('  ' + x)
for x in lines:
    if x.startswith(('/dev/', 'MemAvailable', 'SwapFree')):
        print('state ' + x)
