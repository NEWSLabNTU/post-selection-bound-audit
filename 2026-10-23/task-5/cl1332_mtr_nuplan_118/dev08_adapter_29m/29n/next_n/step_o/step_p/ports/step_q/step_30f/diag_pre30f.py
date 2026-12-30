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
    # Administrative raw diagnostic only. Do not apply, open the bound budget, or send.
    for name,src,a,b in [('signed order',H/'OBSERVE_P12_ND_30F.md',44,61),
                         ('prior local template',W.parent/'step_30e/before_30e.py',33,99),
                         ('first attempt',W/'before_30f.py',33,102)]:
        body=src.read_bytes()
        log('RAW',name,src,sha(body))
        for i,line in enumerate(body.decode('utf-8-sig').splitlines(),1):
            if a<=i<=b:log(name,i,line)
    for index,line in enumerate(Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb'),1):
        if index<34897 or not line.endswith(b'\n'):continue
        event=json.loads(line)
        p=event.get('payload',{})
        if not isinstance(p,dict): continue
        if p.get('type')=='custom_tool_call':
            raw=p.get('input','')
            if "let old=load('src:before_30e.py')" in raw and raw.startswith('let d=load('):
                log('RAW builder',index,event.get('timestamp'),raw.split('.replace(d.C3900')[0])
        if p.get('type')=='message' and p.get('role')=='assistant' and '共用短口现在交还' in str(p.get('content')):log('RAW handback',index,event.get('timestamp'))
    log('SCOPE print raw first attempt, original lines and builder event. No fixing, new validation of a field, or station use.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
