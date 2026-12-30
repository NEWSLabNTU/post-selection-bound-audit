"""Ranking with fixed dispersion and no window-specific information. Exact enumeration.
Run python -B -u cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\\constant_law.py. Single axis duplicated over 15 pairs. Distances in mm."""
from fractions import Fraction as F
from itertools import product
from statistics import mean
import sys
print(sys.version,'No files or draws.')
law=[F(-1)]*2+[F(0)]+[F(1)]*2
a=(F(7,5),F(0))
b=(F(4,5),F(4,5))
m=(F(0),F(0))
dist=lambda x,y:mean(abs(i-j) for i,j in zip(x,y))
cases=list(product(law,repeat=2))
def risk(x):return mean(dist(x,y) for y in cases)
print('candidate A,B; distances from the common center',dist(m,a),dist(m,b),'expected 7/10 4/5')
assert (dist(m,a),dist(m,b))==(F(7,10),F(4,5))
print('same law all frames, all windows. Expected excess costs 3/10 and 4/25, observed',risk(a)-risk(m),risk(b)-risk(m))
assert (risk(a)-risk(m),risk(b)-risk(m))==(F(3,10),F(4,25))
print('Q vs point under true common law, predicted gain 7/50 observed',risk(a)-risk(b))
assert risk(a)-risk(b)==F(7,50)
def discount(x):return dist(x,m)-(risk(x)-risk(m))
print('discount diff = advantage + median premium',discount(b)-discount(a),risk(a)-risk(b)+dist(b,m)-dist(a,m))
assert discount(b)-discount(a)==F(6,25)
# 200 equally weighted, 30 frames. Translate both laws so both are desirable, median at 3 each frame.
def trans(x):return tuple(i+3 for i in x)*15
Z=m*15
ys=[trans(y) for y in cases]*8
J=lambda d:mean(dist(d,y) for y in ys)
print('sample, frames, expected 200 30 observed',len(ys),len(ys[0]))
assert (len(ys),len(ys[0]))==(200,30)
print('mean gains vs abstain A and B, >0 expected',J(Z)-J(trans(a)),J(Z)-J(trans(b)))
assert J(Z)>J(trans(a))>J(trans(b))
# Deterministic shape as a robust loss, evaluated directly at the identical central residual.
def rho(r):return F(1,5)*abs(r) if abs(r)<=1 else abs(r)-F(4,5)
for x in (a,b,m):
    print('rho exact vs enumerated',mean(map(rho,x)),J(trans(x))-J(trans(m)))
    assert mean(map(rho,x))==J(trans(x))-J(trans(m))
print('PASS')