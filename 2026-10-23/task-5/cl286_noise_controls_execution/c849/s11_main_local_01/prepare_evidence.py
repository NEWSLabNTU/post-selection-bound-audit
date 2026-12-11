from pathlib import Path
import hashlib,json,difflib
R=Path(__file__).resolve().parent
S=R.parent/'s7_f4_01/payload'
out=R/'records'
pins={}
for name in ('step0.py','build_fixture.py','f4_main_driver.py','f4_main_auth.py','p14_common.py','sitecustomize.py','PLAN.md','prepare_evidence.py'):
    p=R/name;pins[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    if name.endswith('.py'):compile(p.read_text(encoding='utf8'),str(p),'exec')
for name in ('f4_main_driver.py','f4_main_auth.py','p14_common.py'):
    diff=''.join(difflib.unified_diff((S/name).read_text(encoding='utf8').splitlines(True),(R/name).read_text(encoding='utf8').splitlines(True),fromfile='S7/payload/'+name,tofile='S11/'+name))
    with (out/(name+'.diff')).open('x',encoding='utf8') as f:f.write(diff)
with (out/'PRE_RUN_PINS.json').open('x',encoding='utf8') as f:json.dump(pins,f,indent=2)
print(json.dumps(pins))
