"""Independent arithmetic check of two_clauses_check synthetic scales only.
Original RNG families, new solver. No GPU, study labels or study arrays. python -B -u replay_grid.py
Numerical sensitivity test. Report results at finite accuracy, not directed certificates."""
import sys,numpy as np
from fractions import Fraction as Q
print(sys.version,np.__version__)
def spare(G,S,a,b):
    # Form a*S-b*G as aligned integers. The factors below fit 64 signed bits.
    Ms,Es=np.frexp(S);Mg,Eg=np.frexp(G)
    e=np.minimum(Es,Eg)
    assert np.max(np.abs(Es-Eg))<=4
    is_=(np.ldexp(Ms,53).astype(np.int64)<<(Es-e))
    ig_=(np.ldexp(Mg,53).astype(np.int64)<<(Eg-e))
    d=is_*a-ig_*b
    assert np.max(np.abs(d))<2**53
    D=np.ldexp(d.astype(float), e-53+45)
    for k in np.linspace(0,len(G)-1,14,dtype=int):
        for t in range(2):
            assert Q(D[k,t])==(a*Q(S[k,t])-b*Q(G[k,t]))*2**45
    return D
def fit(y,g,h,x=None):
    # convex IRLS solver. Positive last coefficient by solving the restricted quadratic when needed.
    n=len(g);k=3 if x is None else 5
    z=np.zeros((n,2,k));z[:,0,0]=g[:,0];z[:,1,1]=g[:,1];z[:,:,-1]=h
    if k==5:z[:,0,2]=x[:,0];z[:,1,3]=x[:,1]
    z=z.reshape(-1,k);z/=np.linalg.norm(z,axis=0)
    w=np.zeros(k); yy=y.ravel()
    for i in range(160):
        r=yy-z@w
        d=(r[0::2]**2+r[1::2]**2+1e-14)**(-.5)
        at=z.T*np.repeat(d,2)
        K=at@z;b=at@yy
        v=np.linalg.solve(K,b)
        if v[-1]<0:v=np.r_[np.linalg.solve(K[:-1,:-1],b[:-1]),0.]
        dist=np.linalg.norm(v-w)
        w=v
        if dist<1e-7:break
    return np.linalg.norm((yy-z@w).reshape(-1,2),axis=1).mean(),i+1
for tag,reps in [('between',10),('within',20)]:
    m=3200
    out=[];steps=[]
    for seed in range(reps):
        if tag=='between':
            r=np.random.default_rng([seed,m,3])
            p=r.normal(size=(30*m,2))*170
            t=np.repeat(np.arange(m)%5<3,30)[:,None]
            y=.4*p+r.normal(size=p.shape)*90
            g=np.where(t,.5,1.5)*p;s=np.where(t,.1,.3)*p
            other=r.normal(size=p.shape)*60;d=spare(g,s,5,1)
        else:
            r=np.random.default_rng([seed,m])
            t=np.linspace(1/30,1,30)[None,:,None]
            def way(a):return (r.normal(size=(m,1,2))*a*t).reshape(-1,2)
            p=way(300)+r.normal(size=(30*m,2))*5
            y=p*.4+way(160)
            g=.7*p;s=1.5*p;other=way(100);d=spare(g,s,7,15)
        a,i=fit(y,g,other);b,j=fit(y,g,other,d)
        out.append(a-b);steps+=[i,j]
    print(tag,'m',m,'R',reps,'observed mean,min,max',np.mean(out),min(out),max(out),'reference displayed',1.192 if tag=='between' else .0011,'max iterations',max(steps))
print('End local numerical estimates only')