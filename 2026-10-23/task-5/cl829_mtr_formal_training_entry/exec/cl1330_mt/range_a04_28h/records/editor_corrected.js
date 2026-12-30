store('check2sha','cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65')
store('gate2sha','e305fc503ee9ea67bfb4368e5e677ae02d9099d627ba9a75e5ee1a6d45cb5547')
const hh=load("hhs")
await eval(load("write"))({"verify_label_h.py":`from pathlib import Path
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
for item,h in ${JSON.stringify(Object.entries(hh).filter(([k])=>['casebook_h.tsv','mtr_projection_h.py','example_h.py','check_projection_h.py','receipt_h.py'].includes(k)).concat([[load("plan"),load("psha")],[load("check2"),load("check2sha")],[load("gate2"),load("gate2sha")],["CLAIMS_PLAN_MTR_ROUTE_28H.txt",load('refs')[44][1]],["records/plan_gate_h.txt",load('refs')[45][1]],["records/visible_h.json",load('refs')[46][1]]]),null,2)}:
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
`})
await eval(load("sha"))("verify_label_h.py","records\\label_files_h.txt")
