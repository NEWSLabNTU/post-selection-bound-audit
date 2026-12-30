"""A04 in-memory history protocol only. No loaders, paths, handles or callbacks."""
from dataclasses import dataclass, fields
from math import hypot,isfinite,pi,isclose,atan2

class Invalid(ValueError):
    pass

def need(cond,code):
    if not cond:raise Invalid(code)

def finite(n):
    return type(n) in (int,float) and isfinite(n)

def text(x):
    return type(x) is str and bool(x)

def exact(x,k):
    need(type(x) is k and set(vars(x))=={f.name for f in fields(k)},'schema')

def unique(keys):
    return type(keys) is tuple and all(map(text,keys)) and len(set(keys))==len(keys)

@dataclass(frozen=True)
class Ref:
    # Independent original support projection, not derived from submitted histories.
    key:str
    ego:str
    roster:tuple
    recording:object=None
    vehicle_day:object=None

@dataclass(frozen=True)
class Contract:
    domain:str
    model:str
    tick_s:float
    history_n:int
    ordered:tuple
    history_only:bool=True

@dataclass(frozen=True)
class Window:
    key:str
    ego:str
    seconds:tuple
    # None = invalid slot. An ego sample = (x,y,yaw or None), other = (x,y).
    pose:tuple
    anchor_mps:object
    others:tuple  # ((identity, position tuple),...) before truncation

@dataclass(frozen=True)
class Menu:
    key:str
    domain:str
    model:str
    pre_count:int
    # projected physical menu; None = missing proof, () = signed complete empty list
    selected:tuple
    outside:tuple
    legal:object

def xy(v):
    need(type(v) is tuple and len(v)==2 and all(map(finite,v)),'xy')
    return v

def from_cl162(x,y,sine,cosine):
    """Small scalar adapter only, caller passes valid historical fields."""
    xy((x,y))
    if sine is None or cosine is None:return x,y,None
    need(finite(sine) and finite(cosine) and hypot(sine,cosine)>0,'heading')
    return x,y,atan2(sine,cosine)

def distances(others,n):
    last=[]; closest=[]
    for _,track in others:
        need(type(track) is tuple and len(track)==n,'object-grid')
        d=[hypot(*xy(p)) for p in track if p is not None]
        need(d,'empty-history')
        last.append(d[-1]); closest.append(min(d))
    return min(last,default=None),min(closest,default=None)

def paired_distances(others,pose):
    # Upstream history validation is unchanged. Two valid masks are intersected.
    anchor=[]; history=[]
    for _,track in others:
        need(type(track) is tuple and len(track)==len(pose),'object-grid')
        need(any(p is not None for p in track),'empty-history')
        for t,p in enumerate(track):
            if p is None:continue
            x,y=xy(p)
            ego=pose[t]
            if ego is None:continue
            d=hypot(x-ego[0],y-ego[1])
            history.append(d)
            if t==len(pose)-1:anchor.append(d)
    return min(anchor,default=None),min(history,default=None)

def measures(c,r,w):
    exact(w,Window)
    need(w.key==r.key and w.ego==r.ego,'identity')
    n=c.history_n
    need(type(w.seconds) is tuple and type(w.pose) is tuple and len(w.seconds)==len(w.pose)==n,'shape')
    need(all(finite(t) and t<=0 and abs(t-(i+1-n)*c.tick_s)<=1e-10
             for i,t in enumerate(w.seconds)) and w.seconds[-1]==0 and
         all(t>s for s,t in zip(w.seconds,w.seconds[1:])),'clock')
    need(type(w.others) is tuple and all(type(item) is tuple and len(item)==2 for item in w.others),'track-list')
    ids=tuple(item[0] for item in w.others)
    need(r.ego not in ids,'self')
    need(ids==r.roster,'full-pool')
    need(w.pose[-1] is not None,'anchor')
    for p in w.pose:
        if p is None:continue
        need(type(p) is tuple and len(p)==3 and finite(p[0]) and finite(p[1]),'ego-position')
        need(p[2] is None or finite(p[2]),'yaw')
    need(w.pose[-1][:2]==(0.,0.),'origin')
    speed=w.anchor_mps
    need(speed is None or (finite(speed) and speed>=0),'anchor-speed')
    acc=[]; yaw=[]; side=[]
    prev=None
    for i in range(1,n):
        a,b=w.pose[i-1:i+1]
        if a is None or b is None:
            prev=None
            continue
        ta,tb=w.seconds[i-1:i+1]
        dt=tb-ta
        v=hypot(b[0]-a[0],b[1]-a[1])/dt
        mid=(ta+tb)/2
        if prev is not None:acc.append((v-prev[0])/(mid-prev[1]))
        prev=(v,mid)
        if a[2] is not None and b[2] is not None:
            rate=abs((b[2]-a[2]+pi)%(2*pi)-pi)/dt
            yaw.append(rate); side.append(v*rate)
    last,closest=paired_distances(w.others,w.pose) if c.domain=="WOMD" else distances(w.others,n)
    result=(speed,max(map(abs,acc),default=None),max(0.,-min(acc)) if acc else None,
            max(yaw,default=None),max(side,default=None),last,closest,len(r.roster))
    need(all(v is None or finite(v) for v in result),'overflow')
    return result

def eligibility(c,r,m):
    exact(m,Menu)
    need((m.domain,m.model,m.key)==(c.domain,c.model,r.key),'menu-id')
    need(type(m.pre_count) is int and m.pre_count==len(r.roster),'pre-count')
    need(unique(m.selected+m.outside) and type(m.selected) is tuple and type(m.outside) is tuple
         and set(m.selected+m.outside)<=set(r.roster),'menu-pool')
    if m.legal is None:return 2
    need(type(m.legal) is tuple and all(type(pair) is tuple and len(pair)==2 and
         pair[0] in m.selected and pair[1] in m.outside for pair in m.legal),'action')
    need(len(set(m.legal))==len(m.legal),'duplicate-action')
    return 0 if m.legal else 1

def rows(c,history,menus):
    exact(c,Contract)
    need(c.history_only is True,'history-only')
    need(c.domain in ('WOMD','nuPlan_dev') and type(c.domain) is str and type(c.model) is str and
         c.model in (('AutoBot','NDPNet','Wayformer','DenseTNT','MTR') if c.domain=='WOMD'
                     else ('AutoBot','Wayformer','MTR')),'cell')
    need(finite(c.tick_s) and c.tick_s>0 and type(c.history_n) is int and c.history_n>=1,'axis')
    if c.domain=='nuPlan_dev' and c.model=='AutoBot':
        need(c.history_n==21 and c.tick_s==.1,'cl162-axis')
    need(type(c.ordered) is tuple and type(history) is tuple and type(menus) is tuple and
         len(history)==len(c.ordered)==len(menus)>0,'support')
    for r in c.ordered:
        exact(r,Ref)
        need(text(r.ego) and unique(r.roster) and r.ego not in r.roster,'roster')
        if c.domain=='nuPlan_dev':need(text(r.recording) and text(r.vehicle_day),'coverage-id')
        else:need(r.recording is None and r.vehicle_day is None,'extra-id')
    need(unique(tuple(r.key for r in c.ordered)),'keys')
    return [(measures(c,r,w),eligibility(c,r,m),r.recording,r.vehicle_day)
            for r,w,m in zip(c.ordered,history,menus)]
