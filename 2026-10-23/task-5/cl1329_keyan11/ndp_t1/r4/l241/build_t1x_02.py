"""Render the 241 rehearsal follow-up script run_t1x_02.sh from run_t1x2.template.sh (research 11, 2026-12-23, PC only).
usage: python -I -B build_t1x_01.py
Embeds export/ndpx3.py (0a90b843...) and host241/t1_rejoin2.py (bbdd5774...), each checked by digest, as base64; scans
the rendered text with the refusal patterns of ssh_log.py (ndp_s5_port/l241/build241.scan).  Writes only run_t1x_02.sh
here."""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R4 = HERE.parent
PORT = R4.parents[1] / 'ndp_s5_port' / 'l241'
sys.path.insert(0, str(PORT))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
NDPX = '0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f'
REJ = 'bbdd5774866eca44d0c11cf414b1ca43b8aeab74a4f5b21739c2b9e5ecf45154'
ndpx = (R4 / 'export' / 'ndpx3.py').read_bytes()
rej = (R4 / 'host241' / 't1_rejoin2.py').read_bytes()
assert sha(ndpx) == NDPX and sha(rej) == REJ
tpl = (HERE / 'run_t1x2.template.sh').read_bytes().decode('utf-8')
assert '\r' not in tpl
for k in ('__NDPX_SHA__', '__REJ_SHA__', '__B64_NDPX__', '__B64_REJ__'):
    assert tpl.count(k) == 1, k
text = (tpl.replace('__NDPX_SHA__', NDPX).replace('__REJ_SHA__', REJ)
        .replace('__B64_NDPX__', base64.b64encode(ndpx).decode('ascii'))
        .replace('__B64_REJ__', base64.b64encode(rej).decode('ascii')))
build241.scan(text)
out = HERE / 'run_t1x_02.sh'
with open(out, 'xb') as f:
    f.write(text.encode('utf-8'))
print('RENDERED', out.name, sha(text.encode('utf-8')), len(text))
