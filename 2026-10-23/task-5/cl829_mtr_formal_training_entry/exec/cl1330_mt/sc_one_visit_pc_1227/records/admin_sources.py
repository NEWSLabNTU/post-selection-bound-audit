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

from collections import Counter
selected=Counter()
with session.open('rb') as fd:
    for i,b in enumerate(fd,1):
        if i>31441:break
        if b'"type":"response_item"' not in b[:110]:continue
        if not any(token in b for token in (b'12741',b'12715',b'EXIT_2026100',b'EXIT_seed_',b'EXIT_seed{',b'EXIT_{seed}',b'HANDED_2026100')):continue
        payload=json.loads(b)['payload']
        if payload.get('type')=='message' and payload.get('role')=='assistant' and payload.get('phase')=='final_answer':
            s=' '.join(k.get('text','') for k in payload.get('content',[]))
            for l in s.splitlines():
                if re.search('12741|12715|HANDED|EXIT_|[A-Z_0-9]+\\.md',l):
                    say('prior admin reference',i,l[:430])
        if payload.get('type') not in ('custom_tool_call','function_call'):continue
        s=payload.get('input',payload.get('arguments',''))
        for a in re.findall(r'EXIT_[A-Za-z0-9_{}%.$-]{3,40}\.json',s):selected[a]+=1
say('earlier command templates only',selected.most_common(20))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
