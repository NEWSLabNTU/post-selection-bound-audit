"""Compare a line range of one document with a line range of another, line by line, byte for byte after UTF-8 decoding.
usage: python -I -B -X utf8 compare_freeze_section.py DOC_A FIRST_A LAST_A DOC_B FIRST_B LAST_B
Writes nothing; reads both documents. Prints the SHA-256 of each range, then EQUAL <n> lines, or DIFF and every differing line pair."""
import hashlib, sys


def take(path, first, last):
    rows = open(path, encoding='utf-8').read().split('\n')
    return rows[first - 1:last]


a = take(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
b = take(sys.argv[4], int(sys.argv[5]), int(sys.argv[6]))
for name, rows in (('A', a), ('B', b)):
    print('RANGE_%s_SHA256 %s lines %d' % (name, hashlib.sha256('\n'.join(rows).encode('utf-8')).hexdigest(), len(rows)))
if a == b:
    print('EQUAL %d lines' % len(a))
else:
    print('DIFF')
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else '<none>'
        y = b[i] if i < len(b) else '<none>'
        if x != y:
            print('A%d: %s' % (int(sys.argv[2]) + i, x))
            print('B%d: %s' % (int(sys.argv[5]) + i, y))
