"""One additional independent illustration: a fixed common centered reference, exchange, and a time-curve check.
python -B -u cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\\common.py
No model code, data, randomness, or network. Distances in mm, scalar or planar."""
from math import dist,fsum,isclose,hypot
from statistics import mean
from collections import Counter
import sys
print(sys.version)
m=(2.,2.); X=[(1.,2.)]*80+[m]*40+[(3.,2.)]*80;Y=[(2.,1.)]*80+[m]*40+[(2.,3.)]*80
M1=[(3.,2.),(2.,2.8)]
M2=[(2.,6.),(2.,2.8)]
def L(q,d):return fsum(dist(t,d) for t in q)/len(q)
def select(q,M):return min(M,key=lambda d:L(q,d))
U=(X[::2]+Y[::2])
def info(name,Q,P,M):
    out=[]
    for j,(q,p,A) in enumerate(zip(Q,P,M)):
        other=Q[1-j]
        own,sw,point,globalmix=[select(t,A) for t in [q,other,[m],U]]
        R=lambda d:L(p,d)
        out.append((R(point)-R(own),R(globalmix)-R(own),R(point)-R(globalmix),R(sw)-R(own)))
    a,b,c,d=map(mean,zip(*out))
    print(name,'Z point-Q, improvement vs common mixed Q, improvement from common mix, improvement vs swapped',a,b,c,d,'identity expected 0 observed',a-b-c)
    assert isclose(a,b+c,abs_tol=1e-12)
    return (a,b,c,d)
data=[info('matching', [X,Y],[X,Y],[M1,M1]),
      info('constant truth law', [X,Y],[X,X],[M1,M1]),
      info('same constant truth law, unequal menus', [X,Y],[X,X],[M1,M2])]
print('Positive matched-vs-swapped signal with constant law and unequal menus expected True observed',data[2][-1]>0)
assert data[2][-1]>0
print('Common 50/50 mixture and point choose same actions expected True observed',all(q[2]==0 for q in data))
assert all(q[2]==0 for q in data)
# Candidate at (0,1) competes with (0.9,0) around same center 0. A simple global error shape (0,±1) helps even when true laws identical.
# Moment-matched rank reversal: law has center and variance fixed; change tail frequencies along x.
A=[(1.,0.),(0.,.8)]
X1=[(-1.,0.)]*80+[(0.,0.)]*40+[(1.,0.)]*80
X2=[(-2.,0.)]*20+[(0.,0.)]*160+[(2.,0.)]*20
for name,P,winner in [('broad',X1,0),('rare',X2,1)]:
    meanx=mean(x for x,y in P);varx=mean(x*x for x,y in P)-meanx**2
    costs=[L(P,d)-L(P,(0,0)) for d in A]
    print(name,'mean x, variance x, costs, winner',meanx,varx,costs,select(P,A),'expected 0,0.8, action',A[winner])
    assert meanx==0 and varx==0.8 and select(P,A)==A[winner]
# Comparing shape matching under conditional homogeneity, identical menus and with matching but different ages of uncertainty.
# Paired upper bound even before realizations. No privileged evaluation outcome used in this formula.
for name,P in [('broad',X1),('rare',X2)]:
    d0=select([(0,0)],A);dQ=select(P,A)
    x=[dist(y,d0)-dist(y,dQ) for y in P]; b=mean(x)
    den=dist(d0,dQ)
    print(name,'empirical mean real under correct law, upper via distance, expected 0<=mean<=cap',b,den)
    assert 0<=b<=den
print('PASS')