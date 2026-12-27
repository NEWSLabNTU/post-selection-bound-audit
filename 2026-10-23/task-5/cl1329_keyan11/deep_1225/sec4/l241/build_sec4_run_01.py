"""Render sec4_run.template_01.sh into sec4_run_01.sh (research 11, 2026-12-25; PC only, new file only).
usage: python -I -B build_sec4_run_01.py <deep_sec4_01 sha256>"""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEC4 = HERE.parent
K11 = SEC4.parent.parent
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
want = sys.argv[1]
prog = (SEC4 / 'deep_sec4_01.py').read_bytes()
assert sha(prog) == want
assert b'\r' not in prog
t = (HERE / 'sec4_run.template_01.sh').read_bytes().decode('utf-8')
assert '\r' not in t
keys = ('__SEC4_SHA__', '__B64_SEC4__')
for k in keys:
    assert t.count(k) == 1, k
t = t.replace('__SEC4_SHA__', want).replace('__B64_SEC4__', base64.b64encode(prog).decode('ascii'))
for k in keys:
    assert k not in t
build241.scan(t)
out = HERE / 'sec4_run_01.sh'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
b = out.read_bytes()
print('RENDERED', out.name, sha(b), len(b))
