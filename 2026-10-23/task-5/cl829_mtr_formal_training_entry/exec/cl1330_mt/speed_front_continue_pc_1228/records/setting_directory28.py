from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


o=["MT241_PLANTED_DIRECTORY_DIAG_PC_20261228","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82","9f8a7dc4b57bc56af3a7686be4e8b844e8a27728a1fc012101c65348c8b48389"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

# Local software only. No invocation or material lookup.
dir=mt/'first_read_pre06'
code=(dir/'records/ed_b01.py').read_bytes()
ck('generator static pin',sha(code),'bf91a32594e723538e60d8e3bd599648ee01846777fcf557af11e234bf973106')
say('source locator',code.decode('utf8').splitlines()[1])
doc=known('C3017').decode('utf-8-sig').splitlines()
folder=dir/'site241'
for name in ('b01_start.part','c01_fetch.sh'):
    f=folder/name
    say('local original script direct address only',name,'observed',f.is_file(),'expected if individually retained')
    if not f.is_file():
        say('single-level Get-ChildItem -LiteralPath first_read_pre06/site241 -Filter '+name,[x.name for x in folder.glob(name)])
        continue
    raw=f.read_bytes()
    say('PC script',name,'observed',sha(raw),'expected provenance only')
    for i,l in enumerate(doc,1):
        if f.name in l and ' | sha | ' in l:
            say('prior software title',i,l.split(' | ')[0])
            if l.split(' | ')[2].endswith(chr(92)+name):ck('earlier delivery '+name,sha(raw),l.split(' | ')[3])
    for i,l in enumerate(raw.decode('utf-8-sig').splitlines(),1):
        if re.search(r'^(?:[A-Za-z_][A-Za-z0-9_]*=|cd )|pre06_54|cl1346_|run\.sh|/planted|/blank|/root\b|[A-Za-z_]+/admin',l):
            say(name,i,l[:230])
ck('after',sha(src.read_bytes()),sys.argv[1])
