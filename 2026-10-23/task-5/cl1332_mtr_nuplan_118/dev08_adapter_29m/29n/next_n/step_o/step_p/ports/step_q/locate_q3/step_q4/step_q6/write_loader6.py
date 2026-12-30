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
    old=pin(W.parent/'accept_paths_iso.py','4a992f8b43553c42ba3f750e2f31c96dd5ee151bd4504186e2967089b8fe931d').decode('utf-8')
    new=old
    for a,b in [('W=Path(__file__).resolve().parent\n','W=Path(__file__).resolve().parent.parent\n'),
                ("Z=W/'records'","Z=W/'step_q6'/'records'"),
                ('obj.__loader__=Ext(k,p)','obj.__loader__=Ext(k,p)\n                    obj.__loader__.path=p')]:
        eq('source locus '+repr(a),new.count(a),1)
        new=new.replace(a,b)
    diff=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'accept_paths_iso.py','step_q6/accept_posix6.py'))
    log('DIFF\n'+diff)
    put(Z/'loader6.diff',diff.encode())
    put(W/'accept_posix6.py',new.encode())
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
