"""Independent synthetic oracle. Load only pinned numerical declarations from the frozen policy sources."""
import ast
import json
import math
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np

D = Path(__file__).resolve().parent
PINS = {
    2040: ("wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl244_core.py","97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"),
    2041: ("wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl245_core.py","d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"),
    2042: ("wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl248_core.py","2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"),
    2043: ("wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl253_core.py","e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"),
    2045: ("wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl162v12/cl162/core.py","9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a"),
    2070: ("wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl240_core.py","bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e"),
    2071: ("wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl243_core.py","5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"),
    2072: ("wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl162v12/cl162/features_v1.py","7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af"),
}
def pure(n, names, **deps):
    path,h=PINS[n]
    raw=(D.parents[8]/path).read_bytes()
    if sha256(raw).hexdigest()!=h:
        raise ValueError("oracle dependency identity")
    selected=[]
    names=set(names.split())
    found=set()
    for node in ast.parse(raw,filename=path).body:
        if isinstance(node,(ast.FunctionDef,ast.ClassDef)):
            name=node.name
        elif isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
            name=node.targets[0].id
        else:
            continue
        if name in names:
            selected.append(node)
            found.add(name)
    if found!=names:
        raise ValueError(("missing declarations",n,names-found))
    ns=dict(np=np,math=math,**deps)
    exec(compile(ast.Module(body=selected,type_ignores=[]),path,"exec"),ns)
    return NS(**{k:ns[k] for k in names})

C=pure(2070,"SPEED_CUTS SCORE_FRAMES speed_tier top1_xy")
P=pure(2071,"DECILES stratum_p3 decile_cuts stratum_p10 three_level_mean build_prior", C=C)
Q=pure(2040,"FRAMES_123 SCORE Ridge corr_gain stratum_median s0_summary")
Z=pure(2041,"resid_key grid_candidates")
W=pure(2042,"gate_score gated")
J=pure(2043,"cg_outer select_joint3 ALPHAS_B LAM_GATED_B",W=W,Q=Q)
PC=pure(2045,"fsum_mean agg3 FitStopped RHOS N_GRID SEL_TOL_MM quantile7 grid_thresholds")
FV=pure(2072,"H_NAMES CTX_NAMES")

def truthless_columns():
    return (["ctx_"+name for name in FV.CTX_NAMES]+["N_w_div100","L_w_div100","ego_speed_t0_mps_cache_anchor"]
           +["s0_prob_mode%d"%i for i in range(6)]+["s0_top1_minus_second_prob"]
           +["s0_top1_%s_at_%ds_m"%(c,s) for s in (1,2,3) for c in ("x","y")]
           +["s0_end_sd_x_m","s0_end_sd_y_m"])

def code_tau(z):
    return z if np.isfinite(z) else ("+inf" if z>0 else "-inf")

def compute(batch,targets):
    # Use the synthetic source records, never the engine's fitted arrays.
    days=sorted(set(r.day for r in batch))
    recs=sorted(set(r.recording for r in batch))
    n=len(batch)
    day=np.array([days.index(r.day) for r in batch])
    rec=np.array([recs.index(r.recording) for r in batch])
    dev=NS(n=n, rec_members=[np.flatnonzero(rec==r) for r in range(len(recs))],
           day_recs=[np.unique(rec[day==d]) for d in range(len(days))])
    v=np.array([r.speed for r in batch])
    fold=np.array([r.fold for r in batch])
    ok=np.array([bool(r.replacements) for r in batch])
    idx=np.flatnonzero(ok)
    Y,top=C.top1_xy(np.stack([r.modes for r in batch]),np.stack([r.probabilities for r in batch]))
    E=Y-np.stack([targets[r.key][0][:30,:2] for r in batch])
    F=np.column_stack((np.stack([r.context for r in batch])[ok],
                       np.array([r.count for r in batch])[ok]/100.,
                       np.array([len(r.candidates) for r in batch])[ok]/100.,v[ok],
                       np.stack([Q.s0_summary(r.modes,r.probabilities) for r in batch])[ok]))
    # Precompute exclusions independently. Lookup support is indexed in original window space.
    memo={}
    misses=set()
    def prior(B):
        if B not in memo:
            eligible=ok & ~np.isin(fold,list(B))
            pair=[]
            for kind in ("P10","P3"):
                tab=P.build_prior(E,v,day,rec,eligible,kind)
                med={s:Q.stratum_median(E,np.flatnonzero(eligible & (tab["strata"]==s))) for s in tab["prior"]}
                pair.append((tab,med))
            memo[B]=pair
        return memo[B]
    def residual(kblock,i):
        key=Z.resid_key(kblock,fold[i])
        (a,aa),(b,bb)=prior(key)
        if a["strata"][i] in aa:
            return E[i]-aa[a["strata"][i]]
        misses.add((key,int(i)))
        return E[i]-bb[b["strata"][i]]
    labels=fold[idx]
    rev=np.empty((len(idx),30,2))
    priors={}
    for alpha in J.ALPHAS_B:
        field=np.empty_like(rev)
        for k in range(5):
            tr,te=labels!=k,labels==k
            if not te.any():
                continue
            y=np.stack([residual({k},i) for i in idx[tr]])
            model=Q.Ridge(F[tr],y.reshape(-1,60),alpha)
            field[te]=model.predict(F[te]).reshape(-1,30,2)
            rev[te]=np.stack([residual({k},i) for i in idx[te]])
        priors[alpha]=field
    rows=[]
    # All 201 copies coincide for kappa=0. No donor, alternative scale or menu-arm winner enters.
    for alpha,field in priors.items():
        for lam in J.LAM_GATED_B:
            benefits,_,score=J.cg_outer(rev,field,lam,-math.inf)
            for v0 in Z.grid_candidates(PC,dev,score,benefits,idx,np.ones(n,dtype=bool)):
                rows.append(dict(row=len(rows),kappa=0,alpha=alpha,lam=lam,grid=v0["grid"],tau=code_tau(v0["tau"]),
                                 U=v0["U"],rate=v0["rate"],acted=v0["acted"],support=v0["S_size"]))
    winner=J.select_joint3(rows,PC.SEL_TOL_MM)
    y=np.stack([residual(set(),i) for i in idx])
    rg=Q.Ridge(F,y.reshape(-1,60),winner["alpha"])
    cal=[]
    for (tab,med),edges in zip(prior(frozenset()),(None,[.5,5.])):
        cuts=edges if edges is not None else tab["cuts"]
        cells=[[tab["count"][k],med[k].tolist()] if k in med else [0,None] for k in range(len(cuts)+1)]
        cal.append(dict(cuts=cuts,cells=cells))
    counts=[]
    for k in range(5):
        use=fold==k
        counts.append([len(np.unique(day[use])),len(np.unique(rec[use])),int(use.sum()),int((ok&use).sum())])
    model=dict(columns=truthless_columns(),calibration=cal,standardization="ddof0.train-only",
               ridge=dict(mu=rg.mu.tolist(),safe_sd=rg.sd.tolist(),keep=rg.keep.tolist(),ybar=rg.ybar.tolist(),
                          beta=rg.beta.tolist()),winner=winner,rows=rows,fallback_count=len(misses),fold_counts=counts)
    return model,dict(X=F,prior=np.stack(list(priors.values())),idx=idx,ref=rev,solves=1+len(np.unique(labels))*len(priors))

def compare(a,b):
    """One and the same canonical comparison is used for positive and single-field negative cases."""
    return json.dumps(a,sort_keys=True,allow_nan=False)==json.dumps(b,sort_keys=True,allow_nan=False)
