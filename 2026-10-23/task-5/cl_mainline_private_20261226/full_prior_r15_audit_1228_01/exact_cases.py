"""python -B exact_cases.py, synthetic known optima only"""
from hashlib import sha256
from pathlib import Path
exp='1b43956ae975b5f00b61a5035d7bc8546427be445c74b937aa40305330aef27e'
a=sha256(Path(__file__).with_name('witness.py').read_bytes()).hexdigest()
print('kernel observed',a,'expected',exp);assert a==exp
from witness import *
print(sys.version,np.__version__,'seed 12281801, single CPU; stored binary64 input')
rng=np.random.default_rng(12281801)
def check(name,x,y):
    print(name,'observed',x,'expected',y)
    assert x==y
p=np.array([[2.,2.],[0.,1.],[0.,.5]])
X=np.column_stack((p[:,0],np.zeros(3)))
Y=np.array([[0,2.],[0.,0.],[0.,0.]])
N=np.tile([0.,1.],(3,1))
R=p*.5;Sx=R*[1.,0.];Sy=R*[0.,1.]
Z=X*0.
thin=np.stack([X,Y,N,Z,Z,Z,Z,Z],axis=-1)[:,None]
full=np.concatenate((thin,np.stack([Sx,Sy],axis=-1)[:,None]),axis=-1)
t0=time.perf_counter()
w=Proof(thin,R[:,None],range(3),True)
v=Proof(full,R[:,None],[0,1,2,8,9],True)
# aggregate exactly repeated types; equivalent to 300 scenes, 5 folds and 30 duplicate frames
c0=np.full(3,100,dtype=np.int64); draws=rng.multinomial(300,[1/3]*3,size=2000).astype(np.int64)
print('original 3 row example; scene multiplicity 100 per type on sample; identical frames compressed')
mins=[];nfull=0
for i,c in enumerate([c0,*draws]):
    # On the more frequent line, use a signed fraction, rounded to zero in fixed point.
    z=Z[:,None].copy();t=int(min(c[1:]))
    if t:
        z[1,0,1]=t/c[1];z[2,0,1]=-t/c[2]
    opt=F(t,4*int(c.sum()))
    m,n=w.cert(c,z,audit=i<15);m/=int(c.sum())
    m2,n2=v.cert(c,z,audit=i<15);m2/=int(c.sum())
    assert 0<=m<=opt and m2==0
    nfull+=m2>0
    mins.append((float(m),float(opt)))
    if i==0:print('thin certified, true, full certified, true',m,opt,m2,0)
A=np.array(mins[1:])
print('2.5pct certified reduced / exact reduced',np.quantile(A,.025,axis=0),'max analytic minus certified',max(A[:,1]-A[:,0]))
check('reduced lower>0 draws',sum(A[:,0]>0),2000)
check('full lower>0 including point',nfull,0)
print('counterexample seconds',time.perf_counter()-t0)
# preserve full optimality under exact dependence when the full optimum is positive
# two targets in a direction absent from the span, include 2^-600 and last-bit perturbation
def pair(name,A,y,q,free,opt,prefer=(),count=None,expect=None):
    A=np.array(A,float); y=np.array(y,float)
    A=A.reshape(len(y),-1,2,A.shape[-1]);y=y.reshape(len(y),-1,2)
    q=np.array(q,float).reshape(y.shape)
    p=Proof(A,y,free,True)
    if count is None:count=np.ones(len(y),dtype=np.int64)
    lo,d=p.cert(count,q,prefer,audit=True)
    val=lo/(int(count.sum())*len(y[0]))
    print(name,'L',float(val),'analytic',opt,'mask',d,'expect lower <= optimum',flush=True)
    assert 0<=val<=opt
    if expect!=None:assert val==expect
pair('exact singular; real gain',[[[1,2],[0,0]]],[[0,3]],[[0,1]],[0,1],3,expect=3)
pair('cone at boundary',[[[1,2],[0,0]]],[[-3,0]],[[-1,0]],[],3,expect=3)
pair('same columns freed',[[[1,2],[0,0]]],[[-3,0]],[[-1,0]],[0,1],0,expect=0)
pair('duplicate with opposite signs',[[[1,-2],[0,0]]],[[-3,0]],[[-1,0]],[],0,expect=0)
pair('cone active-set repair, correlated negative column',[[[1,-1],[0,1]]],[[1,1]],[[.75,.25]],[],0,expect=0)
pair('last ulp; exact fit w of order 2^52',[[[1.,1.],[1.,np.nextafter(1.,2.)]]],[[0,1]],[[0,1]],[0,1],0,expect=0)
pair('tiny 2^-600',[[[2.**-600],[0.]]],[[1,0]],[[1,0]],[0],0,expect=0)
pair('third distinct by 2^-51; huge signed fit',[[[1,0,1],[0,1,1]],[[0,0,2.**-51],[0,0,0]]],[[0,0],[1,0]],[[0,0],[1,0]],[0,1,2],0,expect=0)
pair('draw drops only distinguishing scene',[[[1.,1.],[0.,0.]],[[0,1],[0,0]]],[[0,2],[1,0]],[[0,1],[1,0]],[0,1],2,count=np.array([2,0],dtype=np.int64),expect=2)
pair('all zero columns',[[[0,0],[0,0]]],[[1,0]],[[1,0]],[0,1],1,expect=1)
# random objective and arbitrary near-feasible proposals. Verify witnesses on the original dyadic columns, not the Gram route
for i in range(120):
    A=rng.normal(size=(8,4,2,10)); A[...,8]=.5*A[...,0]
    A[...,9]=A[...,1] if i%2 else A[...,2]*2**-20
    if i%3==1:A[1:,...,7]=0
    if i%4==1:A[...,6]*=2.**-600;A[0,0,0,6]=.03
    c=rng.multinomial(8,np.ones(8)/8).astype(np.int64)
    if i==5:c[0]=10001
    y=rng.normal(size=(8,4,2));z=unit(rng.normal(size=y.shape))
    P=Proof(A,y,[0,1,2,8,9],True)
    lo,inf=P.cert(c,z,audit=True)
    assert lo<=fixed(c,ade_up(y))
print('120 integer row-level witness checks expected pass. All passed')
print('RESULT: PASS')