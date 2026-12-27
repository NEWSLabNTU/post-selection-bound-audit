"""Render the 241 short-step chains script run_t1s_01.sh from run_t1s.template.sh (research 11, 2026-12-23, PC only).
usage: python -I -B build_t1s_01.py
Embeds p01.tgz (ndp_s5_port/l241/p01.tgz, b35037e9...), the T1 kit 03 archive (ndp_t1/r5/kit03/t1.tgz) and the BLAS probe
(probe_blas_01.py), each checked by digest, as base64; scans the rendered text with ssh_log.py's refusal patterns
(ndp_s5_port/l241/build241.scan).  Writes only run_t1s_01.sh here."""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R5 = HERE.parent
PORT = R5.parents[1] / 'ndp_s5_port' / 'l241'
sys.path.insert(0, str(PORT))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
P01_TGZ = 'b35037e94d2237af583270f725ebd439b8bf3bc2994a4b4b3a96ca06abb68e10'
KIT_TGZ = '74a520bd059ca410959ba5f53287432f5fcf6f068edb784b94251577fc43ab44'
KIT = '107ceee0a03894d5be0bef620bd024956832e80b2bfca34ca513b6ac49a879b2'
PROBE = sys.argv[1]
p01 = (PORT / 'p01.tgz').read_bytes()
kit = (R5 / 'kit03' / 't1.tgz').read_bytes()
probe = (HERE / 'probe_blas_01.py').read_bytes()
assert sha(p01) == P01_TGZ and sha(kit) == KIT_TGZ and sha(probe) == PROBE
assert sha((R5 / 'kit03' / 't1' / 'FILES.json').read_bytes()) == KIT
tpl = (HERE / 'run_t1s.template.sh').read_bytes().decode('utf-8')
assert '\r' not in tpl
for k in ('__KIT__', '__P01_TGZ__', '__KIT_TGZ__', '__PROBE_SHA__', '__B64_P01__', '__B64_KIT__', '__B64_PROBE__'):
    assert tpl.count(k) == 1, k
text = (tpl.replace('__KIT_TGZ__', KIT_TGZ).replace('__KIT__', KIT).replace('__P01_TGZ__', P01_TGZ)
        .replace('__PROBE_SHA__', PROBE)
        .replace('__B64_P01__', base64.b64encode(p01).decode('ascii'))
        .replace('__B64_KIT__', base64.b64encode(kit).decode('ascii'))
        .replace('__B64_PROBE__', base64.b64encode(probe).decode('ascii')))
build241.scan(text)
out = HERE / 'run_t1s_01.sh'
with open(out, 'xb') as f:
    f.write(text.encode('utf-8'))
print('RENDERED', out.name, sha(text.encode('utf-8')), len(text))
