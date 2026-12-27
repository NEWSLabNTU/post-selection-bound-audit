"""Reviewer's own comparison of the CL1017-36 waiter with the CL1068 candidate (read-only).
usage: python -B diff_candidate.py OLD NEW
Prints sha256 of both, the unified diff of the two files line by line, the count of changed line groups,
and whether every byte outside the handoff loop (from 'while time.monotonic()<end:' to 'jobs=cfg["seeds"]') is equal.
"""
import difflib
import hashlib
import sys

old, new = sys.argv[1], sys.argv[2]
a, b = open(old, 'rb').read(), open(new, 'rb').read()
print('OLD_SHA256', hashlib.sha256(a).hexdigest(), len(a))
print('NEW_SHA256', hashlib.sha256(b).hexdigest(), len(b))
al, bl = a.decode('utf-8').splitlines(), b.decode('utf-8').splitlines()
print('LINES', len(al), len(bl))
sm = difflib.SequenceMatcher(None, al, bl, autojunk=False)
groups = [op for op in sm.get_opcodes() if op[0] != 'equal']
print('CHANGED_GROUPS', len(groups))
for tag, i1, i2, j1, j2 in groups:
    print('GROUP', tag, 'old lines %d-%d' % (i1 + 1, i2), 'new lines %d-%d' % (j1 + 1, j2))
    for k in range(i1, i2):
        print('  - %d: %s' % (k + 1, al[k]))
    for k in range(j1, j2):
        print('  + %d: %s' % (k + 1, bl[k]))
left, right = b'    while time.monotonic()<end:', b'    jobs=cfg["seeds"]'


def outside(x):
    print('MARKER_COUNTS', x.count(left), x.count(right))
    c = x.index(left)
    e = x.index(right, c)
    return x[:c], x[e:]


pa, pb = outside(a), outside(b)
print('PREFIX_EQUAL', pa[0] == pb[0], len(pa[0]), len(pb[0]))
print('SUFFIX_EQUAL', pa[1] == pb[1], len(pa[1]), len(pb[1]))
print('CRLF_OLD', a.count(b'\r\n'), 'CRLF_NEW', b.count(b'\r\n'))
