import sys
from pathlib import Path
B = Path(sys.argv[1]); n = t = 0
for d in ('from_c_1224', 'from_c_1224_b'):
    L = (B / d / 'MANIFEST.tsv').read_text('utf-8').splitlines()
    print(d, len(L), L[0][:160], '|', L[1][:200])
    k = [z.split('\t') for z in L]
    for col in range(len(k[1])):
        if all(q[col].isdigit() for q in k[1:]):
            v = [int(q[col]) for q in k[1:]] + ([int(k[0][col])] if k[0][col].isdigit() else [])
            print('  col', col, 'rows', len(v), 'sum', sum(v))
z = (B / 'c_drive/TRY_delete_c_1224.txt').read_text('utf-8').splitlines()
print('try: ok lines', sum(q.lstrip().lower().startswith('ok') for q in z), 'last', z[-3:])
print((B / 'c_drive/MADE_delete_c_1224.txt').read_text('utf-8')[:700])
print((B / 'first_read_final/records/size4_verify.txt').read_text('utf-8')[:1500])
