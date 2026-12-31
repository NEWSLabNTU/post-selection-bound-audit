"""Wayformer nuPlan CG(F0), independent development fit.

This module has no data path, launcher, permission issuer, network or logging.
The caller owns upstream authentication, reservation, durability and a private
read-back sink. This delivery provides only a synthetic caller.
"""
from dataclasses import dataclass
from hashlib import sha256
from threading import Lock
import json
import math
import re
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
ALPHA = (0.1, 10., 1e3, 1e5, 1e7)
LAMBDA = (0.1, 0.2, 0.3, 0.5, 0.7, 1., 1.5, 2.)
RHO = (0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00)
TOL_MM = 1e-6
ARM = "Wayformer.nuPlan.dev.CG(F0).v1"
_H = ("last_x last_y vavg_x vavg_y dist_last dist_min dist_mean type_vehicle "
      "type_pedestrian type_cyclist speed_last2 path_rate heading_sin heading_cos valid_frac time_span").split()
COLUMNS = (["ctx_mean_h%02d_%s" % (i+1,k) for i,k in enumerate(_H)]
           + ["ctx_ego_speed_last2", "ctx_ego_path_len", "N_w_div100", "L_w_div100", "ego_speed_t0_mps_cache_anchor"]
           + ["s0_prob_mode%d" % i for i in range(6)] + ["s0_top1_minus_second_prob"]
           + ["s0_top1_%s_at_%ds_m" % (c,t) for t in (1,2,3) for c in ("x","y")]
           + ["s0_end_sd_x_m","s0_end_sd_y_m"])
COMMON = ("scope", "registration", "program", "runtime", "features", "folds", "cache_index",
          "eval_list", "dev_store", "group_map", "roster", "columns")
PER_SEED = ("checkpoint", "ledger_header", "ledger_index", "projection", "authorization", "reservation")

class Invalid(ValueError):
    pass

def require(ok, key):
    if not ok:
        raise Invalid(key)

def canonical(obj):
    return (json.dumps(obj, allow_nan=False, sort_keys=True, separators=(",",":"), ensure_ascii=False)+"\n").encode("utf8")

def digest(data):
    return sha256(data).hexdigest()

def finite(*arrays):
    require(all(np.isfinite(a).all() for a in arrays), "nonfinite")

@dataclass(frozen=True)
class Window:
    key: str
    day: str
    city: str
    recording: str
    fold: int
    speed: float
    count: int
    candidates: tuple
    replacements: tuple
    context: tuple
    modes: object
    probabilities: object
    top: int

def ordered_folds(days):
    """days: unique day -> city. Rank entire days within each city."""
    rank = lambda d: digest(("selector-fold-v1|"+d).encode("utf8"))
    return {d:i%5 for city in sorted(set(days.values()))
            for i,d in enumerate(sorted((x for x in days if days[x]==city),key=rank))}

def project(rows):
    require(type(rows) is tuple and len(rows)>0, "population")
    days, records, keys, roster = {}, {}, [], []
    x, y0, idx = [], [], []
    payload = sha256()
    for k,w in enumerate(rows):
        require(type(w) is Window and all(type(v) is str and v for v in (w.key,w.day,w.city,w.recording)), "identity")
        require(days.setdefault(w.day,w.city)==w.city and records.setdefault(w.recording,w.day)==w.day, "group")
        require(type(w.fold) is int and 0<=w.fold<5, "fold")
        require(type(w.count) is int and w.count>=0, "count")
        require(type(w.candidates) is tuple and all(type(t) is str and t for t in w.candidates), "candidates")
        require(w.candidates==tuple(sorted(set(w.candidates),key=lambda v:v.encode("utf8"))), "candidate order")
        L=len(w.candidates)
        require(L==max(0,w.count-31), "excess")
        legal=tuple((o,i) for o in range(1,32) for i in range(L))
        require(type(w.replacements) is tuple and w.replacements==legal and
                all(type(a) is int and type(b) is int for a,b in w.replacements), "menu")
        ctx=np.asarray(w.context,dtype=np.float64)
        t=np.asarray(w.modes,dtype=np.float64)
        p=np.asarray(w.probabilities,dtype=np.float64)
        require(t.shape==(6,30,2) and p.shape==(6,) and ctx.shape==(18,), "dimensions")
        require(type(w.speed) in (int,float) and w.speed>=0, "speed")
        finite(t,p,ctx,w.speed)
        require(np.all(p>=0) and type(w.top) is int and w.top==int(p.argmax()), "native")
        keys.append(w.key)
        roster.append([w.key,w.day,w.city,w.recording,w.fold,float(w.speed),w.count,w.candidates])
        payload.update(canonical([w.key,w.top]))
        for a in (ctx,t,p):
            payload.update(a.astype("<f8",copy=False).tobytes(order="C"))
        y0.append(t[w.top].copy())
        if L:
            q=np.sort(p)[::-1]
            x.append(np.concatenate((ctx,[w.count/100.,L/100.,w.speed],p,[q[0]-q[1]],
                                     t[w.top,[9,19,29]].reshape(-1),t[:,29].std(axis=0))))
            idx.append(k)
    require(keys==sorted(set(keys),key=lambda z:z.encode("utf8")), "ordered keys")
    fm=ordered_folds(days)
    require(set(fm.values())==set(range(5)) and all(fm[w.day]==w.fold for w in rows), "fold")
    require(bool(idx), "no support")
    X=np.asarray(x,dtype=np.float64)
    require(X.shape==(len(idx),36), "columns")
    finite(X)
    return dict(keys=tuple(keys),X=X,Y=np.array(y0),idx=np.array(idx,dtype=np.int64),
                day=tuple(w.day for w in rows),rec=tuple(w.recording for w in rows),
                v=np.array([w.speed for w in rows],dtype=np.float64),
                fold=np.array([w.fold for w in rows],dtype=np.int64),
                roster=digest(canonical(roster)),projection=payload.hexdigest(),columns=digest(canonical(COLUMNS)))

