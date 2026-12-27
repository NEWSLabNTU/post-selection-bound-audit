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
doc=root/r'cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md'
claims=root/r'cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_SPEED_CUSTODIAN_20261227.txt'
dp='45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d'
cp='2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0'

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
