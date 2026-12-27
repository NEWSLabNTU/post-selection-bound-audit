"""Render run_acc_t1s8_<NN>.sh from run_acc_t1s8.template.sh for one finished attempt (research 11, 2026-12-24, PC only).
usage: python -I -B build_acc_t1s8.py <attempt e.g. NDPNet-T1-REHEARSAL-r08> <NN>
(r08 version of build_acc_t1s7.py: acc_t1s8.py with row E7, attempts r08 and r09.)
Embeds acc_t1s8.py and the export program ndpx3.py (ndp_t1/r4/export, 0a90b843...) as base64 with their digests;
scans the text with ssh_log.py's refusal patterns (no signal form at all).  Writes only the new file here."""
import base64, hashlib, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PORT = HERE.parents[2] / 'ndp_s5_port' / 'l241'
sys.path.insert(0, str(PORT))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
A, NN = sys.argv[1], sys.argv[2]
assert re.fullmatch('NDPNet-T1-REHEARSAL-r0[89]', A) and re.fullmatch('[0-9]{2}', NN)
NDPX_SHA = '0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f'
acc = (HERE / 'acc_t1s8.py').read_bytes()
ndpx = (HERE.parent.parent / 'r4' / 'export' / 'ndpx3.py').read_bytes()
assert sha(ndpx) == NDPX_SHA and b'\r' not in acc
t = (HERE / 'run_acc_t1s8.template.sh').read_bytes().decode('utf-8')
assert '\r' not in t
for k in ('__B64_ACC__', '__ACC_SHA__', '__B64_NDPX__', '__NDPX_SHA__'):
    assert t.count(k) == 1, k
t = (t.replace('__ATTEMPT__', A).replace('__NN__', NN).replace('__ACC_SHA__', sha(acc)).replace('__NDPX_SHA__', NDPX_SHA)
     .replace('__B64_ACC__', base64.b64encode(acc).decode('ascii'))
     .replace('__B64_NDPX__', base64.b64encode(ndpx).decode('ascii')))
assert '__' not in re.sub('[A-Za-z0-9+/=]{200,}', '', t).replace('${', '').replace('__debug__', '')
assert 'kill' not in t
build241.scan(t)
out = HERE / ('run_acc_t1s8_%s.sh' % NN)
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
print('RENDERED', out.name, sha(t.encode('utf-8')), len(t), 'acc', sha(acc), 'ndpx', NDPX_SHA)
