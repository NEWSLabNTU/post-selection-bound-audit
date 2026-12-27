"""Render the 241 early-seal whole-chain script (attempt r06) run_t1s6_01.sh from run_t1s6.template.sh (research 11, 2026-12-24, PC only).
usage: python -I -B build_t1s6_01.py
Embeds p01.tgz (ndp_s5_port/l241/p01.tgz, b35037e9...) and the T1 kit 04 archive (ndp_t1/r5/kit04/t1.tgz), each checked
by digest, as base64; scans the rendered text with ssh_log.py's refusal patterns (ndp_s5_port/l241/build241.scan).
Writes only run_t1s6_01.sh here.  As build_t1s_01.py without the BLAS probe (SUPP03 section 2: one chain).  The script
holds exactly one signal, kill -TERM "$p" on its own processes, and is sent with ssh_log.py --allow-term-own; the scan
here removes that one form first, as ssh_log.py does with that flag."""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R5 = HERE.parent
PORT = R5.parents[1] / 'ndp_s5_port' / 'l241'
sys.path.insert(0, str(PORT))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
P01_TGZ = 'b35037e94d2237af583270f725ebd439b8bf3bc2994a4b4b3a96ca06abb68e10'
KIT_TGZ = 'a15fc4cfea7277b41cc09ebcb59412376fd3bbd56b799a7fc2c0368fdd123021'
KIT = '446804d2f8cb73f9da66321d80d75fa5e61865e2347206987eb5ccc083a9742d'
p01 = (PORT / 'p01.tgz').read_bytes()
kit = (R5 / 'kit04' / 't1.tgz').read_bytes()
assert sha(p01) == P01_TGZ and sha(kit) == KIT_TGZ
assert sha((R5 / 'kit04' / 't1' / 'FILES.json').read_bytes()) == KIT
tpl = (HERE / 'run_t1s6.template.sh').read_bytes().decode('utf-8')
assert '\r' not in tpl
for k in ('__KIT__', '__P01_TGZ__', '__KIT_TGZ__', '__B64_P01__', '__B64_KIT__'):
    assert tpl.count(k) == 1, k
text = (tpl.replace('__KIT_TGZ__', KIT_TGZ).replace('__KIT__', KIT).replace('__P01_TGZ__', P01_TGZ)
        .replace('__B64_P01__', base64.b64encode(p01).decode('ascii'))
        .replace('__B64_KIT__', base64.b64encode(kit).decode('ascii')))
assert text.count('kill') == text.count('kill -TERM "$p"') == 1
build241.scan(text.replace('kill -TERM "$p"', ''))   # as ssh_log.py --allow-term-own removes that one form before its scan
out = HERE / 'run_t1s6_01.sh'
with open(out, 'xb') as f:
    f.write(text.encode('utf-8'))
print('RENDERED', out.name, sha(text.encode('utf-8')), len(text))
