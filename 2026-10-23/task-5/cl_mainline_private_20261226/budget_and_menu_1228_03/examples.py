from pathlib import Path
from hashlib import sha256
from math import comb
from itertools import combinations
import numpy as np, sys
print('synthetic constructions only, CPython',sys.version,'numpy',np.__version__)
p=Path(r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md')
b=p.read_bytes()
print('source observed',sha256(b).hexdigest(),'expected','c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9')
assert sha256(b).hexdigest()=='c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9'
r=lambda n:[a.strip() for a in b.decode('utf8').splitlines()[n-1].strip('|').split('|')]
def first(k):
    return float(k.replace(',','').split()[0])
# Equal-length hypothetical menus to isolate the curve, not a model of the real N distribution.
# Mixture components with k good swaps paying H; all others give zero.  Equivalently single menu with k-th spacings.
H=first(r(114)[5])
target=np.array([first(t)/H for t in r(144)[2:6]]+[1.])
R=930; ms=[1,3,7,15,R]; n=R//2
def prob(k,m):return 1-comb(R-k,m)/comb(R,m)
grid=[1,2,3,4,6,10,15,22,32,45,65,90,120,160,200,260,350,470,620,810,930]
P=np.array([[prob(k,m) for k in grid] for m in ms])
Ph=np.array([prob(k,n) for k in grid])
sol=[]
for ii in combinations(range(len(grid)),5):
    try:w=np.linalg.solve(P[:,ii],target)
    except np.linalg.LinAlgError: continue
    if w.min()<=0 or np.max(abs(P[:,ii]@w-target))>1e-11:continue
    sol.append((float(Ph[list(ii)]@w),ii,w))
print('finite exact-size grid feasible count',len(sol),'target normalized H',target)
for v,ii,w in sorted(sol,key=lambda e:e[0])[::max(1,len(sol)-1)]:
    k=np.array([grid[t] for t in ii])
    # independent evaluation against implementation-style sorting probabilities
    g=H*((np.arange(R)[:,None]<k[None,:])@w)
    def review(m):
        j=np.arange(1,R-m+1)
        return (m/R)*np.dot(np.r_[1.,np.cumprod((R-j-m+1)/(R-j))],g[:R-m+1])
    print('top-k spacings',k,'weights',w)
    print('actual',np.array([review(m) for m in ms]),'expected',H*target,'half',review(n),'increase from half to full pct',100*(review(R)/review(n)-1))
    assert np.allclose(np.array([review(m) for m in ms]),H*target,atol=1e-8,rtol=0)
# Counterexamples with fixed joint counts, row & column totals. Synthetic conditional means in millimetres.
C=np.array([[300,333,500],[350,361,360],[590,113,340]])
y=np.array([first(r(i)[6]) for i in [188,189,190]])
print('synthetic joint table',C,'row counts observed',C.sum(1),'expected',[first(r(i)[2]) for i in [188,189,190]],'col totals',C.sum(0))
u=np.linalg.solve(C,y*C.sum(1))
D=np.zeros((3,3))
D[0,0]=D[2,2]=1;D[0,2]=D[2,0]=-1
for alpha in [-1500,0,1500]:
    M=u+alpha*D/C
    print('synthetic alpha',alpha,'cell means',M,'expected row means',y,'obtained',(M*C).sum(1)/C.sum(1),'expected column means',u,'obtained',(M*C).sum(0)/C.sum(0),'standardized high-low', (M[-1]-M[0])@C.sum(0)/C.sum())
    assert np.allclose((M*C).sum(1)/C.sum(1),y) and np.allclose((M*C).sum(0)/C.sum(0),u)
print('RESULT: PASS')