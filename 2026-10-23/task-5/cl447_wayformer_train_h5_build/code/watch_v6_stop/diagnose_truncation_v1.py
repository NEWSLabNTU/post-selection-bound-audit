#!/usr/bin/env python3
"""CL447: why watch v6 stopped on 2026-11-22 21:28, and which saved polls the same cause touched.  Read-only diagnosis.

Hypothesis tested: the wrapper passes on only the tail of the remote stderr, and the 243 state script writes the state
there.  For every saved state pair (.txt, .b64): the full stderr the wrapper logged (found by the "[ssh_log] #n" line in
the .b64, checked against meta.json's SHA) against the .txt the watch judged.

Reported per poll: full length, whether the .txt is exactly the full text's tail, and what was cut (243's time line, the
driver's process line, event lines, progress lines).  Every distinct event or progress line that any poll lost is listed.
The failing check is NOT re-run and nothing is judged here.
argv: <cl447 dir> <phase_b dir> <failed poll prefix, relative to the cl447 dir> <directory>...
"""
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
B, W, FAILED = sys.argv[1:4]
TIME = re.compile(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00$', re.M)
EVENT = re.compile(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+0800 ')
norm = lambda s: s.replace('\r', '')

src = open(os.path.join(W, 'ssh_log.py'), encoding='utf-8').read().split('\n')
for i, line in enumerate(src, 1):
    m = re.search(r'sys\.stderr\..*\[-(\d+):\]', line)
    if m:
        LIMIT = int(m.group(1))
        print('WRAPPER ssh_log.py:%d passes on the last %d characters of stderr | %s' % (i, LIMIT, line.strip()))
        break
else:
    sys.exit('no such line in the wrapper')
print('WRAPPER sha256 %s' % hashlib.sha256(open(os.path.join(W, 'ssh_log.py'), 'rb').read()).hexdigest())

total = cut = no_time = no_driver = not_tail = unmapped = 0
lost_lines = {}
failed_full = None
for d in sys.argv[4:]:
    base = os.path.join(B, d)
    if not os.path.isdir(base):
        print('ABSENT_DIR', d)
        continue
    for name in sorted(os.listdir(base)):
        if not name.endswith('.txt') or not os.path.isfile(os.path.join(base, name[:-4] + '.b64')):
            continue
        out = open(os.path.join(base, name[:-4] + '.b64'), 'rb').read().decode('utf-8', 'replace')
        m = re.search(r'\[ssh_log\] #(\d+) host=(10\.4\.42\.243) rc=', out)
        if not m:
            continue
        ld = os.path.join(W, 'ssh_log', '%04d_%s' % (int(m.group(1)), m.group(2)))
        try:
            raw = open(os.path.join(ld, 'stderr.txt'), 'rb').read()
            meta = json.load(open(os.path.join(ld, 'meta.json'), encoding='utf-8'))
        except (OSError, ValueError):
            unmapped += 1
            continue
        if hashlib.sha256(raw).hexdigest() != meta.get('stderr_sha256'):
            unmapped += 1
            continue
        full = raw.decode('utf-8', 'replace')
        if '=== progress' not in full:
            continue
        total += 1
        poll = (d + '/' + name[:-4]).replace(os.sep, '/')
        judged = norm(open(os.path.join(base, name), 'rb').read().decode('utf-8', 'replace'))
        tail = judged == norm(full[-LIMIT:])
        not_tail += not tail
        if poll == FAILED:
            failed_full = norm(full)
        if len(full) <= LIMIT:
            continue
        cut += 1
        kept = norm(full[-LIMIT:])
        head = norm(full[:-LIMIT])
        kept_lines = kept.split('\n')
        dropped = head.split('\n')
        if dropped[-1] and kept_lines[0]:      # the line the cut went through
            dropped[-1] += kept_lines[0]
        time_kept = bool(TIME.search(kept))
        driver_kept = 'wf_driver_v3g' in kept or 'wf_driver_v3g' not in full
        no_time += not time_kept
        no_driver += not driver_kept
        events = [x for x in dropped if EVENT.match(x) or x.startswith('{')]
        for x in events:
            lost_lines.setdefault(x, poll)
        print('CUT %s ssh#%s chars=%d cut=%d judged_is_tail=%s time_kept=%s driver_kept=%s event_or_progress_lines_cut=%d'
              % (poll, m.group(1), len(full), len(full) - LIMIT, tail, time_kept, driver_kept, len(events)))
print('SUMMARY polls=%d cut=%d without_time_line=%d without_driver_line=%d judged_not_the_tail=%d unmapped=%d '
      'distinct_event_or_progress_lines_cut=%d' % (total, cut, no_time, no_driver, not_tail, unmapped, len(lost_lines)))
for x, poll in sorted(lost_lines.items()):
    print('LOST %s | first in %s' % (x, poll))
if failed_full is None:
    print('FAILED_POLL not found')
    sys.exit(1)
print('=== the failed poll as 243 sent it (complete; descriptive)')
for x in failed_full.split('\n'):
    if TIME.match(x) or x.startswith(('MemAvailable', 'SwapFree', '/dev/')) or (x.startswith('2026-11-22T2') and '+0800' in x):
        print('STATE ' + x[:200])
    m = re.search(r'(wf_driver_v3g\.py|run_full_wayformer_h5\.py|corrected_target_gate\.py|expected_set\.py|verify_full_h5_wf\.py|wf_xcheck_v3\.py)', x)
    if m:
        b = re.search(r'batch-(00\d\d)', x)
        print('STATE process %s %s' % (m.group(1), b.group(1) if b else ''))
