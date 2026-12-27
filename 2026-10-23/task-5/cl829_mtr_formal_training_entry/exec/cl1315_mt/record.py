"""PC only. CL1315 new sample and split placement, retaining both 07 roots."""
import ast, hashlib, json, re
from pathlib import Path
from datetime import datetime, timedelta
d=Path(__file__).resolve().parent
q=d.parent/'cl1312_139'
def check(p,h):
    raw=p.read_bytes()
    actual=hashlib.sha256(raw).hexdigest()
    print(p.name,'observed',actual,'expected',h)
    if actual!=h:raise ValueError('pin')
    return raw
def observation(tag,op):
    p=q/(tag+'_139.json')
    x=json.loads(p.read_bytes())
    print(x['start'],x['end'],x['rc'],'expected 0',x['operation'],'expected',op)
    if x['rc']!=0 or x['operation']!=op:raise ValueError('receipt')
    check(q/(op+'.sh'),x['request'])
    return check(p.with_suffix('.out'),x['stdout']).decode(),datetime.fromisoformat(x['end'])
c,t=observation('c1312005','Csample')
s,_=observation('site131501','resources')
w,a=map(int,re.findall(r'^C_COUNT \d+ (\d+) (\d+) JOURNAL_MTIME_NS \d+ STABLE True$',c,re.M)[-1])
k,n,ns=map(int,re.findall(r'^C_RECENT_INTERVALS (\d+) ACTIONS_AFTER_BASE (\d+) ELAPSED_NS (\d+)',c,re.M)[-1])
age=float(re.findall(r'^C_PID_ELAPSED_S ([0-9.]+)',c,re.M)[-1])
print('windows actions',w,a,'target',5858,3150786,'recent intervals',k)
for rate in [a/age,n*1e9/ns,28.81]:
    end=t+timedelta(seconds=(3150786-a)/rate)
    print('actions/s',rate,'07 C only',end,'08 C end excluding F, audits and gaps',end+timedelta(seconds=3150786/rate))
nv,home=[int(re.search('^SPACE '+p+r' \S+ ext4 \S+ (\d+) ',s,re.M)[1]) for p in ['/var/tmp','/home/thsxw']]
arm=3150786*17113+5858*60
rest=(3150786-a)*17113+(5858-w)*60+44000000000
print('free',nv,home,'split margins',nv-arm-11000000000,home-rest-arm-44000000000,'home fallback margin',home-rest-2*arm-55000000000)
src=d.parent/'cl1311_mt241_local_r2/code'
manifest=check(src/'FILES.tsv','738866f14dc92e93fce3d9b74a67082f1f2706f16ea6076b1a602c80d458e66b')
for line in manifest.decode().splitlines():
    h,f=line.split('\t')
    check(src/f,h)
ev=json.loads(check(d.parent/'cl1312_mt241_admin/PYVENV_EVIDENCE.json','a0930767ef34c970c4852b9cca0ae7f46470bc8db6fdf46b0d4ff703424d9d3b'))
tree=ast.parse((d/'bind_parent.py').read_bytes())
for node in tree.body:
    if isinstance(node,ast.Assign):
        name=node.targets[0].id
        if name in ('SOURCE','VENV'):
            value=ast.literal_eval(node.value)
            expected=ev[{'SOURCE':'source_sha256','VENV':'value'}[name]]
            print(name,value,'expected',expected)
            if value!=expected:raise ValueError(name)
