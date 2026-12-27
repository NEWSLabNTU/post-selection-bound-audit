"""Render the 241 rehearsal script run_t1r_01.sh from run_t1r.template.sh (research 11, 2026-12-23, PC only).
usage: python -I -B build_t1r_01.py
Embeds p01.tgz (ndp_s5_port/l241/p01.tgz, the S5 p01 package archive, b35037e9...) and the T1 kit archive
(ndp_t1/r4/kit02/t1.tgz, 7f9c940d...; t1/FILES.json 1e698c94...), each checked by digest, as base64; scans the rendered
text with the refusal patterns of ssh_log.py (ndp_s5_port/l241/build241.scan).  Writes only run_t1r_01.sh here."""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R4 = HERE.parent
PORT = R4.parents[1] / 'ndp_s5_port' / 'l241'
sys.path.insert(0, str(PORT))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
P01_TGZ = 'b35037e94d2237af583270f725ebd439b8bf3bc2994a4b4b3a96ca06abb68e10'
KIT_TGZ = '7f9c940decccff835d14f2ecab0f8366ef1c95a2aed174463d9be3ddc5bfa841'
KIT = '1e698c940ac68a2cd27f96dcdafb384fd0d705197aa1a6277b0033f41e89b0bb'
p01 = (PORT / 'p01.tgz').read_bytes()
kit = (R4 / 'kit02' / 't1.tgz').read_bytes()
assert sha(p01) == P01_TGZ and sha(kit) == KIT_TGZ
assert sha((R4 / 'kit02' / 't1' / 'FILES.json').read_bytes()) == KIT
tpl = (HERE / 'run_t1r.template.sh').read_bytes().decode('utf-8')
assert '\r' not in tpl
for k in ('__KIT__', '__P01_TGZ__', '__KIT_TGZ__', '__B64_P01__', '__B64_KIT__'):
    assert tpl.count(k) == 1, k
text = (tpl.replace('__KIT_TGZ__', KIT_TGZ).replace('__KIT__', KIT).replace('__P01_TGZ__', P01_TGZ)
        .replace('__B64_P01__', base64.b64encode(p01).decode('ascii'))
        .replace('__B64_KIT__', base64.b64encode(kit).decode('ascii')))
build241.scan(text)
out = HERE / 'run_t1r_01.sh'
with open(out, 'xb') as f:
    f.write(text.encode('utf-8'))
print('RENDERED', out.name, sha(text.encode('utf-8')), len(text))
