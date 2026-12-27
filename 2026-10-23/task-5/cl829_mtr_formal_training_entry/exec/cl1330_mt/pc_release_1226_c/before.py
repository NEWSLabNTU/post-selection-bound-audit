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
check_originals()
say('references',len(refs))
for k,j in [('C02','C01'),('C09','C08'),('C11','C10'),('C17','C16'),('C24','C74'),('C39','C38'),('C47','C46'),('C67','C36'),('C82','C81')]:
 lines=refs[k].read_text('utf-8-sig').splitlines()
 ck(k,lines[-1],'RESULT: PASS')
 ck(k+' filled',[s for s in lines if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pins[j]])
for ln in D.read_text('utf8').splitlines():
 a=ln.split(' | ')
 if len(a)==5 and a[1] in ('line','ruling'):
    ck(a[0],a[4][10:-1] in (root/a[2][3:]).read_text('utf-8-sig').splitlines()[int(a[3])-1],True)
owner=A.read_text('utf8').splitlines()
msg=refs['C18'].read_text('utf8').splitlines()[0]
ck('first paragraph',msg in owner[15],True)
for i,s in enumerate(refs['C36'].read_text('utf8').splitlines()[22:35],1):
 item=s.split('|')[3].strip()
 ck('signed '+str(i),[owner[30+i].split('|')[3].strip()==item,item in refs['C20'].read_text('utf8')],[True,True])
for s in ['01a2920b-47dc-7981-b42b-9c08a501e3d5','01a2b102-f48e-77d1-a6f9-bad8c52545a6',pins['C18'],'2026-12-26T06:21:30.639Z']:
 ck(s,s in refs['C19'].read_text('utf8'),True)
ck('minute source','时刻写负责人发出这一句的那一分钟' in refs['C01'].read_text('utf8').splitlines()[44],True)
for s,v in [('2026-12-26 14:21',1798266060000000000),('2026-12-29 14:21',1798525260000000000)]:
 ck('ruling '+s,s in owner[8],True)
 ck(s,int(datetime.datetime.fromisoformat(s+':00+08:00').timestamp())*10**9,v)
d=json.loads(R.read_bytes())
check_code(d)
ck('canonical',canon(d)==R.read_bytes(),True)
ck('open', [d['valid_from_ns'],d['expires_ns'],d['owner_ruling']],['TO_BE_FILLED']*2+[dict(path='TO_BE_FILLED',sha256='TO_BE_FILLED')])
ck('open count',R.read_bytes().count(b'TO_BE_FILLED'),4)
for k in ['science_lock','registration','access_log','code_root','root','spare_root','interpreter']:say(k,d[k])
ck('case',A.name in os.listdir(A.parent),True)
ck('candidate one link',R.lstat().st_nlink,1)
ck('unused',os.path.lexists(dest),False)
ck('new directory free',os.path.lexists(run),False)
hist=T/'records/LOCK46_TRY_20261225.txt'
say(hist,sha(hist.read_bytes()))
ck('historical test',hist.read_text('utf8').splitlines()[12:15],['ok   the ruling then fills the rest | observed (0, False) | expected (0, False)','ok   a ruling that names the candidate before: refused | observed (True, True, False) | expected (True, True, False)','checks failed 0'])
ck('after',sha(src.read_bytes()),sys.argv[1])
