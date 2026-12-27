"""Paper counterfactuals: exact finite populations. Standard library. No observations or artifacts read."""
from itertools import product
from math import hypot, sqrt
from statistics import mean
import sys
print('Python',sys.version,'No RNG. All populations explicitly enumerated. One unit = 1 mm at each of 30 identical frames.')
def ck(n,a,b):
    print(n,'observed',a,'expected',b,'abs tol 1e-10')
    assert abs(a-b)<1e-10
def L(a,b):return hypot(a[0]-b[0],a[1]-b[1])
def add(a,b):return (a[0]+b[0],a[1]+b[1])
z=(0,0)
def action(p,d):return d if L(p,d)<L(p,z) else z
def data(kind):
    for x,r,s,t,k in product((-1,1),(-1,1),(-1,1),(-1,1),(1,2)):
        w=r if kind=='A' else t
        p=(x,w)
        if kind=='C':
            d=(x*(1+.5*r),0); b=(x*(1+.5*s),0); u=(d[0],w)
        else:
            d=(x*r,0); b=(x*s,0); u=add(p,d)
        a=action(p,d); g=int(a!=z); v=action(p,b)
        # xG=p, x6=(kx,0); fS optimum wG=(0,1), w6=0, wS=2 or 1 (kind C).
        f=(a[0]*(1 if kind=='C' else 2),w)
        yield dict(X=(p,k),p=p,k=k,u=u,G=p,N=(k*x,0),d=d,b=b,a=a,bact=v,g=g,fg=(2*g*x,w),f=f)
# Exact product law replicated in each fold. For base and borrowed the x-axis
# conditional median bound is 1 or 0.5 even after conditioning on x,w via
# restricted axis-linear design: predicted x divided by x can depend on k,s only.
# A zero-error coefficient choice certifies optimality for the local extension.
def risk(A,coef,feature):
    c,e,h,l=coef
    return mean(L(v['u'],(c*v['p'][0]+h*v['N'][0]+l*v[feature][0],e*v['p'][1])) for v in A)
def T(i,j,a,b):
    return (L(i,b)+L(j,a)-L(i,a)-L(j,b))/2
def J(i,j,a,b,delta=0,K=0):
    return (max(0,L(i,j)-K*delta)-L(i,a)-L(j,b))/2
def ex(A,key,field):
    # Paired conditional resampling with replacement. Exact law using N independent first draws and all equal-key second draws.
    def pair(i,j):
        a=i[field];b=j[field];u=i['u'];v=j['u']
        return T(u,v,a,b),J(u,v,a,b),int(a!=b)
    res=[]
    for i in A:
        others=[pair(i,j) for j in A if key(i)==key(j)]
        res.append(tuple(map(mean,zip(*others))))
    return tuple(map(mean,zip(*res)))
