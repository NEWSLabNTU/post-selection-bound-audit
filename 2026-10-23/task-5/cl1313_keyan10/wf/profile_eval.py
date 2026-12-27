"""Candidate evaluation-side item 12b. Only use in the original permitted iterator."""
import numpy as np
from math import fsum
def need(x):
    if not x:raise ValueError('WF profile inconsistency')
class Profile:
    def __init__(self,c240,c247,ids):
        self.c,self.k,self.ids=c240,c247,tuple(ids)
        self.rows=[]
        self.done=False
    def wrap(self,source):
        need(not self.rows and not self.done)
        for i,(m,f,y,cv) in enumerate(source):
            need(m.sid==self.ids[i])
            h=m.history
            mask=h['s0_obj_trajs_mask'][0]
            ego=np.asarray(h['s0_obj_trajs'][0],float)
            speed=np.hypot(*ego[20,35:37])
            need(mask[20] and np.isfinite(speed))
            p=self.c.speed_tier(speed)
            a=self.k.a0_tier(self.k.a0_est(ego[:,0],mask))
            k=int(f['top1'][0])
            xy=np.asarray(f['trajectory'][0,:,:30,:2],float)
            w=np.asarray(f['probability'][0],float)
            need(k==np.argmax(w) and w.sum()>0 and np.isfinite(w).all())
            times=[9,19,29]
            t=np.asarray(y,float)[times,0]
            values=np.empty((3,3))
            values[0]=xy[k,times,0]-t
            values[1]=self.k.y_mix(xy,w)[times,0]-t
            original=self.k.cv_pred(ego[:,:2],mask)
            need((original is None)==(cv is None))
            if cv is not None:
                need(np.array_equal(cv,original))
                values[2]=original[times,0]-t
            else:values[2]=np.nan
            need(np.isfinite(values[:2 if cv is None else 3]).all())
            self.rows.append((p,a,values))
            yield m,f,y,cv
        need(len(self.rows)==len(self.ids))
        self.done=True
    def reduce(self,idx,passed):
        need(self.done and type(passed)==bool)
        self.done=False
        rows,self.rows=self.rows,[]
        if not passed:return None
        speed,acc,values=map(np.asarray,zip(*rows))
        report={}
        for p in range(3):
            for a in (None,0,1,2):
                group=(speed==p) if a is None else (speed==p)&(acc==a)
                for k,name in enumerate(('top1','mix6','cv')):
                    good=group&np.isfinite(values[:,k]).all(axis=1)
                    n=int(good.sum())
                    rec=report[p,a,name]=dict(n=n)
                    if n<=4:continue
                    data=values[good,k]
                    rec['mean_m']=tuple(fsum(c)/n for c in data.T)
                    rec['median_m']=tuple(np.median(data,axis=0))
                    # Keep the original full set of draws. Preserve support multiplicity.
                    y=np.where(good[:,None],values[:,k],0.)
                    z=np.full((len(idx),3),np.nan)
                    for i in range(0,len(idx),64):
                        sel=idx[i:i+64]
                        counts=good[sel].sum(axis=1)[:,None]
                        np.divide(y[sel].sum(axis=1),counts,out=z[i:i+len(sel)],where=counts>0)
                    bad=int((~np.isfinite(z[:,0])).sum())
                    rec.update(undefined=bad,ci95_m=None if bad else np.quantile(z,[.025,.975],axis=0,method='linear').tolist())
        return report
