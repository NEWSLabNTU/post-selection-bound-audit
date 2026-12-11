"""Read-only preservation checks and journal byte snapshots; never append to a journal."""
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import sys

TASK=Path(__file__).resolve().parents[2];WS=TASK.parent;OUT=TASK/'amendment04_checks'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def snapshot(name):
    path=WS/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';data=path.read_bytes()
    record=dict(path=str(path),at=datetime.now().astimezone().isoformat(),sha256=hashlib.sha256(data).hexdigest(),
                last=int(re.findall(r'^##\s*第\s*(\d+)\s*条',data.decode('utf-8-sig'),re.M)[-1]),mode='read bytes only; no writable handle')
    target=OUT/('JOURNAL_'+name+'.json')
    if target.exists():raise FileExistsError(target)
    put(target,record);return record
if len(sys.argv)>1:
    print(json.dumps(snapshot(sys.argv[1])));raise SystemExit(0)
checks=[]
def eq(name,got,want):
    checks.append(dict(case='scope preservation',name=name,actual=got,expected=want,ok=got==want));assert got==want,name
old=TASK/'amendment01';new=TASK/'amendment04';manifest=json.loads((old/'manifest.json').read_text())
for name,want in manifest.items():eq('amendment01 unchanged '+name,sha(old/name),want)
for name in ['cl286_analysis.py','cl286_constructed.py','vendor/cl168_cross.py','vendor/wrap_cl168.py']+sorted(n for n in manifest if n.startswith('authority/')):
    eq('immutable successor member '+name,sha(new/name),sha(old/name))
oldcfg=json.loads((old/'config.json').read_text());cfg=json.loads((new/'config.json').read_text(encoding='utf-8'))
for key,value in oldcfg.items():eq('existing config field unchanged '+key,cfg[key],value)
eq('1 TB threshold retained',cfg['free_bytes'],1000000000000)
b=json.loads((TASK/'BINDINGS_CL286_TRUTH.json').read_text(encoding='utf-8'))
eq('support permissions held pending',b['cross_permitted'],None)
for key,item in b['files'].items():eq('241 absolute binding '+key,item['path'].startswith('/home/thsxw/') or item['path'].startswith('/mnt/'),True)
put(OUT/'SCOPE.json',dict(passed=True,checks=checks,exceptions=[]))
print(len(checks),'scope assertions')
