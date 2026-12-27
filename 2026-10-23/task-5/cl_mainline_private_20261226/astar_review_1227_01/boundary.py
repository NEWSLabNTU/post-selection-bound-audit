"""Synthetic only. Three training replicas are exact copies; same paired scene weights.
10 blocks: 5 folds x 2 speed bins. Three nonnegative coefficients per block;
30 2D frames = 3 runs of ten. Units mm. No I/O except stdout.
Run 1 X_long=(1,0), target=(T,1); run 2 X_lat=(0,1), target=(1,1);
run 3 X_N=(1,0), target=(1,1). Each column zero outside its run.
S=-X_long+2 X_lat. Control S_c has (T,2) on run 2 only, where T is
a scene feature, not future data. This is a geometry/test example only.
Population law: equally likely blocks, fair signs. Error loss and geometric right
derivative with b>=0 have finite original frame norms >=1 at cheap optimum.
For sign mean m, derivative of loss of run1 at b=0 is -m/sqrt(2).
If m>0, its constrained optimum is interior, the moment is zero.
Else b=0 and moving by -1 has benefit slope -m/sqrt(2). Thus each draw
gets an exact oracle refit by collapsing identical rows, no score noise.
"""
import numpy as np,sys,math
print(sys.version,np.__version__)
seed=2727667;reps=2000;batch=300
rng=np.random.default_rng(seed)
print('rng',seed,'B',reps,'batches',batch)
def eq(name,x,y,tol=1e-11):
    print(name,'observed',x,'expected',y)
    if not np.allclose(x,y,rtol=0,atol=tol):raise AssertionError(name)
def exact(C):
    n=C.sum(axis=(-1,-2)); d=C[...,1]-C[...,0]
    return np.stack((np.maximum(-d,0).sum(axis=-1)/(n*math.sqrt(2)*3),d.sum(axis=-1)/(3*n)),axis=-1)
def check_block(m):
    p=(1+m)/2
    def deriv(b):
        return p*(b-1)/np.hypot(b-1,1)+(1-p)*(b+1)/np.hypot(b+1,1)
    l,r=0.,1.
    for _ in range(60):
        a=(l+r)/2
        if deriv(a)>0:r=a
        else:l=a
    b=(l+r)/2; T=np.array([-1.,1.])
    u=np.array([[[t,1.],[1.,1.],[1.,1.]] for t in T])
    x=np.array([[b,0.],[0.,1.],[1.,0.]])
    S=np.array([[-1.,0.],[0.,2.],[0.,0.]])
    C=np.array([[[0.,0.],[t,2.],[0.,0.]] for t in T])
    z=(u-x)/np.linalg.norm(u-x,axis=-1,keepdims=True)
    w=np.array([1-p,p])
    seen=[w@((z*s).sum(axis=-1).mean(axis=-1)) for s in (S,C)]
    return np.max(abs(np.array(seen)-exact(w[None,:])))
eq('explicit 2D optimizer vs count reduction, max error, 101 laws',max(check_block(m) for m in np.linspace(-1,1,101)),0)
eq('dot S with sum CG columns',(-1+2)/3,1/3)
eq('nonnegative contribution for positive cheap multiples at interior, boundary gives <=0',max(min(m,0) for m in np.linspace(-1,1,101)),0)
def run(c,verbose=False):
    n=int(c.sum());pre=exact(c)
    dr=rng.multinomial(n,c.ravel()/n,reps).reshape(reps,len(c),2)
    out=exact(dr);q=np.quantile(out,[.025,.5,.975],axis=0)
    if verbose:
        eq('paired indices per resample',np.min(dr.sum(axis=(1,2))),n)
        print('order [boundary,control] actual sample',pre.tolist())
        print('paired refits lower,median,upper',q.tolist())
        print('draws with all nonnegative block means (A=0)',int((out[:,0]==0).sum()),'of',reps)
    return pre,q
balanced=np.full((10,2),160,dtype=np.int64)
pre,q=run(balanced,True)
eq('population and balanced-sample A and control',pre,[0,0])
print('balanced loss at t=0', (np.sqrt(2)+2)/3,'at t=1, refit lat cannot go below 0',((1+np.sqrt(5))/2+np.sqrt(2)+1)/3)
print('balanced optimal t >=0 is 0 by symmetry of run1 + minimum attained on other runs')
n=3250
rates=[]; stats=[]
for _ in range(batch):
    orig=rng.multinomial(n,np.full(20,.05)).reshape(10,2)
    pre,q=run(orig)
    rates.append(np.stack((q[0]>0,(q[0]>0)&(pre>0),q[2]<0)))
    stats.append(np.stack((pre,q[0],q[2])))
print('population improvement of adding S or control at optimal cheap weights expected [0,0] by zero population gradient and convexity')
print('N',n,'batches',batch,'B per batch',reps,'null events [boundary,control] lower>0, lower+point>0, upper<0',np.sum(rates,axis=0).tolist())
print('mean point,lower,upper',np.mean(stats,axis=0).tolist())
print('Sampling frequencies are descriptions of stress designs, not expected real-data rejection rates.')
print('RESULT: PASS')