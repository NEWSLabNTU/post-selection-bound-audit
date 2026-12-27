"""Independent test in which training and evaluation use exactly the same columns.
Iid scenes, three seeds and their full responses paired on each draw. Three disjoint 10-frame segments.
In a local orthonormal basis of each segment X=(200,0), u=(200+100*T,100).
S=(K*T,-K+tau*W), K=60, tau in {0,3,10}. H=H_r6 with eps=.001 mm.
Each of nine (seed,segment) signs is balanced independently of the common W (pairwise independence).
For every common t>=0, the optimum cheap weight stays 1 by symmetry. The new population norm is
E_W hypot(100-t*K,100+t*K-t*tau*W), convex, derivative zero at 0. No improvement for any t.
"""
import sys,numpy as np,math
N=3250;R=300;B=2000;seed=27122762;K=60.;e2=(.001/100)**2
rng=np.random.default_rng(seed)
print(sys.version,np.__version__,sys.argv)
print('N R B seed K eps^2 normalized',N,R,B,seed,K,e2)
walsh=np.array([[1-2*(bin(j&k).count('1')%2) for k in range(1,11)] for j in range(16)],dtype=np.int32)
T,W=walsh[:,:9],walsh[:,9:10]
def chk(name,x,truth,tol=1.e-8):
    print(name,'observed',x,'expected',truth,'tolerance',tol)
    assert abs(x-truth)<=tol
chk('column means',abs(walsh.mean(axis=0)).max(),0)
chk('second moments',abs(walsh.T@walsh-16*np.eye(10)).max(),0)
for tau in [0.,3.,10.]:
    def prof(t):
        return sum(np.hypot(100-t*K,100+t*K-t*tau*w) for w in [-1.,1.])*.5
    print('tau, profile 0, .1, 1, score SD at optimum',tau,prof(0),prof(.1),prof(1),tau/math.sqrt(2))
    chk('population derivative', (prof(.000001)-prof(-.000001))/.000002,0.,5.e-8)
# integer table keys: total count times 2048 plus positive count
def fit(m,k):
    idx=m*2048+k
    key,inv=np.unique(idx,return_inverse=True)
    p=(key%2048)/(key//2048)
    l=np.full(p.shape,-1.);h=-l
    for _ in range(50):
        d=(h+l)/2
        g=p*(1-d)/np.sqrt(1+e2+(1-d)**2)-(1-p)*(1+d)/np.sqrt(1+e2+(1+d)**2)
        l=np.where(g>=0,d,l);h=np.where(g<=0,d,h)
    return d[inv.reshape(idx.shape)]
def other(x):return x.sum(axis=2,keepdims=True,dtype=np.int32)-x
def summarize(key,arr):
    lo,hi=np.quantile(arr[:,1:],[.025,.975],axis=1)
    v=arr[:,0]
    print(key,'#positive #dual #negative',int((lo>0).sum()),int(((lo>0)&(2*v-hi>0)).sum()),int((hi<0).sum()),
          'mean SD bootmean meanlower meanupper',*(round(x,8) for x in [v.mean(),v.std(),arr[:,1:].mean(),lo.mean(),hi.mean()]))
preg=np.c_[(1+T)//2,W*((1+T)//2),W*((1-T)//2)]
acc={};mx=0.;maxroot=0.;maxest=0.;minimum=np.inf;minval=N;maxtrain=0
for r in range(0,R,6):
    Z=np.empty((6,B+1,5,2,16),dtype=np.int32)
    for z in Z:
        f=rng.multinomial(N,np.full(160,1/160))
        z[0]=f.reshape(5,2,16)
        z[1:]=rng.multinomial(N,f/N,size=B).reshape(B,5,2,16)
    n=Z.sum(axis=-1,dtype=np.int32,keepdims=True)
    k,wp,wm=np.split(Z@preg,3,axis=-1)
    m=other(n);kp=other(k)
    assert m.max()<2048 and n.min()>0
    minval=min(minval,n.min());maxtrain=max(maxtrain,m.max())
    d=fit(m,kp)
    den=0.;eta=0.;eps_eta=0.;score=0.;full=0.;noise=0.;grad=0.;raw=0.
    for t,c,wt in [(1,k,wp),(-1,n-k,wm)]:
        a=t-d; iq=1/np.sqrt(1+a*a); iq0=1/np.sqrt(1+a*a+e2)
        cc=other(c);f3=iq0**3
        den=den+cc*f3*(1+e2)
        eta=eta+cc*f3*K*((1+e2)*t+a)
        eps_eta=eps_eta-other(wt)*f3*a
        score=score+c*a*iq
        grad=grad+cc*a*iq0
        full=full-c*d*t*K*iq
        noise=noise+wt*iq
    minimum=min(minimum,(den/m).min())
    maxroot=max(maxroot,abs(grad/m).max())
    for tau in [0.,3.,10.]:
        ret=(eta+tau*eps_eta)/den
        contrib=full+tau*noise-ret*score
        # pool all seeds and segments; also consider just the first seed triplicated
        def agg(x):return x.sum((2,3,4))/N/x.shape[-1]
        arr=agg(contrib)
        acc.setdefault(('all',tau),[]).append(arr)
        acc.setdefault(('identical seeds',tau),[]).append(agg(contrib[...,:3]))
        if r==0:
            # independent formula for first synthetic batch and all its draws: explicitly
            # accumulate each of the 16 types, compare with 3 sufficient counts.
            explicit=0.;h0=0.;h1=0.
            for j in range(16):
                v=T[j];q=W[j,0]
                b=v-d[:1];norm=np.sqrt(1+b*b)
                l=Z[:1,...,j:j+1];coeff=other(l)/(norm*norm+e2)**1.5
                h0+=coeff*(1+e2);h1+=coeff*((1+e2)*K*v-b*(-K+tau*q))
                explicit+=l*(b*(K*v-ret[:1])+(-K+tau*q))/norm
            mx=max(mx,abs(arr[:1]-agg(explicit)).max())
            maxest=max(maxest,abs(h1/h0-ret[:1]).max())
print('min test n, max train n, minimum H scaled by 100/200^2',minval,maxtrain,minimum)
chk('max stationarity residual',maxroot,0.)
chk('max explicit yield discrepancy',maxest,0.)
chk('max explicit pooled statistic discrepancy',mx,0.)
for key,rows in acc.items():summarize(key,np.concatenate(rows))
print('RESULT: PASS')
