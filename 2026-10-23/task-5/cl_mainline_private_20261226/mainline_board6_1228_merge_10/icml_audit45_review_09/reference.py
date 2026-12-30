"""Exact check of a proposed skew example and two limits of path attribution.
python -B -u reference.py. Synthetic calculations only."""
from statistics import median
from fractions import Fraction as F
from math import fsum
import sys
print(sys.version)
def mean(x):
    x=list(x);return F(sum(x),len(x))
def shift(x,c):return [z+c for z in x]
def center(x):return shift(x,-median(x))
def risk(x,d):return mean(abs(z-d) for z in x)
def run(k):
    # Three speed groups, each with its own nearest 201 donors.
    a=[0]*134+[2]*67
    b=shift([0]*134+[-2]*67,k)
    all0=a+b+b
    E=center(center(a)+center(b)+center(b));L=center(a)
    m=[4+median(all0),4+median(a)]
    true=shift(a,4);menu=[3,6]
    actual=[]
    print('locations',m)
    for x in m:
        out=[]
        for w in [E,L]:
            costs=[risk(shift(w,x),d) for d in menu]
            assert costs[0]!=costs[1]
            winner=menu[costs.index(min(costs))]
            assert min(costs)<risk(shift(w,x),0)
            out.append(risk(true,0)-risk(true,winner))
            print(x,'law','shared' if w==E else 'local','cost',*costs,'pick',winner,'evaluation gain',out[-1])
        actual.append(out[1]-out[0])
    return m,E,L,actual[0],actual[1],actual[1]-actual[0]
r=run(0);s=run(2)
print('identical E,L expected True observed',r[1:3]==s[1:3])
assert r[1:3]==s[1:3]
for row,exp in [(r,[F(1,3),F(1,3),0]),(s,[0,F(1,3),F(1,3)])]:
    print('H0 H1 interaction expected',*exp,'observed',*row[3:])
    assert list(row[3:])==exp
# Positive gap in ranking, alone, cannot identify whether it is needed for the actual win.
for q,m,u in [(3,2,F(5,2)),(3,2,F(3,2)),(3,2,F(7,2))]:
    print('T=1 F1 nearest-minus-direct expected observed',q-m,q-u,m-u,(q-u)-(q-m))
    assert (q-u)-(q-m)==m-u
# Gate terms change when using the opposite ordering even with the same two realized endpoints.
a,b=1,0
gq,gp=1,-2
x=a*(gq-gp),(a-b)*gp
y=b*(gq-gp),(a-b)*gq
print('same policy difference expected 1 first pair and second pair observed',x,y,sum(x),sum(y))
assert sum(x)==sum(y)==1
print('No new policy or real estimates.')