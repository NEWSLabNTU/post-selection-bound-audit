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
    ds={"C9117":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/purpose06_k.py","9c35fd5363d6bc41710fbdd3ec697dbcd3d35ccabfd29ba8f6010aa819ce774d"],"C9130":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ISSUE_30K.md","9780d50ed45fe5ba56e4fabd0a0940670b09cd5272027f9ea2928096aa83ce6a"],"C9131":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ISSUE_30K.txt","229aa107f7f2fcc021f4c33f3b7f47c8d04c1b0e5483083f3a3d566e63bba981"],"C9132":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ISSUE_30K.txt","985324c2bab128f158429c9ea3ddd713e1bdb1c83e9276304bbb6d209a64957b"]}
    data={k:pin(T/p,h).decode('utf-8-sig') for k,(p,h) in ds.items()}
    log('SCOPE raw diagnostic only, no gate execution, issue, test or edit')
    for n,row in enumerate(data['C9117'].splitlines(),1):
        if n in (169,170,171):log('SOURCE',n,repr(row))
    for n,row in enumerate(data['C9130'].splitlines(),1):
        if row.startswith(('C9342 |','C9343 |','C9344 |')):
            log('CLAIM',n,repr(row))
            log('LITERAL BAR FIELDS',n,repr(row.split('|')))
    for k,d in [('RECEIPT',data['C9131']),('OUTPUT',json.loads(data['C9132'])['output'])]:
        for n,row in enumerate(d.splitlines(),1):
            if row.startswith(('C9343 ','claim C','claims:','flags:','RESULT:','draft sha256','C9342 ','C9344 ')):
                log(k,n,repr(row))
    for k,(p,h) in ds.items():eq('after '+k,sha((T/p).read_bytes()),h)
    log('Diagnostic output only. Original filing status remains REFUSE.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
