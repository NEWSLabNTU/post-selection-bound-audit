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


# Raw diagnostic only. No reading source files through the failed helper.
rawdir=rec/'root_editor_first'
rawdir.mkdir()
previous={}
for line,b in snapshot():
    if line<36357 or b'"response_item"' not in b[:132]:continue
    ev=json.loads(b)['payload']
    if ev.get('type') in ('custom_tool_call','function_call'):
        previous[ev.get('call_id')]=(line,b,ev)
    if ev.get('type') not in ('custom_tool_call_output','function_call_output'):continue
    if b'Invalid regular expression flags' not in b:continue
    if ev.get('call_id') not in previous:continue
    i,inp,src0=previous[ev['call_id']]
    s=src0.get('input',src0.get('arguments',''))
    if 'droute28' not in s:continue
    for title,raw in [('event.jsonl',inp+b),('original.js',s.encode())]:
        with (rawdir/title).open('xb') as f:f.write(raw)
        say(title,sha(raw))
    say('own source rows',i,line)
    say('original',s)
    say('observed',ev.get('output'))
    break
ck('after',sha(src.read_bytes()),sys.argv[1])
