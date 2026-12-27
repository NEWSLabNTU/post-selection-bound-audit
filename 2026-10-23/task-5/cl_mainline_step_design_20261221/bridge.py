"""From T5: python -I -B -X utf8 cl_mainline_step_design_20261221/bridge.py
Target-specific implications and mixed-sign partitions. Released aggregate replay only.
"""
from pathlib import Path
import hashlib,runpy,io,contextlib,math
from fractions import Fraction as F
here=Path(__file__).resolve().parent
p=here/'design.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b7d1bca379239b157a7c474adf6f9e565233aa446ec7dd8acd79c1a396b0c60e'
with contextlib.redirect_stdout(io.StringIO()) as z:d=runpy.run_path(str(p))
assert z.getvalue().splitlines()==(here/'DESIGN.txt').read_text('utf8').splitlines()
D=d['D'];rows=d['rows'];out=d['out'];need=d['need'];same=d['same']
A=max(x[0] for x in rows);B=max(x[0]-x[1] for x in rows)
a=A/(A+B);loss=A*B/(A+B)
out('Observed fits only. S_max, W2_max, a, worst mm miss, interval',A,B,a,loss,1-D/A,D/B)
out('fit, s-D, lo, hi (unclipped), thresholds for s at a=.5,.6,.62,optimum; minimum m equal intervals')
for k,(s,w,*_) in zip(d['seeds'],rows):
    left,right=1-D/s,D/(s-w)
    out(k,s-D,left,right,*[need(r,s,w) for r in [.5,.60,.62,a]],math.ceil(s/D))
    if s-D>w:assert need(.60,s,w)>=s-D and need(.62,s,w)>=s-D
for x in (.5,.6,.62,2/3,a):
    M=max(s-need(x,s,w) for s,w,*_ in rows)
    same(M,max((1-x)*A,x*B))
    out('probe, worst width across fits, Delta slack',x,M,D-M)
    assert M+1e-12>=loss
s,w=rows[-1][:2];same(s/2-(s-D),D-s/2)
out('pooled half minus s-Delta, pooled independent two gate margin',(D-s/2),D-(s+d['loss'][-1])/2)
# Concave functions in two strata of different endpoint signs, exact rational numbers.
tent=d['tent'];cap=d['cap']
ctr=0
for j in range(1,9):
    for k in range(1,9):
        for t in range(1,12):
            b=F(t,12);w1=F(3);w2=F(-2)
            f=lambda r:tent(r,F(j,9),F(4),w1)
            g=lambda r:tent(r,F(k,9),F(1),w2)
            v=f(b)+g(b);vhalf=f(F(1,2))+g(F(1,2))
            B=w1;w=w1+w2
            half_bound=B+2*(vhalf-w/2)
            bound=B+(v-b*w)/min(b,1-b)
            assert F(5)<=cap(b,f(b),w1)+cap(b,g(b),w2)<=bound
            assert F(5)<=half_bound<=bound
            assert half_bound==2*vhalf-w2
            ctr+=1
out('mixed-sign checks OK',ctr)
# A two-stratum linear example. A stronger class does not imply a population claim.
out('dev and test identical; 3r, -2r; shared max, partition max',1,3)
f=lambda r:min(3*r,2-r)
g=lambda r:min(2*r,2-2*r)-r
assert (f(0),g(0))==(0,0) and (f(1),g(1))==(1,-1)
grid=[F(i,40) for i in range(41)]
assert max(f(r)+g(r) for r in grid)==max(map(f,grid))+max(map(g,grid))==2
out('negative block with no strict gain. Both peak at half: f=min(3r,2-r), g=min(2r,2-2r)-r',2)
