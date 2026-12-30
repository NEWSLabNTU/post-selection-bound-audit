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
for i,b in snapshot():
    if i>33848:break
    if i in [7633,11024,11112]:
        s=json.loads(b)['payload']['output']
        if isinstance(s,str):
            for m in re.finditer(r'(?:PC_OFF_139|EXCEPTION_139|OWNER_139)\.txt',s):say('admin references',i,s[m.start()-25:m.end()+72])
    if i==21106:
        s=json.loads(b)['payload']['input']
        for j,l in enumerate(s.splitlines(),1):
            if j in (3,4,5,10,11,18,19,20,21,22,23) or 'deliver(' in l:say('historical caller',i,j,l[:320])
    if i==25598:
        s=json.loads(b)['payload']['input']
        for j,l in enumerate(s.splitlines(),1):
            if j in (3,4,5,8,9):say('historical latest admin caller',i,j,l[:290])
    if i>=25604 and b'"send_message_to_thread"' in b[:325] and b'"function_call_output"' in b[:140]:
        x=json.loads(b)['payload']['output']
        if isinstance(x,str):
            x=x.split('**核对纪律')[0].split('**D 检索范围')[0]
            if re.search(r'139|原机(?:已|不)|权限收回|撤销本岗|终止原岗|回收账号|停用账号|移交账号|撤回权限|撤回本岗|取消本岗|CARD27',x):
                say('recent potential assignment or withdrawal',i)
f=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/contact08.py'
say('current local source',str(f),'sha observed',sha(f.read_bytes()),'expected matching historical caller if established')
for j,l in enumerate(f.read_text(encoding='utf-8-sig').splitlines(),1):
    if 12<=j<=26 or j in (1,28,29,34,35,36,37,38,39):say('transport',j,l)
ck('script after',sha(src.read_bytes()),sys.argv[1])
