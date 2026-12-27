"""Render stage3b.template.sh into stage3b_01.sh (research 11, 2026-12-25; PC only, new file only).
usage: python -I -B build_stage3b_01.py <ndpxp2 sha256>"""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R6 = HERE.parent
K11 = R6.parents[1]
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
xp = sys.argv[1]
b = (R6 / 'export' / 'ndpxp2.py').read_bytes()
assert sha(b) == xp and b'\r' not in b
for name, want in (('ndpx3.py', '0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f'),
                   ('ndpx4.py', '9fa2ec64467ad63596ce783cfc0a58ccdd1304f82d037b82eac4c66f8b919ec3')):
    assert sha((R6 / 'export' / name).read_bytes()) == want, name
t = (HERE / 'stage3b.template.sh').read_bytes().decode('utf-8')
assert '\r' not in t
for k, v in (('__XP_SHA__', xp), ('__B64_XP__', base64.b64encode(b).decode('ascii'))):
    assert t.count(k) == 1, k
    t = t.replace(k, v)
build241.scan(t)
out = HERE / 'stage3b_01.sh'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
print('RENDERED', out.name, sha(out.read_bytes()), len(out.read_bytes()))
