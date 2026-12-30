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

import difflib
old=known('C3090')
refusal=known('C3091').decode('utf-8-sig').splitlines()
ck('flags',[l for l in refusal if l.startswith('flags:')],['flags: 1'])
ck('only issue',[l.split('…')[0] for l in refusal if l.startswith('line ')],['line 13: digest '+tab['C3095'][1][:12]])
ck('prior decision',refusal[-1],'RESULT: REFUSE')
s=old.decode('utf8').splitlines(True)
ck('tag pins',sum(l.startswith('C3114 | sha | ') and l.rstrip().endswith(tab['C3095'][1]) for l in s),1)
ck('bound target on original L13',(s[12].count(tab['C3095'][1]),s[12].count('[C3113][C3116]'),s[12].count('[C3114]')),(1,1,0))
t=s.copy()
t[12]=t[12].replace('[C3113][C3116]','[C3113][C3114][C3116]')
ck('changed lines',[i for i,(l,r) in enumerate(zip(s,t),1) if l!=r],[13])
ck('lossless',sha((''.join(t[:12]+[t[12].replace('[C3114]','')]+t[13:])).encode()),sha(old))
p=home/'CUSTODY_STOP_CITED_28.md'
f=rec/'citation_dir28.diff'
raw=''.join(t).encode()
diff=''.join(difflib.unified_diff(s,t,fromfile=tab['C3090'][0].name,tofile=p.name,n=1)).encode()
for dest,data in [(p,raw),(f,diff)]:
    with dest.open('xb') as fw:ck(dest.name+' write',fw.write(data),len(data))
    ck(dest.name+' readback',sha(dest.read_bytes()),sha(data))
ck('after',sha(src.read_bytes()),sys.argv[1])
