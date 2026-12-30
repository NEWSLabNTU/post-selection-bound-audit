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
    pair(H/'P06_CL149_INSTALL_30A.md','9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc','23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d')
    log('L12 original plan',repr((W.parent/'step_30a/PLAN_ENV149.md').read_text(encoding='utf-8-sig').splitlines()[11]))
    for f in [W/'HANDOFF_ENV149.md',W/'CLAIMS_HANDOFF_ENV149.txt',Z/'gate_HANDOFF_ENV149.txt']:
        b=f.read_bytes()
        log(f.name,sha(b))
        s=b.decode('utf-8-sig')
        if f.suffix=='.md':
            log('title and time',s.splitlines()[:4])
            for i,l in enumerate(s.splitlines(),1):
                if l.startswith('C3352 '):log('C3352 original',i,repr(l),'fields',repr(l.split('|')))
        else:
            if f.name.startswith('gate_'):s=json.loads(s)['output']
            for i,l in enumerate(s.splitlines(),1):
                if 'C3352' in l or l.startswith(('flags:', 'RESULT:', 'draft sha256 after fill:')):log(f.name,i,repr(l))
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
