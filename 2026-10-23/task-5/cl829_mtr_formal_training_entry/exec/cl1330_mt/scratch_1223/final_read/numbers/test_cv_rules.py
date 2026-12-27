"""cv_rules_count41.py on the made-up set of 25 windows, and on a set made here whose classes are known beforehand."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CODE = Path(sys.argv[1]).resolve()
MADE = Path(sys.argv[2]).resolve()                       # a folder with parts.json
OUT = Path(sys.argv[3]).resolve()
H = lambda b: hashlib.sha256(b).hexdigest()


def call(root, a, b, windows, replaceable, a_pin=None):
    p = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(HERE / 'cv_rules_count41.py'), str(CODE), str(a), a_pin or H(a.read_bytes()), str(b), H(b.read_bytes()),
                        str(root), str(windows), str(replaceable)], capture_output=True)
    print('exit', p.returncode)
    print(p.stdout.decode(), p.stderr.decode()[-300:], flush=True)
    return p


parts = json.loads((MADE / 'parts.json').read_bytes())
i = {k: Path(v['path']) for k, v in parts['inputs'].items() if k != 'npz_root'}
chosen = json.loads(i['selection'].read_bytes())['windows']
print('== the made-up set', len(chosen))
call(parts['inputs']['npz_root'], i['input'], i['selection'], len(chosen), sum(s['L_mtr'] > 0 for s in chosen))

print('== known classes')
OUT.mkdir()
(OUT / 'w').mkdir()
rng, full = np.random.default_rng(7), np.ones(21, bool)


def mask(*frames):
    m = np.zeros(21, bool)
    m[list(frames)] = True
    return m


moving = np.cumsum(rng.normal(1, .1, (21, 2)), axis=0).astype(np.float32)
moving -= moving[20]
CASES = [('same', full, moving, 1), ('same', full, moving, 0), ('same', mask(19, 20), moving, 1), ('different', mask(17, 18, 20), moving, 1), ('different', mask(*range(18), 20), moving, 0),
         ('same', mask(3, 4, 20), 0 * moving, 0), ('one', mask(18, 20), moving, 1), ('one', mask(0, 20), moving, 0), ('none', mask(20), moving, 0)]
items, chosen = [], []
for k, (_, m, xy, L) in enumerate(CASES):
    h, seen = np.zeros((32, 21, 39), np.float32), np.zeros((32, 21), bool)
    h[0, :, :2], seen[0] = xy, m
    sid = 'made-up-%d' % k
    name = 'w/' + H(sid.encode())[:24] + '.npz'
    np.savez(OUT / name, s0_obj_trajs=h, s0_obj_trajs_mask=seen)
    pin = H((OUT / name).read_bytes())
    items.append(dict(file=name, sha256=pin, meta=dict(window_id=sid, cand_ids=['x'] * L)))
    chosen.append(dict(window_id=sid, npz_sha256=pin, L_mtr=L))
a, b = OUT / 'INPUT.json', OUT / 'SELECTION.json'
a.write_text(json.dumps(dict(windows=items)))
b.write_text(json.dumps(dict(windows=chosen)))
p = call(OUT, a, b, 9, 4)
said = p.stdout.decode()
want = ['all: windows 9 | same 4 different 2 one 2 none 1 | different by more than 1 mm on average 2 | frame 19 of the ego missing 6',
        'replaceable: windows 4 | same 2 different 1 one 1 none 0 | different by more than 1 mm on average 1 | frame 19 of the ego missing 2', 'windows that disagree 0']
print('known counts', [w in said for w in want], 'no window name', 'made-up-' not in said)
ok = p.returncode == 0 and all(w in said for w in want) and 'made-up-' not in said
print('== must refuse: another digest; another number of windows; one byte of a history changed')
ok &= call(OUT, a, b, 9, 4, a_pin='ab' * 32).returncode != 0
ok &= call(OUT, a, b, 8, 4).returncode != 0
q = OUT / items[3]['file']
d = bytearray(q.read_bytes())
d[len(d) // 2] ^= 1
q.write_bytes(bytes(d))
ok &= call(OUT, a, b, 9, 4).returncode != 0
print('ALL AS EXPECTED' if ok else 'NOT AS EXPECTED')
sys.exit(0 if ok else 1)
