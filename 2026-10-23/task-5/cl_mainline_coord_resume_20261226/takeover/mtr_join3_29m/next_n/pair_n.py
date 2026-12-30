"""Synthetic nuPlan validation and final donor exclusions, menu and unconstrained pair."""
from dataclasses import dataclass
from math import fsum, hypot, isfinite
from core_n import j, np, need, physical
from cg_n import path, length, prior, decision, cg, CG, Decision

@dataclass(frozen=True,eq=False)
class Dev:
    wid:str
    day:str
    fold:int
    speed:float
    swappable:bool
    # R_of[K][j] comes from a calibration omitting K and j's own fold.
    R:object
    cal_excl:frozenset
    fit_excl:frozenset
    e_by_ridge:dict

FOLDS=frozenset(range(5))
class PairAbsent(ValueError): pass

def donors(rows,v,K):
    need(isfinite(v) and v>=0 and K<=FOLDS and len(K)<=1,'evaluation fold')
    days={}
    seen=set()
    candidates=[]
    for r in rows:
        need(type(r) is Dev and r.wid.startswith('SYNTH-DEV-') and r.wid not in seen,'dev-only')
        seen.add(r.wid)
        need(r.fold in FOLDS and days.setdefault(r.day,r.fold)==r.fold,'vehicle day')
        if not r.swappable or r.fold in K:continue
        need(r.fit_excl==r.cal_excl==K|{r.fold},'fit exclusion')
        need(isfinite(r.speed) and r.speed>=0,'donor speed')
        candidates.append(r)
    if len(candidates)<201:raise PairAbsent('short donor pool')
    return sorted(candidates,key=lambda r:(abs(r.speed-v),r.wid.encode()))[:201]

def futures(model,e,rows,size):
    need(size in (101,201) and len(rows)==201,'donor count')
    J=rows if size==201 else rows[::2]
    p=prior(model,e)
    if not model.kappa:return np.repeat(p[None],size,0)
    return np.stack([p+(-path(r.R)-prior(model,r.e_by_ridge[model.ridge])) for r in J])

def bound(x,t):
    # Independent residual subgradient certificate in metres, including duplicates.
    v=x-t
    ds=[hypot(a,b) for a,b in v]
    n=ds.count(0.)
    sx,sy=(fsum(u[k]/d for u,d in zip(v,ds) if d) for k in (0,1))
    h=hypot(sx,sy)
    if h<=n:return 0.
    return max(0.,max(a*sx+b*sy for a,b in v)*(1.-n/h)/len(v))

def solve_frame(t):
    # Modified Weiszfeld with snap check, no menu input.
    x=np.median(t,axis=0)
    for k in range(8192):
        d=np.hypot(*(t-x).T)
        if k%8==0:
            y=t[np.argmin(d)]
            by=bound(y,t)
            if by==0.:return y
            bx=bound(x,t)
            if min(bx,by)<=1.e-6:return y if by<=bx else x
        pos=d>0
        if not pos.any():return x
        diff=(t[pos]-x)/d[pos,None]
        s=diff.sum(axis=0)
        h=hypot(*s)
        n=len(d)-int(pos.sum())
        if h<=n:return x
        x=x+(1.-n/h)*s/np.sum(1./d[pos])
    raise PairAbsent('uncertified median')

def solution(t):
    need(t.shape in ((201,30,2),(101,30,2)) and np.isfinite(t).all(),'futures')
    a=np.array([solve_frame(z) for z in t.transpose(1,0,2)])
    need(fsum(bound(x,z) for x,z in zip(a,t.transpose(1,0,2)))/30. <=1.e-6,'median certificate')
    return a

def advantage(T,d):
    # Mean future improvement in metres. Stream one action at a time.
    return fsum(length(t)-length(t-d) for t in T)/len(T)

def frozen(role,m,wid,P,C,options,T):
    need(role in ('pick','correct'),'role')
    allowed=bool(options)
    if role=='correct':
        delta=solution(T)
        return decision(role,m,wid,P,C,advantage(T,delta),allowed,delta)
    best=None
    for row,key,V in options:
        delta=path(V)-path(P)
        score=advantage(T,delta)
        if best is None or score>best[0]:
            best=(score,row,key,V)
    if best is None or best[0]<=m.threshold:
        return decision(role,m,wid,P,C,best[0] if best else 0.,allowed,np.zeros_like(P))
    score,row,key,V=best
    # Keep exact operation order for the frozen physical replacement.
    return Decision(role,m,wid,True,row,key,score,path(path(V)-(path(P)-path(C))),path(P-C))

def produce(a,i,meta,pred,K,prior_excl,rows,size,select_model,correct_model,e):
    # Exclusion record supplied by a synthetic upstream adapter, no fitting here.
    need(K==prior_excl and a['axis'][i]==meta['window_id'],'prior binding')
    raw=j.j2.top1(pred)
    wid=meta['window_id']
    P,C=a['S0'][i],a['C_med'][i]
    need(np.array_equal(P,raw[0]),'formal')
    opts=[(r,physical(meta,r),raw[r]) for r in j.replacements(meta)]
    pool=donors(rows,a['F0'][i,20],K)
    return tuple(frozen(role,m,wid,P,C,opts,futures(m,e[m.ridge],pool,size))
                 for role,m in [('pick',select_model),('correct',correct_model)])
