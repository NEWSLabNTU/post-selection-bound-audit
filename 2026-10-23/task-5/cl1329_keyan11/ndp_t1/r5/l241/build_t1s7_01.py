"""Render the 241 r07 files from their templates (research 11, 2026-12-24, PC only; owner ruling
ORDER_OWNER_R07_NOW_20261224.md, SUPP03 43ab8a21 section 2).
usage: python -I -B build_t1s7_01.py
  sup_t1s7_01.sh   the supervisor text (from sup_t1s7.template.sh), as it will be written to the r07 root
  run_t1s7_01.sh   the one script sent to 241 (from run_t1s7.template.sh): embeds p01.tgz (b35037e9...), the kit 04
                   archive t1.tgz (a15fc4cf...) as base64 and the supervisor text with its digest
  sup_probe_01.sh  the read-only probe (from sup_probe.template.sh): the same supervisor text run with SUP_PROBE=1
Each rendered text holds exactly one signal form, kill -TERM "$p" (the supervisor's own-chain stop), and is scanned with
ssh_log.py's refusal patterns after removing that form, as ssh_log.py does with --allow-term-own.  Writes only these
three new files here (refuses to overwrite)."""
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


def tpl(name, keys):
    t = (HERE / name).read_bytes().decode('utf-8')
    assert '\r' not in t, name
    for k in keys:
        assert t.count(k) == 1, (name, k)
    return t


sup = tpl('sup_t1s7.template.sh', ('__KIT__', '__P01_TGZ__', '__KIT_TGZ__'))
sup = sup.replace('__KIT_TGZ__', KIT_TGZ).replace('__KIT__', KIT).replace('__P01_TGZ__', P01_TGZ)
assert sup.endswith('\n') and '__' not in sup.replace('${', '') and 'SUPEOF' not in sup
SUP_SHA = sha(sup.encode('utf-8'))

run = tpl('run_t1s7.template.sh', ('__P01_TGZ__', '__KIT_TGZ__', '__B64_P01__', '__B64_KIT__', '__SUP__', '__SUP_SHA__'))
run = (run.replace('__P01_TGZ__', P01_TGZ).replace('__KIT_TGZ__', KIT_TGZ)
       .replace('__B64_P01__', base64.b64encode(p01).decode('ascii'))
       .replace('__B64_KIT__', base64.b64encode(kit).decode('ascii'))
       .replace('__SUP_SHA__', SUP_SHA).replace('__SUP__', sup))
probe = tpl('sup_probe.template.sh', ('__SUP__', '__SUP_SHA__')).replace('__SUP_SHA__', SUP_SHA).replace('__SUP__', sup)

for name, text in (('sup_t1s7_01.sh', sup), ('run_t1s7_01.sh', run), ('sup_probe_01.sh', probe)):
    assert text.count('kill') == text.count('kill -TERM "$p"') == 1, name
    build241.scan(text.replace('kill -TERM "$p"', ''))
    if name != 'sup_t1s7_01.sh':
        assert text.count(sup) == 1 and ("<<'SUPEOF'\n" + sup + 'SUPEOF\n') in text, name
with open(HERE / 'sup_t1s7_01.sh', 'xb') as f:
    f.write(sup.encode('utf-8'))
with open(HERE / 'run_t1s7_01.sh', 'xb') as f:
    f.write(run.encode('utf-8'))
with open(HERE / 'sup_probe_01.sh', 'xb') as f:
    f.write(probe.encode('utf-8'))
for name in ('sup_t1s7_01.sh', 'run_t1s7_01.sh', 'sup_probe_01.sh'):
    b = (HERE / name).read_bytes()
    print('RENDERED', name, sha(b), len(b))
print('SUP_SHA', SUP_SHA)
