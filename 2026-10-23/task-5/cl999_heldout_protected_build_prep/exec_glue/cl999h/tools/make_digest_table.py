"""CL999H: turn the #6759 console record into a tab-separated digest and scan-count table (one row per scanned file).

usage: python -I -B make_digest_table.py RECORD_STDOUT OUT_TSV
Reads only the record; the 241 files themselves are not touched. Refuses unless the record has exactly 27 SCAN rows,
27 digests (2 MANIFEST + 25 FILE) and every SCAN row has a digest row. OUT_TSV must not exist. Prints the row count
and the output digest.
"""
import hashlib
import re
import sys

src, out = sys.argv[1:3]
lines = open(src, encoding='utf-8', newline='').read().splitlines()
dig, scan, order = {}, {}, []
SCAN = re.compile(r'^SCAN (\S+) ts16=(\d+) rec=(\d+) day=(\d+) veh=(\d+) wkey=(\d+) frac16=(\d+) int13=(\d+) '
                  r'ts16hex=(\d+) deciding_total (\d+) (ZERO|HIT)$')
for l in lines:
    m = re.match(r'^MANIFEST (\S+) bytes (\d+) sha256 ([0-9a-f]{64})$', l)
    if m:
        dig[m.group(1)] = (m.group(2), m.group(3), 'manifest')
    m = re.match(r'^FILE (\S+) bytes (\d+) sha256 ([0-9a-f]{64}) (MATCH|MISMATCH)$', l)
    if m:
        dig[m.group(1)] = m.groups()[1:]
    m = SCAN.match(l)
    if m:
        scan[m.group(1)] = m.groups()[1:]
        order.append(m.group(1))
if len(scan) != 27 or len(dig) != 27 or set(scan) != set(dig):
    print('STOP: record rows differ (scan %d, digests %d)' % (len(scan), len(dig)))
    sys.exit(2)
cols = ('file', 'bytes', 'sha256', 'against_manifest', 'ts16', 'rec', 'day', 'veh', 'wkey', 'deciding_total',
        'verdict', 'frac16', 'int13', 'ts16hex')
rows = ['\t'.join(cols)]
for rel in order:
    b, sha, mt = dig[rel]
    s = scan[rel]
    rows.append('\t'.join((rel, b, sha, mt, s[0], s[1], s[2], s[3], s[4], s[8], s[9], s[5], s[6], s[7])))
data = ('\n'.join(rows) + '\n').encode('utf-8')
with open(out, 'xb') as f:
    f.write(data)
print('rows %d (plus header); %s sha256 %s' % (len(rows) - 1, out, hashlib.sha256(data).hexdigest()))
