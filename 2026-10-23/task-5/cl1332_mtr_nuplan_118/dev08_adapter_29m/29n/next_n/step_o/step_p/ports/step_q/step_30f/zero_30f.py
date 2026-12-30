from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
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
    s=pair(H/'OBSERVE_P12_ND_30F.md','d2c39bcb66edd811ae476e6dd77afa498dad2f37cd76cbfdd2521c1c8982a08c','d3ccc808a8bf1966d3437683538fec0ee18454447a0428707a98100ea74d090a')
    for i,row in enumerate(s.splitlines(),1):log(i,row)
    from datetime import datetime
    log('WORKSTATION time',datetime.now().astimezone().isoformat())
    for i,raw in enumerate(Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb'),1):
        if i<34849 or not raw.endswith(b'\n'):continue
        row=json.loads(raw)
        event=row.get('payload',{})
        if not isinstance(event,dict):continue
        if '优先立即一次，供 NDPNet 即刻入场排额用' in str(event) and event.get('type') not in ('custom_tool_call','function_call'):
            log('HANDOFF',i,row.get('timestamp'),event.get('type'))
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
