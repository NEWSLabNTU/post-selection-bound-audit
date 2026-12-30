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


o=["CUSTODY_AND_ROOT_CONTINUE_20261228","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

auth=["C13","C1800","C2591","C2592","C27","C3000","C3096","C3101","C3102","C3103","C3120","C3138","C3140","C3141","C3182","C3183"]
v={k:known(k).decode('utf-8-sig').splitlines() for k in auth}
ck('common and own only',len(v),16)
for k,rr in [('C3182',[12,20,21,23]),('C3183',[2,3,5]),('C3101',[24,25,26,27,28,306]),
             ('C3102',[81,85,86]),('C3141',[87,102,126,128]),('C3138',[73,76,80,81])]:
    for i in rr:say(k,i,v[k][i-1][:210])
for i,l in enumerate(v['C3140'],1):
    if re.search(r'base\s*=|Path\(sys\.argv\[1\]|base /|/ .root.',l):say('C3140',i,l[:155])
pub=mt/'first_read_pre06'
for folder,pats in [(pub,['*.md']), (pub/'site241',['*.sh','*.part','*.py','*.md']), (pub/'records',['*.sh','*.part','*start*.py','*send*.py','*pack*.py','*start*.md'])]:
    for pattern in pats:
        say('nonrecursive software/admin titles Get-ChildItem -File -Filter',folder.name,pattern, sorted(p.name for p in folder.glob(pattern) if p.is_file()))
for fn,h in [('pack53.py','0ffbe71b65f124890383cede5f5caa966b8160d7b3050f5bfb8adc29721ff92a'),
             ('fill_design.py','34a07d50b38cc8fae3979a40f26b60ed2a252e3cb4bf00b4155e24534037cae1')]:
    b=(pub/'site241'/fn).read_bytes()
    ck(fn,sha(b),h)
    for i,l in enumerate(b.decode('utf8').splitlines(),1):
        if re.search(r'argv\[|D=%s|cd "\$D"|start\.read|b02_start|t\.replace',l):say(fn,i,l[:160])
ck('after',sha(src.read_bytes()),sys.argv[1])
