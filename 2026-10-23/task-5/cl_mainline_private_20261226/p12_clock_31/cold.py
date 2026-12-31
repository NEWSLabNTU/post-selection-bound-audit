"""PC cost only. No scenario, label, process or ledger access."""
from pathlib import Path
from fractions import Fraction as Q
import sys, time, os, hashlib
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name]="3"
import numpy as np
base=Path(__file__).resolve().parents[2]/"cl1329_keyan11"
files=(
("mechanism_common_r16_synth_1228/exact16.py","377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"),
("mechanism_common_r16_synth_1228/book16.py","6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"),
("primary_29a/plane_29d_r2/plane_29d.py","2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"),
("primary_29a/block_29g/blocks_29g.py","f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"),
("primary_29a/block_29g/reduce_29g.py","596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"),
("primary_29a/p12_29h/paired_h.py","27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"))
for fn,h in files:
    path=base/fn
    got=hashlib.sha256(path.read_bytes()).hexdigest()
    print(fn,'actual',got,'expected',h)
    if got!=h: raise RuntimeError("source changed")
    sys.path.insert(0,str(path.parent))
import paired_h as old
plane=old.plane
print(sys.version, np.__version__)
N,axis,seeds,worlds,live=2000,5858,3,4,3247
ids=old.schedule(axis)
print('draw matrix observed',ids.shape,'expected',(N,axis))
assert ids.shape==(N,axis)
# All zeros, the shortest standard path. No fit iterations, no Gram inversion,
# all roots cached. Measure a cold two-column + five-column profile pair.
m=812
u=np.zeros((m,30,2))
c=tuple(map(int,np.bincount(ids[0],minlength=axis)[:m]))
cols=[('pG.x',True,u),('pG.y',True,u),('W',False,u),('alpha.D',False,u),('alpha.T',False,u)]
blocks=[plane.block(u,cols[:j],c) for j in (2,5)]
tick=time.perf_counter()
start=time.process_time()
for j,x in enumerate(blocks):
    res=old.reduce.execute(x,bool(j))
    lo=old.reduce.accept(x,res)
    print('columns',len(x.names),'point/floor observed',res.point,lo,'expected 0 0')
    assert res.point==lo==0
cpu=time.process_time()-start
wall=time.perf_counter()-tick
print('synthetic_zeros_warm_root_only seconds actual wall cpu',wall,cpu,'n=',m,'single Python thread. No station timing implied.')
# Deterministic collision bound. Features are bucket counts 0 / 1 / 2+.
# Gi[s,t] = 3 * 1(same bucket at coordinate i) - 1. Dot products of Gi
# computed via 3x3 count tables. For any m-coordinate subset S, repeated
# projected counts agree in all m buckets, so sum_k multiplicity_k^2
# <= ||sum_{i in S} Gi||_F^2 / (4*m*m) <= (b*m*m + H*m)/(4*m*m).
# H = max_i sum_j max(0, dot(Gi,Gj)-b), diagonal included.
# Cauchy then gives >= 4*N*N*m/(b*m+H) distinct count vectors.
# Empty and point vectors may each save one call. Applies also with infinite cache.
# Per-draw cost is for all positions, including the zero-weight ones.
# f(m) = 4*N*N*m*m/(b*m+H) is convex. Sum over <=4 blocks using Jensen.
cnt=np.stack([np.bincount(x,minlength=axis) for x in ids]).T
p=np.ascontiguousarray(cnt==0,dtype=np.float32)
q=np.ascontiguousarray(cnt==1,dtype=np.float32)
del cnt
np0=p.sum(1).astype(np.int64)
np1=q.sum(1).astype(np.int64)
np2=N-np0-np1
nr=np0**2+np1**2+np2**2
bs=tuple(range(10000,28001,1000))
mx={b:0 for b in bs}
for i in range(0,axis,256):
    a=slice(i,i+256)
    # All inner-product inputs binary, all partial sums <=2000, exactly representable.
    x,y,z,w=[(A[a]@B.T).astype(np.int64) for A,B in ((p,p),(p,q),(q,p),(q,q))]
    e=np0[a,None]-x-y
    h=np1[a,None]-z-w
    f=np0[None,:]-x-z
    g=np1[None,:]-y-w
    j=np2[a,None]-f-g
    C=9*(x*x+y*y+z*z+w*w+e*e+h*h+f*f+g*g+j*j)-3*(nr[a,None]+nr[None,:])+N*N
    for b in bs:
        mx[b]=max(mx[b],int(np.max(np.maximum(0,C-b).sum(1))))
for l in [live]:
    # Subtract at most 2*l for empty and point. Min over all partitions.
    z,b=max((Q(4*N*N*l*l,b*l+4*mx[b])-2*l,b) for b in bs)
    nb=-(-z.numerator//z.denominator)*seeds*worlds
    print('assumed_n/live',axis,l,'b,H',b,mx[b],'lower cold window pairs',nb,'equiv812',nb/m)
    print('deadline_seconds',86400,'s_per_812_budget_even_ignoring_fit',86400*m/nb,'PC_cheap_clock_linear_hours',nb/m*cpu/3600, 'CPU_factor_vs_budget',nb/m*cpu/86400)
    print('buckets restrict only identical integer counts. Duration is an estimate, NOT a guaranteed wall-time bound.')
