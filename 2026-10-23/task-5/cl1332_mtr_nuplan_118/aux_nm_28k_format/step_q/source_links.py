from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[2]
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
    import ast
    p={
     "C3744": [
      "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py",
      "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"
     ],
     "C3747": [
      "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
      "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
     ],
     "C3765": [
      "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/ledger.py",
      "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"
     ],
     "C3780": [
      "cl1332_mtr_nuplan_118/aux_nm_28k/noise06_window.py",
      "d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495"
     ]
    }
    # Source only, no imports or re-testing. Map existing consumers of the in-memory returns.
    for k,(name,digest) in p.items():
        b=pin(T/name,digest)
        s=b.decode('utf-8-sig')
        tree=ast.parse(s)
        for n in ast.walk(tree):
            if isinstance(n,(ast.ClassDef,ast.FunctionDef)):
                log(k,'defined',n.name,n.lineno,n.end_lineno,'expected=discover already implemented boundaries')
        for i,line in enumerate(s.splitlines(),1):
            if k=='C3744' or k=='C3780' and i<=145 or k=='C3747' and (i<=30 or 69<=i<=178) or k=='C3765' and i<105:log(k,i,line)
    eq('source-side binding inspection count',len(p),4)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
