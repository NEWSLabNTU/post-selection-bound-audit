"""From T5: python -I -B -X utf8 cl_mainline_step_design_20261221/tangent.py
Purely synthetic per-frame norms / derivatives. Aggregate 07 numbers fix only the targets.
"""
import math,hashlib
from pathlib import Path
p=Path(__file__).with_name('DESIGN.txt')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='2bc75acb2c1c3022c2c3859c86dc82a76e10b6ba8e2d266f89a9ca6fce73f32e'
lines=p.read_text('utf8').splitlines()
q,w=map(float,lines[4].split()[1:3]);delta=float(lines[1].split()[1])
def certificate(A,B,w):
    if A<=0:return 0.
    if B>=0:return w
    return A*(w-B)/(A-B)
def frame(e,u):
    end=tuple(x+y for x,y in zip(e,u))
    c,n,d=(math.hypot(*z) for z in (e,end,u))
    value=lambda r:c-math.hypot(*(x+r*y for x,y in zip(e,u)))
    D0=-d if c==0 else (c*c-n*n+d*d)/(2*c)
    D1=d if n==0 else (c*c-n*n-d*d)/(2*n)
    assert D0+1e-10>=c-n>=D1-1e-10
    for i in range(21):
        r=i/20;v=value(r)
        assert abs((c-v)**2-((1-r)*c*c+r*n*n-r*(1-r)*d*d))<1e-10
        assert v<=min(r*D0,c-n+(r-1)*D1,certificate(D0,D1,c-n))+1e-10
    return c-n,D0,D1,value
states=[(a,b) for a in range(-2,3) for b in range(-2,3)]
pairs=[frame(e,u) for e in states for u in states]
print('synthetic frame pairs x grid; includes c=0, n=0, d=0',len(pairs),21)
for xs in [(.5,.5),(.25,.75)]:
    f=[frame((-x,0),(1,0)) for x in xs]
    w0,A,B=[sum(x)/len(f) for x in zip(*(z[:3] for z in f))]
    M=max(sum(z[-1](i/8) for z in f)/len(f) for i in range(9)) # included all kinks
    print('crossings; w A B U M',xs,w0,A,B,certificate(A,B,w0),M)
    assert (w0,A,B)==(0.,1.,-1.)
for goal in (q,q-delta):
    print('07 q; necessary slope at 0 strictly larger, slope at 1 strictly smaller',goal,goal,w-goal)
