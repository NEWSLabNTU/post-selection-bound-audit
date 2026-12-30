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
    for k,(p,h) in {"C5018":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/make_7.py","0bfa4b43a365f334f25c155bbcc000731e37701c293725a5258fca1bc591e30b"],"C5019":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/verify_7.py","065f1acd694bed48a438c15fd506c261d80e6a6caaad8aadca6fff0e1ed56ba6"]}.items():
        rows=pin(T/p,h).decode('utf-8-sig').splitlines()
        for i,r in enumerate(rows):
            if any(x in r for x in ('4063','a4b4367f82530c0f','inner.json','basis_','scope7','CLOSE_LOCK')):
                for j in range(max(0,i-1),min(len(rows),i+3)):log('L',k,j+1,rows[j][:470])
    for p in (O/'records/basis_current_o.txt', O/'records/scan_current_o.txt'):
        b=p.read_bytes()
        log('local contact record',p,sha(b))
        for i,r in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if any(x in r for x in ('C4063 | sha |','a4b4367f82530c0f','INNER_06','INNER_6','INNER_O','INNER06')): log('MATCH',p.name,i,r[:410])
    log('SCOPE original PC control identities only. No listing outside own controls.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
