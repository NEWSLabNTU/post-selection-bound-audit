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
say('source scope expected: historical original administrative grants, resource wrapper names and return, no research evidence or remote streams')
for i,b in snapshot():
    if i>33848:break
    if b'"response_item"' not in b[:140]:continue
    if i in (321,3977,4438,21084,25575):
        p=json.loads(b)['payload']
        x=p.get('output','')
        if not isinstance(x,str):x=json.dumps(x,ensure_ascii=False)
        say('historical delegation',i,x.split('**核对纪律')[0].split('**D 检索范围')[0][:1900])
    elif (21084<i<21364 or 25575<i<25890 or i in (282,4156,7073,7502,7613,7699,11339,11414,11423,12883)) and (b'"custom_tool_call"' in b[:180] or b'"function_call"' in b[:180]):
        p=json.loads(b)['payload']
        s=p.get('input',p.get('arguments',''))
        names=sorted(set(re.findall(r'(?i)[a-z_0-9.-]*(?:ssh|139|gpu|resource|collect|host|space|probe|snapshot|admin)[a-z_0-9.-]*\.(?:py|sh|ps1|md|txt|json)\b',s)))
        if names:say('admin route names only',i,names[:18])
    elif 25575<i<25890 and b'"message"' in b[:200]:
        p=json.loads(b)['payload']
        if p.get('role')!='assistant':continue
        for a in p.get('content',[]):
            for x in a.get('text','').splitlines():
                if '139' in x and any(w in x for w in ('归还','交回','交还','无人','已退','时段','结束','不再','退回','无在途','释放','原口','撤回','收回')):
                    say('admin reply extract',i,x[:260])
ck('script after',sha(src.read_bytes()),sys.argv[1])
