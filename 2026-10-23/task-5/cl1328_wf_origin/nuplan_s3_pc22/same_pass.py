"""S3, trusted memory only. No IO, no retained label handle, no re-read.
Parent authenticates modules, ledger, speed, planned full support, stream numbers
from CL474, join authority, output permission and available memory before opening.
The hook cannot create an authorization or choose a stream numbering convention.
"""
import numpy as np
SEEDS=(20261006,20261007,20261008)
def need(v):
    if not v:raise ValueError("S3 hold")
def array(a):
    b=np.array(a,dtype=np.float64,copy=True,order="C")
    need(np.isfinite(b).all())
    b.flags.writeable=False
    return b

class Hook:
    def __init__(self,core,rows,ledgers,speeds,seed_numbers):
        self.core=core
        self.rows=rows
        self.ledgers=ledgers
        self.nos=dict(seed_numbers)
        need(tuple(rows)==tuple(ledgers)==tuple(seed_numbers)==SEEDS)
        need(all(type(x) is int and x>=0 for x in self.nos.values()) and len(set(self.nos.values()))==3)
        base=rows[SEEDS[0]]
        self.keys=[r["key"] for r in base]
        self.ids=[r["window_id"] for r in base]
        self.days=[r["vehicle_day"] for r in base]
        n=len(base)
        need(n and n==len(set(self.ids))==len(set(self.keys))==len(speeds))
        need(all(type(x) is str and x for x in self.ids+self.keys+self.days))
        self.speed=array(speeds)
        need(self.speed.shape==(n,))
        self.order=sorted(range(n),key=lambda i:self.ids[i].encode("utf8"))
        for s in SEEDS:
            need(len(rows[s])==len(ledgers[s])==n)
            for i,r in enumerate(rows[s]):
                w=ledgers[s][i]
                need(all(r[x]==base[i][x] for x in ("key","window_id","vehicle_day","L")))
                need(w["window_id"]==self.ids[i] and type(r["L"]) is int and len(w["candidate_ids"])==r["L"])
                kinds=[v["kind"] for v in w["actions"]]
                need(kinds[0]=="S0" and kinds.count("S0")==1 and set(kinds)<={"S0","D","R"})
        self.data=[]
        self.state="collect"

    def __call__(self,*,key,predictions_by_seed,target_xy,mask30,mask_accepted,reason,system_reasons):
        if self.state=="held":return
        try:
            i=len(self.data)
            need(self.state=="collect" and self.keys[i]==key and mask_accepted is True and reason is None)
            need(set(system_reasons)==set(SEEDS) and all(v is None for v in system_reasons.values()))
            bits=np.asarray(mask30)
            need(bits.shape==(30,) and bits.dtype.kind in "biu" and (bits==1).all())
            y=array(target_xy)
            need(y.shape==(30,2) and tuple(predictions_by_seed)==SEEDS)
            sample={}
            for s in SEEDS:
                tr,pr,top=predictions_by_seed[s]
                a=len(self.ledgers[s][i]["actions"])
                t=array(tr[:,:,:30,:2]); p=array(pr)
                need(t.shape==(a,6,30,2) and p.shape==(a,6) and np.array_equal(p.argmax(axis=1),top))
                sample[s]=(t,p)
            self.data.append((y,sample))
        except Exception:
            self.state="held"
            self.data.clear()

    def _one(self,s):
        core=self.core
        c=core.ref.C
        days=[]; ids=[]; tiers=[]; j0=[]; dirs=[]
        for i in self.order:
            y,z=self.data[i]; t,p=z[s]
            days.append(self.days[i]);ids.append(self.ids[i]);tiers.append(c.speed_tier(self.speed[i]))
            top=int(p[0].argmax())
            j0.append(float(c.ade_mm(t[0,top],y)))
            _,fields=core.ref.window_fields(t[:1],p[:1],y,0)
            dirs.append({m:array(fields[m][3]) for m in ("top1","min6")})
        need(np.isfinite(j0).all())
        pools=c.donor_pools(tiers,days,np.asarray(j0),ids)
        need(len(pools)==len(ids))
        seed=core.Seed()
        for k,i in enumerate(self.order):
            pool=pools[k]
            draw=pool[c.stream(self.nos[s],k).integers(0,len(pool),size=20)] if len(pool) else ()
            donors={m:np.stack([dirs[j][m] for j in draw]) if len(draw) else np.empty((0,30,2),dtype=np.float64)
                    for m in ("top1","min6")}
            y,z=self.data[i]; t,p=z[s]
            kinds=[{"S0":0,"D":1,"R":2}[a["kind"]] for a in self.ledgers[s][i]["actions"]]
            seed.add(ids[k],t,p,y,kinds,self.rows[s][i]["L"],donors)
        point,tables=seed.finish()
        boot=core.bootstrap(seed.rows,3)
        need(list(boot[0])==ids)
        return point,tables,boot

    def finish(self):
        if self.state=="held":return {"status":"S3_HOLD"}
        need(self.state=="collect")
        self.state="spent"
        try:
            need(len(self.data)==len(self.keys))
            out=[self._one(s) for s in SEEDS]
            points,tables,boots=map(list,zip(*out))
            return dict(status="S3_PRIVATE_ONLY",site=self.core.site_summary(points,boots),
                    seeds={s:dict(point=points[i],tables=tables[i],intervals=self.core.intervals(boots[i][1]))
                           for i,s in enumerate(SEEDS)})
        except Exception:
            return {"status":"S3_HOLD"}
        finally:
            self.data.clear()
