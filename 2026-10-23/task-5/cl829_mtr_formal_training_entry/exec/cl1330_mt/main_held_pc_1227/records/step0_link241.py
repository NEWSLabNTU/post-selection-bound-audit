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

doc=root/"cl_mainline_coord_resume_20261226\\takeover\\MTR_MAIN_HELD_LINK_CHECK_20261227.md"
receipt=root/"cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_MAIN_HELD_LINK_CHECK_20261227.txt"
want='7f30e752bdd202250d540bbb9ac0e94e369cd2a5644eeb298685fd88adb50d6f'
ck('claims exists',receipt.is_file(),True)
r=receipt.read_bytes()
ck('claims digest',sha(r),'ccbdb1aceb14d7d6e34d63c1213ca98f5365004c3a8258e2f4f76684a5585795')
lines=r.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('bound',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+want])
ck('dispatch exists',doc.is_file(),True)
body=doc.read_bytes()
ck('dispatch digest',sha(body),want)
for i,line in enumerate(body.decode('utf-8-sig').splitlines(),1):say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
