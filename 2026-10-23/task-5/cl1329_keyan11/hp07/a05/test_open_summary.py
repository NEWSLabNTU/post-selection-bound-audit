# -*- coding: utf-8 -*-
"""PC, research 11. Synthetic cases for open_summary_body.py. Invented numbers only; no server, no real summary.
usage: python -I -B test_open_summary.py <folder of the script> <new scratch folder>"""
import copy, json, subprocess, sys
from pathlib import Path

HERE, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir()
SEEDS = (20261006, 20261007, 20261008)
proc = {k: 1 for k in ('host', 'boot', 'birth', 'pid', 'uid', 'seed', 'grant', 'channel', 'executable', 'runtime', 'loaded_tree', 'private_domain')}
child = dict(process=proc, exit=0, raw_wait=0, stream='a', summary='b', weight='c', environment='d')
n = 0


def table(base):
    return [[s, b, k, base + i, 7] for i, (s, b, k) in enumerate((s, b, k) for s in (*SEEDS, 'mean') for b in ('N6', 'S') for k in (2, 3, 5))]


good = dict(run='HP07-a05', grant='g', utc=1, children={s: child for s in SEEDS},
            bounds_mm=[[x, y, table(100 * i)] for i, (x, y) in enumerate((('H', 'U'), ('H', 'O'), ('H', 'Fo'), ('Fo', 'Fu'), ('Fu', 'U'), ('O', 'U')))])
fails = []


def case(name, doc, what, rc, must, mustnot=()):
    global n
    n += 1
    p, m = OUT / ('%02d.json' % n), OUT / ('%02d_mark' % n)
    p.write_bytes((json.dumps(doc, separators=(',', ':')) + '\n').encode())
    before = p.read_bytes()
    r = subprocess.run([sys.executable, '-I', '-B', str(HERE / 'open_summary_body.py'), str(p), str(m), what], capture_output=True, text=True)
    ok = r.returncode == rc and all(x in r.stdout for x in must) and not any(x in r.stdout for x in mustnot) and p.read_bytes() == before
    print('PASS' if ok else 'FAIL', name, 'rc', r.returncode)
    if not ok:
        fails.append(name)
        print(r.stdout[-600:], r.stderr[-600:])
    return p, m, r


p, m, r = case('one comparison, 24 values', good, 'H-U', 0, ['SUMMARY_OPENED_OK', 'BOUND H-U mean S 5 ', 'UNCHANGED True'], ['BOUND H-O', 'BOUND O-U'])
if r.stdout.count('BOUND ') != 24: fails.append('count 24')
r2 = subprocess.run([sys.executable, '-I', '-B', str(HERE / 'open_summary_body.py'), str(p), str(m), 'H-U'], capture_output=True, text=True)
ok = r2.returncode != 0 and 'ACCESS' not in r2.stdout
print('PASS' if ok else 'FAIL', 'second start refuses before opening')
if not ok: fails.append('second start')
_, _, r = case('all six, 144 values', good, 'ALL', 0, ['SUMMARY_OPENED_OK'])
if r.stdout.count('BOUND ') != 144: fails.append('count 144')
if 'BOUND H-O 20261006 N6 2 %.12g 100 7' % (100 / 7) not in r.stdout: fails.append('value')
d = copy.deepcopy(good)
for x in d['bounds_mm']:
    if 'O' in x[:2]: x[2] = None
case('both O tables empty', d, 'ALL', 0, ['BOUND H-O NONE', 'BOUND O-U NONE', 'SUMMARY_OPENED_OK'])
d = copy.deepcopy(good); d['bounds_mm'][0][2] = None
case('empty table without O', d, 'ALL', 3, ['STOP_FIELDS'], ['BOUND '])
d = copy.deepcopy(good); d['windows'] = ['w']
case('extra top field', d, 'ALL', 3, ['STOP_FIELDS', 'windows'], ['BOUND '])
d = copy.deepcopy(good); d['children'][20261006] = dict(child, rows=[1])
case('extra child field', d, 'ALL', 3, ['STOP_FIELDS', 'rows'], ['BOUND '])
d = copy.deepcopy(good); d['bounds_mm'][1][2][3].append('w')
case('extra entry in a table row', d, 'H-U', 3, ['STOP_FIELDS'], ['BOUND '])
d = copy.deepcopy(good); d['bounds_mm'][1][2][3][0] = 'windowid'
case('unknown cell name', d, 'H-U', 3, ['STOP_FIELDS'], ['BOUND '])
d = copy.deepcopy(good); d['run'] = 'HP07-a04'
case('another run', d, 'ALL', 3, ['STOP_FIELDS'], ['BOUND '])
print('TEST_RESULT', 'PASS' if not fails else 'FAIL', fails)
