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

target=mt/'first_read_pre06'
doc=known('C3017').decode('utf-8-sig').splitlines()
say('L185 software title run.sh named in original delivery only', 'run.sh' in doc[184])
for i,x in enumerate(doc,1):
    p=x.split(' | ')
    if len(p)==4 and p[1]=='sha' and p[2].endswith('.sh') and 'first_read_pre06' in p[2]:
        say('run source binding in delivery',i,p[0],Path(p[2]).name,p[3])
for d in [target,target/'records']:
    say('nonrecursive local software names only',d.name,'Get-ChildItem -File -Filter *.sh',sorted(p.name for p in d.glob('*.sh') if p.is_file()))
f=target/'records/ed_b01.py'
if f.is_file():
    b=f.read_bytes()
    say('local version generator',f.name,'observed',sha(b),'expected format only')
    for j,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if re.search(r'(?:\.sh\b|cl1346_pre06_|/root\b|pre06_54\.py|run\.sh|^here|^base|^root|^work)',l):
            say(j,l[:240])
ck('after',sha(src.read_bytes()),sys.argv[1])
