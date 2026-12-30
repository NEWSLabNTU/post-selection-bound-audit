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
    p=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    rows=[]
    for i,raw in enumerate(p.open('rb'),1):
        if i<38265 or not raw.endswith(b'\n'):continue
        row=json.loads(raw)
        ev=row.get('payload',{})
        if not isinstance(ev,dict):continue
        v=ev.get('input') if ev.get('type')=='custom_tool_call' else ev.get('output')
        if isinstance(v,str) and (v.startswith("await eval(load(\"runit7\"))('before_30l'") or 'SyntaxError: Invalid regular expression flags' in v[:240]):
            log('RAW',i,row.get('timestamp'),ev.get('call_id'),repr(v[:1000]))
            rows.append([i,ev.get('call_id'),v])
    log('STATUS',str(Z/'before_30l.txt'),(Z/'before_30l.txt').exists(),str(Z/'issued_30l.json'),(Z/'issued_30l.json').exists())
    log('NAME LIST',repr([x.name for x in Z.iterdir() if '30l' in x.name.lower()]))
    log('SOURCE SHA',sha((W/'before_30l.py').read_bytes()))

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
