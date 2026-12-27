"""Render a batch-2 template into a 241 script (research 11, 2026-12-26; PC only, new file only).  Same steps as
deep_1225/sec2/build_sh_01.py, for templates and programs in this folder.
usage: python -I -B build_sh_b2_01.py <template> <program> <program sha256> <out name>"""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
K11 = HERE.parent
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
tpl, prog_name, want, out_name = sys.argv[1:5]
prog = (HERE / prog_name).read_bytes()
assert sha(prog) == want and b'\r' not in prog, 'program digest or CR'
t = (HERE / tpl).read_bytes().decode('utf-8')
assert '\r' not in t
assert t.count('__B64__') == 1 and t.count('__SHA__') >= 1
t = t.replace('__SHA__', want).replace('__B64__', base64.b64encode(prog).decode('ascii'))
assert '__SHA__' not in t and '__B64__' not in t
build241.scan(t)
out = HERE / out_name
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
b = out.read_bytes()
print('RENDERED', out.name, sha(b), len(b))
