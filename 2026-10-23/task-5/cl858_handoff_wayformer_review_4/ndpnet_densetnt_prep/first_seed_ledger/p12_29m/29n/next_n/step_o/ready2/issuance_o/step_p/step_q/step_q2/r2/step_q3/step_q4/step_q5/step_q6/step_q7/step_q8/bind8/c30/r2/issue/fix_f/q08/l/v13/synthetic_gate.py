"""P12 ND Q12 local-only fault isolation. No input reader. Load only pinned numerical functions. Do not alter thresholds."""
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS']: os.environ[key]='1'
import sys,hashlib,types,collections,ast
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
src=ROOT/r"cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/v13/w6/rev/fit_n_r3.py"
exec(compile(pinned(src,"6187122cb55f1fe7475567a92e9e566351eb2a7ffa90d89428284440f0b4e1c0"),str(src),"exec"),f.__dict__)
print("PC",sys.version.split()[0],"numpy",np.__version__,"F0-29 synthetic only. Each trial fits one original five-fold packet sequence, unmodified joint grid and gates, no student fits.")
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

# Same single witness; no traceback, frame or raw exception.
def run():
    assert sys.version_info[:3]==(3,9,13) and np.__version__=='2.0.2'
    v=test(2,101)
    p=f.packet(v,1,0,'NDPNet')
    s=p.arms['S']
    z=p.choices['S']
    i=19
    base=f.priors(v,1)[0]
    row=v.rows[i]
    origin=row.native/1000.
    Y=np.concatenate((origin[None],origin+row.delta/1000.))
    raw=f.C.gains(Y,0,origin[None]-(z['lam']*base[z['alpha']][i])[None])[0,1:]
    pick=int(np.argmax(raw))
    a=s.prior_mm[i]
    geo=np.hypot(*a.T).mean()-np.hypot(*(a-row.delta).transpose(2,0,1)).mean(1)
    want=(True,27,27,27,True,True,False,True,False,True,True,True)
    got=(bool(p.keep[i]),int(s.j[i]),pick,int(np.argmax(geo)),
         raw[pick].tobytes()==s.original_score[i].tobytes(),bool(raw[pick]==z['tau']),
         bool(raw[pick]>z['tau']),bool(geo[pick]>z['tau']),bool(s.act[i]),
         not bool(s.move_mm[i].any()) and s.executed_position[i]==-1,
         s.raw_mm[i].tobytes()==row.delta[pick].tobytes(),
         s.score[i].tobytes()==geo[pick].tobytes())
    print('training, winners, original, equality, gates, act, displacement, raw, geometry',got,'expected',want)
    assert got==want
    def use(path,pin,name,**env):
        tr=ast.parse(pinned(path,pin))
        tr.body=[n for n in tr.body if isinstance(n,ast.FunctionDef) and n.name==name]
        assert len(tr.body)==1
        exec(compile(tr,str(path),'exec'),env)
        return env[name]
    physical=use(src.parents[3]/'w6/rev/chain_i.py','417831045759b9f4de45214a008a4114b45f9cffd23fa13e14e729e6d613a95d','physical',np=np,require=need)
    check=use(src.with_name('f029.py'),'5719dc2e76f1c7e2a1b8110e60774b0cae2f4ff07f905cfff3d27369eb628f91','check',
              packet=NS(c=NS(physical=physical),TAGS=('06','07','08'),ALPHAS=f.K.ALPHAS),
              np=np,need=need,NAMES=('NDPNet','DenseTNT'),link=NS(blocks=NS(GRID=(1,2,3,5,7,10,15,20))))
    cell=NS(name='NDPNet',records=[v.rows],keys=v.d.window_id,live=tuple(range(101)))
    check(cell,[(key,None,y) for key,y in zip(cell.keys,v.target)],p,0,1)
    print('f029.check on same packet observed PASS expected PASS')
try:run()
except BaseException as exc:
    print('failed',type(exc).__name__)
    sys.exit(1)
