from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
D=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_PC_RELEASE_20261226_r3.md'
A=root/'cl_mainline_owner_mtr_womd_20261226/OWNER_RULING_MTR_WOMD_20261226_1421.md'
T=mt/'first_read_two_kept'
R=mt/'first_read_pre06/RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json'
Dpin='95a05fb3fdc1a9cf1107b779fafd94042b7f598f9387923d1e334609da1bb8c3'
Apin='c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3'
Rpin='73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9'
import os,datetime,stat
run=mt/'run1_1226_pc'
dest=run/'RELEASE.json'
fill=T/'fill_ruling44.py'
fpin='7ce8983b3475933154d64c40bc0858bba92dd32d3ff97ff5b4c87b1165c4c8a8'
ck('dispatch',sha(D.read_bytes()),Dpin)
refs={}
pins={}
for ln in D.read_text('utf8').splitlines():
 a=ln.split(' | ')
 if len(a)==4 and a[1] in ('sha','exec'):
    refs[a[0]]=root/a[2][3:]
    pins[a[0]]=a[3]
def check_originals():
 for name,f in refs.items():ck(name+' '+str(f),sha(f.read_bytes()),pins[name])
 for name,f in [('C37',R),('C16',A),('C73',fill)]:ck(name+' path',refs[name],f)
 ck('authority',sha(A.read_bytes()),Apin)
 ck('fill',sha(fill.read_bytes()),fpin)
 ck('candidate',sha(R.read_bytes()),Rpin)
def canon(d):return (json.dumps(d,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def expected(d):
 from copy import deepcopy
 x=deepcopy(d)
 x.update(valid_from_ns=1798266060000000000,expires_ns=1798525260000000000,owner_ruling={'path':'/home/thsxw/mtr_womd_first_read_run1/signed/'+A.name,'sha256':Apin})
 return canon(x)
def check_code(d):
 m=json.loads(refs['C28'].read_bytes())
 ck('81 entries',len(m),81)
 ck('manifest',d['code']==m,True)
 for n,h in m.items():
    p=T/'code'/n
    ck(n,sha(p.read_bytes()),h)
u=json.loads(R.read_bytes())
v=json.loads(dest.read_bytes())
def flatten(x,prefix=''):
 if isinstance(x,dict) and x:
    return {k:v for n,e in x.items() for k,v in flatten(e,prefix+'/'+n).items()}
 if isinstance(x,list) and x:
    return {k:v for i,e in enumerate(x) for k,v in flatten(e,prefix+'/'+str(i)).items()}
 return {prefix:x}
a,b=flatten(u),flatten(v)
ck('all keys and indices',sorted(a)==sorted(b),True)
diff={k:b[k] for k in b if canon(a[k])!=canon(b[k])}
ck('only four',diff,{'/owner_ruling/path':'/home/thsxw/mtr_womd_first_read_run1/signed/'+A.name,'/owner_ruling/sha256':Apin,'/valid_from_ns':1798266060000000000,'/expires_ns':1798525260000000000})
ck('before four open',all(a[k]=='TO_BE_FILLED' for k in diff),True)
ck('canonical',dest.read_bytes()==canon(v),True)
say('remaining unchanged',len(a)-4,'of',len(a))
ck('sha of source',[sha(f.read_bytes()) for f in [R,A,fill]],[Rpin,Apin,fpin])
ck('release reported by filler','release '+sha(dest.read_bytes())+' from the candidate '+Rpin in (rec/'once.txt').read_text('utf8'),True)
say('release',dest,sha(dest.read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
