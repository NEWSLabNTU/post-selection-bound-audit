"""A1: the main table as delivered equals journal/primary value by value (research 11, 2026-12-25).

Reads the record copy (its SHA-256 must equal the pinned digest) and a Markdown file; takes the rows between
<!-- PRIMARY_TABLE_BEGIN --> and <!-- PRIMARY_TABLE_END -->, drops the last (claim tag) column, and compares every
cell with the cells built from the record (prow_unpack_01.cells: group, row, point, band low, band high, undefined,
grade, status, delta; floats as repr, None as an em dash).  Counts the cells compared and the cells that differ; also
counts missing or extra rows.  --inject changes the last digit of the first table row's point cell before the
comparison: exactly one difference must then be reported.
usage: python -I -B prow_compare_01.py <record copy> <record sha256> <markdown> [--inject]"""
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prow_unpack_01 as U


def table_rows(md):
    text = md.split(U.BEGIN, 1)
    if len(text) != 2 or U.END not in text[1]:
        return None
    body = text[1].split(U.END, 1)[0]
    rows = []
    for line in body.splitlines():
        if not line.startswith('| ') or line.startswith('| 组 ') or line.startswith('|---'):
            continue
        parts = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(parts[:-1])
    return rows


def compare(rec, rows):
    want = [U.cells(r) for r in rec['body']['rows']]
    n = diffs = 0
    for i in range(max(len(want), len(rows))):
        if i >= len(want) or i >= len(rows):
            diffs += 1
            continue
        a, b = want[i], rows[i]
        if len(a) != len(b):
            diffs += 1
            continue
        for x, y in zip(a, b):
            n += 1
            diffs += x != y
    return n, diffs


def main(argv):
    path, pin, md = argv[0], argv[1], argv[2]
    inject = argv[3:] == ['--inject']
    raw = open(path, 'rb').read()
    if hashlib.sha256(raw).hexdigest() != pin:
        print('COMPARE REFUSED record digest')
        return 2
    rec = json.loads(raw.decode('utf-8'))
    rows = table_rows(open(md, encoding='utf-8').read())
    if rows is None:
        print('COMPARE REFUSED no table markers')
        return 2
    if inject:
        c = rows[0][2]
        d = c[-1]
        rows[0][2] = c[:-1] + str((int(d) + 1) % 10)
    n, diffs = compare(rec, rows)
    print('COMPARE rows_record %d rows_table %d cells %d diffs %d%s' % (len(rec['body']['rows']), len(rows), n,
                                                                       diffs, ' (injected)' if inject else ''))
    return 0 if diffs == (1 if inject else 0) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
