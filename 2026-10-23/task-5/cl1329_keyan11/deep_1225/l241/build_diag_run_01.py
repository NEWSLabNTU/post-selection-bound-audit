"""Render diag_run.template.sh into diag_run_01.sh (research 11, 2026-12-25; PC only, new file only).
usage: python -I -B build_deep_run_01.py <deep_diag_01.py sha256>"""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEEP = HERE.parent
K11 = DEEP.parent
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
want = sys.argv[1]
prog = (DEEP / 'deep_diag_01.py').read_bytes()
assert sha(prog) == want and b'\r' not in prog
t = (HERE / 'diag_run.template.sh').read_bytes().decode('utf-8')
assert '\r' not in t
for k in ('__SHA__', '__B64__'):
    assert t.count(k) == 1, k
t = t.replace('__SHA__', want).replace('__B64__', base64.b64encode(prog).decode('ascii'))
assert '__SHA__' not in t and '__B64__' not in t
build241.scan(t)
out = HERE / 'diag_run_01.sh'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
b = out.read_bytes()
print('RENDERED', out.name, sha(b), len(b))
