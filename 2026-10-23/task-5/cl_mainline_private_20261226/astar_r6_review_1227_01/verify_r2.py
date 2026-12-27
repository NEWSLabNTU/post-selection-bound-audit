"""Independent, no I/O, no labels. 3 identical seed copies. Scene bootstrap."""
import sys, math
import numpy as np
print(sys.version, np.__version__, sys.argv)
N,B,R,seed=3250,2000,300,27122755
print('N draws batches seed',N,B,R,seed)
def check(name,x,expected,tol=1.e-8):
    print(name,'observed',x,'expected',expected,'tolerance',tol)
    assert np.allclose(x,expected,rtol=0,atol=tol)
def solve(p,h):
    # log-odds relation, not bisection on the mean gradient
    l=np.full(p.shape,-1.); r=-l
    for _ in range(55):
        x=(l+r)*.5
        left=(p*(1-x))**2*((1+x)**2+h*h)
        right=((1-p)*(1+x))**2*((1-x)**2+h*h)
        l=np.where(left>right,x,l);r=np.where(left<right,x,r)
    return (l+r)*.5
def find(m,k,h):
    key=m*4096+k
    a,b=np.unique(key,return_inverse=True)
    return solve((a%4096)/(a//4096),h)[b.reshape(key.shape)]
def stats(name,val):
    point=val[:,0]
    lo,hi=np.quantile(val[:,1:],(.025,.975),axis=1)
    out=[(lo>0).sum(),((lo>0)&(2*point-hi>0)).sum(),(hi<0).sum()]
    print(name,'mean, SD, mean lower, mean upper',*(round(x,7) for x in (point.mean(),point.std(),lo.mean(),hi.mean())),'#positive, #both, #negative',*out)
    return out
def other(x):return x.sum(axis=2,keepdims=True)-x
def pool(x):return x.sum(axis=(2,3))/N
rng=np.random.default_rng(seed)
h=.1
v=60*h/np.sqrt(1+h*h)
rows={}; deltas=[]; gap=0.
for i in range(0,R,10):
    c=np.empty((10,1+B,5,2,4),dtype=np.int32)
    for batches in c:
        k=rng.multinomial(N,np.full(40,1/40))
        batches[0]=k.reshape(5,2,4)
        batches[1:]=rng.multinomial(N,k/N,B).reshape(B,5,2,4)
    n=c.sum(-1); k=c[...,2:].sum(-1)
    nt=other(n);kt=other(k)
    assert nt.max()<4096 and n.min()>0
    ds=find(n,k,h)
    dt=find(nt,kt,h)
    if i==0:
        check('train excluded #errors',np.count_nonzero(other(c)[:,:,1]!=c[:,:,[0,2,3,4]].sum(axis=2)),0)
    for name,d in [('same',ds),('other',dt),('fixed',dt[:,:1])]:
        # x,y are the unit residual. Derivative contribution = product of
        # perpendicular projections, averaged over all 4 scene types.
        xx=0.; perpsq=0.; base=0.; b1=0.; b2=0.; r1=0.; r2=0.
        for j,(t,w) in enumerate([(-1,-1),(-1,1),(1,-1),(1,1)]):
            length=np.sqrt((t-d)**2+h*h)
            x=(t-d)/length; y=h/length
            mass=c[...,j]; tr=other(mass)
            if name=='fixed':tr=tr[:,:1]
            xx+=mass*x
            base+=mass*length
            perpsq+=tr*y*y/length
            for version in [1,2]:
                a,b,offset=(120.,60.,-v) if version==1 else (60*(2-h*t),60*(1+.3*w),0.)
                hproj=tr*(a*y-b*x)*y/length
                zproj=mass*(a*x+b*y+offset)
                if version==1:b1+=hproj;r1+=zproj
                else:b2+=hproj;r2+=zproj
        if name=='same':rf=100*pool(base)/3
        if name=='other':
            bc=100*pool(base)/3
            yd=100*pool(n[:,:1]*(np.sqrt((1-d[:,:1])**2+h*h)+np.sqrt((1+d[:,:1])**2+h*h)-2*np.sqrt(1+h*h)))/6
            deltas.append(np.c_[yd[:,0],(bc-rf)[:,0]])
            # independently check yield in the first world from differentiating
            # the optimizer with a finite difference on the height parameter
            p=kt[:,0]/nt[:,0]; dh=1.e-6
            delta=(solve(p,h+dh)-solve(p,h-dh))/(2*dh)
            gap=max(gap,abs((120+60*delta)-b1[:,0]/perpsq[:,0]).max())
        for t,m,b in [('A',r1,b1),('B',r2,b2)]:
            z=pool(m-xx*(b/perpsq))/3
            for key,arr in [('raw',pool(m)/3),('yield',z)]:
                if name=='fixed' and key=='raw' or name=='same' and key=='yield':continue
                rows.setdefault(t+' '+name+' '+key,[]).append(arr)
check('yield vs re-solving max difference in horizontal displacement',gap,0.,2.e-5)
print('A=fixed S, B=variable S. Raw same/other two bands, yield single band')
for key,arr in rows.items():stats(key,np.concatenate(arr))
a,b=np.concatenate(deltas).mean(axis=0)
print('empirical actual excess, observed gap, ratio, gap/5, bias',a,b,a/b,b/5,b/5-a)
def weights(n):
    # Windows longdouble max exponent 1024. Use Python integers for the ratio.
    mass=np.array([math.comb(n,i)/2**n for i in range(n+1)])
    assert np.isfinite(mass).all() and abs(mass.sum()-1.)<1e-12
    return np.arange(n+1)/n,mass
def integrate(n,h):
    p,mass=weights(n);d=solve(p,h)
    score=0.;perp=0.;ps=0.;L=0.;new=0.;u=0.;z=0.
    for t,pr in [(-1,1-p),(1,p)]:
        r=np.sqrt((t-d)**2+h*h);x=(t-d)/r;y=h/r
        perp+=pr*y*y/r;ps+=pr*(120*y-60*x)*y/r
        L+=pr*r;new+=r/2
        score+=x*.5
        u+=(120*x+60*y)*.5
        z+=60*y*.5
    c=60*h/np.sqrt(1+h*h)
    return [float(mass@value/3) for value in (100*(new-np.sqrt(1+h*h)),100*(np.sqrt(1+h*h)-L),u-c,z-c,u-c-ps/perp*score)]
print('balanced, exact binomial enumeration, n_test=325 n_train=1300')
print('h regret optimism ratio gap/5 bias (gap/5 minus regret) raw fixed0.6 yield')
for h in [.05,.1,.2,.4,1.]:
    r,_,a,b,z=integrate(1300,h);o=integrate(325,h)[1]
    print(*['%.9f'%v for v in (h,r,o,r/(r+o),(r+o)/5,(r+o)/5-r,a,b,z)])
print('All synthetic. Only the given A/B scenarios independently reconstructed.')
print('RESULT: PASS')