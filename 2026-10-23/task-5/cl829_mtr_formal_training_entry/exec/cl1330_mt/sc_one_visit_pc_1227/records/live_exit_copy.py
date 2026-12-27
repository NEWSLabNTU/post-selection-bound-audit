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
with session.open('rb') as f:
    for i,line in enumerate(f,1):
        if i<33235:continue
        if i>=33244:break
        e=json.loads(line)
        p=e.get('payload',{})
        if i==33235:call=p.get('call_id')
        if call and p.get('call_id')==call:
            say('L',i,line.decode('utf8').rstrip('\r\n'))
ck('after',sha(src.read_bytes()),sys.argv[1])
