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

v={k:known(k) for k in tab}
ck('order bindings',len(v),23)
def lines(k):return v[k].decode('utf-8-sig').splitlines()
for k,a,b in [('C3090',13,13),('C3094',107,116),('C3094',136,155)]:
    for j in range(a,b+1):say(k,j,lines(k)[j-1])
for j,l in enumerate(lines('C3091'),1):
    if l.startswith(('flags:','line 13:','RESULT:')):say('prior refusal',j,l)
ck('existing plan receipt binding','C3114 | sha | T5\\'+str(tab['C3095'][0].relative_to(root))+' | '+tab['C3095'][1] in lines('C3090'),True)
for k in ['C3098','C3100','C3101','C3102']:
    for j,l in enumerate(lines(k),1):
        if re.search(r'ROOTS|records_|\.records\b|def fresh|folders?\b|HANDED|Run\(|stage_|finish_|\.resolve\(|def (root|records)|\.root\b|(?:^|\W)CASES\s*=|^SEEDS|/planted|/blank',l):say(k,j,l)
for k in ['C2898','C3020']:
    for j,l in enumerate(lines(k),1):
        if l.startswith(chr(96)*3+'claims'):break
        if k=='C2898' or 7<=j<=11:say(k,j,l)
ck('after',sha(src.read_bytes()),sys.argv[1])
