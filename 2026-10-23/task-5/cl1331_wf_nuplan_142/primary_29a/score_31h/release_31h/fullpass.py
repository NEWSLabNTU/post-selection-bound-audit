"""Private callback only. No source, storage, permit, publication or retry.
The caller authenticates the three packages, speed and coverage before the join.
full_actions, when supplied, is an in-process consumer of every physical row.
Columns in metric order are Top1, probability weighted, min6, in mm.
"""
import numpy as np
from collections import Counter
from . import adapter, inpass
from .adapter import day, need
from ..lib.sections import _arm

names = ('J', 'H', 'N6-C-med', 'S-N6', 'C-med-S0')


def all_metrics(pred, y, n):
    traj, probs, top = pred
    p = np.asarray(probs, dtype=np.float64)
    need(p.shape == (n,6) and traj.shape[:2] == (n,6) and traj.shape[2] >= 30)
    need(np.array_equal(top, np.argmax(p, axis=1)))
    xy = np.asarray(traj[:,:,:30,:2], dtype=np.float64)
    with np.errstate(invalid='ignore', divide='ignore', over='ignore'):
        per = 1000.0*np.linalg.norm(xy-y,axis=-1).sum(axis=-1)/30
        return np.column_stack((per[np.arange(n),top], (per*p).sum(1)/p.sum(1), per.min(1)))


class FullSink(inpass.Sink):
    def __init__(self, day_bytes, day_sha, packages, v0, full_actions=None):
        super().__init__(day_bytes, day_sha, packages)
        first = packages[day.SYSTEMS[0]]
        stages = []
        for s,p in packages.items():
            need(p['metadata']==first['metadata'])
            stages.append((s,p['ledger_sha'],p['windows'],p['private'],p['refs']))
            for a,b in zip(first['windows'],p['windows']):
                need(all(a[k]==b[k] for k in ('key','window_id','vehicle_day','slot_ids','candidate_ids','actions')))
        need(adapter.prepare(first['metadata'],stages,float(adapter.DELTA))==day_bytes)
        self.keys=tuple(r['key'] for r in first['metadata']['rows'])
        self.v0=np.array(v0,dtype=np.float64,copy=True)
        need(self.v0.shape==(self.n,) and len(set(self.keys))==self.n)
        self.full_actions=full_actions
        self.data={s:{k:np.full(self.n,np.nan) for k in names+('C-med','N6','S','N6-1se','Hdel')}
                   for s in packages}
        self.issues={s:[None]*self.n for s in packages}
        # Same window and top mode as loss_map. Columns are Top-1 ADE,
        # probability-weighted ADE, minADE6 and 3 s Top-1 FDE in mm.
        self.cg={s:{k:np.full((self.n,4),np.nan) for k in inpass.CG} for s in packages}
        self.processed=Counter()
        self.complete=False

    def push(self,key,predictions_by_seed,target_xy,mask_accepted,reason=None):
        """A failed window stays at its signed position. None per seed denotes a missing package row."""
        i=self.next
        need(not self.spent and i<self.n and self.keys[i]==key)
        self.spent=True
        need(type(mask_accepted) in (bool,np.bool_) and reason in (None,'mask','missing','nonfinite','integrity'))
        need(not mask_accepted or (reason is None and tuple(predictions_by_seed)==day.SYSTEMS))
        y=np.asarray(target_xy,dtype=np.float64) if mask_accepted else None
        if mask_accepted:
            need(y.shape==(30,2))
        for s,p in self.packages.items():
            row,w,a=self.rows[s][i],p['windows'][i],p['private']
            n=len(w['actions'])
            why=reason or ('mask' if not mask_accepted else None)
            pred=predictions_by_seed[s] if mask_accepted else None
            if not why and not np.isfinite(y).all():
                why='nonfinite'
            if not why and pred is None:
                why='missing'
            v=self.data[s]
            if row['L']==0:
                v['H'][i]=v['Hdel'][i]=0.
            try:
                if why is None:
                    m=all_metrics(pred,y,n)
                    d=inpass.loss_map(row,i,a,w,pred,y,True)
                    need(np.isclose(d['S0'],m[0,0],rtol=0,atol=0,equal_nan=True))
                    if a['N6_1se'] is not None:
                        d['N6-1se']=float(1000.*np.linalg.norm(a['N6_1se']['output'][i]-y,axis=-1).sum()/30)
            except (ValueError,KeyError,IndexError,TypeError,ArithmeticError):
                why='integrity'
            if why is not None:
                d=inpass.loss_map(row,i,a,w,None,None,False)
                m=np.full((n,3),np.nan)
            else:
                c,b,z,j=d['C-med'],d['N6'],d[row['arms']['S']],d['S0']
                paths,probs,top=pred
                raw=np.asarray(paths[0,:,:30,:2],dtype=np.float64)
                prob=np.asarray(probs[0],dtype=np.float64)
                cm=a['C_med'][i]
                aligned=cm+(raw-a['S0'][i])
                for arm in inpass.CG:
                    chosen=a[arm]['output'][i]
                    values=_arm(aligned+(chosen-cm),prob,y,top[0],chosen)
                    values[0]=d[arm]
                    self.cg[s][arm][i]=values
                for k,x in [('J',j),('C-med',c),('N6',b),('S',z),('N6-C-med',c-b),
                            ('S-N6',b-z),('C-med-S0',j-c),('N6-1se',d.get('N6-1se',np.nan))]:
                    v[k][i]=x if np.isfinite(x) else np.nan
                if row['L']:
                    for name,part in [('H',m[32:,0]),('Hdel',m[1:32,0])]:
                        if np.isfinite(j) and np.isfinite(part).all():
                            v[name][i]=max(0.,j-float(part.min()))
            self.losses[s][key]=d
            self.issues[s][i]=why
            self.processed[s]+=n
            if self.full_actions is not None:
                m.setflags(write=False)
                self.full_actions(s,i,key,m,why)
        self.next+=1
        self.spent=False

    def finish(self):
        r=super().finish()
        self.complete=True
        return r

    def projection(self):
        need(self.complete)
        out={}
        for s,v in self.data.items():
            values={k:v[k].copy() for k in names}
            reasons,counts={},{}
            for k,x in values.items():
                x.setflags(write=False)
                ok=np.isfinite(x)
                reasons[k]=tuple(None if a else b or 'nonfinite' for a,b in zip(ok,self.issues[s]))
                counts[k]=dict(finite=int(ok.sum()),missing=int((~ok).sum()))
            out[s]=dict(keys=self.keys,values=values,reasons=reasons,n=self.n,counts=counts)
        return out
