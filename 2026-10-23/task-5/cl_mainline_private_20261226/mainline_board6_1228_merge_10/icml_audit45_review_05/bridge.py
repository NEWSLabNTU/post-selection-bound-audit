"""Same-recipe math; deterministic 2-D symmetric samples with a point mass at the center.
All positions and distances in mm. One frame repeated 30 times (ADE same).
python -B -u cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\\bridge.py
"""
import math,sys,itertools
from collections import Counter
from statistics import mean
print(sys.version,'no random draws, standard library. No file input.')
L=math.dist
zero=(0.,0.)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
def vunit(x):
    v=L(zero,x)
    return zero if v==0 else (x[0]/v,x[1]/v)
def loss(q,x):return math.fsum(n*L(t,x) for t,n in q.items())/sum(q.values())
def sym(m,v,extra):
    # A centered atom pins the unique minimizing center. Every pair contributes >= twice its radius.
    a=Counter({m:40})
    for p,n in [(v,60),(extra,20)]:
        a[add(m,p)]+=n
        a[sub(m,p)]+=n
    return a
m=(2.,2.)
D=[(3.,2.),(2.,2.8)]
print('point winner, center',min(range(2),key=lambda i:L(m,D[i])),m,'expected 1')
assert L(m,D[1])<L(m,D[0])
for j,v in enumerate(((1,0),(0,1))):
    q=sym(m,v,v)
    cost=[loss(q,d)-loss(q,m) for d in D]
    which=min(range(2),key=cost.__getitem__)
    print('center',m,'axis',v,'r',loss(q,m),'penalties',cost,'winner',which,'expected',j,'simulated improvement by picking',loss(q,zero)-loss(q,D[which]))
    assert which==j and loss(q,zero)>loss(q,D[which])
M=[(0,0),(1,2),(-.6,.3)]
coords=[(0,0),(-1,0),(0,1),(.25,-.5),(.5,.5),(1.5,-2),(-3,4)]
targets=[(0,0),m,(3,2),(2.,2.8),(-1,.1)]
abuse=Counter(); lines=0
for m,v,h,opts in itertools.product(M,coords,coords,itertools.combinations(coords,3)):
    q=sym(m,v,h); r=loss(q,m)
    d=min(opts,key=lambda a:loss(q,a))
    c=loss(q,d)-r; nearest=min(L(m,a) for a in opts)
    qgap=loss(q,m)-loss(q,d)
    for y,A,other in itertools.product(targets+[m,d],(0,1),[zero,d]):
        realized=L(y,m)-L(y,d)
        delta=A*(realized-qgap)
        same=A*realized
        W=L(y,zero)-L(y,d if A else zero)
        R=L(y,zero)-L(y,other)
        Rstar=L(y,zero)-L(y,m if A else zero)
        errs={'qmin_minus_2r':max(0.,nearest-2*r)-c,'qmin_upper':c-nearest,
              'D_le_g':realized-dot(vunit(sub(y,m)),sub(d,m)),
              'same':abs(same-(delta-A*c)),'F1':abs((W-R)-(delta-A*c+Rstar-R))}
        lines+=1
        for k,x in errs.items():abuse[k]=max(abuse[k],x)
print('deterministic instances',lines,'expected',3*7*7*35*7*2*2)
assert lines==3*7*7*35*7*2*2
for k,x in sorted(abuse.items()):
    print(k,'observed max positive violation / abs mismatch',x,'expected <= 1e-11')
    assert x<=1e-11
print('PASS')