#!/usr/bin/env python3
"""CL447 watch v8, before test_release_v4's one permitted run: raw values only.  Judges nothing, runs nothing of the test.

Use: whether that one run can measure what the ruling's 15 new cases are meant to measure.
  V1 where check_start_v5 opens the two lists it is given, and what test v4 and steps v2 give it
  V2 where the given strings resolve when the test is run from the task directory, as test v3 was
  V3 the ledger line test v4 would pick as 0016's gate (Q cases)
  V4 what the generated release and steps hold of ruling 1's second attempt
argv: <cl447 dir> <poll prefix test v4 would be given>
"""
import base64
import io
import json
import os
import re
import sys
import tarfile

sys.dont_write_bytecode = True
B, POLL = sys.argv[1:3]
C = os.path.join(B, 'code', 'watch_v8')


def show(name, pattern):
    print('## %s : lines matching %r' % (name, pattern))
    n = 0
    for i, x in enumerate(open(os.path.join(C, name), encoding='utf-8').read().split('\n'), 1):
        if re.search(pattern, x):
            n += 1
            print('%4d: %s' % (i, x))
    print('matches=%d' % n)


print('=== V1')
show('check_start_v5.py', r"open\(listed|BEFORE, FROZEN, REH|os\.path\.join\(B, p\)")
show('test_release_v4.py', r"def go\(|return subprocess\.run\(args|^\s+'records/watch_v8/pins_v2\.sha256', 'records/")
show('steps_v8_v2.sh', r'check_start_v5')
print('=== V2')
for given in ('records/watch_v8/pins_v2.sha256', 'records/watch_v8/event_20261123T063000/release.sha256'):
    p = os.path.abspath(os.path.join(B, given))
    print('given=%s resolves=%s exists_now=%s' % (given, p.replace(os.sep, '/'), os.path.exists(p)))
print('=== V3')
blob = base64.b64decode(max(open(os.path.join(B, POLL + '.b64'), 'rb').read().splitlines(), key=len))
with tarfile.open(fileobj=io.BytesIO(blob)) as t:
    ledger = t.extractfile('runtime/space_ledger.jsonl').read().decode('utf-8')
rows = [json.loads(x) for x in ledger.split('\n') if 'batch-0016' in x]
for r in rows:
    print('ledger event=%s batch_id=%s t=%s keys=%s' % (r.get('event'), r.get('batch_id'), r.get('t'), sorted(r)))
print('picked event=%s batch_id=%s' % (rows[-1].get('event'), rows[-1].get('batch_id')))
print('=== V4')
for name in ('release_v8_v3.py', 'steps_v8_v2.sh'):
    show(name, r'write_accept|d243_write_to_expect|unparsed_lines|release_attempt_0019|event_\$\{3|event_. \+ stamp')
