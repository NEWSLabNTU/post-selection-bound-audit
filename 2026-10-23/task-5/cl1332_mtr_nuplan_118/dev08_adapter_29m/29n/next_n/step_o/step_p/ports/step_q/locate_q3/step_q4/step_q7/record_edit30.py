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
    session=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    for i,raw in enumerate(session.open('rb'),1):
        if i<33645 or not raw.endswith(b'\n'): continue
        evt=json.loads(raw)['payload']
        if not isinstance(evt,dict):continue
        if evt.get('type')=='custom_tool_call' and "text(load('src:receive_id7.py').split" in evt.get('input','') and "zero_id30" in evt.get("input","") and 'record_edit30' not in evt['input']:
            log('INPUT',i,evt['input'])
            put(Z/'editor_id30'/'lookup.js',evt['input'].split(';text(load(')[-1].join(['text(load(','\n']).encode())
        if evt.get('type')=='custom_tool_call_output' and "TypeError: Cannot read properties of undefined (reading 'split')" in str(evt.get('output','')) and "exec_main.mjs:4:102" in str(evt.get('output','')):
            log('OUTPUT',i,evt['output'])
            put(Z/'editor_id30'/'first.json',raw)
            break
    log('RAW request in file',W/'receive_id7.py')
    for j,line in enumerate((W/'receive_id7.py').read_bytes().decode().splitlines(),1):
        if j<16 or j>=92:log('RAW',j,line)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
