"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/input_loc.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    log('raw session source',src,'available',src.is_file())
    if src.is_file():
        import mmap
        with src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
            log('size',len(m))
            for token in (b'DISPATCH_PRIMARY_29N.md',b'let orig=load("b:"+load',b'let orig=load(\\"b:\\"+load',b'29N. Mount metadata and this uid only.'):
                n=m.find(token)
                log('term',token,'position',n)
                if token.startswith(b'29N.') and n>=0:
                    m.seek(m.rfind(b'\n',0,n)+1)
                    rr=m.readline()
                    if b'response_item' in rr[:200]:
                        e=json.loads(rr).get('payload',{})
                        log('type',e.get('type'))
                        if e.get('type') in ('function_call','custom_tool_call'):
                            body=str(e.get('input',e.get('arguments','')))
                            log('input prefix',body[:175],'bytes',len(body))
                            if body.startswith('let orig=load("b:"') and len(body)<16000:
                                (W/'records/author_original_js.txt').open('x',encoding='utf8',newline='\n').write(body)
    me()
