"""Compares the list of delete_c_draft6.py (read as text, parsed with ast, never run) with real_list.txt and the TSV. Opens these four files only."""
import ast
import csv
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
T = Path(r'D:\Codex\2026-10-23\task-5')
C = T / r'cl829_mtr_formal_training_entry\exec\cl1330_mt'
src = (C / r'c_drive\delete_c_draft6.py').read_text('utf-8')
copy = (C / r'scratch_1224\review_delete2\delete_copy.py').read_text('utf-8')
real = (C / r'scratch_1224\review_delete2\real_list.txt').read_text('utf-8')
tsv = (T / r'cl1343_c_drive_20261224\LEFT_MTR-WOMD-241_20261224_ALL.tsv').read_text('utf-8-sig')


def const(text):
    r = {}
    for n in ast.parse(text).body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name):
            r[n.targets[0].id] = ast.literal_eval(n.value)
    return r


d, c = const(src), const(copy)
print('draft6 constants', {k: v for k, v in d.items() if k != 'ENTRIES'})
print('copy constants  ', {k: v for k, v in c.items() if k != 'ENTRIES'})


def bare(text):
    """The program without its constants, as a syntax tree."""
    t = ast.parse(text)
    t.body = [n for n in t.body if not (isinstance(n, ast.Assign) and n.targets[0].id in ('BASE', 'RECEIPT', 'ENTRIES'))]
    return ast.dump(t)


print('program of draft6 and of the copy the same but for BASE, RECEIPT, ENTRIES:', bare(src) == bare(copy))
E = d['ENTRIES']
R = ast.literal_eval('[' + real + ']')
print('rows draft6', len(E), 'rows real_list', len(R), 'identical in order and values', E == R)
rows = list(csv.reader(tsv.splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
head, rows = rows[0], rows[1:]
print('tsv head', head, 'rows', len(rows), 'columns', Counter(map(len, rows)))
t = {r[5]: (int(r[0]), int(r[1]), r[2], r[3]) for r in rows}
print('tsv paths unique', len(t) == len(rows))
big = {p: v for p, v in t.items() if v[0] >= 10_000_000}
e = {x[0]: x for x in E}
print('tsv rows >= 10,000,000 bytes', len(big))
print('in the list, not in the tsv at all', [p for p in e if p not in t])
print('in the list, tsv below 10 MB', [p for p in e if p in t and p not in big])
print('tsv >= 10 MB, not in the list', [(p, *v) for p, v in big.items() if p not in e])
print('bytes or files differ', [(p, e[p][1:], t[p]) for p in e if p in t and (e[p][4], e[p][1]) != t[p][:2]])
print('sums: files', sum(x[1] for x in E), 'folders below', sum(x[2] for x in E), 'with the entries', sum(x[2] for x in E) + len(E), 'links', sum(x[3] for x in E), 'bytes', sum(x[4] for x in E))
print('largest below the line', sorted((v[0], p) for p, v in t.items() if v[0] < 10_000_000)[-3:])
print('smallest in the list', sorted((x[4], x[0]) for x in E)[:2])
print('mark column, in the list', Counter(t[p][3] for p in e if p in t))
print('mark column, all', Counter(v[3] for v in t.values()))
print('in the list with another mark than 不要了:')
for p in e:
    if p in t and t[p][3] != '不要了':
        r = next(r for r in rows if r[5] == p)
        print('   ', r)
low = [x[0].lower() for x in E]
print('entries inside entries', [(a, b) for a in low for b in low if a != b and a.startswith(b + '\\')])
print('all inside BASE', all(x.startswith(d['BASE'].lower() + '\\') for x in low), 'twice', len(low) - len(set(low)), 'not ascii', [x for x in low if not x.isascii()])
print('tsv rows not listed that lie inside an entry', [p for p in t if p not in e and any(p.lower().startswith(b + '\\') for b in low)])
print('tsv rows not listed that contain an entry', [(p, *t[p]) for p in t if p not in e and any(b.startswith(p.lower() + '\\') for b in low)])
print('tsv rows outside BASE', [p for p in t if not p.lower().startswith(d['BASE'].lower() + '\\')][:5])
s = [v for p, v in t.items() if p not in e]
print('tsv rows not listed', len(s), 'files', sum(v[1] for v in s), 'bytes', sum(v[0] for v in s))
print('rows newest', sorted(((t[p][2], p) for p in e if p in t))[-6:])
