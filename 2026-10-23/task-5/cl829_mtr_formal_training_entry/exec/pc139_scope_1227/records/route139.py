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
ck('own thread',os.environ.get('CODEX_THREAD_ID'),sid)
say('Scope observed: prior 139 resource and last administration caller, PC source only. Expected original transport name, path, role and active restrictions.')
for i,b in snapshot():
    if i>25603:break
    if b'"response_item"' not in b[:140] or not (b'"custom_tool_call"' in b[:180] or b'"function_call"' in b[:180]):continue
    p=json.loads(b)['payload']
    s=p.get('input',p.get('arguments',''))
    if not isinstance(s,str):continue
    if i==21106 or i==25598:
        for j,l in enumerate(s.splitlines(),1):
            if re.search(r'contact08|^import |^(from |import )|ssh|def |subprocess|\.py\b|statvfs|(^|\W)df\s|^root|^home|^[a-z_]+\.write|\.sh|\.cmd|nvidia|([Ss]et|[Pp]ush)-Location',l,re.I):say('admin issue source',i,j,l[:350])
    elif re.search(r"""store\(['"](?:mtbase|q|mtsh)['"],""",s):
        for l in s.splitlines():
            if re.search(r'(cl829_mtr|cl1311_mtr|link=|/order139|/receive08|\$[btp]=)',l) and '241' not in l:say('base',i,l[:300])
    elif i in (21124,25603):
        say('prior handback',i,s[:53],re.findall(r'T5[/\\][A-Za-z0-9_./\\-]+',s))
ck('script after',sha(src.read_bytes()),sys.argv[1])
