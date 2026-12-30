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
    # Prior approved bytes only. No remote operation, log lookup or observation.
    original={
     "C7105": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt",
      "9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312"
     ],
     "C7106": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
      "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
     ],
     "C7107": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py",
      "339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"
     ],
     "C7108": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt",
      "1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b"
     ],
     "C7111": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py",
      "5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ]
    }
    data={k:pin(T/rel,h) for k,(rel,h) in original.items()}
    eq('old P12 components',len(data),6)
    for k,b in data.items():
        log('FILE',k,'len',len(b),'sha256',sha(b))
        for i,row in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if (k=='C7106' and i<=5) or k=='C7105' and i in (8,9) or k=='C7107' and row.startswith('def ') or k=='C7108' and i>len(b.splitlines())-5:log(k,i,row)
    log('SCOPE reuse only. Future slot, number, window, instrument return and resource truth are unassigned.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
