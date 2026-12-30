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
def bound(loc,expected):
    f=root/loc;b=f.read_bytes()
    ck(str(f),sha(b),expected)
    return b.decode('utf-8-sig')
def admin(loc,h):return json.loads(bound(tc/'records'/loc,h))
owner=admin('owner_cards_bytes27.json','cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f')
ck('C2002',owner['userMessage'],'01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc')
question=json.loads(owner['raw'].splitlines()[1])[0]
ck('scope','原岗只读核对卡和磁盘余量' in question['question'],True)
ck('CARD27 answer',question['answer'],'同意，代转这次只读清点')
roles=admin('roles_cards_bytes27.json','e3964813a481df24701e8ca3f45484fc7c8cbdf6fadb11514821d1bac56f0f55')
matched=[r for r in roles if r['id']==sid]
say('C2008 observed',matched,'expected for preparation: current original 139 assignment')
code=bound('cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
for n,l in enumerate(code.splitlines(),1):
    if 'HOSTS' in l or 'REFUSED host' in l:say('C1925',n,'observed',l.strip(),'expected for preparation: original authorized host 139')
pattern=re.compile(r'(?<![\w.])(?:\d{1,3}\.){3}139(?!\d)|(?<![A-Za-z0-9])139(?![0-9])|CARD27|PREP_CARDS_AND_NONLABEL_ID',re.I)
count={};n=0;last=0;hits=[];primary=0
for i,b in snapshot():
    last=i
    if b'"user_message"' not in b[:200] and b'"message"' not in b[:200]:continue
    event=json.loads(b)
    p=event.get('payload',{})
    if not isinstance(p,dict):continue
    t=p.get('type');role=p.get('role','')
    if t=='user_message':body=p.get('message','')
    elif t=='message' and role in ('user','developer','assistant'):
        a=p.get('content',[])
        if not isinstance(a,list):continue
        body='\n'.join(m.get('text','') for m in a if isinstance(m,dict))
        if role!='user' and '<codex_delegation>' not in body[:400]:continue
    else:continue
    if not isinstance(body,str):continue
    n+=1
    key=t+'/'+role;count[key]=count.get(key,0)+1
    body=body.split('**核对纪律')[0].split('**D 检索范围')[0]
    if 'PREP_CARDS_AND_NONLABEL_ID_20261227' in body:primary=i
    matches=list(pattern.finditer(body))
    if not matches:continue
    snippets=[]
    for m in matches:
        if m.start()>0 and any(w in body[max(0,m.start()-25):m.start()] for w in ['sha256:', 'SHA-256:']) and not m.group().endswith('139岗'):continue
        snippets.append(body[max(0,m.start()-65):m.end()+68].replace('\n',' '))
    hits.append((i,event.get('timestamp'),key,snippets[:6]))
say('input envelope count (including mirrored events)',count,'lines',1,last,'current dispatch envelope',primary)
say('observed possible original assignment/withdrawal/conflict or CARD27 request references',len(hits),'expected before proposal: affirmative current original 139 role and route, no conflicts or repeats')
for h in hits:say(*h)
ck('script after',sha(src.read_bytes()),sys.argv[1])
