"""PC tests of inv_01.py and inv_check_01.py (research 11, 2026-12-25).
Synthetic files of every kind carry planted values (a float 123.456789, an int 987654321, a string SECRETSTR, a key
KEYLEAK inside a 50-key dict).  Cases: V1 the run succeeds, the checker passes, and none of the planted values appear;
V2 array placeholders report dtype and shape, tuple positions kept apart; V3 a missing file prints ERR and the rest still runs; V4 a line with a
float value added is refused by the checker; V5 a decimal-looking quoted name is refused.
usage: python -I -B test_inv_01.py <python.exe> <scratch dir>"""
import json
import os
import shutil
import struct
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inv_check_01 as K

PY, SCR = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(SCR, 'inv_root')
if os.path.exists(root):
    shutil.rmtree(root)
os.makedirs(os.path.join(root, 'restricted', '20261006'))
d = os.path.join(root, 'restricted', '20261006')
row = {'id': 'SECRETSTR', 'fold': 3, 'actions': ['S0', 'D1', 'R1-2'], 'action_ade': [123.456789, 1.5, 2.5],
       'F0-29': {'C_eval': 987654321, 'N6_threshold': '-inf', 'other_totals': {'C|F0': 0.25}}}
with open(os.path.join(d, 'actions.jsonl'), 'w') as f:
    for k in range(4):
        r = dict(row)
        r['actions'] = row['actions'][:k + 1]
        f.write(json.dumps(r) + '\n')
big = {'KEYLEAK%02d' % i: 123.456789 for i in range(50)}
with open(os.path.join(d, 'seed.json'), 'w') as f:
    json.dump({'seed': 20261006, 'big': big, 'controls': {'K7': {'n': 987654321}}}, f)
np.savez_compressed(os.path.join(d, 'components.npz'), a=np.full((7, 3), 123.456789), b=np.arange(5))
with open(os.path.join(root, 'RESULTS.csv'), 'w', newline='') as f:
    f.write('model,quantity,point\nAutoBot,W4,123.456789\nAutoBot,W2,987654321\n')


def enc(x, blocks):
    if isinstance(x, np.ndarray):
        blocks.append(x.tobytes())
        return ['a', x.dtype.str, list(x.shape)]
    if isinstance(x, dict):
        return ['map', [[enc(k, blocks), enc(v, blocks)] for k, v in x.items()]]
    if isinstance(x, (list, tuple)):
        return ['t' if isinstance(x, tuple) else 'l', [enc(y, blocks) for y in x]]
    return x


blocks = []
head = json.dumps(enc((20261006, 'SECRETSTR', {'gate': {'pass': True}, 'W1': 123.456789},
                       [(['a'], ['b'], np.full(4, 123.456789), np.zeros(4, np.uint8)),
                        ([], [], np.full(2, 1.5), np.zeros(2, np.uint8))],
                       np.full((5858, 18), 123.456789)), blocks)).encode()
with open(os.path.join(root, 'REDUCED.bin'), 'wb') as f:
    f.write(struct.pack('>Q', len(head)) + head + b''.join(blocks))
args = ['NDP_d', 'dir', d, 'NDP_a06', 'jsonl', os.path.join(d, 'actions.jsonl'),
        'NDP_s06', 'json', os.path.join(d, 'seed.json'), 'NDP_c06', 'npz', os.path.join(d, 'components.npz'),
        'AB_res', 'csv', os.path.join(root, 'RESULTS.csv'), 'WF_r06', 'reduced', os.path.join(root, 'REDUCED.bin'),
        'XX_miss', 'json', os.path.join(root, 'nope.json')]
r = subprocess.run([PY, '-I', '-B', os.path.join(HERE, 'inv_01.py')] + args, capture_output=True, text=True)
out = r.stdout
open(os.path.join(SCR, 'inv_synth_out.txt'), 'w', encoding='utf-8').write(out + r.stderr)
res = []


def case(name, ok, detail=''):
    res.append(ok)
    print('%s %s %s' % (name, 'PASS' if ok else 'FAIL', detail[:300].replace('\n', ' / ')))


leaks = [s for s in ('123.456789', '987654321', 'SECRETSTR', 'KEYLEAK', '1.5', '0.25') if s in out]
chk = K.check(out)
case('V1 no leak, check passes', r.returncode == 0 and not leaks and chk is None, 'leaks=%s chk=%s rc=%d %s' % (
    leaks, chk, r.returncode, r.stderr[-200:]))
arr = [l for l in out.splitlines() if l.startswith(('ARR ', 'ARRAY '))]
ok2 = (any(l.startswith('ARR WF_r06 $[4] count=1 dtype=<f8 ndim=2 dim0_min=5858') and 'dim1_min=18' in l
           for l in arr) and
       any('"a" dtype=<f8 shape=7x3' in l for l in arr) and
       'ARR WF_r06 $[3][][2] count=2 dtype=<f8 ndim=1 dim0_min=2 dim0_med=2 dim0_max=4' in arr and
       any(l.startswith('ARR WF_r06 $[3][][3] count=2 dtype=|u1') for l in arr))
case('V2 arrays shown by dtype and shape', ok2, ' | '.join(arr))
case('V3 missing file -> ERR, rest runs', 'ERR XX_miss FileNotFoundError errno=2' in out and out.rstrip().endswith('END'),
     out[-200:])
bad = out.replace('ROWS NDP_a06 4', 'ROWS NDP_a06 4 0.5')
case('V4 float value refused', (K.check(bad) or (0, ''))[1].startswith('decimal'), str(K.check(bad)))
bad = out.replace('"F0-29"', '"0.1"', 1)
case('V5 decimal-looking name refused', (K.check(bad) or (0, ''))[1] == 'decimal-looking name', str(K.check(bad)))
print('TESTS %d/%d PASS' % (sum(res), len(res)))
sys.exit(0 if all(res) else 1)
