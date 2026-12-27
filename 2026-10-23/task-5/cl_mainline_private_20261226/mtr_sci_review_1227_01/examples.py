"""Algebra and synthetic 30-frame constant-axis ADE only. No trained systems or private inputs."""
import sys,itertools
from fractions import Fraction as Q
print('Python',sys.version.split()[0],'stdlib Fraction, no sampling or thresholds. All numbers below hypothetical.')
def ck(k,v,w):
    print(k,'observed',v,'expected',w)
    if v!=w:raise SystemExit(2)
# 60 equally weighted windows per fold, repeated fit/validation distribution.
# Two disjoint types A and B. The S arm chooses t on A and abstains on B.
# Both have same prior within a world, base arms gated off. A constant student is the MSE minimizer.
# Fit X for A exactly. Its B error cannot move. Fit T to median b. Joint T+S exactly fits.
for nA in (15,20,24):
    n=60;p=Q(nA,n);t=12/p;b=4/p
    student=p*t
    ck('constant student',student,12)
    def risk(x,z):
        a=x*t+z*student
        y=z*student
        return p*abs(t-a)+(1-p)*abs(b-y)
    def l(v):return str(v)
    B=risk(0,0);X=risk(1,0);S=risk(1,0);T=risk(0,b/student)
    joint=(1-b/t,b/student); J=risk(*joint)
    ck('nonnegative weights',min(joint)>=0,True)
    ck('T median proof',p<Q(1,2),True)
    ck('X minimum',X,(1-p)*b)
    ck('T minimum',T,p*(t-b))
    ck('J minimum',J,0)
    A=B-X;E=T-J;H=B-S;D=T-X;V=B-T
    print('synthetic p t b student B X S T J -> A E H D V',*[l(v) for v in (p,t,b,student,B,X,S,T,J,A,E,H,D,V)])
    ck('A E H all equal across synthetic worlds',(int(A),int(E),int(H)),(12,8,12))
    ck('D=A-V',D,A-V)
    ck('H=V+E-(S-J)',H,V+E-(S-J))
    ck('D against direct risk',D,12-b)
# Counterexample to inferring significance of a change from two marginal bands: no random draws needed.
# d_A = g_X-g_B, d_E = g_J-g_T, d_H = -g_B where g_Z=R_Z2-R_Z3. Pure risk arithmetic.
print('sensitivity identities in hypothetical units')
for gB,gX,gT,gJ in [(2,2,1,1),(2,1,2,1),(1,2,1,2)]:
    B,X,T,J,S=10,8,9,7,9
    b,x,t,j=B-gB,X-gX,T-gT,J-gJ
    diff=((b-x)-(B-X),(t-j)-(T-J),(b-S)-(B-S))
    ck('A3-A2 E3-E2 H3-H2',diff,(gX-gB,gJ-gT,-gB))
# A rounding-order demo with exact binary inputs: subtract per seed, then average vs reverse.
a=(10.,20.,30.);b=(9.,19.,29.5)
left=sum(s-t for s,t in zip(a,b))/3
right=sum(a)/3-sum(b)/3
print('same real-arithmetic difference, two floating evaluation orders',repr(left),repr(right),'bitwise equal',left.hex()==right.hex())
print('RESULT: PASS')