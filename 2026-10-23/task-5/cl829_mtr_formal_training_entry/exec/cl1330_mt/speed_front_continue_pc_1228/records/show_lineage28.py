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
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
def snapshot():
    if not session.is_file():
        say('session source observed unavailable expected own record for evidence',session)
        return
    with session.open('rb') as h:
        lim=h.seek(0,2);h.seek(0)
        say('own record',session, 'snapshot bytes',lim)
        for i,b in enumerate(h,1):
            if h.tell()>lim or not b.endswith(b'\n'):break
            yield i,b

for name in ('lineage28.py','sources28.py'):
    f=rec/name
    raw=f.read_bytes()
    say('original',name,sha(raw))
    for i,l in enumerate(raw.decode('utf8').splitlines(),1):
        if i>=35:say(name,i,repr(l))
say('Get-ChildItem -Force -LiteralPath',rec,'| Select-Object -ExpandProperty Name')
say('Path.iterdir',sorted(x.name for x in rec.iterdir()))
for i,b in snapshot():
    if i<35379 or b'a36782' not in b or b'IndentationError' not in b or b'"response_item"' not in b[:132]:
        continue
    x=json.loads(b)
    if x['payload'].get('type') not in ('custom_tool_call_output','function_call_output'):continue
    say('original event',i,x['payload'].get('type'),x['payload'].get('call_id'))
    with (rec/('original_event_'+str(i)+'.jsonl')).open('xb') as dst:dst.write(b)
    say('event sha',sha(b))
    say(x['payload'].get('output',''))
    break
ck('after',sha(src.read_bytes()),sys.argv[1])