def calibration(E,speeds,training):
    """Training support contains replaceable rows only. Empty bins stay explicit."""
    require(len(training)>0, "empty calibration")
    cuts=np.quantile(speeds[training],tuple(j/10. for j in range(1,10)))
    finite(cuts)
    tables=[]
    for edges in (cuts,np.array([.5,5.])):
        bins=np.searchsorted(edges,speeds[training],side="right")
        table=[]
        for i in range(len(edges)+1):
            rows=training[bins==i]
            if len(rows):
                med=np.median(E[rows],axis=0)
                finite(med)
                table.append([len(rows),med.tolist()])
            else:
                table.append([0,None])
        tables.append(dict(cuts=edges.tolist(),cells=table))
    return tables

def lookup(cal,v):
    for j,tab in enumerate(cal):
        at=np.searchsorted(tab["cuts"],v,side="right")
        count,vec=tab["cells"][at]
        if count:
            return np.array(vec,dtype=np.float64),j
    raise Invalid("double empty")

def ridge(X,R,alpha):
    require(len(X)>0,"no train")
    mu=X.mean(axis=0)
    std=X.std(axis=0)
    keep=std>0
    sd=np.where(keep,std,1.)
    Z=(X-mu)/sd
    Z[:,~keep]=0.
    Y=R.reshape(len(R),60)
    offset=Y.mean(axis=0)
    beta=np.linalg.solve(Z.T@Z+alpha*np.eye(36),Z.T@(Y-offset))
    finite(mu,sd,offset,beta)
    return dict(mu=mu,safe_sd=sd,keep=keep,ybar=offset,beta=beta)

def predict(model,X):
    Z=(X-model["mu"])/model["safe_sd"]
    Z[:,~model["keep"]]=0.
    ans=(model["ybar"]+Z@model["beta"]).reshape(-1,30,2)
    finite(ans)
    return ans

def thresholds(scores):
    s=np.sort(scores[np.isfinite(scores)])
    if not len(s):
        return (math.inf,)*12
    out=[math.inf]
    for rho in RHO:
        if rho==1.:
            out.append(-math.inf)
        else:
            h=(len(s)-1)*(1.-rho)
            lo=int(math.floor(h))
            out.append(float(s[lo] if lo==len(s)-1 else s[lo]+(h-lo)*(s[lo+1]-s[lo])))
    return tuple(out+[0.])

def firing(score,tau):
    return np.isfinite(score) & (score>tau)

def groups(day,rec):
    buckets={}
    for i,(d,r) in enumerate(zip(day,rec)):
        buckets.setdefault(d,{}).setdefault(r,[]).append(i)
    return tuple(tuple(r.values()) for r in buckets.values())

def aggregate(values,tree):
    def avg(rows):
        return math.fsum(rows)/len(rows)
    return avg([avg([avg([values[i] for i in ids]) for ids in day]) for day in tree])