for kind in ['A','B','C']:
    A=list(data(kind))
    print('WORLD',kind,'support rows',len(A),'five identical fold populations, not five independent experiments')
    base=risk(A,(1,1,0,0),'a')
    own=risk(A,(0,1,0,1 if kind=='C' else 2),'a')
    other=risk(A,(1,1,0,0),'bact')
    # Any restricted x predictor from base plus borrowed is a function of (k,s) after sign rotation.
    lower=[]
    for k,s in product((1,2),(-1,1)):
        vals=[v['u'][0]*v['p'][0] for v in A if v['k']==k and (1 if v['b'][0]*v['p'][0]>(1 if kind=='C' else 0) else -1)==s]
        lower.append(min(mean(abs(x-y) for y in vals) for x in vals))
    ck('base-vs-sharp-lower',base,mean(lower));ck('borrowed-vs-sharp-lower',other,mean(lower))
    ck('refit base minus own',base-own,.5 if kind=='C' else 1)
    ck('base minus own with real gate alone and axis rescale',base-min(base,mean(L(v['u'],v['fg']) for v in A)),0 if kind=='C' else 1)
    own_minus_b=mean(L(v['u'],v['bact'])-L(v['u'],v['a']) for v in A)
    ck('own minus borrowed, common zero gate',own_minus_b, (sqrt(2)-1)/2 if kind=='C' else (sqrt(5)-1)/4)
    orig=mean(L(v['u'],v['p'])-L(v['u'],add(v['p'],v['a'])) for v in A)
    print('gain of literal sum over p',orig,'gate frequency',mean(v['g'] for v in A))
    X=lambda v:v['X']
    Xg=lambda v:(v['X'],v['g'])
    reduced=lambda v:(v['p'][0],v['k'])
    print('keys',len(set(X(v) for v in A)),len(set(Xg(v) for v in A)))
    for lab,key in [('exact',X),('exact+gate',Xg),('omit_y',reduced)]:
        for act in ('a','f'):
            pair=ex(A,key,act)
            print(lab,act,'T,J,Pr(diff)',*pair)
    ck('swap exact p actual',ex(A,X,'a')[0],dict(A=0,B=(sqrt(5)-1)/4,C=(sqrt(2)-1)/2)[kind])
    ck('swap exact p weighted',ex(A,X,'f')[0],dict(A=0,B=1,C=.5)[kind])
    ck('oracle bound exact p weighted',ex(A,X,'f')[1],dict(A=0,B=.5,C=.25)[kind])
    ck('swap condition also on gate',ex(A,Xg,'f')[0],dict(A=0,B=0,C=.5)[kind])
    ck('swap coarse actual',ex(A,reduced,'a')[0],(sqrt(2)-1)/2 if kind=='C' else (sqrt(5)-1)/4)
print('NEAR MATCH: y component encodes r without noise. a=f=u, exact-prior repeats forbid any disagreement.')
for eps in (1e-1,1e-3,1e-6):
    p=(1,1-eps);q=(1,1+eps);u=(0,1-eps);v=(2,1+eps)
    delta=L(p,q)
    print('eps,prior distance,T, J(K=1), Kcrit',eps,delta,T(u,v,u,v),J(u,v,u,v,delta,1),L(u,v)/delta)
    ck('exact nonlinear predictor error',L(u,(p[0]*(1+(1 if p[1]>1 else -1)),p[1]))+L(v,(q[0]*(1+(1 if q[1]>1 else -1)),q[1])),0)
    ck('J zero with Kcrit',J(u,v,u,v,delta,L(u,v)/delta),0)
print('POSITIVE T DOES NOT ENSURE ADE VALUE')
A=[((d,0),(d if j==3 else 0,0)) for d in (-1,1) for j in range(4)]
ck('swap T',mean(T(u,v,d,e) for (d,u),(e,v) in product(A,repeat=2)),.25)
ck('zero action optimal with or without d',mean(L(u,z) for d,u in A),.25)
ck('actual action risk',mean(L(u,d) for d,u in A),.75)
print('OTHER CHECKS')
def diff(g,n,s,u,w):
    return abs(u-g-w*n)-abs(u-g-w*n-s)
ck('property17 at zero N6 weight is blind to sign flip',diff(2,1,1,3,0)-diff(2,-1,1,3,0),0)
ck('one additional nonzero weight case, true minus flipped',diff(2,1,1,3,1)-diff(2,-1,1,3,1),-2)
# With two independent arms, T1 inequality for the first part. A correct gate plus a zero gain is not a true abstention.
ck('fallback same visible gains gap when unobserved gate true vs false',0-3,-3)
ck('collinear mixture is nonunique on training where G=S=1',abs(1-1)-abs(1-1),0)
ck('same optimal training loss but test predictions G=1 and S=-1 differ',abs(1-(-1))-abs(1-1),2)
print('Asymmetric step example, actual gains two steps at residual 1: ',1-abs(1-1),1-abs(1+.1))
print('PASS exact constructions; no inference on data distributions.')
