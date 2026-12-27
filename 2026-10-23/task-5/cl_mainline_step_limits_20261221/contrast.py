"""Aggregate-only diagnostic and simplified geometric examples. Run at T5.
python -IB -X utf8 cl_mainline_step_limits_20261221/contrast.py
"""
from pathlib import Path
import hashlib,contextlib,io,runpy,math
here=Path(__file__).resolve().parent
def load(n,h):
    p=here/n
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    return p
p=load("limits.py","70f2c9e614c4d68eb6a47687f6e0a458dacaa7fc4b06b870d5c36008210e0c7f")
with contextlib.redirect_stdout(io.StringIO()) as b:
    obj=runpy.run_path(str(p))
assert b.getvalue().splitlines()==load("LIMITS.txt","6493c852bbc9db1679d2869ae5274f860a35178930acd174e8c761b71fecef11").read_text("utf8").splitlines()
g,emit,same,minm=[obj[n] for n in ('g','emit','same','minimum_m')]
def kernels(V):
    s,w,D,T,da,off,to,u,v,aa,ba,hs,hn,p,q,ca,cb=V
    cp=w+hn-ca
    cm=hs-cb
    pa=w+hn-u
    ha=hn-v
    same(cp,s+hs-p);same(cm,hn-q)
    assert 0<cp<pa and 0<cm<ha
    def H(r):
        return r*u+max(0,r*pa-cp)+cb+max(0,cm-r*ha)
    return H,[0.,cm/ha,cp/pa,1.],(cp,cm,pa,ha,cb,u,v)
print('full day denominator, gap relative to S in mm. H bounds E[(f_r-X)+].')
functionals=[]
for j,(k,V) in enumerate(zip(g['seeds'],g['values'])):
    H,breaks,aux=kernels(V)
    vb,r=min((H(r),r) for r in breaks)
    assert vb<=min(H(i/1000) for i in range(1001))+1.e-10
    s,w,D,T,da,off,to,u,v,aa,ba,hs,hn,p0,q,ca,cb=V
    same(H(0),hs);same(H(1),ca+cb)
    ell=w+2*hn; m=minm(s,w,ell); x=1-D/m
    ed=p0+q+ca+cb
    same(ed,2*(p0+q)-D)
    emit(k,'cp cm pa ha cb u v',*aux)
    emit(k,'r_min r2 H_min tie_min H(.6) tie(.6) E|X-Y| tie_min_at_mNeed',r,breaks[2],vb,2*vb,H(.6),2*H(.6),ed,ed-D)
    if j<3:functionals.append((H,breaks))
def pooled(r):return sum(fun(r) for fun,br in functionals)/3
val,r=min((pooled(r),r) for fun,br in functionals for r in br)
emit('pooled common r, Hmin, tie gap, H at .6',r,val,2*val,pooled(.6))
emit('different r by fit, pooled tie gap',2*sum(min(f(r) for r in br) for f,br in functionals)/3)
# Sign identity at all quadrants and check a positive-part lower bound for synthetic distributions.
for y in range(-6,7):
    for x in range(-6,7):
        for j in range(21):
            r=j/20
            same(max(0,r*y-x),max(0,r*max(y,0)-max(x,0))+max(0,max(-x,0)-r*max(-y,0)))
            assert max(0,r*y-x)+1.e-12>=max(0,-x-max(0,-y))
print('3549 sign identities verified. Geometry below is a relaxation only, never a reconstruction.')
s,w,D,T,da,off,to,u,v,aa,ba,hs,hn,p0,q,ca,cb=g['values'][1]
f=g['get']('20261007','N6')
p=w+hn
ell=w+2*hn
m0=minm(s,w,ell)
for m in (m0,59.,60.):
    t=m-ell
    assert t<s
    # On the left half rw+(1-r)t <= max(t,(t+w)/2)<s.
    lo=s/(w+t);hi=1-D/m
    assert .5<lo<=hi+1.e-10
    emit('07 m conditional, rLo rHi, absGap from endpoint, from sign bound',m,lo,hi,p0+q+ca+cb-(1-lo)*m,2*min(kernels(g['values'][1])[0](r) for r in [lo,hi]+[z for z in kernels(g['values'][1])[1] if lo<z<hi]))
# Five step lengths in a relaxed model. Q1 conditionals are scalars, not nested sampled days.
q1=obj['conds']('20261007')['actual_Jq']['Q1']
J,C,y,x,fr,ar,days,n=obj['rowvals'](q1)
d=-y/fr
q1mass,q1z,z=.127,.126,.32
assert 609/4860<=q1mass<=609/4860+f-2971/4860
assert 603/4860<=q1z<=q1mass and 0<q1mass-q1z<=6/4860
assert .240421<f-z<.413694
# type: all-mass, positive gross, negative gross. Negative group moves away, positive group may overshoot.
cases=[(z-q1z,u,v-q1z*d),(f-z-q1mass+q1z,p-u,hn-v-(q1mass-q1z)*d)]
for m in (ell,m0,60.):
    t=m-ell
    scale=1+t/p
    peak=1-.5*t/(p+t)
    acc=[(q1mass,d,-d)]
    for mf,pp,hh in cases:
        b=(pp+hh)/mf
        acc.extend([(pp/b,b*scale,b),(hh/b,b,-b)])
    def agg(fn):return math.fsum(mu*fn(dd,yy) for mu,dd,yy in acc)
    same(agg(lambda a,b:1.),f)
    same(agg(lambda a,b:b),w)
    same(agg(lambda a,b:abs(b)),ell)
    same(agg(lambda a,b:a),m)
    same(q1z*d+acc[2][0]*acc[2][1],v)
    same(acc[1][0]*acc[1][2],u)
    def gain(r):return agg(lambda a,b:min(r*a,b+(1-r)*a))
    same(gain(peak),w+m*t/(2*(m-hn)))
    same(gain(1),w)
    if m==m0:same(gain(peak),s)
    # A linear response with identical magnitudes: per scalar use fraction (1+y/d)/2 inward.
    for _,dd,yy in acc:
        l=(1+yy/dd)/2
        assert 0<=l<=1
        same(dd*(2*l-1),yy)
    # Same C budget can be padded by common translation of the scalar residual
    # on inactive mass. No assertion about cells, PCA, menu, time or calibration tables.
    same(agg(lambda a,b:(a+b)/2),(m+w)/2)
    emit('07 simplified m, dQ1 dZ+ dZ- dI+ dI-, peak r, peak gain, linear best',m,*[v[1] for v in acc],peak,gain(peak),w)
print('End of aggregate and analytic checks.')
