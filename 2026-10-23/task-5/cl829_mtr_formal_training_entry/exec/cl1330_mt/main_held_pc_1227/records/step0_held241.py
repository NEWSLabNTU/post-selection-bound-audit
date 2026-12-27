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

doc=root/"cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_MAIN_HELD_241_20261227_r4.md"
receipt=root/"cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_MAIN_HELD_241_20261227_r4.txt"
want='207a6bf70fabe15d4d3fe39292e9ab27f6eaa55433156a2191c81fa2001fc6a0'
ck('claims exists',receipt.is_file(),True)
r=receipt.read_bytes()
ck('claims digest',sha(r),'97b96c47f3c124b648f96bf46ee58c6b128ff781bc0586944c7fe64a7c0168d0')
lines=r.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('bound',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+want])
ck('dispatch exists',doc.is_file(),True)
body=doc.read_bytes()
ck('dispatch digest',sha(body),want)
for i,line in enumerate(body.decode('utf-8-sig').splitlines(),1):say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
