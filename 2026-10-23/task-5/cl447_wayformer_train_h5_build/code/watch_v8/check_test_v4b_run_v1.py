#!/usr/bin/env python3
"""CL447, ruling CL551 1.1: the one run of test v4b against what was written before it.  Local, read-only.

Compared: the last line; rc 0; 73 case lines, every one OK; the first 58 cases' names, verdicts and exit values against
test_run2.txt (the process ids in C02 and C03 differ by nature and are not compared); the 15 new names in their order.
Printed for the three cases the ruling says prove less than their names (Q05, Q07, C05): their own saved reason.
Not compared: what those 73 cases leave untested.

argv: <cl447 dir> <run output> <run rc file> <the 58-case run it must match>
exit 0 as ruled, 1 not
"""
import os
import re
import sys

sys.dont_write_bytecode = True
B, RUN, RC, BEFORE = sys.argv[1:5]
LAST = 'PREP_TEST PASS cases=73 bad=0'
bad = []


def lines(p):
    return open(os.path.join(B, p), encoding='utf-8', errors='replace').read().replace('\r', '').rstrip('\n').split('\n')


def item(name, ok, observed, expected):
    if not ok:
        bad.append(name)
    print('%-30s %s observed=%r expected=%r' % (name, 'OK' if ok else 'STOP', observed, expected))


def cases(rows):
    out = []
    for x in rows:
        m = re.match(r'^([A-Z]\d\d_\S+) +(OK|BAD)\b(.*)$', x)
        if m:
            e = re.match(r'^ exit=(-?\d+)', m.group(3))
            out.append((m.group(1), m.group(2), e and e.group(1)))
    return out


run, old = lines(RUN), cases(lines(BEFORE))
new = cases(run)
item('last line', run[-1] == LAST, run[-1], LAST)
rc = re.match(r'^test v4b rc=(\d+) ', lines(RC)[0])
item('exit code', bool(rc) and rc.group(1) == '0', rc and rc.group(1), '0')
n_ok = sum(v == 'OK' for _, v, _ in new)
item('case lines, OK', (len(new), n_ok) == (73, 73), (len(new), n_ok), (73, 73))
differ = [a for a, b in zip(new, old) if a != b]
item('58 carried unchanged', len(old) == 58 and len(new) >= 58 and not differ, (len(old), differ), (58, []))
got = [x[0][:3] for x in new[58:]]
want = ['Q%02d' % i for i in range(1, 8)] + ['E%02d' % i for i in range(1, 9)]
item('the 15 new, in order', got == want, got, want)
for case in ('Q05', 'Q07'):
    p = 'records/watch_v8/t4/%s/receipts.txt' % case
    said = [x for x in lines(p) if x.startswith('PROBLEM') or x.startswith('RECEIPTS ')] if os.path.isfile(os.path.join(B, p)) else []
    print('NOT_EVIDENCE %s (its name claims more): %r' % (case, said))
print('NOT_EVIDENCE C05 (exit-3 branch of first_poll_v3 is not reached: that poll has .cases)')
print('TEST_V4B %s' % ('STOP %s' % bad if bad else 'CHECKS_PASS'))
sys.exit(1 if bad else 0)
