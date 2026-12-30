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

for f in [rec/'origins28.txt',rec/'origins28.py',rec/'check_front28.txt',rec/'document28_PLAN_FRONT_28.txt',rec/'plan_delta28.diff']:
    b=f.read_bytes()
    say('raw sha',f.name,sha(b),'lines',len(b.splitlines()))
    if f.name=='origins28.py':
        for i,l in enumerate(b.decode().splitlines(),1):
            if i>=71:say(i,l)
    if f.name=='origins28.txt':
        for i,l in enumerate(b.decode().splitlines(),1):
            if i>=35 and not 'readback formal' in l:say(i,l)
    if f.name=='check_front28.txt':
        for i,l in enumerate(b.decode().splitlines(),1):
            if 'terminal observed' in l or 'unchanged objects observed' in l or 'decision observed' in l or 'only intended review negative' in l or l.startswith('RESULT:'):say(i,l)
ck('after origins28.py',sha((rec/'origins28.py').read_bytes()),'44821f48f8bcd3f1a033977ab3df5cb329ec0851e1fc82604a99545aa6073a2f')
say('command Get-ChildItem -LiteralPath',str(rec),'-Force | Select-Object -ExpandProperty Name')
say('Path.iterdir single level',sorted(x.name for x in rec.iterdir()))
for i,b in snapshot():
    if i<35380:continue
    if b'CONTINUE_MTR_BOTH_LOCAL_20261228' in b and b'"response_item"' in b[:132]:
        e=json.loads(b)['payload']
        if e.get('type')=='function_call_output':say('own order event',i)
    if b'9ad813' in b and b'approved stage observed' in b and b'"response_item"' in b[:132]:
        e=json.loads(b)['payload']
        if e.get('type')=='custom_tool_call_output':
            say('own first output event',i)
            with (rec/('origin_event_'+str(i)+'.jsonl')).open('xb') as fh:fh.write(b)
            say('original raw event sha',sha(b))
            break
ck('after',sha(src.read_bytes()),sys.argv[1])
