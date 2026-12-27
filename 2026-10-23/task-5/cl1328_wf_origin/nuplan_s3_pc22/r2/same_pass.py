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
    def __init__(self,core,rows,ledgers,speeds,seed_numbers,average):
        self.average=average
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
                need(tr.ndim==4 and tr.shape[:2]==(a,6) and tr.shape[2]>=30 and tr.shape[3]>=2)
                t=np.array(tr[:,:,:30,:2],copy=True,order="C")
                p=np.array(pr,copy=True,order="C")
                need(t.dtype==p.dtype==np.float32 and np.isfinite(t).all() and np.isfinite(p).all())
                t.flags.writeable=p.flags.writeable=False
                need(t.shape==(a,6,30,2) and p.shape==(a,6) and np.array_equal(p.argmax(axis=1),top))
                sample[s]=(t,p)
            self.data.append((y,sample))
        except Exception:
            self.state="held"
            self.data.clear()
            raise ValueError("S3 callback hold") from None

    def _one(self,s):
        core=self.core
        c=core.ref.C
        ids=[self.ids[i] for i in self.order]
        days=[self.days[i] for i in self.order]
        tiers=[c.speed_tier(self.speed[i]) for i in self.order]
        z=[self.data[i][1][s] for i in self.order]
        bases=np.stack([t[0] for t,p in z])
        ys=np.stack([self.data[i][0] for i in self.order])
        tops=np.asarray([int(p[0].argmax()) for t,p in z])
        ix=np.arange(len(ids))
        j0=c.ade_mm(bases[ix,tops],ys)
        need(np.isfinite(j0).all())
        modes=core.ref.best_mode(c.ade_mm(bases,ys[:,None]),tops)
        directions={"top1":core.ref.unit(bases[ix,tops]-ys),
                    "min6":core.ref.unit(bases[ix,modes]-ys)}
        pools=c.donor_pools(tiers,days,j0,ids)
        need(len(pools)==len(ids) and c.R_DONOR==20)
        seed=core.Seed()
        for k,i in enumerate(self.order):
            pool=pools[k]
            draw=pool[c.stream(self.nos[s],k).integers(0,len(pool),size=c.R_DONOR)] if len(pool) else np.array([],dtype=np.int64)
            donors={m:v[draw] for m,v in directions.items()}
            y,z=self.data[i]; t,p=z[s]
            kinds=[{"S0":0,"D":1,"R":2}[a["kind"]] for a in self.ledgers[s][i]["actions"]]
            seed.add(ids[k],array(t),array(p),y,kinds,self.rows[s][i]["L"],donors)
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
            return dict(status="S3_PRIVATE_ONLY",companion_mean=self.average(tables),site=self.core.site_summary(points,boots),
                    seeds={s:dict(point=points[i],tables=tables[i],intervals=self.core.intervals(boots[i][1]))
                           for i,s in enumerate(SEEDS)})
        except Exception:
            return {"status":"S3_HOLD"}
        finally:
            self.data.clear()

def make(isolation,domain,core,report,config_bytes,rows,ledgers,velocity_bytes,verified_velocity_sha):
    # Parent authenticates modules, immutable prelabel bindings, heldout coordinates,
    # full eligibility and original one-pass authority. No discovery / fallback.
    import json,hashlib
    need(hashlib.sha256(config_bytes).hexdigest()=="f585e67c7761aa97db8d217e343125d50e7076d3bf4781ad07eac43052cbab93")
    records=json.loads(config_bytes)["seeds"]
    nos={v["system"]:v["no"] for v in records}
    need(len(records)==3 and tuple(nos)==SEEDS)
    v=domain.bind(rows,ledgers,velocity_bytes,verified_velocity_sha)
    hook=Hook(core,rows,ledgers,v,nos,report.average)
    return isolation.IsolatedS3(hook,hook.finish)
