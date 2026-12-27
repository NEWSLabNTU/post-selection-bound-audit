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

doc=root/"cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MAIN_HELD_PC_20261227.md"
receipt=root/"cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MAIN_HELD_PC_20261227.txt"
want="c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7"
ck('claims exists',receipt.is_file(),True)
r=receipt.read_bytes()
ck('claims digest',sha(r),'77e058dbba6fa0687b614fe306a7281b7bb0b33a0cbf73813460e3d52d64c631')
lines=r.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('bound',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+want])
ck('dispatch exists',doc.is_file(),True)
body=doc.read_bytes()
ck('dispatch digest',sha(body),want)
for i,line in enumerate(body.decode('utf-8-sig').splitlines(),1):say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
