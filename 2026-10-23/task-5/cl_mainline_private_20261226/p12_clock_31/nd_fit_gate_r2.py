# Diagnostic v2: original traceback ends inside need(x,s), not packet. Inspect the packet frame.
# Scope unchanged: same 70 synthetic fits, no policy edits, same numerical code. First failure is in records/nd_fit_gate.txt.
"""P12 ND Q12 local-only fault isolation. No input reader. Load only pinned numerical functions. Do not alter thresholds."""
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS']: os.environ[key]='1'
import sys,hashlib,types,collections,traceback
from types import SimpleNamespace as NS
from pathlib import Path
import numpy as np
ROOT=Path.cwd()
def need(x,s):
    if not x: raise ValueError(s)
def pinned(p,h):
    raw=p.read_bytes()
    d=hashlib.sha256(raw).hexdigest()
    print(p.name,"observed",d,"expected",h)
    assert d==h
    return raw
shim=types.ModuleType('link_n')
shim.need,shim.pinned,shim.NS,shim.ROOT=need,pinned,NS,ROOT
sys.modules['link_n']=shim
f=types.ModuleType('nd_local')
src=ROOT/r"cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py"
exec(compile(pinned(src,"e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"),str(src),"exec"),f.__dict__)
print("PC",sys.version.split()[0],"numpy",np.__version__,"F0-29 synthetic only. Each trial fits one original five-fold packet sequence, unmodified joint grid and gates, including student input preparation, not student fits.")
# Accepted: ordinary packet. Counterexample of interest: original grid-selected tau exactly on a training row,
# same argmax but opposite decision in the second implementation.
def test(seed,n):
    rng=np.random.default_rng(seed)
    axis=tuple('sim%05d'%i for i in range(n))
    data=rng.normal(size=(n,29))
    data[:,20]=rng.uniform(0,15,n)
    native=np.cumsum(rng.normal([.45,.05],[.15,.10],size=(n,30,2)),axis=1)
    err=np.linspace(.2,1,30)[None,:,None]*(.09*data[:,None,0:2]+.28*rng.normal(size=(n,1,2)))+.06*rng.normal(size=(n,30,2))
    target=(native-err)*1000
    rows=[]
    for i in range(n):
        delta=(np.linspace(.2,1,30)[None,:,None]*rng.normal(0,.15,(31,1,2))+rng.normal(0,.04,(31,30,2)))
        y=(native[i]+delta).astype(np.float32).astype(np.float64)
        origin=native[i].astype(np.float32).astype(np.float64)
        rows.append(NS(x=data[i],native=origin*1000.,delta=(y-origin)*1000.,positions=tuple(range(31)),actions=tuple(range(31)),fold=i%5))
    t=f.calibrate(rows,target,axis,np.arange(n))
    return t
counts=collections.Counter()
first=None
for seed,n in [(c,101) for c in (2,3,4,5,6,7,8,9,10,11,12,13)]+[(14,100),(15,100)]:
    v=test(seed,n)
    for fold in range(5):
        try:
            pkt=f.packet(v,fold,0,'NDPNet')
        except ValueError as ex:
            if str(ex)!='winner-or-gate-mismatch':raise
            tb=ex.__traceback__
            while tb.tb_frame.f_code is not f.packet.__code__:tb=tb.tb_next
            h=tb.tb_frame.f_locals
            s,i,k,z=h['s'],h['i'],h['k'],h['choices']['S']
            x,y,tau=s.original_score[i],h['values'][k],z['tau']
            key=('gate' if k==s.j[i] and (x>tau)!=(y>tau) else 'other',bool(x==tau),bool(v.d.fold[i]!=fold))
            counts[key]+=1
            case=(seed,n,fold,i,int(k),int(s.j[i]),z['grid'],float(x),float(y),float(tau),bool(x>tau),bool(y>tau),bool(v.d.fold[i]!=fold))
            if first is None:
                print("first (seed,n,fold,i,k,stored_k,grid,x,y,tau,x>tau,y>tau,train)",case)
                first=case
        else:
            counts[('packet returned',)]+=1
print("observed packet outcomes",dict(counts),"expected trials",70,"observed",sum(counts.values()))
assert sum(counts.values())==70
print('A synthetic mismatch establishes a reachable failure site, never a claim on Q12 protected data.')
