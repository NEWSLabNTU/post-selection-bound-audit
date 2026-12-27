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
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
say('Codex single current source',session)
def interval():
    # No other directories or sessions. Seek tail, never decode past turns or tool output.
    marker='原 241 岗，首读和合并行政已核收，交还确认。'.encode()
    marker2='已核原拒，仅表头缺出处。'.encode()
    rows=[]
    with session.open('rb') as h:
        end=h.seek(0,2)
        offset=max(0,end-16*1024*1024)
        h.seek(0)
        skipped=0
        while h.tell()<offset:
            skipped+=h.read(min(offset-h.tell(),1024*1024)).count(b'\n')
        if offset:
            skipped+=h.readline().count(b'\n')
        first=None
        for i,b in enumerate(h,skipped+1):
            if h.tell()>end or not b.endswith(b'\n'):
                break
            if b[:43]<b'{"timestamp":"2026-12-26T16:42:00':
                continue
            if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180]:
                if first is None: first=i
            if marker2 in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180]:
                say('correction marker at',i)
            if b'"type":"response_item"' not in b[:110]:continue
            if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
            e=json.loads(b)
            p=e['payload']
            if p.get('type') not in ('custom_tool_call','function_call'):continue
            cmd=p.get('input',p.get('arguments',''))
            rows.append((i,e['timestamp'],p['name'],cmd))
    say('dispatch marker line',first,'end byte',end,'scanned through line',i)
    return [x for x in rows if first is None or x[0]>=first]

for i,t,name,cmd in interval():
    say(i,t,name,len(cmd),repr(cmd[:100]))
ck('after',sha(src.read_bytes()),sys.argv[1])
