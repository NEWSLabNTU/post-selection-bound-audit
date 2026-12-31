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


# Same frozen synthetic samples as nd_fit_gate_r2. Compare raw data at the exit
# site even if the previous version threw. Check the actual candidate consumer.
old=f
import ast
def helpers(p,h,names,**extra):
    tree=ast.parse(pinned(Path(p),h))
    tree.body=[n for n in tree.body if getattr(n,"name","") in names or (isinstance(n,ast.Assign) and any(getattr(a,"id","") in names for a in n.targets))]
    scope=dict(np=np,need=need,require=need,**extra)
    exec(compile(tree,str(p),"exec"),scope)
    return NS(**{k:scope[k] for k in names})
c=helpers(r"cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\fast30p\train30p\w6\ND\t5\cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py","417831045759b9f4de45214a008a4114b45f9cffd23fa13e14e729e6d613a95d",['physical','TAGS','ALPHAS'])
blocks=helpers(r"cl1329_keyan11/primary_29a/block_29g/blocks_29g.py","f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4",['GRID'])
facade=NS(c=c,TAGS=c.TAGS,ALPHAS=c.ALPHAS)
check=helpers(r"cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\v13\w6\rev\f029.py","5719dc2e76f1c7e2a1b8110e60774b0cae2f4ff07f905cfff3d27369eb628f91",['check','NAMES'],packet=facade,link=NS(blocks=blocks)).check
f=types.ModuleType('candidate')
newfit=Path(r"cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\v13\w6\rev\fit_n_r3.py")
exec(compile(pinned(newfit,'6187122cb55f1fe7475567a92e9e566351eb2a7ffa90d89428284440f0b4e1c0'),str(newfit),'exec'),f.__dict__)
stats=collections.Counter()
def prev(v,a):
    try:
        pkt=old.packet(v,a,0,'NDPNet')
        stats['old_ok']+=1
        return pkt.choices,pkt.arms
    except ValueError as exc:
        if str(exc)!='winner-or-gate-mismatch':raise
        tb=exc.__traceback__
        while tb.tb_frame.f_code is not old.packet.__code__:tb=tb.tb_next
        info=tb.tb_frame.f_locals
        stats['old_mismatch']+=1
        return info['choices'],info['arms']
for seed,n in [(c,101) for c in (2,3,4,5,6,7,8,9,10,11,12,13)]+[(14,100),(15,100)]:
    v=test(seed,n)
    cell=NS(keys=v.d.window_id,name='NDPNet',records=(v.rows,),live=tuple(range(n)))
    bank=[(None,None,t) for t in v.target]
    for fold in range(5):
        choices,arms=prev(v,fold)
        packet=f.packet(v,fold,0,'NDPNet')
        check(cell,bank,packet,0,fold)
        stats['new_ok']+=1
        assert repr(choices)==repr(packet.choices)
        for k,arm in arms.items():
            actual=packet.arms[k]
            for field in ('act','move_mm')+(('j','executed_position') if k in ('S','Sdonor') else ()):
                assert getattr(arm,field).tobytes()==getattr(actual,field).tobytes()
        s=packet.arms['S']
        assert arms['S'].original_score.tobytes()==s.original_score.tobytes()
        stats['checked_rows']+=n
        if seed==2 and fold==1:
            print('reference row 19 gate observed,expected',s.act[19],False,'original,geometry,tau',s.original_score[19],s.score[19],packet.choices['S']['tau'])
print("observed",dict(stats),"expected old_ok=53 old_mismatch=17 new_ok=70 checked_rows=7060. identical choices, flags, menu indices and executed vectors compared before old rejection.")
assert (stats['old_ok'],stats['old_mismatch'],stats['new_ok'],stats['checked_rows'])==(53,17,70,7060)
print("Scope strictly synthetic. Does not identify Q12's original failure or test the rest of the full run.")
