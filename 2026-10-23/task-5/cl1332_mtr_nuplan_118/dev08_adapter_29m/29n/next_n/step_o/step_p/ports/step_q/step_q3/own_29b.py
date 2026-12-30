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
    root=T/'cl1332_mtr_nuplan_118'
    log('scope single level names only. No descendants. Expected discovery, missing receipt is not proof a job never ran.')
    dirs=('admin_29b','aux_28i','aux_nm_28j','aux_nm_28j_parent','aux_nm_28k','aux_nm_28k_format')
    for name in dirs:
        p=root/name
        log('directory',p,'observed=',p.is_dir(),'expected=locate legacy handoff if present')
        log('list command','Get-ChildItem -LiteralPath',str(p),'-File -Name -Filter *HANDOFF*')
        if p.is_dir():
            for f in sorted(p.iterdir()):
                if f.is_file() and (re.fullmatch(r'(?:CLAIMS_)?(?:HANDOFF|STOP|REPORT|RECEIPT|RETURN|DELIVERY)_[\w-]+\.(?:md|txt)',f.name,re.I) or (name=='admin_29b' and f.suffix in ('.txt','.md'))):
                    log('administrative name',f.relative_to(T))
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    # Use only prior messages, tool-call texts and branch assignment literal names. No drill-down in tool outputs.
    targets=('ORDER_ONCE_BY_KEEPER_29B','admin_29b','N08','N09','HANDOFF_NM_28K','HANDOFF_NM10','DISPATCH_N10_FORMAT_28K','PRIMARY_ASSEMBLY_29Q','AUX_RESUME_29Q')
    kinds={}; hits={}; n=0; start=None; end=None
    with src.open('rb') as f:
        for no,line in enumerate(f,1):
            if not line.endswith(b'\n') or no>31166: continue
            e=json.loads(line)
            t=e.get('timestamp','')
            if t<'2026-12-28T10:00:00':continue
            if e.get('type')!='response_item':continue
            p=e.get('payload',{})
            kind=p.get('type')
            if kind=='message' and p.get('role') in ('assistant','user'):
                kind=p['role']; data=' '.join(str(s.get('text','')) for s in p.get('content',[]) if isinstance(s,dict))
            elif kind=='function_call_output' and '<codex_delegation>' in str(p.get('output',''))[:200]:
                kind='delegation';data=str(p['output'])
            elif kind in ('custom_tool_call','function_call'):
                kind='call';data=str(p.get('input',p.get('arguments','')))
            else:continue
            if not start:start=no
            end=no
            kinds[kind]=kinds.get(kind,0)+1
            found=[k for k in targets if k.lower() in data.lower()]
            if not found:continue
            n+=1
            for k in found:hits[k]=hits.get(k,0)+1
            log('event',no,t,kind,'keys',found,'sha',sha(line))
            if kind in ('assistant','delegation'):
                for frag in data.splitlines():
                    if any(x.lower() in frag.lower() for x in found):
                        log('admin excerpt',no,frag[:390])
    log('source',src,start,end,kinds,'expected original events. Names by message type only, no OS history inference.')
    for k in targets:log('key',k,'observed=',hits.get(k,0),'expected=prior assignment or receipt if previously present')
    log('matched events',n)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
