"""After gate refusal 01 (a bar inside two claim patterns): C10 and C11 become two line claims each (C14, C15 added); time line reset."""
import re
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'STEP1_CL1153_NAS_PATHS_AND_SPACE_20261214.md'; s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
R = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger06_01.txt'
new = {'C10': (18, 'HASH_START 2026-12-13T21:59:28'), 'C11': (21, 'SCAN_START 2026-12-13T22:00:15'), 'C14': (20, 'HASH_END 2026-12-13T22:00:15'), 'C15': (37, 'SCAN_END 2026-12-13T22:01:04')}
L = []
for x in s.split('\n'):
    if x.startswith(('C10 |', 'C11 |')):
        k = x[:3]; x = f'{k} | line | {R} | {new[k][0]} | contains "{new[k][1]}"'
    L.append(x)
    if x.startswith('C13 |'):
        L += [f'{k} | line | {R} | {new[k][0]} | contains "{new[k][1]}"' for k in ('C14', 'C15')]
s = '\n'.join(L); assert s.count('[C10][C11]') == 1; s = s.replace('[C10][C11]', '[C10][C14][C11][C15]')
s, n = re.subn(r'^时间：[^。]+。', '时间：{{NOW}}。', s, flags=re.M); assert n == 1
p.write_bytes(s.encode('utf-8')); print('ok')
