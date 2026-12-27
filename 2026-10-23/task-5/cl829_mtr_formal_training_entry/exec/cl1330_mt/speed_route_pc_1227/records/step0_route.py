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

doc=root/"cl_mainline_coord_resume_20261226\\takeover\\MTR_SPEED_ROUTE_PC_20261227.md"
receipt=root/"cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_SPEED_ROUTE_PC_20261227.txt"
want="07fca56d25913d954a31f72edbfb1513e02b191711ed16be2d71229e27f30c14"
ck('claims exists',receipt.is_file(),True)
r=receipt.read_bytes()
ck('claims digest',sha(r),'38c19e833ee509feb8870bc026d28f53ebf35f8eeec85b736665b04393d97f3a')
lines=r.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('bound',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+want])
ck('dispatch exists',doc.is_file(),True)
body=doc.read_bytes()
ck('dispatch digest',sha(body),want)
for i,line in enumerate(body.decode('utf-8-sig').splitlines(),1):say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
