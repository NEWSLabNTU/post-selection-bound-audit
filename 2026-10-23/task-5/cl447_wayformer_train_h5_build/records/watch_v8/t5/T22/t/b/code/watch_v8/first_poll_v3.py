#!/usr/bin/env python3
"""CL447 watch v7, ruling 512128de section 2 item 4: what the first real poll says about the gap since the last clean one.

v3, from first_poll_v2.py by code/watch_v8/make_post_start_checks_v1.py: batches 0017..0020 for 0015, 0016.
v2, supersedes first_poll_v1.py (kept, never run).  Why changed (pre-run review):
  ruling-2 (= runtime-1): a poll that rightly ends early (driver gone, event) has no .cases or .new, and v1 then printed
            nothing, exactly when the gap held an incident.  Each part is now read and printed on its own.
  ruling-5: "verified" lines were compared across two clocks and without an upper bound.  Both bounds are now local times,
            and each line is printed with that batch's PASS time.
What is reported: the two relay cases' counts, the stages of 0015 and 0016, the driver, and what is dated inside the gap.
If the poll ended before the relay step (exit 2 or 3), the unchanged relay_cases_v1.py is run here for the first time on
that poll's saved files and is labelled so.  A relay check that ran and failed is never run again.
Limit: case 1 is the state at this poll.  A longer wait that ended inside the gap shows as a verified line with its wait.

argv: <poll prefix> <last clean poll prefix> <pipeline_local.log> <"running" or the watch's exit code> <relay_cases_v1.py>
exit 0 all parts read, 1 some part was not
"""
import base64
import datetime as dt
import io
import json
import os
import re
import subprocess
import sys
import tarfile

sys.dont_write_bytecode = True
P, LAST, LOG, ENDED, CASES_PY = sys.argv[1:6]
ROLES = (('run_full_wayformer_h5.py', 'WRITE'), ('corrected_target_gate.py', 'WRITE built-in checker'),
         ('expected_set.py', 'EXPECT'), ('verify_full_h5_wf.py', 'VERIFY'), ('wf_xcheck_v3.py', 'XCHECK'))
missing = 0


def read(path):
    return open(path, encoding='utf-8', errors='replace').read().replace('\r', '')


def not_read(what, why):
    global missing
    missing += 1
    print('%s: NOT READ (%s)' % (what, why))


def stamp(prefix):
    return dt.datetime.strptime(re.search(r'state_(\d{8}T\d{6})', prefix).group(1), '%Y%m%dT%H%M%S')


def section(lines, a, b):
    return lines[lines.index(a) + 1:lines.index(b)]


local_from, local_to = stamp(LAST), stamp(P)
print('poll %s; watch: %s' % (os.path.basename(P), ENDED))
try:
    print(read(P + '.source').strip())
except OSError as exc:
    not_read('state source', exc)
