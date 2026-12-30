"""Independent exact examples for the synthetic recovery criterion only.
python -B -u examples.py
No inputs, no fit on the held-out exercise. Units mm; identical frames on one spatial axis, scalar ADE.
Each outer fold and each of three seeds has the same composition, so weights fixed on the other folds apply here.
"""
from fractions import Fraction as F
import sys
print(sys.version)
def check(label,measured,expected):
    print(label,"observed",measured,"expected",expected)
    assert measured==expected
def cmp(a,r):
    return 'uninformative' if a<=0 else ('pass' if 10*r>=9*a else 'fail')
def err(y,p):
    return sum(abs(a-b) for a,b in zip(y,p))/len(y)
def blind(k,n):
    # Student equal to unconditional mean, scaled by a non-negative factor fit on the other folds.
    # With this binary signal, inspecting the two knots of the L1 objective suffices.
    x=[F(1)]*k+[F(0)]*(n-k)
    m=F(k,n);E=err(x,[F(0)]*n);U=min(err(x,[m*s]*n) for s in [F(0),1/m])
    V=err(x,x); sq=1-sum((y-m)**2 for y in x)/sum(y*y for y in x)
    return E,V,U,(E-U)/(E-V),sq,cmp(E-V,E-U)
check('19 open, 1 closed, candidate blind',blind(19,20),(F(19,20),0,F(1,20),F(18,19),F(19,20),'pass'))
check('matched on/off, candidate blind',blind(10,20),(F(1,2),0,F(1,2),0,F(1,2),'fail'))
check('no recovery target',cmp(0,1),'uninformative')
check('negative teacher improvement',cmp(-1,2),'uninformative')
check('boundary inclusive',cmp(10,9),'pass')
check('just below',cmp(10000,8999),'fail')
# Matched pairs: base, S, and four example actions. Common error constant outside teacher dimension is zero.
y=[F(1),F(0)]
b=err(y,[0,0]);v=err(y,y);A=b-v
for a,c,expected in [(F(1),F(0),F(1)),(F(9,10),F(0),F(9,10)),(F(19,20),F(1,20),F(9,10)),(F(9,10),F(1,10),F(4,5))]:
    U=err(y,[a,c])
    check('paired (on/off) output '+str((a,c)),((b-U)/A,U-v), (expected,(1-expected)*A))
r=[q/10 for q in y]
E_fixed=err(y,r)
E_refit=err(y,[10*q for q in r])
check('student shrunk to one tenth, recovery after refitting versus fixed teacher weight',
   ((b-E_refit)/A,(E_fixed-v)/A),(F(1),F(9,10)))
# Same denominators inside each seed. Average first, then compare.
delta=[F(10),F(1),F(1)];stu=[F(10),F(1),F(0)]
check('ratio of equal-seed means and mean of ratios', (sum(stu)/sum(delta),sum(s/d for s,d in zip(stu,delta))/3),(F(11,12),F(2,3)))
print('RESULT: PASS')
