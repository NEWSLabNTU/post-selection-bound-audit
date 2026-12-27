"""PC design for the eventual single authorized in-memory pass. No data opener."""
from types import SimpleNamespace as NS
from collections import deque
from math import fsum
import numpy as np

def need(x):
    if not x:raise ValueError('WF input hold')

def independent_context(m):
    h=m.history
    a=h['s0_obj_trajs'];mask=h['s0_obj_trajs_mask']
    need(a.shape[:2]==mask.shape and mask.shape==(32,21) and mask[0,20])
    v=float(np.hypot(float(a[0,20,35]),float(a[0,20,36])))
    need(np.isfinite(v))
    if not m.outs:return np.zeros(18),v
    def walk(i):
        valid=[k for k in range(21) if mask[i,k]]
        need(valid)
        first,last=valid[0],valid[-1]
        span=(last-first)*.1
        p=np.array(a[i,valid,:2],dtype=np.float64)
        step=np.diff(p,axis=0)
        segments=np.hypot(step[:,0],step[:,1])
        rate=fsum(segments)
        speed=0. if not span else np.hypot(*(step[-1]/(.1*(last-valid[-2]))))
        if not i:return speed,rate
        d=np.hypot(p[:,0],p[:,1])
        u=(p[-1]-p[0])/span if span else [0.,0.]
        return [*p[-1],*u,d[-1],min(d),fsum(d)/len(d),*a[i,last,6:9],speed,
                rate/span if span else 0.,*a[i,last,33:35],len(valid)/21,span]
    rows=[walk(i) for i in range(1,32)]
    x=np.array([*[fsum(col)/31 for col in zip(*rows)],*walk(0)],np.float64)
    need(x.shape==(18,) and np.isfinite(x).all())
    return x,v

class Mirror:
    """Retain ONLY the six-by-30 xy view and selected metadata needed by
    independent.rebuild. Never queue another label request. Dispose on gate failure.
    """
    def __init__(self,ids):
        self.ids=tuple(ids);self.buf=deque();self.stage='new'
    def capture(self,records):
        need(self.stage=='new')
        self.stage='capturing'
        for i,row in enumerate(records):
            m,f,y,cv=row
            need(m.sid==self.ids[i])
            x,v=independent_context(m)
            key=NS(**{k:getattr(m,k) for k in ('sid','lexical','ego')})
            key.slots,key.outs,key.physical=map(tuple,(m.slots,m.outs,m.physical))
            # independent.rebuild compares to a list; it materializes list(m.physical).
            frame=dict(trajectory=f['trajectory'][:,:,:30,:2].copy(),
                       top1=f['top1'].copy(),probability=f['probability'].copy())
            self.buf.append((key,frame,x,v,np.array(y,copy=True)))
            yield row
        need(len(self.buf)==len(self.ids))
        self.stage='full'
    def __iter__(self):
        need(self.stage=='full')
        self.stage='draining'
        while self.buf:yield self.buf.popleft()
        self.stage='empty'
    def discard(self):
        self.buf.clear()
        self.stage='closed'

def enter_seed(entry,authority,seed_sink,unopened,**kwargs):
    # The private parent binds both iterators to unopened before the original
    # reservation. seed_sink supplies its finish_in_seed_only callback.
    mirror=Mirror(seed_sink.ids)
    try:
        primary=seed_sink.primary(mirror.capture(unopened))
        need(authority.bind_seed_views(seed_sink,unopened,primary,mirror) is True)
        entry.seed_worker(authority,seed=seed_sink.seed,primary=primary,independent=mirror,**kwargs)
        need(seed_sink.stage=='reduced')
        need(mirror.stage==('empty' if seed_sink.reduced[1].gate['pass'] else 'full'))
    finally:mirror.discard()
