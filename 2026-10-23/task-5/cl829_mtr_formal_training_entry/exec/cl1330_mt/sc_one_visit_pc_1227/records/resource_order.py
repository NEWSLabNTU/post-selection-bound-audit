from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('session',os.environ.get('CODEX_THREAD_ID'),sid)
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
say('Source',session)

import traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
prefix='续原本机派发第三稿，不是现场指令'
end='最终只在我另给正式实办单后一次执行。'
def values(x):
    if isinstance(x,dict):
        for v in x.values():yield from values(v)
    elif isinstance(x,list):
        for v in x:yield from values(v)
    elif isinstance(x,str):yield x
with session.open('rb') as f:
    for i,b in enumerate(f,1):
        if i<=32697 or prefix.encode() not in b or end.encode() not in b:continue
        v=json.loads(b)
        if v['payload'].get('type') in ('function_call','custom_tool_call','function_call_output','custom_tool_call_output'):continue
        for s in values(v):
            if prefix in s and end in s:
                segment=s[s.index(prefix):s.index(end)+len(end)]
                say('own session',i,'UTC',v['timestamp'],'line-sha',sha(b))
                say(segment)
                break
        else:continue
        break
ck('after',sha(src.read_bytes()),sys.argv[1])
