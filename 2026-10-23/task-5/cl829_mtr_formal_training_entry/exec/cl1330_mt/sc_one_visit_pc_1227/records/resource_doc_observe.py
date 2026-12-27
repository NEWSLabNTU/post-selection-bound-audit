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
for p in [home/'PLAN_BOUND_RESOURCE_27.md',rec/'paper_PLAN_BOUND_RESOURCE_27.txt',rec/'mock_resource.py',rec/'mock_resource_bound.py',rec/'check_resource.py',rec/'check_resource_bound.py']:
    b=p.read_bytes()
    say(p,sha(b))
    for i,line in enumerate(b.decode('utf8').splitlines(),1):
        if p.name=='paper_PLAN_BOUND_RESOURCE_27.txt' or (p.name.startswith('check_resource') and i in (20,23,92)):say(i,line)
say('directory command',r'Get-ChildItem -LiteralPath . -Filter *BOUND_RESOURCE_27*')
say('members',list(home.glob('*BOUND_RESOURCE_27*')))
with session.open('rb') as f:
    for i,b in enumerate(f,1):
        if i<=32887 or b'call' in b[:240]:continue
        s=b.decode()
        if '收到生成器停报，已独核 binding_raw.txt' in s and '若已按上述执行则不要重复。' in s:
            say('dispatch',i,sha(b),s[s.index('收到生成器停报，已独核 binding_raw.txt'):s.index('若已按上述执行则不要重复。')+len('若已按上述执行则不要重复。')])
            break
say('after',sha(src.read_bytes()))
