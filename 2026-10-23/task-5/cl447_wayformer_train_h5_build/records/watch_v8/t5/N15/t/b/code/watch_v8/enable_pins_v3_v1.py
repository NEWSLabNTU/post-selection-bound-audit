#!/usr/bin/env python3
"""CL447 watch v8: the only writer of records/watch_v8/pins_v3.enabled (CL544 section 2, CL545 section 1 deadline).

Use: the second-attempt package is used only if everything passed before the 0019 event; nothing is enabled by hand.
E1 every file of pins_v3 has its bytes
E2 the CL545 test output ends PASS with all 99 cases
E3 the CL544 section 2 test output ends PASS with all 73 cases
E4 the newest poll of v7 holds no 0019 "shell_end WRITE" row, is judged, and is at most 70 minutes old (60 = v7's back-off)
E5 no release attempt exists and nothing is enabled yet
Not checked: 243 after that poll (the gate compares the AT time with line (a) at the event).
argv: <cl447 dir> <CL545 test output> <CL544 section 2 test output>
exit 0 enabled, 1 refused (nothing written)
"""
import datetime as dt
import glob
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
B, SECOND_TEST, FIRST_TEST = (a.replace('\\', '/') for a in sys.argv[1:4])
R = B + '/records/watch_v8'
bad = []


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def item(name, ok, info=''):
    if not ok:
        bad.append(name)
    print('%-44s %s %s' % (name, 'OK' if ok else 'STOP', info))


def last(p):
    rows = read(p).decode('utf-8', 'replace').replace('\r', '').strip().split('\n') if os.path.isfile(p) else ['']
    return rows[-1]


pins = read(R + '/pins_v3.sha256')
rows = [x.split(None, 1) for x in pins.decode('utf-8').split('\n') if x]
wrong = [p for h, p in rows if hashlib.sha256(read(os.path.join(B, p.lstrip('*')))).hexdigest() != h]
item('E1 pinned files', bool(rows) and not wrong, '%d files %r' % (len(rows), wrong))
item('E2 CL545 test 99/99', last(SECOND_TEST) == 'PREP_TEST PASS cases=99 bad=0', last(SECOND_TEST))
item('E3 CL544 section 2 test 73/73', last(FIRST_TEST) == 'PREP_TEST PASS cases=73 bad=0', last(FIRST_TEST))
polls = sorted(glob.glob(glob.escape(B + '/raw/watch_v3g_v7') + '/state_*.source'))
now = dt.datetime.now().astimezone()
newest = polls[-1][:-len('.source')] if polls else ''
judged = bool(newest) and os.path.isfile(newest + '.cases_new') and os.path.isfile(newest + '.txt')
seen, age = ['no judged poll'], None
if judged:
    text = read(newest + '.txt').decode('utf-8', 'replace')
    seen = [x for x in text.split('\n') if re.match(r'^\S+ 0019 shell_end WRITE', x)]
    age = (now.replace(tzinfo=None) - dt.datetime.strptime(newest[-15:], '%Y%m%dT%H%M%S')).total_seconds() / 60
item('E4 no 0019 event in the newest judged poll', judged and not seen and age <= 70,
     '%s age=%s %r' % (os.path.basename(newest), age and round(age), seen[:1]))
there = [p for p in ('release_attempt_0019.txt', 'release_attempt_0019_second.txt', 'pins_v3.enabled') if os.path.lexists(R + '/' + p)]
item('E5 no attempt, not enabled yet', not there, repr(there))
if not bad:
    line = 'ENABLED %s\nAT %s\n' % (hashlib.sha256(pins).hexdigest(), now.strftime('%Y-%m-%dT%H:%M:%S%z'))
    with open(R + '/pins_v3.enabled', 'x', encoding='utf-8', newline='\n') as f:
        f.write(line)
    print(line, end='')
print('ENABLE %s' % ('STOP' if bad else 'DONE'))
sys.exit(1 if bad else 0)
