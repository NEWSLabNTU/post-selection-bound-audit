"""Pure numpy student. X columns = F0, S prior (60), speed tier (1).
All targets are executed offsets, including zeros. No evaluation truth accepted.
"""
import numpy as np
from sample28c import BANK,rng,sha
Q=1200
FACTORS=(.5,1.,2.)
RIDGE=(.1,10.,1e3,1e5,1e7)
FOLDS=tuple(range(5))
INHERIT=1.e-6

def bank(width):
    g=rng(BANK)
    return g.standard_normal((width,Q)),g.uniform(0.,2.*np.pi,Q)

def stats(x):
    mean=x.mean(0); scale=x.std(0)
    scale[np.ptp(x,axis=0)==0]=1.
    if np.any(scale<=0):raise ValueError('scale')
    z=(x-mean)/scale
    # No diagonal. Repeated rows at distinct indices are included.
    r=(z*z).sum(1)
    d2=z@z.T
    d2*=-2.; d2+=r[:,None]; d2+=r[None,:]
    dist=d2[np.triu_indices(len(z),k=1)]
    median=float(np.median(np.sqrt(np.maximum(dist,0.)),overwrite_input=True))
    if not np.isfinite(median) or median<=0.:raise ValueError('bandwidth')
    return mean,scale,median

def project(x,state,omega):
    mu,sd,med=state
    return (((x-mu)/sd)@omega)/med

def phi(p,phase,c):
    return np.cos(p/c+phase)*np.sqrt(2./Q)

def select(x,y,v,t,draw):
    state=stats(x)
    om,phase=draw
    fit=project(x,state,om); val=project(v,state,om)
    my=y.mean(0); dy=y-my
    scores=[]
    for c in FACTORS:
        h=phi(fit,phase,c); mh=h.mean(0); h-=mh
        e,u=np.linalg.eigh(h.T@h)
        rhs=u.T@(h.T@dy)
        left=(phi(val,phase,c)-mh)@u
        for a in RIDGE:
            p=left@(rhs/(e[:,None]+a))+my
            scores.append((float(np.mean((t-p)**2)),c,a))
    if not np.isfinite(scores).all():raise ValueError('validation loss')
    return min(scores,key=lambda r:(r[0],r[1],-r[2])),scores,state

def refit(x,y,v,draw,c,alpha):
    state=stats(x)
    om,phase=draw
    h=phi(project(x,state,om),phase,c)
    mh=h.mean(0); my=y.mean(0); h-=mh
    a=h.T@h
    a.flat[::Q+1]+=alpha
    beta=np.linalg.solve(a,h.T@(y-my))
    pred=(phi(project(v,state,om),phase,c)-mh)@beta+my
    if not np.isfinite(pred).all():raise ValueError('prediction')
    return pred,state

def split(a,f):
    allowed=tuple(i for i in FOLDS if i not in (a,f))
    return allowed[1:],allowed[0],allowed

def student(x,s,fold,a,f,draw,memo=None):
    # Only the requesting outer fit's inputs are valid. memo confined to immutable
    # examples in which x and s are identical for swapped a/f. No truth parameter.
    train,b,whole=split(a,f)
    i=np.isin(fold,train); j=fold==b; k=np.isin(fold,whole); out=fold==f
    y=s.reshape(len(x),60)
    key=(whole,sha(x[k]),sha(y[k]),sha(fold[k]))
    if memo is not None and key in memo:
        preds,trace=memo[key]
    else:
        (_,c,al),loss,inner=select(x[i],y[i],x[j],y[j],draw)
        preds,state=refit(x[k],y[k],x[~k],draw,c,al)
        trace=dict(inner=list(train),valid=b,refit=list(whole),band=c,ridge=al,
                   inner_center=sha(inner[0]),inner_scale=sha(inner[1]),inner_med=inner[2],
                   refit_center=sha(state[0]),refit_scale=sha(state[1]),refit_med=state[2],
                   losses=loss,fit_x=key[1],fit_y=key[2])
        if memo is not None:memo[key]=(preds,trace)
    p=preds[fold[~k]==f].reshape(-1,30,2)
    return p,dict(trace,a=a,f=f,pred=sha(p))

def error(u,p):
    return np.hypot(*(u-p).transpose(2,0,1)).mean(1)

def optimum(u,p):
    # Scalar, nonnegative multiplier of a vector-valued arm; lower minimizer.
    # Inactive observations have zero derivative. Project onto p and its normal.
    x,y=p.reshape(-1,2).T
    a,b=u.reshape(-1,2).T
    w=np.hypot(x,y)
    on=w>0.
    if not on.any():return 0.
    x,y,a,b,w=(t[on] for t in (x,y,a,b,w))
    q=(a*x+b*y)/(w*w)
    h=np.abs(a*y-b*x)/(w*w)
    def right(t):
        v=t-q
        length=np.hypot(v,h)
        return np.sum(w*np.divide(v,length,out=np.ones_like(v),where=length>0.))
    if right(0.)>=0.:return 0.
    lo,hi=0.,max(1.,float(q.max()))
    for _ in range(90):
        m=(lo+hi)/2.
        if m==lo or m==hi:break
        if right(m)>=0.:hi=m
        else:lo=m
    return hi

def put(w,p,tier):
    return w[(tier>=3).astype(int),None,None]*p

def weights(u,p,tier):
    # Bottom is fixed zero. Same global inheritance check for the two groups.
    w=np.array([optimum(u[m],p[m]) for m in (tier<3,tier>=3)])
    gain=np.mean(error(u,0.)-error(u,put(w,p,tier)))
    return np.zeros(2) if gain<=INHERIT else w

def decision(a,e):
    if not np.isfinite([a,e]).all():raise ValueError('nonfinite')
    if a<=0.:return 'UNDECIDED'
    return 'PASS' if 10.*e>=9.*a else 'FAIL'
