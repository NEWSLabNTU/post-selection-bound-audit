set -u
# 241, research 11: the one read-only opening of the joint summary of HP07-a05 (owner rulings b02a88d6 and 02, 2026-12-20).
# Sent once. Only closed.json is opened; the marker folder is mine. Whatever happens, it is not sent again.
date -Is
/usr/bin/python3 -IBS - /home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a05/HP07-a05/closed.json /home/thsxw/KEYAN11_HP07_A05_SUMMARY ALL <<'K11EOF'
# -*- coding: utf-8 -*-
"""Research 11. One read-only opening of the joint summary (closed.json) of HP07-a05, after the owner's ruling of 2026-12-20.
Opens that one file once, takes the approved comparisons' bounds and nothing else, prints them with an access line.
A marker made exclusively in a folder of mine comes first, so a second start refuses before any opening.
Any field outside the list written down beforehand: nothing is printed but the names of the differing fields.
usage: python -I -B open_summary_body.py <joint summary> <marker folder> <comparisons, e.g. H-U,H-O or ALL>"""
import hashlib, json, os, stat, sys, time
from fractions import Fraction

TOP = {'run', 'grant', 'children', 'bounds_mm', 'utc'}
CHILD = {'process', 'exit', 'raw_wait', 'stream', 'summary', 'weight', 'environment'}
PROC = {'host', 'boot', 'birth', 'pid', 'uid', 'seed', 'grant', 'channel', 'executable', 'runtime', 'loaded_tree', 'private_domain'}
PAIRS = ['H-U', 'H-O', 'H-Fo', 'Fo-Fu', 'Fu-U', 'O-U']
SEEDS = ['20261006', '20261007', '20261008']
CELLS = {(s, b, k) for s in (*SEEDS, 'mean') for b in ('N6', 'S') for k in (2, 3, 5)}


class Differs(Exception):
    pass


def same(have, want, what):
    if set(have) != set(want) and what == 'table cells':
        raise Differs('table cells differ from the list, number of differing cells %d' % len(set(have) ^ set(want)))
    if set(have) != set(want):
        raise Differs('%s differs from the list: %s' % (what, sorted(map(str, set(have) ^ set(want)))[:20]))


def pick(doc, wanted):
    same(doc, TOP, 'top level')
    same(doc['children'], SEEDS, 'children')
    for s in SEEDS:
        same(doc['children'][s], CHILD, 'children entry')
        same(doc['children'][s]['process'], PROC, 'process')
    same(['%s-%s' % (x[0], x[1]) for x in doc['bounds_mm']], PAIRS, 'comparisons')
    if len(doc['bounds_mm']) != 6 or doc['run'] != 'HP07-a05':
        raise Differs('run or number of comparisons')
    out = []
    for x in doc['bounds_mm']:
        if len(x) != 3:
            raise Differs('comparison entry')
        name, table = '%s-%s' % (x[0], x[1]), x[2]
        if table is None:
            if 'O' not in name.split('-'):
                raise Differs('empty table')
        else:
            if any(len(r) != 5 or type(r[3]) is not int or type(r[4]) is not int or r[3] < 0 or r[4] <= 0 for r in table) or len(table) != 24:
                raise Differs('table entry')
            same([(str(r[0]), r[1], r[2]) for r in table], CELLS, 'table cells')
        if name in wanted:
            out.append((name, table))
    return out


def main():
    path, folder, what = sys.argv[1], sys.argv[2], sys.argv[3]
    wanted = PAIRS if what == 'ALL' else what.split(',')
    assert wanted and set(wanted) <= set(PAIRS)
    s = os.lstat(path)
    assert stat.S_ISREG(s.st_mode) and s.st_size < 1 << 20
    os.mkdir(folder, 0o700)  # refuses a second start
    now = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    with open(os.path.join(folder, 'OPENED.txt'), 'x') as f:
        f.write(now + ' about to open the joint summary once, comparisons ' + ','.join(wanted) + '\n')
    fd = os.open(path, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0))
    with os.fdopen(fd, 'rb') as f:
        raw = f.read()
    print('ACCESS', now, 'file closed.json bytes', len(raw), 'sha256', hashlib.sha256(raw).hexdigest(), 'openings 1')
    try:
        got = pick(json.loads(raw), wanted)
    except Differs as e:
        print('STOP_FIELDS', e, '| nothing taken')
        raise SystemExit(3)
    for name, table in got:
        if table is None:
            print('BOUND', name, 'NONE')
            continue
        for seed, base, k, n, d in table:
            print('BOUND', name, seed, base, k, '%.12g' % float(Fraction(n, d)), n, d)
    t = os.lstat(path)
    print('UNCHANGED', (s.st_size, s.st_mtime_ns, s.st_ino) == (t.st_size, t.st_mtime_ns, t.st_ino))
    print('TAKEN bounds_mm of', ','.join(wanted), '| not taken: run grant utc children | compared only: field names, run name')
    print('SUMMARY_OPENED_OK')


if __name__ == '__main__':
    main()
K11EOF
echo "RC $?"
date -Is
