"""No experimental records. Exact rational ADE, 30 on-axis frames. Each block is repeated ten times."""
from fractions import Fraction as Q
import sys
print(sys.version,sys.argv, 'no external inputs, synthetic units')
def check(label,value,expect):
    print(label, value, 'expected',expect,flush=True)
    if value != expect: raise RuntimeError(label)
def L(r):return sum(map(abs,r),Q(0))/len(r)
def sub(r,s,t=1):return tuple(a-t*b for a,b in zip(r,s))
def aim(r,x):return sum(((a>0)-(a<0))*b for a,b in zip(r,x))/Q(len(r))
z=(10,)*30
x=(3,Q(3,2),3)*10
for d in (3,6,30,300,30000):
    e=Q(1,d)
    u=(10+3*e,Q(23,2)-3*e,Q(17,2))*10
    v=sub(u,z)
    def f(t):return L(v)-L(sub(v,x,t))
    print('epsilon',e)
    check('u ADE, S and CG projection, S and CG net, H_C, q, S score, direction',
        (L(u),aim(u,x),aim(u,z),L(u)-L(sub(u,x)),L(u)-L(v),max(0,L(u)-L(sub(u,x))),L(sub(z,x)),L(z)-L(sub(z,x)),aim(u,(1,)*30)),
        (10,Q(5,2),10,Q(5,2),9,Q(5,2),Q(15,2),Q(5,2),1))
    A=aim(v,x)
    C=-aim(sub(v,x),x)
    F=f(1)
    check('F, A, C, M, H_after_CG',(F,A,C,L(x),max(F,0)),(Q(-3,2),Q(1,2),Q(5,2),Q(5,2),0))
    check('exact one-sided secants before first and after last knot',(f(e/2)/(e/2),(f(1-e/2)-F)/(e/2)),(A,C))
    ts=sorted({Q(0),Q(1)}|{a/b for a,b in zip(v,x) if 0<a/b<1})
    check('all breakpoints',ts,sorted({Q(0),e,1-2*e,Q(1)}))
    check('max gain, exact by piecewise linearity',max(map(f,ts)),e/2)
    check('slope bound A(F+C)/(A+C)',A*(F+C)/(A+C),Q(1,6))
    check('gain at 1/3',f(Q(1,3)),2*e-Q(1,2))
print('RESULT: PASS')