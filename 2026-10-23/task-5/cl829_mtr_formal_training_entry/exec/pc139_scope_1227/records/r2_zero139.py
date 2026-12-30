from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='ORDER_CARD27_139_20261227_r2'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
def now():return datetime.now(timezone(timedelta(hours=8))).isoformat()
say('PC',now())
dc=tc/(d+'.md')
cc=tc/('CLAIMS_'+d+'.txt')
pin='169523fdc0c6dd7839ee4a8abf1f161b92838ae15a509f028c945e61e759a155'
ck(str(cc),cc.is_file(),True)
cb=cc.read_bytes()
ck('receipt SHA256',sha(cb),'43129dc092aaed2ff2236bacb426212b6908d0ea0e20c357786895898a985a0d')
cv=cb.decode('utf-8-sig').splitlines()
ck('last',cv[-1],'RESULT: PASS')
ck('draft bound',[x.split()[-1] for x in cv if x.lower().startswith('draft sha256 after fill:')],[pin])
ck(str(dc),dc.is_file(),True)
db=dc.read_bytes()
ck('dispatch SHA256',sha(db),pin)
dv=db.decode('utf-8-sig').splitlines()
for i,x in enumerate(dv,1):say(i,x)
ck('after',sha(src.read_bytes()),sys.argv[1])
