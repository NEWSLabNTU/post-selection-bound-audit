"""Test decomposition after allowing the direct family to copy the actual combination on jointly closed rows.
Independent of study files. Mirrored, nonparallel 2D frames force both nominated direct fits to be optimal.
The same argument works on unpaired data. Resampling was checked separately.
"""
import sys,numpy as np
rng=np.random.default_rng(20261227)
print('synthetic only',sys.version.split()[0],np.__version__,'paired opposite residuals paired weights, exact two primal/dual witnesses')
def length(v): return np.sqrt((v*v).sum(-1))
def dot(a,b): return (a*b).sum(-1)
def unit(a):
    return a/np.maximum(length(a)[...,None],1.e-100)
def rebuild(X,w):
    return np.einsum('...jd,j->...d',X,w)
err=[]; pos=0;neg=0
for i in range(2001):
    n,F=10,30
    base=rng.normal(size=(n,F,3,2))
    base[:,:,0,1]=base[:,:,1,0]=0
    # Two more combined columns. Weights constant within block, vary across five folds.
    b=rng.uniform(size=(5,3))[np.arange(n)%5]
    c=rng.uniform(size=(5,3))[np.arange(n)%5]
    X=np.concatenate((base,np.einsum('itjd,ikj->itkd',base,np.stack([b,c],1))),axis=2)
    X=np.repeat(X,2,axis=0)
    Z=np.repeat(np.arange(n)%4==0,2); X[Z]=0.
    a=rng.normal(size=(2,5));a[:,3:]=abs(a[:,3:])
    x,y=[rebuild(X,w) for w in a]
    # Known optimal correction x on u, y on v, incl. nonnegative weights.
    res=[]
    for k in range(2):
        r=rng.normal(size=(2*n,F,2))
        r[1::2]*=-1
        r[1::2]=-r[::2]
        r[Z]=rng.normal(size=(Z.sum(),F,2))
        if i%2==0:r[:,1:6]=0.
        res.append(r)
    if i==2000:
        print("original 2000 positive negative",pos,neg,"now append one v=u on Z control")
        res[1][Z]=res[0][Z]
    u=x+res[0];v=y+res[1]
    z,q=map(unit,res)
    weights=np.repeat(rng.uniform(size=n),2)
    weights=weights/weights.sum()
    E=lambda a:(a.mean(1)*weights).sum()
    cert=lambda d,p,t: [np.max(abs(np.einsum('i,itjd,itd->j',weights,X,d)/F)),abs(E(dot(d,p))-E(length(p-t)))]
    R=E(length(u-x)-length(u-v));M=E(length(v-y))
    O=E(Z[:,None]*(length(u)-length(u-v)));P=E(Z[:,None]*length(v))
    pos+=O>0;neg+=O<0
    free=np.where(Z[:,None,None],v,x);free2=np.where(Z[:,None,None],v,y)
    T=lambda r,m: dot(unit(r),m)-length(m)*(length(r)==0)
    on=(~Z[:,None]).astype(float)
    aim=E(on*dot(z,v));slope=E(on*T(res[0],v-x))
    err.append(cert(z,u,x)+cert(q,v,y)+[abs(R-O-E(length(u-free)-length(u-v))),abs(M-P-E(length(v-free2))),max(0,R-O-slope),max(0,slope-aim),max(0,aim-M+P),abs(M-P-E(length(v-free2)-length(v-v)))])
print('2000 plus one control aggregate maxima abs(dual orthogonality and optimality u,v); gain, distance; upper violations gain->chord slope->certified aim->distance outside Z; sharpness u=v')
print('observed',np.max(err,axis=0),'expect <=1e-11')
print('signed Z contribution examples, positive negative',pos,neg,'expected both > 0')
assert np.max(err)<=1e-11 and min(pos,neg)>0
print('PASS')