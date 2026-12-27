"""Same 300 synthetic batches. No files read. Fixed S, two test laws: observed fold and new balanced draws.
All weights unrestricted on the three cheap columns. The second and third are at their exact solution.
No refitting of the alternative in the evaluation fold. All dollars in mm, t is dimensionless."""
import math,sys
import numpy as np
print('Python',sys.version,'numpy',np.__version__,'args',sys.argv)
h=.1;v=60*h/math.hypot(1,h); seed=27122755; N=3250; B=2000; R=300
rng=np.random.default_rng(seed)
print('seed,N,B,R,h,v',seed,N,B,R,h,v)
def eq(tag,a,b,tol=1.e-8):
    print(tag,'observed',a,'expected',b)
    assert np.allclose(a,b,rtol=0,atol=tol)
def fit(p):
    # Normal equation inverted: d is the sign of p-.5. Use symmetry and monotone bisection.
    a=np.zeros_like(p);b=np.ones_like(p);u=np.maximum(p,1-p)
    for _ in range(58):
        d=(a+b)/2
        # square with both sides nonnegative
        good=(u*(1-d))**2*((1+d)**2+h*h)>( (1-u)*(1+d) )**2*((1-d)**2+h*h)
        a,b=np.where(good,d,a),np.where(good,b,d)
    return np.sign(p-.5)*(a+b)/2
def stats(p,d,signal=0.,c=.6,t=.05):
    # d: OTHER-fold optimum. p: either actual test or test population.
    # c*X1 is absorbed into the cheap baseline. R(t) follows S-c*X1. New v gives true optimum slope 'signal'.
    de=fit(p); vv=v-3*signal; s=120-200*c
    q=lambda x,sign:np.hypot(sign-x,h)
    loss=lambda x:100*(p*q(x,1)+(1-p)*q(x,-1)+2)/3
    D=(p*(1-d)/q(d,1)-(1-p)*(1+d)/q(d,-1))
    inv=p/q(d,1)+(1-p)/q(d,-1)
    Z=(s*D+60*h*inv-vv)/3
    amt=(p*np.hypot(100*(1-d)-t*s,10-60*t)+(1-p)*np.hypot(100*(-1-d)-t*s,10-60*t)+np.abs(100+vv*t)+100)/3
    star=(60*h*(p/q(de,1)+(1-p)/q(de,-1))-vv)/3
    M=((s*s+3600)*inv+vv*vv)/300
    debt=loss(d)-loss(de)
    return np.stack([Z,star,M,debt,loss(d)-amt,loss(de)-amt,40*D],axis=-1)
def inspect(tag,values):
    a,star,m,gap,gross,net,x=values.T
    l=a-np.sqrt(2*m*np.maximum(gap,0.))
    eq('worst excess above slope interval',np.max(np.maximum(0.,np.abs(a-star)-np.sqrt(2*m*np.maximum(gap,0.)))),0.,1e-6)
    eq('identity, gross minus debt vs net',np.max(np.abs(gross-gap-net)),0.)
    eq('slope upper for t=.05',np.max(np.maximum(net-.05*star,0.)),0.)
    print(tag,'mean Z;A*;M;gap;gross;net;horizontal;lower',*map(float,[*values.mean(axis=0),l.mean()]))
    print(tag,'positive out of 300:Z,gross,net,lower',*(int((k>1e-9).sum()) for k in [a,gross,net,l]))
# exact iid training expectation at fixed training size m=1300, nearest mean group size
n=1300
pmf=np.array([math.comb(n,k)/(2**n) for k in range(n+1)])
p=np.arange(n+1)/n
eq('binomial mass',pmf.sum(),1.)
d=fit(p)
for D in ([.8,-.8],[0.]):
    j=stats(np.full(len(D),.5),np.array(D))
    print('d=',D,'Zres,A*,M,gap,gross,net,horizontal and raw=',np.column_stack((j,j[:,0]+j[:,-1])).tolist())
j=stats(np.full_like(d,.5),d)
print('fixed n=1300 exact binomial weighted means Zres,A*,M,gap,gross,net,horizontal',pmf@j)
eq('symmetric mean of raw horizontal term',np.dot(pmf,j[:,-1]),0.)
eq('conditional population net always nonpositive',bool(np.all(j[:,5]<=1e-9)),True)
# reproduce the actual draws without storing bootstrap. Follow the same RNG advances.
counts=[]
for _ in range(R):
    first=rng.multinomial(N,np.ones(40)/40);counts.append(first.reshape(5,2,2,2).sum(axis=-1))
    rng.multinomial(N,first/N,B)
counts=np.array(counts)
train=np.stack([np.delete(counts,a,axis=1).sum(axis=1) for a in range(5)],axis=1)
p=train[:,:,:,1]/train.sum(axis=-1)
d=fit(p);pt=counts[:,:,:,1]/counts.sum(axis=-1);pw=counts.sum(axis=-1)/N
eq('training frequency equation max score',np.max(abs(p*(1-d)/np.hypot(1-d,h)-(1-p)*(1+d)/np.hypot(1+d,h))),0.)
def fold_mean(j,pw):return (j*pw[:,:,:,None]).sum(axis=(1,2))
for scope,pp,ww in [('test',pt,pw),('population',pt*0+.5,pw*0+.1)]:
    raw=fold_mean(stats(pp,d,c=0.),ww)
    res=fold_mean(stats(pp,d),ww)
    eq(scope+' difference of slopes = contribution of 0.6X1',np.max(np.abs(raw[:,0]-res[:,0]-res[:,6])),0.)
    if scope=='test':
        eq('old cf raw mean',raw[:,0].mean(),1.4300447,1e-7)
        eq('old refit score mean',raw[:,1].mean(),2.52866044,1e-7)
    inspect(scope+'_raw0',raw)
    for sig in [0.,1.5,6.]:
        val=fold_mean(stats(pp,d,sig),ww)
        inspect(scope+'_res'+str(sig),val)
        if scope=='population':
            eq('population slope matches target',np.max(abs(val[:,1]-sig)),0.)
print('Fixed common .05 is a synthetic diagnostic. No generalization claim from an observed fold.')
print('RESULT: PASS')