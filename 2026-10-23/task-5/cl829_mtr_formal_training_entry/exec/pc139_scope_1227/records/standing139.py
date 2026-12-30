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
p=root/'cl1254_139_mainline_candidates'
q=root/'cl1330_keyan10/mt'
w=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/contact08.py'
h='7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'
raw=w.read_bytes();ck('original contact sha (inbox L21106)',sha(raw),h)
ck('host original transport',"'thsxw@10.4.42.139',cmd" in raw.decode('utf-8-sig'),True)
ck('transport uses exclusive receipts',"open('xb')" in raw.decode('utf-8-sig'),True)
for f,h in [(p/'CLAIMS_DISPATCH_CL1254A_MTR139_r2.txt','202d5c3760afe507a396de0e5fbd7760f74007070ae92f516e5922ff1f1b6c50'),(p/'DISPATCH_CL1254A_MTR139_r2.md','de1a26eb7e89392894066751992f2487eca9732804880d5dff1294f9ef91ed43'),(p/'OWNER_CL1254.txt','4ca6506e22ee7c6cc997dcaef163799ce1f4e354e74fa6678daef06295ef6697'),(q/'EXCEPTION_139.txt','da8b85f01958faee072c379449c568f66dc5c9e2783393e134e87935e2bdb0b7'),(q/'OWNER_139.txt','9fd761610c2c28d8e87fc57782c889ccb3f9cf4c5e2a57808cb40ca762b3fe5c'),(root/'cl1324_keyan10/PC_OFF_139.txt',None)]:
    if not f.is_file():
        say('historical administrative source unavailable',f,'expected if relied on current file')
        continue
    b=f.read_bytes()
    if h:ck(str(f),sha(b),h)
    else:say('historical corroboration only',str(f),sha(b),'expected no independent pin asserted')
    v=b.decode('utf-8-sig').splitlines()
    if f.name.startswith('CLAIMS_'):
        ck('historic last',v[-1],'RESULT: PASS')
        ck('historic bound',[s.split()[-1] for s in v if s.lower().startswith('draft sha256 after fill:')],['de1a26eb7e89392894066751992f2487eca9732804880d5dff1294f9ef91ed43'])
    else:
        for n,x in enumerate(v,1):
            if x.startswith(chr(96)*3+'claims'):break
            if f.parent==p and re.search(r'139|权限|账户|账号|使用期|撤回|SSH|GPU|保留|回收|到期|有效期|终止|有效至',x,re.I):say(f.name,n,x[:400])
            if '退役' in x or '不恢复桌面' in x:say(f.name,n,x[-165:])
say('own incoming 139 administrative message clauses expected: any limits, revocation, transfer, expiry of resource access')
for i,b in snapshot():
    if b'"send_message_to_thread"' not in b[:320] or b'"function_call_output"' not in b[:180]:continue
    x=json.loads(b)['payload']['output']
    if not isinstance(x,str):continue
    x=x.split('**核对纪律')[0].split('**D 检索范围')[0]
    if '139' not in x and 'CARD27' not in x:continue
    if i>=33848:say('inbound now',i)
    for m in re.finditer(r'原账户|原账号|回收账户|回收账号|撤回|退役|到期|原口禁|停用|停机|有效期|使用期|使用权|禁用|禁接139|不再接139|账号|账户|access expi|revoke|retire|139 access|authority withdrawn',x,re.I):
        say('historical clause',i,x[max(0,m.start()-44):m.end()+52].replace('\n',' '))
ck('script after',sha(src.read_bytes()),sys.argv[1])
