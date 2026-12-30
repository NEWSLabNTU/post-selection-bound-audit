from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
import sys,json
from datetime import datetime

me=Path(__file__).resolve()
base=me.parent
rec=base/'records'
def eq(tag,a,b):
    print(tag,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def digest(p):return sha256(p.read_bytes()).hexdigest()
def delta(p,q):
    a=p.read_bytes().decode('utf-8').splitlines(True)
    b=q.read_bytes().decode('utf-8').splitlines(True)
    return ''.join(unified_diff(a,b,p.name,q.name,n=1))

print('PC',datetime.now().astimezone().isoformat())
eq('self before',digest(me),sys.argv[1])
for item,h in [
  [
    "casebook_h.tsv",
    "36386ef1f0b597a88ed8c801638bc14e5142b168f51c66436f2f435b387dc78b"
  ],
  [
    "mtr_projection_h.py",
    "8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8"
  ],
  [
    "example_h.py",
    "42e91bd4e4664351867eefd66ac5531048e1efbba3d7b67a8a21249da4cd0d07"
  ],
  [
    "check_projection_h.py",
    "fb297a9a75547f571eed2c6d69ea146b4b3028acd17eedaa30b3bed21e84f6e7"
  ],
  [
    "receipt_h.py",
    "613b8c402d8d8ee1136cf4a6e45e22c870d17c4002eeb4944fc0592c08c89505"
  ],
  [
    "PLAN_MTR_ROUTE_28H.md",
    "69f177f0318ded2f24c065b81af36f33da8ae9955d39c85fc213aae9fda0cdb1"
  ],
  [
    "check_projection_h_r2.py",
    "cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65"
  ],
  [
    "receipt_h_r2.py",
    "e305fc503ee9ea67bfb4368e5e677ae02d9099d627ba9a75e5ee1a6d45cb5547"
  ],
  [
    "CLAIMS_PLAN_MTR_ROUTE_28H.txt",
    "520ca93ac4f6d938cae53dbff84c7781e79de03f9b3b877b9b73695d4022c76a"
  ],
  [
    "records/plan_gate_h.txt",
    "b7ac1e32929247f7e1d247b26b9df4f99211f9f73fa2f0f38d53f8ef99afc5b6"
  ],
  [
    "records/visible_h.json",
    "9af3594ab02a41ca3d8c8a6fa0e09cf04a399c8a818ccb3b05398f08f535b5c8"
  ]
]:
    eq(item,digest(base/item),h)
p=base/'PLAN_MTR_ROUTE_28H.md'
q=base/'PLAN_MTR_ROUTE_28H_r2.md'
patch=''
for stem in ('check_projection_h','receipt_h'):
    a=base/(stem+'.py')
    b=base/(stem+'_r2.py')
    eq('one new literal '+stem,b.read_bytes().count(q.name.encode()),1)
    eq('restored bytes '+stem,sha256(b.read_bytes().replace(q.name.encode(),p.name.encode())).hexdigest(),digest(a))
    patch+=delta(a,b)

old=p.read_bytes()
oldh=digest(base/'check_projection_h.py').encode()
newh=digest(base/'check_projection_h_r2.py').encode()
label='|正例与独立预期|'.encode()
revised='|正例与独立预期 [C38][C41]|'.encode()
oldname=b'check_projection_h.py'
newname=b'check_projection_h_r2.py'
for token,n in ((label,1),(oldh,6),(oldname,6)):
    eq('original occurrences '+token.decode(),old.count(token),n)
out=old.replace(label,revised).replace(oldname,newname).replace(oldh,newh)
with q.open('xb') as f:f.write(out)
raw=q.read_bytes()
eq('changed line numbers', [i for i,(a,b) in enumerate(zip(old.splitlines(),raw.splitlines()),1) if a!=b],
   [13,15,16,17,18,19,len(old.splitlines())-1])
eq('reverse complete plan',sha256(raw.replace(revised,label).replace(newname,oldname).replace(newh,oldh)).hexdigest(),digest(p))
patch+=delta(p,q)
with (rec/'label_h.diff').open('xb') as f:f.write(patch.encode('utf-8'))
eq('actual diff',digest(rec/'label_h.diff'),sha256(patch.encode()).hexdigest())
calls=json.loads((rec/'visible_h.json').read_text('utf-8'))['log']
eq('original execution in prefix',[s for s,ids in calls if 'python ' in s and 'check_projection_h.py' in s],[])
for name in ('records/check_projection_h.txt','CLAIMS_PLAN_MTR_ROUTE_28H_r2.txt','records/plan_gate_r2.txt'):
    eq(name+' used',(base/name).exists(),False)
eq('self after',digest(me),sys.argv[1])
print('new plan',q.name,digest(q))
