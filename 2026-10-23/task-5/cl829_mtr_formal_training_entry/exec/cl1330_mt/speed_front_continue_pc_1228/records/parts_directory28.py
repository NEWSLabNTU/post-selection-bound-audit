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

ck('prior diagnostic output',sha((rec/'read_directory28.txt').read_bytes()),'9471cffb76d14a6adfb2c0254e97e791fcd352db8d6af913c294030af6c822a5')
data=json.loads((rec/'admin_directory_original28.json').read_bytes())
for i,z in enumerate(data['raw_field_breakdown']):
    u=z['root_observed'].split('/')
    v=z['root_expected'].split('/')
    say('original directory ordinal',i,'observed POSIX separator offsets',z['separators_observed'],'expected',z['separators_expected'])
    for j in range(max(len(u),len(v))):
        a=u[j] if j<len(u) else None
        b=v[j] if j<len(v) else None
        def mark(s):
            if s is None:return 'absent'
            if s in ('root','planted','blank',''):return repr(s)
            return 'component length '+str(len(s))
        say('component',j,'observed',mark(a),'expected',mark(b),'equal',a==b)
    say('first differing component observed',next((j for j,(a,b) in enumerate(zip(u,v)) if a!=b),None),'expected no difference')
say('No new retrieval or new candidate path; the original whole-path decision still applies.')
ck('after',sha(src.read_bytes()),sys.argv[1])
