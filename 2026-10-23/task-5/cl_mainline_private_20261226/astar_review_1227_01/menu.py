"""Subset, ordering and paired gains on synthetic menus only.
No production routines executed. One synthetic 1D example is repeated across all frames.
"""
from fractions import Fraction as F
from math import isclose
from random import Random
def check(label,a,b):
    print(label,'observed',a,'expected',b)
    if a!=b:raise AssertionError(label)
def rep(x):
    out=[0]
    while len(out)<min(8,len(x)):
        out.append(max((i for i in range(len(x)) if i not in out),key=lambda i:min(abs(x[i]-x[j]) for j in out)))
    return out
def s(x,rr,p,tau):
    j=max((i for i in sorted(rr) if i),key=lambda j:abs(p)-abs(p-x[j]))
    return j if abs(p)-abs(p-x[j])>tau else 0
def record(x,p,y,tau):
    x=list(map(F,x))
    a=list(range(len(x)));r=rep(x)
    i=s(x,a,p,tau);k=s(x,r,p,tau)
    j=min(sorted(r),key=lambda j:abs(x[j]-x[i]))
    f=[abs(y)-abs(y-d) for d in x]
    H=max(f);hr=max(f[d] for d in r)
    assert H>=hr>=0 and H>=f[i] and hr>=f[k]
    assert (i!=0 and i not in r) or i==k
    assert abs(f[i]-f[k])<=abs(x[i]-x[k])
    assert f[i]-f[k]==(f[i]-f[j])+(f[j]-f[k])
    return r,(i,j,k),(H,hr,f[i],f[k],f[i]-f[j],f[j]-f[k])
A=record([0,'.5','1.5',3,-3,-6,-9,-12,1,2],1,2,0)
B=record([0,'1.2','2.8',-3,-6,-9,-12,-15,2],0,2,0)
for name,e in [('A',A),('B',B)]:print(name,'greedy ids; full, nearest, rescore; HA,HR,SA,SR,first,second:',e)
check('two full gate decisions', (A[1][0],B[1][0]), (8,0))
check('tied nearest and rescored use original smaller id',A[1][1:],(1,1))
H,h,a,b,l,r=[(u+v)/2 for u,v in zip(A[2],B[2])]
check('Q using closed gate vs dropping closed HR',(h/H*a-b,A[2][1]/2/H*a-b),(F(7,80),-F(1,16)))
check('Q = Ls - SA/HA times lost H', h/H*a-b,l+r-a/H*(H-h))
# A nearest-noop example with a 1 mm chosen move and a -3 mm forced gain.
# R includes 0 and -3. S selects 1 on A, threshold 0 means R chooses 0.
C=record([0,-3,-6,-9,-12,-15,-18,-21,1],1,1,0)
check('nearest + reselect actual pair vs omit noop',(C[2][4:],(1+3,-3)),((1,0),(4,-3)))
rng=Random(2727691);ne=ng=nd=0
for _ in range(2000):
    x=[0]+[rng.randint(-20,20) for _ in range(12)]
    rr,(i,j,k),z=record(x,rng.randint(-13,13),rng.randint(-13,13),rng.randint(0,5))
    ne+=i==0;ng+=i!=0 and i in rr;nd+=i!=0 and i not in rr
check('partition and exact protected-choice invariance',ne+ng+nd,2000)
print('off, on kept, on deleted',ne,ng,nd)
print('RESULT: PASS')