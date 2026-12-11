# -*- coding: utf-8 -*-
"""Do two saved checker outputs report the same checks with the same results?

Written before use (ruling CL557 section 2): seal_branch_values.py must not change what check_seal_03.py concludes.
Compares, in order, every line starting with 'PASS ', 'DIFFERENT ', 'NOT IN REHEARSAL ' or 'checks N, different N'
inside the '===== output' section of each file.  Diff lines (starting with + or -) and VALUE / DETAIL / TAG lines are
not compared.  Lines after 'checks N, different N' (self-test mutations) are not compared: the values run has none.
usage: compare_check_lines.py CHECK_OUTPUT VALUES_OUTPUT       (names inside records/)
exit 0 same, 1 different.
"""
import pathlib
import re
import sys

R = pathlib.Path(__file__).resolve().parent.parent / 'records'
KEEP = re.compile(r'^(PASS |DIFFERENT |NOT IN REHEARSAL |checks \d+, different \d+$)')


def lines(name):
    t = (R / name).read_text(encoding='utf-8').replace('\r', '')
    body = t.split('\n===== output\n', 1)[1]
    out = []
    for x in body.split('\n'):
        if KEEP.match(x):
            out.append(x)
            if x.startswith('checks '):
                break
    return out


if len(sys.argv) != 3:
    sys.exit('usage')
a, b = lines(sys.argv[1]), lines(sys.argv[2])
print('compared lines', len(a), len(b))
same = a == b
if not same:
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else '<absent>'
        y = b[i] if i < len(b) else '<absent>'
        if x != y:
            print('line', i + 1, 'check output', repr(x[:160]), 'values output', repr(y[:160]))
print('summary lines', [x for x in a if x.startswith('checks ')], [x for x in b if x.startswith('checks ')])
print('SAME' if same else 'DIFFERENT')
sys.exit(0 if same else 1)
