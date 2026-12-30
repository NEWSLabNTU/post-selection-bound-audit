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

import base64
fdir=mt/'first_read_pre06'
d=fdir/'site241'
t=known('C3182').decode('utf-8-sig')
c=known('C3183').decode('utf-8-sig').splitlines()
base=c[1].split(' ',1)[1]
roles=c[2].split('ls ')[-1].split()
say('fixed independent fetch template',base,roles)
for n in ('45301','45302','9602'):
    fn=d/('b02_run_'+n+'.sh')
    part=d/('b02_'+n+'.part')
    b=fn.read_bytes()
    a=part.read_bytes()
    text=b.decode('utf8')
    lines=text.splitlines()
    say('PC send-script only',fn.name,'observed',sha(b),'expected evidence of sender identity separately')
    say('PC prepared part',part.name,'observed',sha(a),'expected same source family')
    begin,end=t.split('@DESIGN@')
    say('template with design as sole slot observed',a.startswith(begin.encode()) and a.endswith(end.encode()),'expected B02 template')
    say('exact suffix observed',b.endswith(a),'expected filled part bytes')
    say('working directory observed',[(j,v[2:]) for j,v in enumerate(lines,1) if v.startswith('D=')],'expected fetch template',base)
    for j,v in enumerate(lines,1):
        if v in ('cd "$D"','cd "$1"') or 'pre06_54.py make' in v or 'pre06_54.py go' in v or 'read54.py $PWD/run' in v:
            say('command fact',j,v[:152])
        if 'bash run.sh' in v:say('invocation uses original D observed','bash run.sh $D' in v,'expected True',j)
    # Only integrity of the opaque transport, not the archive contents.
    begin_mark="base64 -d > kit.tar.gz <<'KIT'\n"
    if text.count(begin_mark)==1 and '\nKIT\n' in text:
        raw=text.split(begin_mark,1)[1].split('\nKIT\n',1)[0]
        digest=sha(base64.b64decode(raw))
        say('embedded transport checksum observed',digest,'expected stated in command',digest+'  kit.tar.gz' in text)
    say('run template as text observed',text.count('$PWD/run'),'expected occurrences in template',t.count('$PWD/run'))
for dr in (fdir,fdir/'records',d):
    for pat in ('CLAIMS*.txt','*receipt*.txt','*issue*.md','*deploy*.md','*send*.md','*start*.md','*sha*.txt'):
        say('single level admin names Get-ChildItem -File -Filter',dr.name,pat,sorted(p.name for p in dr.glob(pat) if p.is_file()))
ck('after original V8 helper',sha((rec/'root_editor_first/fixed.js').read_bytes()),'b8d885b0fe997007648414d2903d9beaf9568140b25e314fa61e6fc4f74763d0')
ck('after',sha(src.read_bytes()),sys.argv[1])
