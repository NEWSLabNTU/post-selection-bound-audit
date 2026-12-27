"""B2 independent receipt calculation: in-domain only, no file access or outputs."""
from math import sin,cos,isfinite
import numpy as np
def need(q):
    if not q:raise ValueError("training source unresolved")
def verify(sealed,paired,ordered,table,abs_m,abs_speed):
    need(all(isfinite(t) and t>=0 for t in (abs_m,abs_speed)))
    need(sealed.same_runtime_and_load_identity() is True and sealed.approved_training_only() is True)
    seen=set();values=[];motion=[]
    order=iter(ordered)
    for key,b,g in paired:
        need(key==next(order)==g.key==b.key and key not in seen);seen.add(key)
        need(b.xy60.shape==(6,60,2) and len(b.scores)==6 and np.isfinite(b.xy60).all())
        p=list(map(float,b.scores))
        need(all(map(isfinite,p)))
        top=p.index(max(p));need(top==b.top and isfinite(g.v0))
        if not g.selected or g.v0<.5:continue
        x,y,h=g.pose;c=cos(h);s=sin(h)
        row=[]
        for i,(wx,wy) in enumerate(b.xy60[top,:30]):
            dx,dy=wx-x,wy-y
            row.append([c*dx+s*dy-g.y[i,0],c*dy-s*dx-g.y[i,1]])
        motion.append(row);values.append(g.v0)
    need(len(seen)==36854 and len({k[0] for k in seen})==100 and next(order,None) is None)
    v=sorted(values);q=[]
    for j in range(1,10):
        a=(len(v)-1)*(j/10);l=int(a)
        t=a-l
        x0,x1=v[l],v[l+1]
        q.append(x0+(x1-x0)*t if t<0.5 else x1-(x1-x0)*(1-t))
    need(np.isfinite(motion).all() and np.max(abs(np.array(q)-table.cuts))<=abs_speed)
    need(np.asarray(q).tobytes()==table.cuts.tobytes())
    lab=np.array([sum(y>=edge for edge in q) for y in values])
    need(np.array_equal(lab,table.membership))
    for i in range(10):
        u=np.sort(np.array(motion)[lab==i],axis=0);n=len(u)
        need(n>=5 and n==table.counts[i])
        ref=(u[(n-1)//2]+u[n//2])/2
        need(np.max(abs(ref-table.values[i]))<=abs_m)
        need(ref.tobytes()==table.values[i].tobytes())
    return sealed.compare_and_retire_private_only()
