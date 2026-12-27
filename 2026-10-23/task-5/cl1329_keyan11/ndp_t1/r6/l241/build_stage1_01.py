"""Render stage1.template.sh into stage1_01.sh (research 11, 2026-12-25; PC only, new file only).
usage: python -I -B build_stage1_01.py <t1_rejoin3 sha256> <t1_iso sha256> <t1_tietest sha256> <order sha256>
Embeds host241/t1_rejoin3.py, t1_iso.py and t1_tietest.py (base64) after checking each against the digest given,
checks the order file ORDER_OWNER_T1_REJOIN_20261225.md, and scans the rendered text with ssh_log.py's refusal
patterns (build241.scan).  Prints the rendered file's digest and size."""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R6 = HERE.parent
K11 = R6.parents[1]
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
rej_sha, iso_sha, tie_sha, order_sha = sys.argv[1:5]
progs = {}
for name, want in (('t1_rejoin3.py', rej_sha), ('t1_iso.py', iso_sha), ('t1_tietest.py', tie_sha)):
    b = (R6 / 'host241' / name).read_bytes()
    assert sha(b) == want, name
    assert b'\r' not in b, name
    progs[name] = b
assert sha((K11 / 'ORDER_OWNER_T1_REJOIN_20261225.md').read_bytes()) == order_sha
t = (HERE / 'stage1.template.sh').read_bytes().decode('utf-8')
assert '\r' not in t
keys = ('__REJ_SHA__', '__ISO_SHA__', '__TIE_SHA__', '__ORDER_SHA__', '__B64_REJ__', '__B64_ISO__', '__B64_TIE__')
for k in keys:
    assert t.count(k) == 1, k
t = (t.replace('__REJ_SHA__', rej_sha).replace('__ISO_SHA__', iso_sha).replace('__TIE_SHA__', tie_sha)
     .replace('__ORDER_SHA__', order_sha)
     .replace('__B64_REJ__', base64.b64encode(progs['t1_rejoin3.py']).decode('ascii'))
     .replace('__B64_ISO__', base64.b64encode(progs['t1_iso.py']).decode('ascii'))
     .replace('__B64_TIE__', base64.b64encode(progs['t1_tietest.py']).decode('ascii')))
for k in keys:
    assert k not in t
build241.scan(t)
out = HERE / 'stage1_01.sh'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
b = out.read_bytes()
print('RENDERED', out.name, sha(b), len(b))
