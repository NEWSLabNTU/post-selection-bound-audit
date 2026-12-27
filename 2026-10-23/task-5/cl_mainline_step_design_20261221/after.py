"""From T5: python -I -B -X utf8 cl_mainline_step_design_20261221/after.py
Checks of the review and extensions. Approved aggregate values and synthetic arithmetic only.
"""
from pathlib import Path
from fractions import Fraction as F
import io,runpy,contextlib,math,hashlib
here=Path(__file__).resolve().parent
p=here/'design.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b7d1bca379239b157a7c474adf6f9e565233aa446ec7dd8acd79c1a396b0c60e'
with contextlib.redirect_stdout(io.StringIO()) as s0:d=runpy.run_path(str(p))
assert s0.getvalue().splitlines()==(here/'DESIGN.txt').read_text('utf8').splitlines()
g=d['g'];out=d['out'];rows=d['rows'];seeds=d['seeds'];same=d['same'];delta=d['D']
out('07 actual J lowest group; n S F, days, native, C, Y, N6 rate, S rate, min Z, max movement all, max Z average, min required if uniform 64')
r=g['order']['actual_J'][seeds[1]]['margins']['Q1|all L']
n,A,N=g['row'](r)[:3];days=r['counts']['days']
for j in ('J_native','C-med - S0','N6 - C-med','S - N6'):
    assert (r[j]['days'],r[j]['windows'])==(days,n)
for j in ('S_rate','N6_rate'):assert (r[j]['day_equal']['days'],r[j]['day_equal']['windows'])==(days,n)
J=r['J_native']['value'];C=J-r['C-med - S0']['value'];Y=r['N6 - C-med']['value']
F0=r['N6_rate']['day_equal']['value'];S0=r['S_rate']['day_equal']['value']
mmax=2*C-Y;z0=F0-S0;out(n,A,N,days,J,C,Y,F0,S0,z0,mmax,mmax/z0,64*z0)
assert (n,A,N,days)==(817,6,609,226) and mmax<64*z0
# Under original full weights, a member weight divided by the cell weight is
# days/243 * count(cell on this day)/count(all on this day), <= days/243.
s,w,strict,ell,T,ms,h=rows[1]
upperQ=mmax*days/243;minQ=(N-A)/(243*20)
old=next(l for l in (here.parent/'cl_mainline_short_step_20261221/STEP.txt').read_text('utf8').splitlines() if l.startswith('07 toy: strict'))
assert hashlib.sha256((here.parent/'cl_mainline_short_step_20261221/STEP.txt').read_bytes()).hexdigest()=='6e7c384f4fc6582e11b01a30edb1b643f2b94759f3bbb6ecff6e7d55d8d823b7'
toy=float(old.split()[-3])+1e-9
minM=2*s-w+T;rem=minM-upperQ
out('Q1 full Z min mass, full N6 upper contribution, necessary Z length for half if I linear, length required outside Q1',minQ,upperQ,minM,rem)
for name,z in [('old_mass_upper',toy),('observed_upper',d['zmax'])]:
    mass=z-minQ;upperM=upperQ+64*mass
    out(name,z,'non-Q1 max Z mass, necessary non-Q1 Z mean d, overall Z max d if rest<=64, half max if I linear',mass,rem/mass,upperM,(w+upperM-T)/2)
out('seed V(N6 on I), lower (2/3) S, m_S*2/3, min m_NI, lower margin vs N6 on I, min movement saved; admissible t open interval')
lower=[];upper=[]
for k,row,z in zip(seeds,rows,g['values']):
    s,w,strict,ell,T,ms,h=row;I=w+z[5];abI=ell-T
    assert 2*s/3>I>w and 2*ms/3<abI
    lower.append(I/s);upper.append(abI/ms)
    out(k,I,2*s/3,2*ms/3,abI,2*s/3-I,abI-2*ms/3,I/s,abI/ms)
out('joint open interval',max(lower[:3]),min(upper[:3]))
out('If all smaller neighbors exist and none reverse, separate maximum bound vs s',2*rows[-1][1],rows[-1][0])
def Mmax(m,p,h):
    t=m-p-h;w=p-h
    if t<=0:return w
    return w+m*t/(2*(m-h))
def mmin(goal,w,h):
    assert goal>w>=0
    D=goal-w;b=w+2*h+2*D
    return (b+math.sqrt(b*b-8*D*h))/2
out('seed ell; necessary for any by half; sharp any by signs; half itself; necessary any vs Delta; ratios no hidden rounding')
for k,row in zip(seeds,rows):
    s,w,strict,ell,T,ms,h=row;p=w+h
    m=mmin(s,w,h)
    out(k,ell,s+2*h,m,2*(s+h),mmin(s-delta,w,h) if w<s-delta else 'reached')
    same(Mmax(m,p,h),s)
    assert m>s+2*h
# Exact upper using only the two sign masses and the total movement.
tests=0
for p in range(1,8):
    for h in range(0,p+1):
        for t in [F(1,4),F(1),F(5),F(21)]:
            m=p+h+t;w=p-h;rstar=(m+w)/(m+w+t)
            cap=Mmax(m,p,h)
            # Two signed contributions, positive triangle and negative line. Sharpness.
            assert rstar>=F(1,2) and cap==min(rstar*(p+t),p+(1-rstar)*(p+t))-rstar*h
            for i in range(33):
                r=F(i,32);U=min(r*m,w+(1-r)*m,r*w+max(r,1-r)*t)
                assert U<=cap
                for a in [F(0),F(1,3),F(1)]:
                    dp=p+a*t;dn=h+(1-a)*t
                    assert min(r*dp,p+(1-r)*dp)+min(r*dn,-h+(1-r)*dn)<=U
                    tests+=1
out('rational envelope checks',tests)
# Same movement and identical grid, different peaks (any fixed nontrivial mesh).
for a,b in [(F(1,2),F(3,4)),(F(3,4),F(1))]:
    c=(a+b)/2;f=lambda z,r:z-abs(z-r)
    assert all(f(c,x)==(f(a,x)+f(b,x))/2 for x in (0,a,b,1))
    print('left right peaks with unit displacement',a,b,c,a)
