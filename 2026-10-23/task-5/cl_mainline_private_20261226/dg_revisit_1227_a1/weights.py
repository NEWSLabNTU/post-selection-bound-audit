"""Exact one-axis witnesses, not clinical or trajectory data. Positions repeated as blocks of equal size in 30 frames."""
from fractions import Fraction as F
from itertools import combinations,product
from random import Random
import sys
print(sys.version,sys.argv)
def ck(tag,v,e):
    print(tag,str(v),'expected',str(e),flush=True)
    if v!=e: raise AssertionError(tag)
def avg(x):
    x=list(x);return sum(x,F(0))/len(x)
def sub(a,b):return tuple(i-j for i,j in zip(a,b))
def dot(a,b):return avg(i*j for i,j in zip(a,b))
def length(u):return avg(map(abs,u))
def ray(v,x,t):return length(v)-length(tuple(a-t*b for a,b in zip(v,x)))
def deriv(v,x):return avg(((a>0)-(a<0))*b if a else -abs(b) for a,b in zip(v,x))
def fit(u,x):
    # Exact LAD for nonnegative constant and candidate coefficient. Enumerate 2D chamber vertices.
    lines=[(1,0,0),(0,1,0)]+[(1,b,a) for a,b in zip(u,x)]
    out=[]
    for (a,b,c),(d,e,f) in combinations(lines,2):
        D=a*e-b*d
        if not D:continue
        v,j=F(c*e-b*f,D),F(a*f-c*d,D)
        if min(v,j)>=0:out.append((avg(abs(y-v-j*s) for y,s in zip(u,x)),j,v))
    return min(out)
def base(u):return min((avg(abs(y-c) for y in u),c) for c in [0]+list(u) if c>=0)
def slope_case(name,u,z,x,expected):
    r0,c=base(u);r1,b,v=fit(u,x)
    h=sub(u,z)
    combos=(length(u),dot(tuple(1 for _ in u),x),length(u)-length(sub(u,x)),length(z)-length(sub(z,x)),length(u)-length(h),length(sub(z,x)),max(0,length(u)-length(sub(u,x))))
    knots={F(0),F(1)}|{F(r,t) for r,t in zip(h,x) if t and 0<F(r,t)<1}
    out=(ray(h,x,1),r0,r1,r0-r1,deriv(h,x),max(ray(h,x,t) for t in knots))
    ck(name+' F base best theta A peak',out,expected)
    print('standalone and oracle summary',combos,'fit constant,S weight',c,'=>',v,b)
    return combos
print('Original example with identical training/evaluation worlds')
u=(F(1,2),F(3,2));z=(1,1)
x=(F(2,5),F(1,10));y=x[::-1]
slope_case('old A',u,z,x,(-F(3,20),F(1,2),F(1,2),0,-F(3,20),0))
slope_case('old B',u,z,y,(F(3,20),F(1,2),0,F(1,2),F(3,20),F(3,20)))
loss,j,c=fit(u,y)
ck('B-trained combination tested in A: theta',base(u)[0]-avg(abs(p-c-j*q) for p,q in zip(u,x)),-F(1,2))
print('New pair. Repeat rows in train and evaluation. One candidate. CG constant, N6 constant, orthogonal displacement zero.')
u=(9,11,11);z=(10,10,10)
one=slope_case('new A',u,z,(5,2,2),(-F(5,3),F(2,3),F(2,3),0,-F(1,3),0))
two=slope_case('new B',u,z,(2,5,2),(-F(5,3),F(2,3),F(2,3),0,F(5,3),F(1,3)))
ck('equal summaries',one,two)
ck('zero-frame right derivative',deriv((0,2),(3,1)),-1)
print('R8 arm signs: errors for base, base+swap, base+student, joint, solo S, CG')
B,V,U,J,S,C=10,7,8,6,9,11
ck('jia yi bing ding wu xin',(B-V,U-J,B-S,U-V,B-U,S-U),(3,2,1,1,2,1))
ck('property 17 initial, reversed N6',tuple(abs(3-2-n)-abs(3-2-n-1) for n in (1,-1)),(-1,1))
ck('property 19 original, CG substitution',(9-10,11-10),(-1,1))
g=Random(271226); ok=0
for i in range(5000):
    B,V,U,J,S=[g.randint(0,100) for j in range(5)]
    a,b,c,d,e,k=B-V,U-J,B-S,U-V,B-U,S-U
    ok+=int(c==e+b-(S-J) and d==a-e and k==e-c and k+d==a-c and a-b==J+B-U-V)
ck('identity trials',ok,5000)
print('Table 3. Subgradient sign and complementary slackness')
u=(1,1,3);r,b=base(u)
ck('median beta and optimum',(b,r),(1,F(2,3)))
ck('naive mean normalized residual',avg([0,0,1]),F(1,3))
yc=(-F(1,2),-F(1,2),F(1))
ck('valid dual moments, risk',(avg(yc),dot(u,yc)),(0,F(2,3)))
u=(1,2,3);r,b=base(u);bad=F(5,2)
rb=avg(abs(i-bad) for i in u)
yb=(-1,-1,1)
ck('suboptimal beta: moment, primal, dual, optimum',(avg(yb),rb,dot(u,yb),r),(-F(1,3),F(5,6),0,F(2,3)))
ck('feasible, no better than trivial zero, adding zero leaves same, moment passes',bad>=0 and rb<=length(u) and avg(yb)<=0 and rb==avg(abs(i-bad-0) for i in u),True)
ck('sign flip vs held-out alternative 3/4',(rb-F(3,4),r-F(3,4)),(F(1,12),-F(1,12)))
print('Resampling. Two equally weighted scenes and a predetermined alternative with loss 9/10 on both.')
u=(-1,1);r,b=base(u)
ck('original tie (closest to zero)',(r,b),(1,0))
q=[]
for idx in product(range(2),repeat=2):
    t=tuple(u[k] for k in idx)
    fixed=avg(abs(y-b) for y in t)-F(9,10)
    opt=base(t)[0]-F(9,10)
    print(idx,'fixed',fixed,'reoptimized',opt)
    q.append((fixed,opt))
ck('counts negative: fixed vs refit',tuple(sum(a[k]<0 for a in q) for k in range(2)),(0,1))
ck('same direction, information about magnitude still matters',tuple(ray((k,),(3,),1) for k in (1,3)),(-1,3))
print('RESULT: PASS')