#!/usr/bin/env python3
"""CL447 watch v8: the five clauses of AMENDMENT_PROPOSAL_v4.md tried on the stored diagnostic output of 243.

Use: the proposed words must be able to hold on a real accepted batch before anyone rules on them.
Expected, written before the run: all five hold for 0002, 0003, 0005, 0008, 0013 (WRITE exit 1, later PASS); they do not
all hold for 0014, 0015, 0016 (exit 0) nor for 0017 (WRITE not ended).
The alert's time is taken as that batch's own shell_end line, so "the same time" is not tested here.
Also: clause 3's quoted bytes occur verbatim in the proposal, and the diagnostic's SHA there is the file's.
argv: <cl447 dir> <stored diagnostic> <poll .txt> <proposal>   exit 0 as expected, 1 not
"""
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
B, DIAG, POLL, PROPOSAL = sys.argv[1:5]
QUOTE = 'step write_accept rc=None ok=True attempt=1'
EXPECT = {'0002': True, '0003': True, '0005': True, '0008': True, '0013': True,
          '0014': False, '0015': False, '0016': False, '0017': False}


def lines(p):
    return open(os.path.join(B, p), encoding='utf-8', errors='replace').read().replace('\r', '').split('\n')


d, poll, prop = lines(DIAG), lines(POLL), '\n'.join(lines(PROPOSAL))
now_pid = [x.split()[0] for x in poll if 'wf_driver_v3g.py run' in x]
diag_pid = [x.split()[0] for x in d if 'wf_driver_v3g.py run' in x]
bad = 0
for batch, want in EXPECT.items():
    rows = [x for x in d if re.match(r'^ROW \S+ \d+ %s ' % batch, x)]
    starts = [i for i, x in enumerate(rows) if ' shell_start WRITE ' in x]
    ends = [i for i, x in enumerate(rows) if ' shell_end WRITE ' in x]
    c1 = 'unparsed_lines 0' in d
    c2 = len(starts) == len(ends) == 1 and ' rc=1 ' in rows[ends[0]]
    later = rows[ends[0] + 1:] if ends else []
    c3 = bool(later) and QUOTE in later[0]
    c4 = bool(ends) and not any(' shell_start WRITE ' in x for x in later)
    c5 = len(diag_pid) == 1 and diag_pid == now_pid
    holds = all((c1, c2, c3, c4, c5))
    bad += holds != want
    print('%s %s clauses=%s expected=%s' % (batch, 'OK' if holds == want else 'STOP',
                                          ''.join('TF'[not c] for c in (c1, c2, c3, c4, c5)), want))
named = re.search(r'd243_write_to_expect_v2\.sh`（`([0-9a-f]{64})`', prop)
real = hashlib.sha256(open(os.path.join(B, 'code/watch_v8/d243_write_to_expect_v2.sh'), 'rb').read()).hexdigest()
for name, ok in (('quote in the proposal', QUOTE in prop), ('script SHA in the proposal', bool(named) and named.group(1) == real)):
    bad += not ok
    print('%-28s %s' % (name, 'OK' if ok else 'STOP'))
print('PROPOSAL_CHECK %s batches=%d' % ('STOP' if bad else 'CHECKS_PASS', len(EXPECT)))
sys.exit(1 if bad else 0)
