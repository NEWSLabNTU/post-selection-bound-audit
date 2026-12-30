"""Synthetic checks for the scope discussion. No project data, imports or fit objects."""
import itertools, math, sys
from fractions import Fraction as F
print("Python",sys.version,"stdlib only, deterministic, no data")
n=0
def check(name,observed,expected):
    global n
    print(name,"observed",observed,"expected",expected)
    if observed!=expected:raise AssertionError(name)
    n+=1

# Constant 2D trajectories along x. A signed a=-lambda*e is a displacement from C. Units mm.
def policies(a,d,tau,valid=True):
    b=abs(a)
    q=abs(a-d)
    S=valid and b-q>tau
    CGS=valid and b>tau
    return (S,CGS,d if S else 0,a if CGS else 0)
def diff(Sout,CGout,y):
    return abs(y-CGout)-abs(y-Sout)
a=10
t=6
S,G,X,Z=policies(a,3,t)
check("S score, CG_S score, tau",(abs(a)-abs(a-3),abs(a),t),(3,10,6))
check("eligible, CG_S only",(S,G,X,Z),(False,True,0,10))
check("when y=C, S minus CG_S (mm)",diff(X,Z,0),10)
check("when y=C+10, S minus CG_S (mm)",diff(X,Z,10),-10)
check("wrong implementation CG_S borrows S mask, passes one-way inclusion",(not S) or S,True)
check("same mutation fails direct action check", (a if S else 0)==Z,False)
check("no swap blocks both",policies(a,3,t,False),(False,False,0,0))
check("perfect candidate",policies(a,10,t),(True,True,10,10))
check("strict S, equal score to threshold",policies(a,6,t),(False,True,0,10))
check("strict CG_S, equal score to threshold",policies(a,6,10),(False,False,0,0))
# Fixed-window losses, not fits. S has smaller error than same-parameter, larger than independent.
JS,JC,JC_S,JQ,JR=4,2,7,1,3
F1=JR-JQ
F2=JS-JQ
baseline=JC-JS
F3=JC-JR
check("S-CG(F0) and S-CG_S can oppose",(baseline,JC_S-JS),(-2,3))
check("F1, F2, F3 correct, S-CG correct",(F1,F2,F3,baseline),(2,3,-1,-2))
check("F1 telescope",baseline+F2-F3,F1)
check("single substitution caught",(JC_S-JS)+F2-F3 == F1,False)
check("dual wrong substitution still cancels",(JC_S-JS)+F2-(JC_S-JR),F1)
check("reference row independent of F1 catches dual swap",(JC_S-JS,JC_S-JR)==(baseline,F3),False)
check("same action gains decompose",(JC_S-JS)+(JC-JC_S),baseline)
# Simple candidate utilities illustrate independently restricting to kappa=0 before choosing.
u={(0,'A'):3,(0,'B'):1,(1,'A'):2,(1,'B'):4}
winner=max(u,key=u.get)
restricted=max((c for c in u if c[0]==0),key=u.get)
check("kappa selection, restricted and switched winner",(restricted,(0,winner[1])),((0,'A'),(0,'B')))
# Rational mean norms for constant two-frame motions, all gates including continuous sign, no-swap and ties.
# Verify inclusion and four identities/bounds for every legal combination by direct evaluation.
def L(v): return F(abs(v[0])+abs(v[1]),2)
def sub(u,v): return (u[0]-v[0],u[1]-v[1])
z=(0,0)
points=list(itertools.product(range(-2,3),repeat=2))
fails=[0,0,0,0]
ct=0
for a,d,tau,valid in itertools.product(points,points,(F(-1),F(0),F(1,2),F(1),F(2),math.inf),(True,False)):
    b=L(a)
    q=L(sub(d,a))
    sa=valid and b-q>tau
    ca=valid and b>tau
    X,Z=(d if sa else z),(a if ca else z)
    for y in (z,(2,-2),(-2,1)):
        v=L(sub(y,Z))-L(sub(y,X))
        fails[0]+=int(sa and not ca)
        fails[1]+=int(v!=sa*(L(sub(y,a))-L(sub(y,d)))+(ca and not sa)*(L(sub(y,a))-L(y)))
        fails[2]+=int(abs(v)>sa*q+(ca and not sa)*b)
        fails[3]+=int(d==a and X!=Z)
        ct+=1
check("synthetic window cases",ct,22500)
check("inclusion, exact split, triangle bound, exact match violations",fails,[0]*4)
print("checks",n,"expected",20)
print("RESULT: PASS")
