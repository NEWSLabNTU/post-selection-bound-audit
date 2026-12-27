from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('session',os.environ.get('CODEX_THREAD_ID'),sid)
p=rec/'make_held_r2.py'
b=p.read_bytes()
say('Python',sys.version)
say('script length',len(b),'SHA-256',sha(b))
say('source lines 1,2',b.splitlines(keepends=True)[:2])
x=b.splitlines(keepends=True)[30]
say('line 31',len(x),repr(x))
say('offset 494 to 536',x[494:537].hex(' '))
say('offset of e5',[i for i,c in enumerate(x) if c==0xe5])
try:say('line 31 utf8',x.decode('utf8'))
except UnicodeError as e:say('Unicode error',repr(e))
say('original records/make_held_r2.txt exists', (rec/'make_held_r2.txt').exists())
say('r2 markdown exists', (home/'HANDOFF_HELD_PC_r2.md').exists())
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
say('source',session)
with session.open('rb') as h:
    h.seek(max(0,h.seek(0,2)-1024*1024))
    h.readline()
    for row in h:
        if b'"type":"response_item"' in row[:110] and b'tool_call_output' in row[:222] and b'Non-UTF-8 code starting' in row and b'make_held_r2.py' in row:
            item=json.loads(row)
            payload=item['payload']['output']
            orig=payload if isinstance(payload,str) else json.dumps(payload,ensure_ascii=False)
            say('first tool output',item['timestamp'],orig)
            with (rec/'make_held_r2_first.txt').open('xb') as t:t.write(orig.encode('utf8'))
            break
ck('after',sha(src.read_bytes()),sys.argv[1])
