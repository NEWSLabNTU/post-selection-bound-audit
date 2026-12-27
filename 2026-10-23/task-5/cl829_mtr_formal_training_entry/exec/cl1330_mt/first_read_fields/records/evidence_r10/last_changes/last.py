import json, shutil, sys
from pathlib import Path
import numpy as np
import check_records40 as K
from staged_r10 import wire
W = Path(sys.argv[1]); out = W / 'ff10_rev3' / 'copies'; out.mkdir(exist_ok=True)
def put(f, h, v):
    can = v['replaceable'] == 1
    h['counts'] = {k: dict(acted=int((x == 1).sum()), abstained=int((can & (x == 0)).sum()), not_replaceable=int((~can).sum())) for k, x in v.items() if k != 'replaceable'}
    (f / 'F_acted').write_bytes(wire(h) + b''.join(v[k].astype('<f8').tobytes() for k, _ in h['arrays']))
told = lambda q: [x[:60] for x in q[4] if 'said to have acted' in x]
# 1. an act of N1 with a gain of exactly nothing, told as an abstention
B = W / 'ff10_rev3' / 'big300'
q0 = K.verdict(B, B / 'later')
f = out / 'big300 N1'; shutil.copytree(B, f)
h, v = K.record((f / 'F_acted').read_bytes()); t = K.record((f / 'F_statistics').read_bytes())[1]
i = np.flatnonzero((v['N1|F0'] == 1) & (t['N1|F0'] == t['baseline'])); v['N1|F0'] = v['N1|F0'].copy(); v['N1|F0'][i] = 0
put(f, h, v)
q1 = K.verdict(f, f / 'later')
print('zero-gain act of N1 told as an abstention, windows', i, '| reasons the same as before:', q0[1] == q1[1] and q0[3] == q1[3], '| told before', told(q0), 'after', told(q1))
print('reasons of the 300-window folder without alignment:', [x for x in q0[1] if 'alignment' not in x], q0[2], q0[3])
# 2. every abstention of N6-1se told as an act, one at a time
for s in ('s06', 's07', 's08'):
    h, v = K.record((W / 't43' / s / 'F_acted').read_bytes())
    f = out / ('one ' + s); shutil.copytree(W / 't43' / s, f)
    got = []
    for i in np.flatnonzero((v['replaceable'] == 1) & (v['N6-1se'] == 0)):
        x = {k: y.copy() for k, y in v.items()}; x['N6-1se'][i] = 1
        put(f, json.loads(json.dumps(h)), x)
        q = K.verdict(f); got.append((q[0], len(told(q)), v['N6|F0'][i]))
    print(s, 'N6-1se: abstentions', len(got), 'accepted', sum(a == 0 for a, _, _ in got), 'of them told', sum(a == 0 and b == 1 for a, b, _ in got))
# 3. sizes of the correct F_statistics rows
h = K.record((W / 't43' / 's06' / 'F_statistics').read_bytes())[0]
print({k: sorted(h['table'][k]) for k in ('E', 'CV', 'model_minus_CV')}, len(h['table']))
