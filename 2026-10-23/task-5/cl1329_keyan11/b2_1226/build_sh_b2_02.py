"""Render a batch-2 template that embeds two programs into a 241 script (research 11, 2026-12-26; PC only, new file
only).  Same steps as build_sh_b2_01.py, with placeholders __B64_1__/__SHA_1__ and __B64_2__/__SHA_2__.
usage: python -I -B build_sh_b2_02.py <template> <program 1> <sha256 1> <program 2> <sha256 2> <out name>"""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
K11 = HERE.parent
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
tpl, p1, w1, p2, w2, out_name = sys.argv[1:7]
t = (HERE / tpl).read_bytes().decode('utf-8')
assert '\r' not in t
for i, (pn, want) in enumerate(((p1, w1), (p2, w2)), 1):
    prog = (HERE / pn).read_bytes()
    assert sha(prog) == want and b'\r' not in prog, 'program %d digest or CR' % i
    assert t.count('__B64_%d__' % i) == 1 and t.count('__SHA_%d__' % i) >= 1
    t = t.replace('__SHA_%d__' % i, want).replace('__B64_%d__' % i, base64.b64encode(prog).decode('ascii'))
assert '__SHA_' not in t and '__B64_' not in t
build241.scan(t)
out = HERE / out_name
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
b = out.read_bytes()
print('RENDERED', out.name, sha(b), len(b))
