"""Reads three text files on D: only (as text, nothing is imported or run)."""
import ast, re
from pathlib import Path
from hashlib import sha256
E = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
T = Path('D:/Codex/2026-10-23/task-5/cl1343_c_drive_20261224/LEFT_MTR-WOMD-241_20261224_ALL.tsv')
tree = ast.parse((E / 'c_drive/delete_c_draft2.py').read_text('utf-8'))
c = {}
for n in tree.body:
    if isinstance(n, ast.Assign) and n.targets[0].id in ('BASE', 'KEPT', 'KEPT_SHA', 'RECEIPT', 'ENTRIES'):
        c[n.targets[0].id] = ast.literal_eval(n.value)
for k in ('BASE', 'KEPT', 'KEPT_SHA', 'RECEIPT'):
    print(k, c[k])
real = [ast.literal_eval(x.strip().rstrip(',')) for x in (E / 'scratch_1224/review_delete/real_list.txt').read_text('utf-8').splitlines() if x.strip()]
print('draft2 rows', len(c['ENTRIES']), 'real_list rows', len(real), 'same', c['ENTRIES'] == real)
rows = [x.split('\t') for x in T.read_text('utf-8').splitlines()]
print('head', rows[0], 'rows', len(rows) - 1)
rows = rows[1:]
big = {r[5]: (int(r[1]), int(r[0]), r[2], r[3], r[4]) for r in rows if int(r[0]) >= 10_000_000}
small = [r for r in rows if int(r[0]) < 10_000_000]
print('big', len(big), 'bytes', sum(v[1] for v in big.values()), 'small', len(small), 'bytes', sum(int(r[0]) for r in small), 'largest small', max(int(r[0]) for r in small))
d = {e[0]: e for e in c['ENTRIES']}
print('in big, not in draft2', sorted(set(big) - set(d)))
print('in draft2, not in big', sorted(set(d) - set(big)))
for p in d:
    if p in big and (d[p][1], d[p][4]) != big[p][:2]:
        print('other count', p, 'draft', d[p][1:], 'tsv', big[p][:2])
print('sum files', sum(e[1] for e in real), 'folders', sum(e[2] for e in real), 'links', sum(e[3] for e in real), 'bytes', sum(e[4] for e in real), 'under 10MB in draft', [e for e in real if e[4] < 10_000_000])
from collections import Counter
print(Counter(v[3] for v in big.values()))
for p, v in big.items():
    if v[3] != '不要了':
        print(v[3], v[2], v[0], p[len(c['BASE']):], v[4])
low = [p.lower() for p in d]
print('not inside base', [p for p in d if not p.lower().startswith(c['BASE'].lower() + '\\')], 'nested', [(a, b) for a in low for b in low if a.startswith(b + '\\')])
smallp = [r[5].lower() for r in small]
print('small rows inside of a listed entry', [a for a in smallp if any(a.startswith(b + '\\') for b in low)])
print('listed entries inside of a small row', [(b, a) for a in smallp for b in low if b.startswith(a + '\\')])
print('manifest', sha256((Path(c['KEPT']) / 'MANIFEST.tsv').read_bytes()).hexdigest() == c['KEPT_SHA'], 'receipt there', Path(c['RECEIPT']).exists())
m = (Path(c['KEPT']) / 'MANIFEST.tsv').read_text('utf-8').splitlines()
print('manifest rows', len(m) - 1, m[:4])
print('kept bytes', sum(int(x.split('\t')[1]) for x in m[1:]))
