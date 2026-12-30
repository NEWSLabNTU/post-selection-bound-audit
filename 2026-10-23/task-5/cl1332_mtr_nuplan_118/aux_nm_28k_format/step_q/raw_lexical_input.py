from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[2]
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    first=31373
    log('source',src,'from',first,'own tool event input and matching output only')
    seen_id=None
    with src.open('rb') as f:
        for i,line in enumerate(f,1):
            if i<first or not line.endswith(b'\n'):continue
            item=json.loads(line)
            if item.get('type')!='response_item':continue
            p=item.get('payload',{})
            if p.get('type')=='custom_tool_call':
                s=p.get('input','')
                if s.startswith('eval(load("lines"))([[9570,9510,8'):
                    seen_id=p.get('call_id')
                    log('original input',i,seen_id,repr(s))
                    log('untouched input begin')
                    log(s)
                    log('untouched input end')
            if seen_id and p.get('type') in ('custom_tool_call_output','function_call_output') and p.get('call_id')==seen_id:
                log('original output',i,p.get('call_id'),repr(p.get('output')))
                log('untouched output begin')
                log(p.get('output'))
                log('untouched output end')
                break
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
