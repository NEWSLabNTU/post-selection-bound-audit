from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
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

import difflib,datetime as dt
def original(path,pin):
 data=path.read_bytes()
 ck(path,sha(data),pin)
 return data.decode('utf8')
original(rec/'keep_plan.txt','e28f186d62b86182e894c1ea82e97f464d427dc26d2f10e2e0490a631d52f4db')
a=original(rec/'admin_connect.py','a56f1b066850b062c4a6085bba756490aa10bba370c8378be242ee6625f02ab3')
b=original(rec/'keep241.py','3431f9a627d5f163986d7a30a334aedae2e0244b8478c983a041c9943247fbcf')
for l in difflib.unified_diff(a.splitlines(),b.splitlines(),'C38','keep241',n=0,lineterm=''):say(l)
for x,y in [('def send(', 'import datetime'),('def assess(', " ck('unused helper'"),('    rows=send(',None)]:
 s=a[a.index(x):a.index(y) if y else None]
 ck('unaltered '+x,s in b,True)
ck('compile',bool(compile(b,'keep241.py','exec')),True)
d=root/'cl131_post_seed2_tools/phase_b/ssh_log'
prior=None
for n in range(12682,12686):
 f=d/(str(n)+'_10.4.42.241')
 m=json.loads((f/'meta.json').read_bytes())
 say(n,m)
 ck('SSH',[m['n'],m['host'],m['rc'],m['stdout_sha256'],m['stderr_sha256']],[n,'10.4.42.241',255,sha(b''),'bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8'])
 if prior:ck('gap seconds',(dt.datetime.fromisoformat(m['start'])-prior).total_seconds(),305 if n==12683 else 306)
 prior=dt.datetime.fromisoformat(m['end'])
ck('first possible',(prior+dt.timedelta(seconds=301)).isoformat(),'2026-12-26T15:15:05+08:00')
ck('after',sha(src.read_bytes()),sys.argv[1])
