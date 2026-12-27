from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
base=root/'cl_mainline_coord_resume_20261226/takeover'
name='DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227'
doc=base/(name+'.md')
claims=base/('CLAIMS_'+name+'.txt')
dp='05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a'
cp='bc2800cf6e430f069de3a15c92a31457be244bfeec94a7c0a7b3c3534c68baab'

ck('claims exists',claims.is_file(),True)
a=claims.read_bytes()
ck('claims digest',sha(a),cp)
lines=a.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('bound',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+dp])
ck('dispatch exists',doc.is_file(),True)
d=doc.read_bytes()
ck('dispatch digest',sha(d),dp)
for i,x in enumerate(d.decode('utf-8-sig').splitlines(),1):say(i,x)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
