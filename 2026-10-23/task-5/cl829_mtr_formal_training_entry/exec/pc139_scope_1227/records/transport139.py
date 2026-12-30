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
from collections import Counter
count=Counter()
for i,b in snapshot():
    if i<=33811:continue
    obj=json.loads(b)
    p=obj.get('payload') or {}
    if not isinstance(p,dict):continue
    k=(obj.get('type'),p.get('type'),p.get('role'),p.get('name'))
    count[k]+=1
    if (b'PREP_CARDS_AND_NONLABEL_ID' in b or b'codex_delegation' in b or i<33831):
        say('raw index',i,obj.get('timestamp'),k,list(p.keys()),len(b),'order',b'PREP_CARDS_AND_NONLABEL_ID' in b)
say('raw counts',count)
ck('script after',sha(src.read_bytes()),sys.argv[1])
