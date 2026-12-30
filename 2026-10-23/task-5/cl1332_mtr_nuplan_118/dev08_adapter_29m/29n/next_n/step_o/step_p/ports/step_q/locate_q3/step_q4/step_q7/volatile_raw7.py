from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
R=O/'ready2_link_r2'
A=O/'ready2'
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
    log('RAW V8 stored names and types received',sys.argv[2:])
    for d in [W,Z]:log('RAW path',d,'names',sorted(p.name for p in d.iterdir()))
    log('RAW own session id',__import__('os').environ.get('CODEX_THREAD_ID'))
    p=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    log('RAW session',str(p),p.is_file())
    if p.is_file():
        for i,b in enumerate(p.open('rb'),1):
            if i<32954 or not b.endswith(b'\n'):continue
            row=json.loads(b)
            v=row.get('payload',{});v=v if isinstance(v,dict) else {}
            if v.get('type') not in ('custom_tool_call','custom_tool_call_output','function_call','function_call_output'):continue
            body=str(v.get('input',v.get('arguments',v.get('output',''))))
            if any(k in body for k in ['test7a','Cannot convert undefined or null to object','zero_close7','sources_close7']):
                log('RAW',i,len(body),v.get('type'),body[:95],body[-90:])
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
