"""Independent synthetic algebra for the R9/03-r2 review. All units mm; tied 30 frames are repeated 1D coordinates unless stated."""
import sys, math, itertools
from fractions import Fraction as F
from pathlib import Path
print(sys.version,sys.argv)
def ck(label,got,want):
    print(label,repr(got),'expected',repr(want))
    assert got==want
def avg(a):
    a=list(a); return sum(a,F(0))/len(a)
def slope(v,x):
    return avg(q if r>0 else -q if r<0 else -abs(q) for r,q in zip(v,x))
def loss(u,z):return avg(abs(a-b) for a,b in zip(u,z))
def case(u,z,x):
    v=[a-b for a,b in zip(u,z)]
    return slope(v,x), loss(u,z)-loss(u,[a+b for a,b in zip(z,x)])
print('R9')
tot=0
for B,V,U,J,T in itertools.product([F(i,7) for i in range(7)],repeat=5):
    a,b,c,d,e,f=B-V,U-J,B-T,U-V,B-U,T-U
    tot+=int(c==e+b-(T-J) and d==a-e and f==e-c)
ck('R9 identities strict enumeration',tot,7**5)
ck('R9 salt: initial vs substituted baseline',(9-10,11-10),(-1,1))
ck('R9 replace query vs compare solo S, U=8 V=7 T=9',(8-7,9-8),(1,1))
print('Native not calibrated')
def val(doc,i,j):
    return F(Path(doc).read_text(encoding='utf-8-sig').splitlines()[i-1].split('|')[j].strip().split()[0])
d='cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md';e='cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md'
for name,i,k,h,target in [('NDPNet',23,27,133,'69.74'),('AutoBot',30,36,135,'4.78')]:
    H,R,T=val(d,i,5),val(d,k,5),val(e,h,3)
    print(name,H,R,T);ck('analogous threshold in percent (display precision)',format(float((H-R)*100/T),'.2f'),target)
print('Slopes')
for name,x,s in [('case 1',[5,2,2],F(-1,3)),('case 2',[2,5,2],F(5,3))]:
    u=[9,11,11]
    ck(name+' CG',case(u,[10]*3,x),(s,F(-5,3)))
    ck(name+' B',case(u,[11]*3,x)[0],-3)
    ck(name+' B slightly smaller',case(u,[11-F(1,10**8)]*3,x)[0],s)
    ck(name+' B actual loss',loss(u,[11]*3),F(2,3))
u=[2,3,4]; z=[3]*3;x=u[:]
ck('constant optimal baseline, full step and slope',case(u,z,x),(F(-1,3),F(-7,3)))
ck('possible gain under joint reweighting',loss(u,z)-loss(u,x),F(2,3))
u=[1,3,1,3];z=[2]*4;x=[0,1,3,0]
ck('mean slope, no zero residual',case(u,z,x)[0],-F(1,2))
ck('gain by 2-speed reweighting',loss(u,z)-loss(u,[1,3,2,2]),F(1,2))
print('Menu control')
def sel(ds,p=1,u=4):
    A=list(range(len(ds)));R=[0]
    while len(R)<min(len(A),8):
        R.append(max((i for i in A if i not in R),key=lambda i:min(abs(ds[i]-ds[r]) for r in R)))
    def sc(i):return abs(p)-abs(p-ds[i])
    def act(ids):
        k=max(sorted(i for i in ids if i!=0),key=sc)
        return k if sc(k)>0 else 0
    i=act(A);b=act(R)
    j=min(R,key=lambda k:(abs(ds[i]-ds[k]),k))
    bad=min(R[1:],key=lambda k:(abs(ds[i]-ds[k]),k))
    def D(k):return abs(u)-abs(u-ds[k])
    def split(k):return D(i)-D(k), D(k)-D(b)
    return sorted(ds[k] for k in R),[ds[k] for k in (i,j,b,bad)],split(j),split(bad), (max(map(D,A)),max(map(D,R)))
good=sel([0,1,4,8,12,16,20,24,28])
ck('with 0 (correct), without 0 (incorrect)',good,([0,4,8,12,16,20,24,28],[1,0,0,4],(1,0),(-3,4),(4,4)))
ck('mis-indexed intermediate also telescopes',sum(good[2]),sum(good[3]))
# 50 replacements: final two ranks reverse, all other ranks unchanged.
ds=[F(i,100) for i in range(1,49)]+[10,19]
def rank(xs):return [sorted(xs).index(x)+1 for x in xs]
g=ds;D=[10-abs(10-d) for d in ds];n=len(ds)
rho=1-F(6*sum((a-b)**2 for a,b in zip(rank(g),rank(D))),n*(n*n-1))
ck('Spearman top two swapped',rho,1-F(12,50*2499))
ck('Spearman to 4 decimals','%.4f'%float(rho),'0.9999')
ck('full best, actual D of projection winner, regret',(max(D),D[g.index(max(g))],max(D)-D[g.index(max(g))]),(10,1,9))
print('RESULT: PASS')