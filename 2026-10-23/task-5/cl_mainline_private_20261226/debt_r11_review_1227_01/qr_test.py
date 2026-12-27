"""Synthetic arithmetic tests, no study data. Same 2000 multinomial draws for both evaluations.
A single repeated pair of scenes is enough to test the hand example against all fixed weights.
The target is an exact signed linear combination of two available columns.
Work on the original floating-point columns, not the rounded basis.
"""
import numpy as np, sys,hashlib
from pathlib import Path
code=Path(r'cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.py').resolve()
src=code.read_bytes()
assert hashlib.sha256(src).hexdigest()=='bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75'
l=src.decode('utf-8').splitlines()
exec('\n'.join(l[8:14]+l[17:36]).replace('os.path.abspath(__file__)','str(code)'))
print(sys.version.split()[0],np.__version__, 'solver import',hashlib.sha256(src).hexdigest())
F=30; e=np.eye(5); draws=np.random.default_rng(271211).multinomial(2,[.5,.5],size=2000)
print('ordered unique draws',np.bincount(draws[:,0]),'expect total',2000)
def setup(a,k,b):
    # The signed witness is exactly plus and minus a power of two.
    A=np.full((2*F,5,2),0.)
    t=np.tile(np.r_[np.zeros(k),np.tile([1,-1],(F-k)//2)],2)
    a=float(a); hi=np.nextafter(a,np.inf)
    A[:,0,0]=np.where(t==1,hi,a)
    A[:,2,0]=np.where(t==-1,hi,a)
    u=np.column_stack([b*t,0*t])
    w=np.array([b/(hi-a),0,-b/(hi-a),0,0])
    assert np.array_equal(move(A,w),u)
    return u,A,w
def sample(u,X):
    out=[]
    for k in (1,0,2):
        c=np.repeat([k,2-k],F)
        w,p=fit(u,X,(3,4),w=e[3],c=c)
        low,g=floor_of(u,X,w,(3,4),c,v=u)
        out.append((k,p,low,p-low,g))
    return np.array(out)
for b in [2.**-5,2.**-6,2.**-7,2.**-8,2.**-9]:
    top=-1.e9; exemplar=None
    for a in np.linspace(1.,1.96875,32):
        for k in [4,6,10,14,20]:
            u,X,w=setup(a,k,b); result=sample(u,X)
            score=result[:,2].min() if result[:,3].max()<.001 else -1
            if score>top:top=score;exemplar=a,k,result
            if score>.001:break
        if top>.001:break
    a,k,M=exemplar; u,X,w=setup(a,k,b)
    print('scale firstzero target',a,k,b,'witness free coefficients',w[0],w[2])
    print('true optimal error by attainable original weights',abs(u-move(X,w)).max(),'expected 0. candidate lower must be <=0; k,primal,lower,gap,aim at u')
    print(M)
    q=np.zeros(3);q[M[:,0].astype(int)]=M[:,2]
    print('q025 all same draws',np.quantile(q[draws[:,0]],.025),'max gap',M[:,3].max(),'passes .001?',M[:,3].max()<=.001,'expected <=0 with V exact')
# A lower certificate for property 25 should be 1.414... within 0.001.
u=np.array([[2.,1.],[0.,1.]])
K=np.array([[[1.,0],[0,0],[1,0]],[[1.,0],[2,0],[1,0]]])
x=np.array([1.,0.,0.]);v=np.array([[1.,.5],[1.,.5]])
du=(u-move(K,x))/np.sqrt(2.);true=(du*u).sum()/2
print('property 25 exact witness products',np.einsum('nkd,nd->k',K,du)/2,'expected [0,-1/sqrt(2),0]','lower',true,'target sqrt2')
for ids in ([0,1,2],[0,2,1]):
    D=K[:,ids];nn=tuple(ids.index(i) for i in (1,2))
    lower,aim=floor_of(u,D,x,nn,v=v)
    print('original example columns',ids,'lower and gap',lower,true-lower,'aim',aim,'expected gap for usable point <=.001')
# Separation between exact T and any z at a zero residual.
u=np.array([[1.,0.],[1.,0.],[1.,0.]])
v=np.array([[1.5,0.],[.5,0.],[1.,0.]])
g=np.array([[1.,0.],[1.,0.],[0.,0.]])
for h in [.0,1e-4]:
    x=g*(1+h); r=u-x; m=v-x; nr=length(r); z=np.divide(r,nr[:,None],out=np.zeros_like(r),where=nr[:,None]>0)
    T=np.mean((z*m).sum(-1)-(nr==0)*length(m))
    print('exact-line T at x coefficient',1+h,T,'new action',length(v-g).mean(), 'expected T<=M for optimum',h==0)
print('end synthetic diagnostics')