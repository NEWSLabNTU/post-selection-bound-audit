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
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    patterns=['正式认可软件基准 Python 投影','职责直接指定你为 06 及 07 的受托执行保管岗','第四项仅指这份单的第 4 项','06 候选已固定，供统筹先审']
    seen=set()
    for n,b in enumerate(src.open('rb'),1):
        if n<35444 or not b.endswith(b'\n'):continue
        obj=json.loads(b)
        pl=obj.get('payload',{})
        if not isinstance(pl,dict) or pl.get('type') in ('custom_tool_call','function_call'):continue
        v=str(pl)
        for i,k in enumerate(patterns):
            if k not in v or i in seen:continue
            loc=v.index(k)
            excerpt=v[loc:loc+455].split('**D')[0].split('</input>')[0]
            log('ORDER_ID',i,n,obj.get('timestamp'),pl.get('type'),'original row sha',sha(b),excerpt)
            seen.add(i)
    log('SCOPE first exact phrases in own thread only, positions',sorted(seen),'no other conversation, no authorization inferred')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
