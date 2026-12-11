#!/usr/bin/env python3
"""v2, from second_gate_v1.py by make_second_v2.py: G6, the same pins as the first attempt, more needed pins.

CL447 watch v8: may the second attempt begin?  (ruling CL544 section 1 as corrected by CL545)

Use: the one query of 243 is sent only if the ruling allows it; run by steps before the query, and by release v4 again.
G1 the pins hold and include the second attempt's files
G2 no second attempt yet; none of the three products exists
G3 the first attempt's record belongs to this poll
G4 in that record every P, (a) and (c) line is OK, (b) alone says STOP, and it ends with the conditions' stop
G5 in the exit poll's event list nothing after line (a) is a driver_start or a 0019 row
G6 pins were enabled (<pins>.enabled) strictly before the time of line (a); 243 being slow errs towards refusal
argv: <cl447 dir> <poll stamp> <pins .sha256>
exit 0 may begin, 1 not
"""
import datetime as dt
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
SECOND = 'records/watch_v8/release_attempt_0019_second.txt'
FIRST = 'records/watch_v8/release_attempt_0019.txt'
PRODUCTS = ('records/watch_0019/watch_ack_v4.txt', 'remote/watch_v3g_v8.sh', 'records/watch_0019/watch_v8.diff')
D243 = 'code/watch_v8/d243_write_to_expect_v2.sh'
D243_SHA = 'e724c43f46ca92ba4466f32b3b1fef6b9b3f5b19e57a236aaf53d8a20a1b4ffe'
NEEDED = ('code/watch_v8/release_v8_v4b.py', 'code/watch_v8/judge_five_v1.py', 'code/watch_v8/second_gate_v2.py',
          'code/watch_v8/steps_v8_v3b.sh', 'code/watch_v8/RUNBOOK_v4b.md', D243,
          '../cl131_post_seed2_tools/phase_b/ssh_log.py', 'code/watch_v8/release_v8_v3.py',
          'code/watch_v8/start_gate_v1.py', 'code/watch_v8/start_v8_v2.sh')
B_RULE = 'b the first 0019 row after that line is shell_start EXPECT'
LABELS = (
    'P no earlier release attempt for 0019', 'P run directory is new', 'P every required file is pinned', 'P bound files',
    'P this script is the pinned one', 'P bash is an absolute existing bash.exe', 'P one EVENT line',
    'P the watch ended with exit 3', 'P nothing after the exit line but the task trailer',
    'P the EVENT poll is the newest poll of v7', 'P the run directory names that poll', 'P the poll names its log entry',
    'P the poll is bound to its log entry', 'P judged text = the entry\'s stderr', 'P the flag script ran',
    'a flags recomputed = saved', 'a unacknowledged = saved = printed by v7', 'a the only one is 0019 shell_end WRITE 1',
    'a relay reported list holds only cases this watch printed', 'a no unreported relay case (poll clock, log as of now)',
    B_RULE, 'c driver v3g under v5g is present',
)
LAST = 'RELEASE STOP a condition of the ruling does not hold; ack v4 and v8 were not created'
LINE_A = re.compile(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+0800 0019 shell_end WRITE   1 $')
bad = []


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def lines(p):
    return [x for x in read(p).decode('utf-8', 'replace').replace('\r', '').split('\n') if x]


def item(name, ok, info=''):
    if not ok:
        bad.append(name)
    print('%-52s %s %s' % (name, 'OK' if ok else 'STOP', info), flush=True)
    return ok


def main(argv):
    b, stamp, pins = argv[1].replace('\\', '/'), argv[2], argv[3]
    if not item('G3 a poll stamp', re.match(r'^\d{8}T\d{6}$', stamp) is not None, stamp):
        return 1
    rows = {p.lstrip('*'): h for h, p in (x.split(None, 1) for x in lines(pins))}
    wrong = [p for p, h in rows.items()
             if not os.path.isfile(os.path.join(b, p)) or hashlib.sha256(read(os.path.join(b, p))).hexdigest() != h]
    item('G1 pinned files', bool(rows) and not wrong, '%d files %r' % (len(rows), wrong))
    absent = [p for p in NEEDED if p not in rows]
    item('G1 the second attempt\'s files are pinned', not absent and rows.get(D243) == D243_SHA, repr(absent))
    item('G2 no second attempt yet', not os.path.lexists('%s/%s' % (b, SECOND)))
    made = [p for p in PRODUCTS if os.path.lexists('%s/%s' % (b, p))]
    item('G2 none of the three products', not made, repr(made))

    poll = '%s/raw/watch_v3g_v7/state_%s' % (b, stamp)
    run = '%s/records/watch_v8/event_%s' % (b, stamp)
    there = [os.path.isfile(p) for p in ('%s/%s' % (b, FIRST), run + '.txt', run + '/full_state.txt', poll + '.new', poll + '.txt')]
    if not item('G3 the first attempt left its record', all(there), repr(there)):
        return 1
    mark = lines('%s/%s' % (b, FIRST))
    item('G3 the record is of this poll', mark.count('poll ' + poll) == 1 and mark.count('run ' + run) == 1)

    item('G1 the first attempt used these pins',
         os.path.isfile(run + '/pins.sha256') and read(run + '/pins.sha256') == read(pins))
    said = lines(run + '.txt')
    checks = [x for x in said if re.match(r'^[PabcMR] ', x)]
    odd = []
    for label in LABELS:
        status = 'STOP' if label == B_RULE else 'OK'
        if sum(x.startswith('%-62s %s ' % (label, status)) for x in checks) != 1:
            odd.append(label)
    item('G4 P, (a), (c) OK and (b) alone STOP', not odd and len(checks) == len(LABELS), repr(odd or len(checks)))
    item('G4 stopped at the conditions', said[-1:] == [LAST], repr(said[-1:]))

    fresh = lines(poll + '.new')
    state = read(run + '/full_state.txt')
    item('G5 the poll text is the one first judged', state == read(poll + '.txt'))
    all_lines = state.decode('utf-8', 'replace').replace('\r', '').split('\n')
    events = all_lines[all_lines.index('=== events') + 1:all_lines.index('=== progress')]
    if item('G5 line (a), once in the events', len(fresh) == 1 and bool(LINE_A.match(fresh[0])) and events.count(fresh[0]) == 1):
        hit = [x for x in events[events.index(fresh[0]) + 1:] if re.match(r'^\S+ +0019 |^\S+ +driver_start(\s|$)', x)]
        item('G5 no driver_start, no 0019 row after it', not hit, repr(hit[:2]))
        on = pins[:-len('.sha256')] + '.enabled' if pins.endswith('.sha256') else ''
        mark = lines(on) if on and os.path.isfile(on) else []
        ok = len(mark) == 2 and mark[0] == 'ENABLED ' + hashlib.sha256(read(pins)).hexdigest() and mark[1].startswith('AT ')
        clock = lambda x: dt.datetime.strptime(x, '%Y-%m-%dT%H:%M:%S%z')
        ok = ok and clock(mark[1][3:]) < clock(fresh[0].split(' ', 1)[0])
        item('G6 enabled before line (a)', ok, repr(mark[1:]))
    return 1 if bad else 0


if __name__ == '__main__':
    try:
        code = main(sys.argv)
    except Exception as exc:
        print('not readable: %s: %s' % (type(exc).__name__, exc))
        code = 1
    print('SECOND_GATE %s' % ('CHECKS_PASS' if code == 0 else 'STOP %s' % bad))
    sys.exit(code)
