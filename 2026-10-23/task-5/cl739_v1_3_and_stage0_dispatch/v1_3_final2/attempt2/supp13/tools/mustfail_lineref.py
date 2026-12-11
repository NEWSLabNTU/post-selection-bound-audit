"""CL739 supp 13 must-fail cases for check_lineref_table.run (ruling section 1 item 1), applied in memory to copies
of the r3 text (the record file is not touched).  Every table row gets:
  (a) its final2 line number with one digit changed (numbered rows) or (b) its successor line number with one digit
      changed (statement-gone rows);
  (c) its version replaced by another version (r1->r2->...->r5->r1);
  (d) one hex digit of its file digest changed;
plus (e) one row deleted and (f) the unmodified text (must pass).  Each mutation must make the checker fail.
usage: python -I -B mustfail_lineref.py DISPATCH_DIR RECORD_R3 SPEC_TSV"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_lineref_table as C  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
D, rec, spec = sys.argv[1:4]
r3 = open(rec, encoding='utf-8').read().split('\n')
hdr = [i for i, x in enumerate(r3) if x.startswith('| 行 | 引用 | 所指版本 |')][0]
t0 = hdr + 2
rows = []
i = t0
while r3[i].startswith('|'):
    rows.append(i)
    i += 1
bad = 0


def bump(d):
    return str((int(d) + 1) % 10)


def expect(name, text, should_fail):
    global bad
    fails, _ = C.run(text, D, spec)
    ok = bool(fails) == should_fail
    bad += not ok
    print('CHECK %s observed=%s expected=%s %s' % (name, 'fail(%d)' % len(fails) if fails else 'pass',
                                                   'fail' if should_fail else 'pass', 'PASS' if ok else 'FAIL'))


expect('baseline', r3, False)
nxt = {'r1': 'r2', 'r2': 'r3', 'r3': 'r4', 'r4': 'r5', 'r5': 'r1'}
counts = {'a': 0, 'b': 0, 'c': 0, 'd': 0}
for k, ri in enumerate(rows):
    cells = C.split_row(r3[ri])
    parts = re.split(r'(?<!\\)\|', r3[ri])          # parts[1..7] = cells with their spaces
    # (a)/(b)
    t = list(r3)
    if cells[5].isdigit():
        p = list(parts)
        p[6] = p[6].replace(cells[5], cells[5][:-1] + bump(cells[5][-1]), 1)
        t[ri] = '|'.join(p)
        expect('a_final2_digit_row%02d_%s' % (k, cells[0]), t, True)
        counts['a'] += 1
    else:
        m = re.match(r'对应语句在第 (\d+) 行', cells[6])
        p = list(parts)
        p[7] = p[7].replace('第 %s 行' % m.group(1), '第 %s%s 行' % (m.group(1)[:-1], bump(m.group(1)[-1])), 1)
        t[ri] = '|'.join(p)
        expect('b_successor_digit_row%02d_%s' % (k, cells[0]), t, True)
        counts['b'] += 1
    # (c)
    t = list(r3)
    p = list(parts)
    p[3] = p[3].replace(cells[2], nxt[cells[2]], 1)
    t[ri] = '|'.join(p)
    expect('c_version_row%02d_%s_%s_to_%s' % (k, cells[0], cells[2], nxt[cells[2]]), t, True)
    counts['c'] += 1
    # (d)
    t = list(r3)
    fn, h8 = cells[3].split(' ')
    p = list(parts)
    h8b = h8[:-1] + ('0' if h8[-1] != '0' else '1')
    p[4] = p[4].replace(h8, h8b, 1)
    t[ri] = '|'.join(p)
    expect('d_digest_row%02d_%s' % (k, cells[0]), t, True)
    counts['d'] += 1
t = list(r3)
del t[rows[0]]
expect('e_row_deleted', t, True)
print('mutations: a=%(a)d b=%(b)d c=%(c)d d=%(d)d e=1, plus baseline' % counts)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
