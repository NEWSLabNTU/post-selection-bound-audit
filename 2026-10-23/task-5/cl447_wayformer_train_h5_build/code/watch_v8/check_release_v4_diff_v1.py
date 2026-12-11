#!/usr/bin/env python3
"""CL447, ruling CL545 1.2: release v4 against v3.  Compared: every line.
From step M to the end: byte for byte.  Before that: the changed places are exactly five blocks, in this order:
names, precondition, run directory, two blocks of (b).  Not judged: what the changed lines mean (the diff is delivered).
argv: <v3> <v4>   exit 0 as expected, 1 not"""
import difflib
import sys

sys.dont_write_bytecode = True
a, b = (open(p, 'rb').read() for p in sys.argv[1:3])
mark = b'    made = [rel for rel in (ACK4, V8, DIFF)'
same = a.count(mark) == b.count(mark) == 1 and a[a.index(mark):] == b[b.index(mark):]
print('M, R and end identical: %s (%d bytes)' % (same, len(a) - a.index(mark)))
la, lb = a.decode().split('\n'), b.decode().split('\n')
ops = [x for x in difflib.SequenceMatcher(None, la, lb, False).get_opcodes() if x[0] != 'equal']
keys = ('release_attempt_0019', 'first attempt', "'event2_'", 'after, five', 'held.append')
ok = len(ops) == len(keys)
for i, (tag, a1, a2, b1, b2) in enumerate(ops):
    text = '\n'.join(lb[b1:b2])
    hit = i < len(keys) and keys[i] in text
    ok = ok and hit
    print('block %d %-7s v3 %d-%d v4 %d-%d %s' % (i + 1, tag, a1 + 1, a2, b1 + 1, b2, 'OK' if hit else 'STOP'))
print('V4_DIFF %s' % ('CHECKS_PASS' if same and ok else 'STOP'))
sys.exit(0 if same and ok else 1)
