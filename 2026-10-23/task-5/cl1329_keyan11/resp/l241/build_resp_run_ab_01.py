"""Render resp_run_ab.template.sh into resp_run_ab_01.sh (research 11, 2026-12-25; PC only, new file only).
usage: python -I -B build_resp_run_ab_01.py <response_core sha256> <resp_run sha256>"""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESP = HERE.parent
K11 = RESP.parent
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
core_sha, run_sha = sys.argv[1:3]
core = (RESP / 'response_core.py').read_bytes()
run = (RESP / 'resp_run.py').read_bytes()
assert sha(core) == core_sha and sha(run) == run_sha
assert b'\r' not in core and b'\r' not in run
t = (HERE / 'resp_run_ab.template.sh').read_bytes().decode('utf-8')
assert '\r' not in t
keys = ('__CORE_SHA__', '__RUN_SHA__', '__B64_CORE__', '__B64_RUN__')
for k in keys:
    assert t.count(k) == 1, k
t = (t.replace('__CORE_SHA__', core_sha).replace('__RUN_SHA__', run_sha)
     .replace('__B64_CORE__', base64.b64encode(core).decode('ascii'))
     .replace('__B64_RUN__', base64.b64encode(run).decode('ascii')))
for k in keys:
    assert k not in t
build241.scan(t)
out = HERE / 'resp_run_ab_01.sh'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
b = out.read_bytes()
print('RENDERED', out.name, sha(b), len(b))
