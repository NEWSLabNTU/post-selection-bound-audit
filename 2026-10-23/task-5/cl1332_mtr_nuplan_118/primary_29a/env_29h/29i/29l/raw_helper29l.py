"""P06 29L. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/raw_helper29l.txt').open('x',encoding='utf-8') as out:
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
    import mmap
    me()
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    with src.open('rb') as fh,mmap.mmap(fh.fileno(),0,access=mmap.ACCESS_READ) as mm:
        pos=mm.find(b'P06_P09_NEXT_29L.md')
        log('original source',str(src),pos,len(mm))
        mm.seek(mm.rfind(b'\n',0,pos)+1)
        for_call=None
        while mm.tell()<len(mm):
            at=mm.tell()
            ln=mm.readline()
            if not ln.endswith(b'\n') or b'response_item' not in ln[:200]:continue
            event=json.loads(ln)['payload']
            kind=event.get('type')
            if kind in ('function_call','custom_tool_call'):
                entry=event.get('input',event.get('arguments',''))
                if 'Select-Object -Last 25' in entry:
                    for_call=event.get('call_id')
                    log('raw call',at,for_call)
                    log(entry)
                    log('repr',repr(entry))
            if kind in ('function_call_output','custom_tool_call_output') and for_call is not None and for_call==event.get('call_id'):
                log('raw return',at)
                log(event.get('output'))
                break
    me()
