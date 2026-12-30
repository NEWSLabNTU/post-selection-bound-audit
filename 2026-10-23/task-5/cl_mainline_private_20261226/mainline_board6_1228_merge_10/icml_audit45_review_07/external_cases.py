"""Independent use of finite distributions from the consultations. No fitted data, no external services. Run python -B -u external_cases.py."""
from math import dist, comb, fsum
from fractions import Fraction as F
import sys
print('Python',sys.version)
def mix(t,q):return fsum(a*b for a,b in zip(t,q))
states=[-1,0,1]
for weights in [(1/3,1/3,1/3),(.4,.2,.4)]:
    print('group probabilities',weights)
    losses=[]
    for i,r in enumerate(states):
        def loss(k,local):
            # Work in offsets relative to target's own local median.
            # local=True means its actual centered shape is a point, else the raw pool shifted at will.
            v=(0,0,0) if local else states
            return [mix(weights,[dist((k+z,0),a) for z in v]) for a in [(1,0),(0,.8)]]
        # Order: Q/M, Cc, P, alternative local shape at pool center. True offsets all zero.
        metrics=[loss(0,True),loss(0,False),loss(-r,False),loss(-r,True)]
        choices=[0 if a[0]<a[1] else 1 for a in metrics]
        row=[(1,.8)[a] for a in choices]+[abs(r)]
        losses.append(row)
        print(r,'rankings',choices,'distance losses',row)
    Q,Cc,P,alternate,D=[mix(weights,k) for k in zip(*losses)]
    print('T H K H+K, shape-first step and center-second step, direct center saving',Q-Cc,Cc-Q,P-Cc,P-Q,P-alternate,alternate-Q,D)
# Exact binomial tail under a common unknown law. Training medians nonzero only on a rare event.
def right(n):
    r=F(49,10000)*n
    m=int(r)+1
    return 1-sum(F(comb(n,k)*199**(n-k),200**n) for k in range(m))
a=right(201);b=right(2001);gap=(a-b)*F(1,5000)
bd=2**201*F(1,200)**101+2**2001*F(1,200)**1001
print('rare outcome common law: select right P201 P2001 and improvement, bound on absolute change by recentering',float(a),float(b),float(gap),float(2*bd))
# Under the sharp pooled null an arithmetic half-swap gives a positive number for unequal menus.
# Costs under equally weighted X,Y using exact source probabilities 2/5,1/5,2/5.
Ea=(1+(.8*2**.5+.2))/2
Eb=((.8*1.64**.5+.16)+(.8+.16))/2
print('Pooled costs A B',Ea,Eb,'H=0 with insensitive first menu, Match of 1/2 rotation',.25*(Ea-Eb))
print('Done. Additional cases, no formal tests.')