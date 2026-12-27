"""Render stage1b.template.sh into stage1b_01.sh (research 11, 2026-12-25; PC only, new file only).
usage: python -I -B build_stage1b_01.py <ndpx3 sha256> <ndpx4 sha256>"""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R6 = HERE.parent
K11 = R6.parents[1]
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
x3_sha, x4_sha = sys.argv[1:3]
x3 = (R6 / 'export' / 'ndpx3.py').read_bytes()
x4 = (R6 / 'export' / 'ndpx4.py').read_bytes()
assert sha(x3) == x3_sha and sha(x4) == x4_sha and b'\r' not in x3 + x4
t = (HERE / 'stage1b.template.sh').read_bytes().decode('utf-8')
assert '\r' not in t
keys = ('__X3_SHA__', '__X4_SHA__', '__B64_X3__', '__B64_X4__')
for k in keys:
    assert t.count(k) == 1, k
t = (t.replace('__X3_SHA__', x3_sha).replace('__X4_SHA__', x4_sha)
     .replace('__B64_X3__', base64.b64encode(x3).decode('ascii'))
     .replace('__B64_X4__', base64.b64encode(x4).decode('ascii')))
build241.scan(t)
out = HERE / 'stage1b_01.sh'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
print('RENDERED', out.name, sha(out.read_bytes()), len(out.read_bytes()))
