import ast
from pathlib import Path
T = Path(r'D:\Codex\2026-10-23\task-5')
C = T / r'cl829_mtr_formal_training_entry\exec\cl1330_mt'
E = {}
for n in ast.parse((C / r'c_drive\delete_c_draft6.py').read_text('utf-8')).body:
    if isinstance(n, ast.Assign):
        E[n.targets[0].id] = ast.literal_eval(n.value)
E = E['ENTRIES']
rd = lambda p: [x.split('\t') for x in p.read_text('utf-8-sig').splitlines()]
old = {r[5]: r for r in rd(T / r'cl1343_c_drive_20261224\LEFT_MTR-WOMD-241_20261224_ALL.tsv')[1:]}
new = rd(C / r'scratch_1224\left_try\LEFT_MTR-WOMD-241_20261224_r2_DELETE.tsv')
print('r2_DELETE head', new[0])
print('r2_DELETE rows', len(new) - 1, '| the same rows as draft6, all five values', {(r[5], int(r[1]), int(r[2]), int(r[3]), int(r[0])) for r in new[1:]} == set(E))
m = [x for x in E if old[x[0]][3] != '不要了']
for x in m:
    print('mark in the first list', old[x[0]][:4], '| in draft6', x[1:], '| in r2_DELETE', [r[:5] for r in new if r[5] == x[0]])
print('sum of the three', sum(x[4] for x in m), 'bytes', sum(x[1] for x in m), 'files')
md = (C / r'scratch_1224\left_try\LEFT_MTR-WOMD-241_20261224_r2.md').read_text('utf-8')
print([x for x in md.splitlines() if '4.4 GB' in x or '取代' in x])
