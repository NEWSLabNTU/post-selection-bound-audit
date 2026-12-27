"""Check additional suggestions against previously released, pinned scalar tables.
Run from T5 with python -I -B -X utf8 cl_mainline_overlap_20261221/review_check.py
No simulation or row data. The final three observations are synthetic coordinates.
"""
import runpy,math,hashlib,io,contextlib,json
from pathlib import Path
here=Path(__file__).resolve().parent
path=here/'audit.py'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'
out=io.StringIO()
with contextlib.redirect_stdout(out):
    data=runpy.run_path(str(path))
assert out.getvalue().splitlines()==(here/'CHECKS.txt').read_text(encoding='utf8').splitlines()
emit,same,keys,seeds,row,values,get,iv=[data[i] for i in ('emit','same','keys','seeds','row','values','get','intervals')]
# If d=i-z and t=sum(I-Z)/n_day_in_cell, then i/20-z <= t <= i-z/20.
# The same holds for d=s-f and S-only/N6-only. Relax the ceiling by 1e-8.
def lower(d,t):
    return max(0,d,math.ceil((20*t-d)/19-1e-8),math.ceil(20*(d-t)/19-1e-8))
for k in keys:
    for label in ('actual_J','P_diff','speed'):
        cells=(data['order'][label][k]['cells'] if label!='speed' else
               {name:obj[k] for name,obj in data['speed']['bands'].items()})
        bounds=[]
        for key,c in cells.items():
            n,s,f,l,h,*_=row(c)
            d=c['counts']['days']
            assert c['counts']['recordings']==d
            a,b=[c[q+'_rate']['day_equal']['value'] for q in ('S','N6')]
            L=lower(s+f-n,d*(a+b-1));H=s-lower(s-f,d*(a-b))
            assert l<=L<=H<=h
            bounds.append((l,h,L,H))
            if (k,label,key)==('20261007','actual_J','Q2|L>=53'):
                emit('07 Q2 L>=53: n,s,f,days,delta,lower',n,s,f,d,d*(a+b-1),L)
                assert s+f==n and L==2
        emit(k,label,'raw then also using cell day rates',*map(sum,zip(*bounds)))
    if k=='20261008':
        low=iv[k][0];a=get(k,'S');b=get(k,'N6')
        emit(k,'I/(A union F) lower, count then mass',2098/(3100+3015-2098),low/(a+b-low))
        assert 3*low>a+b
emit('fit, joint N6 absolute and fraction, min of joint |D| and fraction of all |D|, min joint X, U at joint majority threshold, local oracle UB')
for k,V in zip(seeds,values):
    x,y,d,T,da,off,toff,u,v,aA,bA,hs,hn,p,q,ca,cb=V
    yabs=y+2*hn; yabsI=yabs-toff; dabs=p+q+ca+cb; mind=q-v+ca-u
    same(dabs,2*(p+q)-d);same(yabsI,x-da+2*(hn-v))
    assert q>v and ca>u and aA-(hs-cb)<0
    emit(k,yabsI,yabsI/yabs,mind,mind/dabs,x-p,da-d/2,aA-(hs-cb))
    if k=='20261007':assert mind/dabs>.5 and x>p
emit('fit, joint min +X per mass, only max +X per mass, joint min |D| per mass, only max |D| per mass, S gain/move, N6 upper gain/move')
for k,V in zip(keys,values):
    x,y,d,T,da,off,toff,u,v,aA,bA,hs,hn,p,q,ca,cb=V
    m=iv[k][1];s=get(k,'S')-m
    bounds=((x+hs-p)/m,p/s,(q-v+ca-u)/m,(p+cb)/s)
    if k=='20261006':assert bounds[0]>bounds[1] and bounds[2]>bounds[3]
    g=data['geometry']['systems'][k]['groups']['V_prime']
    ys=y/(y+2*hn);xs=g['acted_per_mm']
    assert xs>ys and min(x,y)>0
    emit(k,*bounds,xs,ys)
# Three synthetic 2D examples with exact ADE distances. Positive means improvement.
c=(0.,0.); action=(6.,0.); goal=(6.,8.)
S=[(3.,8.-math.sqrt(r*r-9)) for r in (3,7,9.5)]
dist=math.dist
X=[dist(c,goal)-dist(p,goal) for p in S]
all_rows=[]
for flags in [(1,0,1),(0,1,1)]:
    N=[action if f else c for f in flags]
    Y=[dist(c,goal)-dist(p,goal) for p in N]
    D=[x-y for x,y in zip(X,Y)]
    plus=lambda t:max(t,0)
    ds=[dist(p,c) for p in S]
    sn=[dist(p,q) for p,q in zip(S,N)]
    for a,b in zip(ds,sn):same(a,b)
    totals=[sum(plus(sign*x) for x in ar) for ar in (X,Y,D) for sign in (1,-1)]
    totals += [sum(plus(plus(t*x)-plus(t*y)) for x,y in zip(X,Y)) for t in (1,-1)]
    totals += [sum(flags),sum(D),sum(Y),sum(dist(n,c) for n in N)]
    net=sum(f*d for f,d in zip(flags,D))/3
    all_rows.append((totals,net))
    emit('Synthetic: F, common D, all D, S-C and S-N6 distances',flags,net,sum(D)/3,*ds,*sn)
for a,b in zip(all_rows[0][0],all_rows[1][0]):same(a,b)
same(all_rows[0][1],7/6);same(all_rows[1][1],-1/6)
emit('Geometry witness preserves signed totals and the two S-distance vectors, not every joint moment or the D distribution.')
