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
def clean(s):
    s=re.sub(r'(?i)[a-z0-9]{30,}', '[pin]',s)
    s=re.sub(r'(?i)(?:[a-z]:|T5)?[/\\][^ ，。；\]\)）\n]*?(?:private|restricted|sealed|custody_27|handoff02)[^ ，。；\]\)）\n]*','[protected]',s)
    s=re.sub(r'(?<!\w)[+-]?\d+\.\d+(?:[eE][-+]?\d+)?','[fraction]',s)
    return s
ck('operator',os.environ.get('CODEX_THREAD_ID'),sid)
for key in ['speed_custody_pc_1227','sc_one_visit_pc_1227','same_scope_r2_pc_1227','speed_pc_1227','speed_join_pc_1227','speed_route_pc_1227']:
    path=mt/key
    say('SEEN exact desk',key,path.is_dir(),'expected only if part of prior work')
    if path.is_dir():
        for f in sorted(path.iterdir()):
            if f.is_file() and f.suffix.lower()=='.md' and not re.search('research|truth|private|sealed',f.name,re.I):
                say('desk-name only',key,f.name)
for i,b in snapshot():
    if i<25750 or b'"response_item"' not in b[:125]:continue
    if b'"message"' in b[:160]:
        p=json.loads(b)['payload']
        if p.get('role')!='assistant' or p.get('phase')!='final_answer':continue
        s='\n'.join(item.get('text','') for item in p.get('content',[]) if isinstance(item,dict))
        names=sorted(set(re.findall(r'(?i)(?:HANDOFF|STOP|PREP|RESULT|CARD27|DELIVERY|REPORT|INVENTORY|CLOSE|DESK|RECEIPT|PLAN|SC|AUDIT|ACCEPT)[A-Za-z0-9_]+\.md',s)))
        if i>=33847:continue
        say('admin reply',i,names,clean(s[:108]).replace('\n',' '))
    if i>34278 and b'"send_message_to_thread"' in b[:300] and b'"function_call_output"' in b[:180]:
        x=json.loads(b)['payload'].get('output')
        if isinstance(x,str):say('latest instruction',i,clean(x.split('<input>')[-1][:120]))
ck('script after',sha(src.read_bytes()),sys.argv[1])
