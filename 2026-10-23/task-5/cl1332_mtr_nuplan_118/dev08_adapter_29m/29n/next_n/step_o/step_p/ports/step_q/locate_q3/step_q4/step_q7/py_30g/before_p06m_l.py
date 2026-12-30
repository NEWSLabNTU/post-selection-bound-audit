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
    from types import ModuleType
    from datetime import datetime
    msg=pair(H/'P06_MEASURE_30L.md','6ddc18f021f43038a6e8ab5d339c4d15a82189f1743d3fceea4acaa39d889075','5af3a0547ff583021d3b5256dc61a2798c1438c3dd598b6687fccea3ea604ab2')
    lines=msg.splitlines()
    command=lines[6]
    start='2026-12-30T14:30:00+08:00'
    until='2026-12-30T15:30:00+08:00'
    real='/home/thsxw/cl829_mtr_scoring/desk_f3_30k_01/ACCESS_LOG.md'
    realpin='c20ee9a14f96221b27ca12a7f757c89f196bd40ec4ee984d8fd701def8827b3a'
    eq('path string identity only',sha(real.encode()),realpin)
    ds={k:(path[3:].replace(chr(92),'/'),h) for k,role,path,h in (r.split(' | ') for r in lines if ' | sha | ' in r or ' | exec | ' in r)}
    eq('bound count',len(ds),35)
    eq('plan only',[r for r in lines if ' | plan | ' in r],['C7750 | plan | P06_JOIN_30J.P1-P3'])
    p={k:pin(T/path,h) for k,(path,h) in ds.items()}
    def mod(k):
        a=ModuleType(k)
        exec(compile(p[k],k,'exec',dont_inherit=True),vars(a))
        return a
    pack=mod('C9069')
    eq('exact command',command,pack.COMMAND)
    eq('exact original request',ds['C9207'],(pack.DEST,'40449877ecd723aa4df2bd2b4371f9ca44ea80aae9e38dc566dc40dc0d5dbb8c'))
    eq('all source pins independently named',all(tuple(t) in ds.values() for t in pack.SOURCES.values()),True)
    parts={k:p[next(r for r,v in ds.items() if v==tuple(t))] for k,t in pack.SOURCES.items()}
    eq('source count',len(parts),15)
    raw=p['C9207']
    for k,c in [('C8928','C8929'),('C9130','C9131'),('C9043','C9044'),('C9150','C9151')]:
        pair(T/ds[k][0],ds[k][1],ds[c][1])
    eq('template',pack.template(parts)==p['C9042'],True)
    eq('confirmed actual request',pack.bind(p['C9042'],ds['C9042'][1],real,realpin)==raw,True)
    eq('help first',raw.splitlines()[0],b'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('no GPU compute',pack.config(parts)[0]['env']['CUDA_VISIBLE_DEVICES'],'')
    eq('graded prior exercise','合计 37 项通过' in p['C9043'].decode('utf-8-sig'),True)
    eq('prior contract','未发' in p['C9043'].decode('utf-8-sig'),True)
    eq('root',Path.cwd(),T)
    eq('log identity, never opened',real.encode() in raw and b'Never open it' in raw,True)
    eq('slot text','十四时三十分至十五时三十分左闭右开' in lines[3],True)
    for j,x in enumerate(p['C9229'].decode('utf-8-sig').splitlines(),1):
        if 'PASS' in x or '40449877' in x: log('independent review',j,x[:270])
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    seen=[]
    for n,b in enumerate(src.open('rb'),1):
        if n<38265 or not b.endswith(b'\n'): continue
        data=json.loads(b)
        ev=data.get('payload',{})
        if not isinstance(ev,dict):continue
        item=ev.get('item') if ev.get('type')=='item_completed' else ev
        if '本单正式交出 241 共用短口' in str(ev.get('output','')) and 'P06_MEASURE_30L.md' in str(ev.get('output','')):
            log('order handover row',n,data['timestamp'])
        if not isinstance(item,dict) or item.get('type') not in ('exec_command_end','command_execution','CommandExecution'):continue
        cmd=item.get('command','')
        if isinstance(cmd,list) and cmd:cmd=cmd[-1]
        if 'ssh_log.py 10.4.42.241 --script' in str(cmd) and 'P06_JOIN_30J.sh' in str(cmd):seen.append(n)
    eq('prior submit in session',seen,[])
    eq('no local issuance receipt',(Z/'issued_p06m_l.json').exists(),False)
    logdir=(T/ds['C8715'][0]).parent/'ssh_log'
    ids=sorted(int(x.name.split('_')[0]) for x in logdir.iterdir() if re.match(r'^\d+_',x.name))
    n=1+sum(q.is_dir() for q in logdir.iterdir())
    log('number only',ids[-4:],'next',n,'expected no previous use under this grant')
    eq('next unique',n,ids[-1]+1)
    eq('unused',n in ids,False)
    eq('after P12 return',n>12900,True)
    for k in ('C9207','C8715'):
        eq('pre-send '+k,sha((T/ds[k][0]).read_bytes()),ds[k][1])
    now=datetime.now().astimezone()
    log('time',now.isoformat(),'expected',start,until)
    eq('valid slot',datetime.fromisoformat(start)<=now<datetime.fromisoformat(until),True)
    log('SUMMARY only this administrative call now authorized. Original wrapper records own number. No other log contents touched.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
