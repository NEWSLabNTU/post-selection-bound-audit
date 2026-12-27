"""Exact arithmetic for ordinary paired scene resampling on the balanced sample."""
from math import comb
from fractions import Fraction as F
def check(title,obs,expected):
    print(title,'observed',obs,'expected',expected)
    assert obs==expected
def mass(n):
    return F(0) if n%2 else F(comb(n,n//2),2**n)
# With K=10 disjoint cells, N=3200, all original blocks exactly balanced.
# Conditional on multinomial occupancies the sign draws in each block are independent.
q=(1+mass(160))/2
check('central mass decreases from 160 among occupied blocks of size at least 160',all(mass(n)<=mass(160) for n in range(160,3201)),True)
p_small=10*2**160*F(19,20)**3200
p0=q**10+p_small
print('per block upper no-negative',float(q),'occupancy-exception upper',float(p_small),'atom upper',float(p0))
check('upper probability at zero < 0.00181',p0<F(181,100000),True)
check('upper probability at zero < 0.025',p0<F(1,40),True)
print('conclusion the exact conditional 2.5th percentile is positive for balanced point zero')
print('RESULT: PASS')