since = re.search(r'now_243=(\S{19})', read(LAST + '.cases')).group(1)
lines, now, progress = [], None, None
try:
    lines = read(P + '.txt').split('\n')
    now = [x for x in lines if re.match(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00$', x)][0][:19]
    print('window: 243 clock %s .. %s; local clock %s .. %s' % (since, now, local_from.isoformat(), local_to.isoformat()))
except (OSError, IndexError) as exc:
    not_read('state time', exc)
try:
    blob = base64.b64decode(max(open(P + '.b64', 'rb').read().splitlines(), key=len), validate=True)
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        progress = [json.loads(x) for x in t.extractfile('runtime/progress.jsonl').read().decode().splitlines() if x.strip()]
except Exception as exc:
    not_read('progress.jsonl', '%s: %s' % (type(exc).__name__, exc))

cases, label = None, 'as the watch judged'
if os.path.isfile(P + '.cases'):
    cases = read(P + '.cases')
elif ENDED in ('2', '3') and lines:
    r = subprocess.run([sys.executable, '-B', CASES_PY, P + '.txt', P + '.b64', LOG], stdin=subprocess.DEVNULL,
                       capture_output=True)
    cases = r.stdout.decode('utf-8', 'replace').replace('\r', '')
    label = 'computed after the poll, which ended before this step; unchanged script'
if cases is None or 'SUMMARY ' not in cases:
    not_read('relay cases', 'not computed: %s' % (cases.strip() if cases else 'no output'))
else:
    hits = [x for x in cases.split('\n') if x.startswith('HIT ')]
    print('relay cases (%s)' % label)
    print('  case 1 (PASS over 2 h, not verified): %d' % sum(x.startswith('HIT NO_VERIFIED_AFTER_2H') for x in hits))
    print('  case 2 (chunk line not ok, whole log): %d' % sum(x.startswith('HIT CHUNK_NOT_OK') for x in hits))
    for x in cases.split('\n'):
        if x.startswith(('HIT ', 'WAITING ', 'SUMMARY ')):
            print('  ' + x)

try:
    procs = section(lines, '=== processes', '=== control')
    print('driver wf_driver_v3g present: %s' % any('wf_driver_v3g.py' in x for x in procs))
    events = [x for x in section(lines, '=== events', '=== progress') if re.match(r'\d{4}-', x)]
    for batch in ('0017', '0018', '0019', '0020'):
        running = sorted({role for x in procs for key, role in ROLES if key in x and 'batch-' + batch in x})
        last = [x for x in events if re.match(r'\S+ %s ' % batch, x)]
        final = [(r.get('attempt'), r.get('status'), r.get('t')) for r in progress or []
                 if r.get('batch') == 'train-s02-batch-' + batch]
        print('batch %s: running=%s | last event: %s | progress: %s'
              % (batch, running or 'none', last[-1].strip() if last else 'none',
                 'not read' if progress is None else final or 'none'))
    inside = [x for x in events if x[:19] > since]
    print('events inside the window: %d' % len(inside))
    for x in inside:
        print('  ' + x.strip())
except ValueError as exc:
    not_read('driver, stages, events', exc)
if progress is not None:
    rows = [r for r in progress if r.get('t', '')[:19] > since]
    print('progress lines inside the window: %d' % len(rows))
    for r in rows:
        print('  ' + json.dumps(r, sort_keys=True))
try:
    found = []
    for x in read(LOG).split('\n'):
        m = re.match(r'^=== train-s02-batch-(00\d\d)\S* verified (\S{19})', x)
        if m and local_from < dt.datetime.fromisoformat(m.group(2)) <= local_to:
            found.append(m.groups())
    print('relay "verified" lines inside the window (local clock): %d' % len(found))
    for batch, when in found:
        passed = [r['t'][:19] for r in progress or [] if r.get('batch') == 'train-s02-batch-' + batch and r.get('status') == 'PASS']
        wait = ''
        if passed and now:
            offset = local_to - dt.datetime.fromisoformat(now)
            waited = dt.datetime.fromisoformat(when) - (dt.datetime.fromisoformat(passed[-1]) + offset)
            wait = '; waited about %.0f min' % (waited.total_seconds() / 60)
        print('  %s verified %s (local); PASS %s (243 clock)%s' % (batch, when, passed[-1] if passed else '?', wait))
except OSError as exc:
    not_read('relay log', exc)
if os.path.isfile(P + '.new'):
    flags = [x for x in read(P + '.new').split('\n') if x]
    print('flag lines not acknowledged: %d' % len(flags))
    for x in flags:
        print('  ' + x)
else:
    not_read('flag lines', '.new was not produced')
for x in lines:
    if x.startswith(('/dev/', 'MemAvailable', 'SwapFree')):
        print('state ' + x)
print('FIRST_POLL %s' % ('COMPLETE' if not missing else 'PARTS_NOT_READ=%d' % missing))
sys.exit(1 if missing else 0)
