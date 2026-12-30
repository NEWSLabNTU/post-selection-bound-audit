from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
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
    a=pin(W/'diag_join_j_e1.py','508a973e110379fe5b14f9d1a1fad19e847a9d460a4c574d6d80079b10da00c5')
    r=pin(Z/'terminal_diag_join_j_e1.txt','e749da4c60d5ba7fc5df2344fdec63e7e66c345431f299f3c387f0fba7c43bc7')
    log('terminal',json.loads(r)['output'])
    for i,v in enumerate(a.decode().splitlines(),1):
        if 36<=i<=42:log('source',i,v)
    log('pre-output file',str(Z/'diag_join_j_e1.txt'),'exists', (Z/'diag_join_j_e1.txt').exists())
    log('SCOPE pre-execution syntax error in diagnostic tool only. No assessment under test.')
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    for i,raw in enumerate(src.open('rb'),1):
        if i<37590 or not raw.endswith(b'\n'):continue
        event=json.loads(raw).get('payload',{})
        if not isinstance(event,dict) or event.get('type') not in ('function_call_output','custom_tool_call_output'):continue
        body=str(event.get('output') or '')
        if 'Cannot find path' in body and 'diag_join_j_e1.txt' in body:
            log('prior terminal',i,body[:2300])
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
