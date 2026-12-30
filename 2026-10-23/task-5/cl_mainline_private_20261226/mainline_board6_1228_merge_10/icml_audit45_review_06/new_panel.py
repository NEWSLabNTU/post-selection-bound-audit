from math import sqrt, fsum, hypot, comb, dist
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import sys
print('Python',sys.version, 'no random samples, synthetic cases in mm. Each case can be repeated in all 30 frames.')
for p in ["cl_mainline_owner_20261225\\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt","cl_mainline_owner_20261227\\OWNER_REOPEN_SELECTOR_0017_20261229.txt","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl253_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\native.py","cl_mainline_private_20261226\\cl_dg_1227\\supp04_sim_record_20261229.txt","cl_mainline_private_20261226\\cl_dg_1227\\supp04_review_check_20261229.txt"]:
    print('src', p,sha256(Path(p).read_bytes()).hexdigest())
def check(k,a,expected):
    print(k,'observed',a,'expected',expected)
    assert a==expected
def near(k,a,b):
    print(k,'observed',a,'expected',b)
    assert abs(a-b)<1e-11
def cost(Q,d):return fsum(dist(t,d) for t in Q)/len(Q)
def centered(m,d):return tuple(a+b for a,b in zip(m,d))
def panel(n):
    k={201:80,101:40}[n]
    m=(2.4,3.)
    A=(m[0]+1.,m[1]);B=(m[0],m[1]+.8)
    core=[-1]*k+[0]*(n-2*k)+[1]*k
    Q=[centered(m,(x,0)) for x in core]
    if n==201:check('odd positions',core[::2],[-1]*40+[0]*21+[1]*40)
    for lam in (.1,.2,.3,.5,.7,1,1.5,2):
        p=tuple(lam*x for x in m)
        assert abs(dist(A,p)**2-dist(B,p)**2-.36)<1e-10
    E0=cost(Q,(0,0))
    ca=cost(Q,A)-cost(Q,m)
    cb=cost(Q,B)-cost(Q,m)
    print('panel J',n,'A,B costs over median',ca,cb,'gate scores A,B,m',[E0-cost(Q,x) for x in (A,B,m)],'ranking gain',cb-ca)
    near('cost on A',ca,(n-2*k)/n)
    check('any scaled point chooses B, expected distribution chooses A and gains on held population',(dist(A,m)>dist(B,m),0<ca<cb), (True,True))
    near('ledger predicted saving plus price is median-only price',(cb-ca)+ca,cb)
    X=tuple(centered(m,(0,x)) for x in core)
    print('perpendicular same radius and mean',cost(X,A)-cost(X,m),cost(X,B)-cost(X,m))
    check('true Q rotated: actual held performance flips',cost(X,A)>cost(X,B),True)
    # Old point prior gives A, median only gives B. Then F2 zero even with positive reranking.
    p=A
    near('same action before/after changes in center and ranking',cost(Q,A)-cost(Q,A),(cb-ca)+(ca-cb))
panel(201);panel(101)
def medtest(a):
    z=sorted(a);m=z[len(z)//2];n=len(z)
    assert m==0 and n==201
    r=F(sum(abs(v) for v in a),n)
    costmin=min(F(sum(abs(v-d) for v in a),n)-r for d in (1,2))
    return r,costmin
base=[-1]*80+[0]*41+[1]*80
new=[-4]*40+[0]*121+[4]*40
# row: original value, conditional new draws with multiplicities
rows=[(-1,[-4]*20+[0]*60),(0,[-4]*20+[0]+[4]*20),(1,[4]*20+[0]*60)]
check('martingale rows',all(sum(v)==x*len(v) for x,v in rows),True)
check('new law',sorted(sum([v for x,v in rows],[]))==new,True)
check('base r,c',medtest(base),(F(160,201),F(41,201)))
check('larger r but c grows',medtest(new),(F(320,201),F(121,201)))
print('symmetric wider', tuple(map(float,medtest(new))), 'base',tuple(map(float,medtest(base))))
check('radial dilation old directions',medtest([2*t for t in base]),(F(320,201),F(41,201)))
# A correct objective-gap certificate at an approximate solution need not validate the exact-median quadratic check.
Q=[(-1.,0.)]*100+[(0.,0.)]+[(1.,0.)]*100
x=(0.,.02);m=(0.,0.);d=(0.,.3)
def cert(Q,x,d):
    n=sum(t==x for t in Q)
    s=tuple(fsum((x[j]-t[j])/dist(x,t) for t in Q if t!=x) for j in (0,1))
    factor=0. if hypot(*s)<=n else (1.-n/hypot(*s))/len(Q)
    v=tuple(factor*a for a in s)
    lin=lambda t:fsum(a*(b-c) for a,b,c in zip(v,t,x))
    bound=max(-lin(t) for t in Q);q=dist(x,d)
    B=fsum(min(q*q/(2*dist(t,x)),2*q) if t!=x else 2*q for t in Q)/len(Q)
    return v,bound,B,lin(d)
v,bound,B,lin=cert(Q,x,d)
actual=cost(Q,x)-cost(Q,m);cx=cost(Q,d)-cost(Q,x)
print('v, certificate, objective loss, estimated c, B(x), excess, linear term',v,bound,actual,cx,B,cx-B,lin)
check('42 gap passed and 47 raw failed',(actual<=bound<=.001,cx>B+.001),(True,True))
check('47 with linear term passes',cx<=B+lin,True)
v0,b0,B0,l0=cert(Q,m,d)
check('exact median bound passes',(b0==0,l0==0,cx+actual<=B0),(True,True,True))
# Signed bias: direct median is also optimized; the search on the menu may overfit more or less.
# 201 IID draws X=-1,0,+1 with weights 2,1,2 out of five. Use integer counts only, enumerate all trinomial histograms.
n=201
s=[0]*5
for p in range(n+1):
    for q in range(n-p+1):
        z=n-p-q
        weight=comb(n,p)*comb(n-p,q)*2**(p+q)
        risk={-1:z+2*q,0:p+q,1:z+2*p}
        truth={-1:5,0:4,1:5}
        median=min(risk,key=risk.get)
        s[0]+=weight
        for i,D in [(1,(-1,1)),(3,(1,))]:
            action=min(D,key=risk.get)
            s[i]+=weight*(risk[action]-risk[median])
            s[i+1]+=weight*(truth[action]-truth[median])
check('enumerated law',s[0]==5**n,True)
for i in (1,3):
    a=F(s[i],n*s[0]);b=F(s[i+1],5*s[0])
    print('menu',i,'in, out, in minus out',float(a),float(b),float(a-b))
    check('sign of expected first term',a>b,i==3)
# check 30-frame common-law mechanism at the revised number of futures
for n,k in [(201,80),(101,40)]:
    Q=[-1]*k+[0]*(n-2*k)+[1]*k
    def exc(v):
        return sum(abs(t-v)-abs(t) for t in Q)/n
    a=(exc(1.4)+exc(0))/2;b=exc(.8)
    print('fixed symmetric shape, lower point loss A, A,B excess and Z',n,a,b,a-b)
    check('symmetric framewise common shape can matter at correct centering',0<b<a,True)
print('PASS')