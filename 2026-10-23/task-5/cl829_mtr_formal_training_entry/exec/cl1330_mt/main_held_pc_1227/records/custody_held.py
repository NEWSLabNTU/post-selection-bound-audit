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

doc=root/"cl_mainline_coord_resume_20261226\\takeover\\MAIN_HELD_PC_CUSTODY_20261227.md"
receipt=root/"cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MAIN_HELD_PC_CUSTODY_20261227.txt"
want='53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69'
ck('claims exists',receipt.is_file(),True)
r=receipt.read_bytes()
ck('claims digest',sha(r),'3c1f23216cb1256f184fce0e37ea3ed5ff7b5bd0b3731370ae99249602a74e3c')
lines=r.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('bound',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+want])
ck('dispatch exists',doc.is_file(),True)
body=doc.read_bytes()
ck('dispatch digest',sha(body),want)
for i,line in enumerate(body.decode('utf-8-sig').splitlines(),1):say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