def choose(rows):
    require(len(rows)==480,"pool size")
    best=max(d["U"] for d in rows)
    for i,row in enumerate(rows):
        require(row["kappa"]==0 and row["row"]==i and row["grid"]==i%12+1 and
                row["alpha"]==ALPHA[i//96] and row["lam"]==LAMBDA[(i//12)%8],"pool order")
        require(not math.isnan(row["tau"]),"threshold")
        finite(row["U"],row["rate"])
    return min((r for r in rows if best-r["U"]<=TOL_MM),
               key=lambda r:(r["lam"],-r["alpha"],r["rate"],r["grid"]))

def _fit(d,E,trace):
    """No accumulator for another arm. Shared fold predictions are local to a seed."""
    X,idx=d["X"],d["idx"]
    n=len(E)
    f=d["fold"][idx]
    tree=groups(d["day"],d["rec"])
    memo={}
    fallbacks=set()
    def table(block):
        if block not in memo:
            allowed=idx[~np.isin(f,sorted(block))]
            memo[block]=calibration(E,d["v"],allowed)
        return memo[block]
    def residuals(block):
        R=np.empty((len(idx),30,2))
        for j,i in enumerate(idx):
            excluded=block|frozenset([int(f[j])])
            c,p3=lookup(table(excluded),d["v"][i])
            if p3:
                fallbacks.add((excluded,int(i)))
            R[j]=E[i]-c
        finite(R)
        return R
    ref=np.full((len(idx),30,2),np.nan)
    prior=np.full((5,len(idx),30,2),np.nan)
    solves=0
    for k in range(5):
        tr=np.flatnonzero(f!=k)
        te=np.flatnonzero(f==k)
        if not len(te):
            continue
        R=residuals(frozenset((k,)))
        ref[te]=R[te]
        for a,alpha in enumerate(ALPHA):
            model=ridge(X[tr],R[tr],alpha)
            prior[a,te]=predict(model,X[te])
            solves+=1
    finite(ref,prior)
    candidates=[]
    base=np.linalg.norm(ref,axis=-1).mean(axis=-1)
    for a,alpha in enumerate(ALPHA):
        for lam in LAMBDA:
            step=lam*prior[a]
            score=1000.*np.linalg.norm(step,axis=-1).mean(axis=-1)
            gain=1000.*(base-np.linalg.norm(ref-step,axis=-1).mean(axis=-1))
            finite(score,gain)
            for g,tau in enumerate(thresholds(score),1):
                on=firing(score,tau)
                ext=np.zeros(n)
                acts=np.zeros(n)
                ext[idx[on]]=gain[on]
                acts[idx[on]]=1.
                candidates.append(dict(row=len(candidates),kappa=0,alpha=alpha,lam=lam,
                                       grid=g,tau=tau,U=aggregate(ext,tree),rate=aggregate(acts,tree),
                                       acted=int(on.sum()),support=len(idx)))
    selected=choose(candidates)
    final_cal=table(frozenset())
    final=ridge(X,residuals(frozenset()),selected["alpha"])
    if trace is not None:
        trace.update(X=X.copy(),ref=ref.copy(),prior=prior.copy(),idx=idx.copy(),solves=solves+1)
    for row in candidates:
        if math.isinf(row["tau"]):
            row["tau"]="+inf" if row["tau"]>0 else "-inf"
    return dict(columns=COLUMNS,calibration=final_cal,standardization="ddof0.train-only",
                ridge={k:v.tolist() for k,v in final.items()},winner=selected,rows=candidates,
                fallback_count=len(fallbacks),fold_counts=[
                [len(set(d["day"][j] for j in np.flatnonzero(d["fold"]==i))),
                 len(set(d["rec"][j] for j in np.flatnonzero(d["fold"]==i))),
                 int((d["fold"]==i).sum()),int((f==i).sum())] for i in range(5)])

class Once:
    """Reserve the exact next key before a read. A bad read poisons this cursor."""
    def __init__(self,keys,read):
        self.keys,self.read=keys,read
        self.used=set()
        self.stopped=False

    def take(self,key):
        i=len(self.used)
        ok=not self.stopped and i<len(self.keys) and self.keys[i]==key and key not in self.used
        self.stopped=True
        require(ok,"cursor")
        self.used.add(key)
        name,xy,mask=self.read(key)
        require(name==key,"target key")
        m=np.asarray(mask)
        g=np.asarray(xy)
        require(m.ndim==1 and m.size>=30 and np.isin(m[:30],[0,1]).all() and m[:30].astype(bool).all(),"mask")
        require(g.ndim==2 and g.shape[0]>=30 and g.shape[1]>=2 and g.dtype.kind in "fiu","target")
        y=g[:30,:2].astype(np.float64)
        finite(y)
        self.stopped=False
        return y

def _validate_binding(data,seed,d,pins):
    b=json.loads(data)
    require(canonical(b)==data and type(b) is dict and set(b)=={"arm","seed","profile","windows","days","common","system"},"schema")
    require(b["arm"]==ARM and b["seed"]==seed and type(b["seed"]) is int,"seed")
    require(b["profile"]==pins["profile"] and b["profile"] in ("PC_SYNTHETIC","BOUND_DEV"),"profile")
    require(type(b["windows"]) is int and type(b["days"]) is int and
            (b["windows"],b["days"])==(len(d["keys"]),len(set(d["day"]))),"population")
    if b["profile"]=="BOUND_DEV":
        require((b["windows"],b["days"])==(2915,40),"development size")
    for section,fields in (("common",COMMON),("system",PER_SEED)):
        x=b[section]
        require(type(x) is dict and set(x)==set(fields) and
                all(type(v) is str and re.fullmatch("[0-9a-f]{64}",v) for v in x.values()),"source fields")
    for k in ("runtime","program"):
        require(b["common"][k]==pins[k],"software")
    for k in ("columns","roster"):
        require(b["common"][k]==d[k],k)
    require(b["system"]["projection"]==d["projection"],"projection")
    return b

def validate_output(blob,calculated):
    """No re-selection on data from the sink. Compare the full original encoded result."""
    require(type(blob) is bytes and blob==calculated,"readback")
    obj=json.loads(blob)
    result=obj["model"]
    w=result["winner"]
    require(len(result["rows"])==480 and result["rows"][w["row"]]==w and w["kappa"]==0,"winner")
    require(canonical(obj)==blob,"encoding")

class Cohort:
    """One call per member. This in-process guard is not durable authorization.

    The trusted outer layer independently verifies program/runtime and binds
    per-seed tickets before calling. It must own the one-use reader and
    synchronous private writer. In this release only the PC mock supplies them.
    """
    def __init__(self,*,profile,program,runtime):
        self.pins=dict(profile=profile,program=program,runtime=runtime)
        self.lock=Lock()
        self.reserved={}
        self.readers={}
        self.complete=set()
        self.blocked=False

    def fit_one(self,seed,*,expected_sha256,binding_bytes,rows,source,put_and_readback,synthetic_trace=None):
        with self.lock:
            require(not self.blocked and seed in SEEDS and type(seed) is int and seed not in self.reserved,"once")
            # Any unknown exit retains this attempt. No automatic continuation.
            self.blocked=True
            require(type(binding_bytes) is bytes and digest(binding_bytes)==expected_sha256,"ticket")
            require(source.binding_sha256==expected_sha256 and source.seed==seed,"reader binding")
            require(synthetic_trace is None or self.pins["profile"]=="PC_SYNTHETIC","trace")
            with np.errstate(invalid="raise",divide="raise",over="raise"):
                d=project(rows)
                b=_validate_binding(binding_bytes,seed,d,self.pins)
                for old in self.reserved.values():
                    require(b["common"]==old["common"],"common")
                    require(all(b["system"][k]!=old["system"][k] for k in
                                ("ledger_header","ledger_index","checkpoint","authorization","reservation")),"seed link")
                self.reserved[seed]=b
                reader=Once(d["keys"],source.fetch)
                self.readers[seed]=reader
                E=np.empty_like(d["Y"])
                for i,key in enumerate(d["keys"]):
                    E[i]=d["Y"][i]-reader.take(key)
                require(len(reader.used)==b["windows"] and not reader.stopped,"reads")
                source.finish(b["windows"])
                finite(E)
                model=_fit(d,E,synthetic_trace)
                raw=canonical(dict(schema="WF-CG-F0-1",binding=expected_sha256,profile=b["profile"],
                                   arm=ARM,seed=seed,model=model))
                validate_output(put_and_readback(raw),raw)
            self.complete.add(seed)
            self.blocked=False
            return dict(seed=seed,binding_sha256=expected_sha256,output_sha256=digest(raw),
                        windows=len(reader.used),status="FIT_RETURNED",profile=b["profile"])

    def census(self):
        with self.lock:
            unique=set()
            counts={}
            for seed,reader in self.readers.items():
                unique.update(reader.used)
                counts[seed]=len(reader.used)
            return dict(attempted_reads=counts,total=sum(counts.values()),unique=len(unique),
                        completed=sorted(self.complete),blocked=self.blocked)
