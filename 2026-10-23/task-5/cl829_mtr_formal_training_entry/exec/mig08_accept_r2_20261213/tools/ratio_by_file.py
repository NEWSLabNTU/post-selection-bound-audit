"""08 / 06 seconds per batch for each training file, from the 50-batch table of one saved read_disk08 record (only 50-batch blocks that lie fully inside a file).
usage: python -B ratio_by_file.py RECORD"""
import re
import sys

S = [0, 246, 829, 1410, 1939, 2475, 3125, 3720, 4245, 4799]
rows = [(int(a), int(b), float(x), float(y)) for a, b, x, y in
        re.findall(r'^batches +(\d+)- *(\d+): 08 ([\d.]+) s/batch, 06 ([\d.]+)$', open(sys.argv[1], encoding='utf-8').read(), re.M)]
for i in range(len(S) - 1):
    r = [q for q in rows if q[0] >= S[i] and q[1] <= S[i + 1]]
    if r:
        x, y = sum(q[2] for q in r) / len(r), sum(q[3] for q in r) / len(r)
        print('file %2d batches %4d-%4d blocks %2d: 08 %.3f 06 %.3f ratio %.2f%s' % (i + 1, S[i], S[i + 1], len(r), x, y, x / y, '' if rows[-1][1] >= S[i + 1] - 50 else ' (not finished)'))
