from pathlib import Path
from hashlib import sha256
import json,difflib
W=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def take(n,p):
    raw=(W/n).read_bytes()
    assert h(raw)==p
    return raw.decode()
def put(n,s):
    with (W/n).open('xb') as f:f.write(s.encode())
    return h(s.encode())
def edit(s,a,b):
    assert s.count(a)==1
    return s.replace(a,b)
def change(old,new,n):
    with (W/'renew.diff').open('a',encoding='utf8',newline='') as f:
        f.writelines(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'prior',n))
    return put(n,new)
assert not (W/'renew.diff').exists()
j=take('join30.py','607702c4a41c16a1b18a20353ac17043bf2b8203faca1399c962d7fde1ce1b4e')
p=take('pack30.py','d6eea399768f6321c5da32d4a8a7ff12d7674e3e03dfe4654ee98e4870e546ec')
s=take('dispatch30.ps1','5879eacb47cb6bb024fa58cb4191c79090d3342c4a6f87a6248019490ac5ae39')
old='f99c106f46464234b9a4a5c8115345a4ec4372dc0747d43b267c27efc3c6a5b1'
text=take('../ordinary8.json',old)
o=json.loads(text)
o['issue']=[str(Path(o['issue'][0]).with_name('nd_issue_30a.py')),'4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7']
n=change(text,json.dumps(o,sort_keys=True,indent=1),'ordinary30a.json')
desk=take('desk.txt','9fea919744aa755f39a681103952c715a2d9463faad74b91ac3a5917bae6561e')
v=edit(edit(j,old,n),"D/'ordinary8.json'","D/'bind8/ordinary30a.json'")
v=edit(v,'    fresh(registered,now)','    fresh(compare30(registered),now)')
v=edit(v,'    need(Q.same(a[\'quote\'],registered)',"""    checked,trust=control30(a['epoch'],a['observer'],a['listed']['proofs'],a['grant_bytes'],a['grant_cap'],registered)
    need(Q.same(checked,a['listed']) and Q.same(trust,a['trust']))
    need(Q.same(a['quote'],registered)""")
v=edit(v,"    need(Q.same(listed,listed30(a['epoch'],a['observer'],listed['proofs'])))\n",'')
join=change(j,v+'\n'+edit(desk,'authenticated_epoch,mapped,proof,registered','authenticated_epoch,registered'),'join30a.py')
v=edit(edit(p,old,n),"D/'ordinary8.json'","HERE/'ordinary30a.json'")
v=edit(edit(v,"'join30.py'","'join30a.py'"),"'dispatch30.ps1'","'dispatch30a.ps1'")
v=edit(v,h(j.encode()),join)
pack=change(p,v,'pack30a.py')
v=edit(s,"'pack30.py'","'pack30a.py'")
entry=change(s,edit(v,h(p.encode()),pack),'dispatch30a.ps1')
print('NDP_CONTROL_ONCE | P12_ND_29Q06 | P12_ND_29Q_AUDIT06 | 1 | 241 | 172800 | 1798598370 | 1798619400 | '+' | '.join([entry,pack,'bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e',n,join]))
