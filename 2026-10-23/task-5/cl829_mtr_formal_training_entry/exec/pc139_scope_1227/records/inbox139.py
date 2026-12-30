from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='PREP_CARDS_AND_NONLABEL_ID_20261227'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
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
from datetime import datetime,timezone,timedelta
say('PC time',datetime.now(timezone(timedelta(hours=8))).isoformat())
ck('own thread',os.environ.get('CODEX_THREAD_ID'),sid)
pat=re.compile(r'(?<!\d)(?:\d{1,3}\.){3}139(?!\d)|(?<![A-Za-z0-9])139(?!\d)|CARD27|PREP_CARDS_AND_NONLABEL_ID',re.I)
r=tc/'FOUR_ROLES_20261226_2030.md'
b=r.read_bytes()
ck('C2003',sha(b),'5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b')
say('C2003 observed lines with 139 in text', [i for i,x in enumerate(b.decode('utf-8-sig').split(chr(96)*3+'claims')[0].splitlines(),1) if pat.search(x)],'expected for independent evidence: explicit authorization')
n=0;match=[];after=[];last=0;oldtool=[];ownorders=[]
for i,b in snapshot():
    last=i
    if b'"response_item"' not in b[:140]:continue
    if b'"send_message_to_thread"' in b[:300]:
        e=json.loads(b);p=e['payload']
        if p.get('type')!='function_call_output' or p.get('name')!='send_message_to_thread':continue
        n+=1
        x=p.get('output','')
        if not isinstance(x,str):x=json.dumps(x,ensure_ascii=False)
        x=x.split('**核对纪律')[0].split('**D 检索范围')[0]
        if i>33848:after.append(i)
        if 'PREP_CARDS_AND_NONLABEL_ID_20261227' in x:ownorders.append(i)
        h=list(pat.finditer(x))
        if h:
            match.append(i)
            say('inbox',i,e['timestamp'],'hits',len(h),'snippet',[x[max(0,m.start()-38):m.end()+40].replace('\n',' ') for m in h[:4]])
    elif i<33848 and (b'"custom_tool_call"' in b[:180] or b'"function_call"' in b[:180]) and b'139' in b:
        p=json.loads(b)['payload']
        if p.get('type') not in ('custom_tool_call','function_call'):continue
        text=p.get('input',p.get('arguments',''))
        if not isinstance(text,str):continue
        if re.search(r'(?<!\d)(?:\d{1,3}\.){3}139(?!\d)|(?i:ssh[_a-z0-9.]{0,24}139\b)|\b139(?:岗|原口|原路|机器)',text):
            oldtool.append(i)
say('inbound transport observed',n,'events, matching 139 or CARD27',match,'expected for proposal: independent 139 grant + route')
say('current order indices',ownorders,'subsequent incoming delegations',after,'expected one current and no conflicting or duplicate delegation')
say('historical local invocation input references to explicit address ending 139 / 139 wrapper or role, indices only',oldtool,'for orientation only, no previous command can confer access')
say('lines',1,last)
ck('script after',sha(src.read_bytes()),sys.argv[1])
