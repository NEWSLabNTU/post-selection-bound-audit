"""Static E9 derivative, preserving original fit and scoring. No global patch."""
from time import monotonic_ns
import numpy as np
from types import SimpleNamespace

class _Design:
    # Pinned score_ext indexes X only at Ridge(X[m],...) and predict(X[idx]).
    # First fit is outer 0, inner 1. Return the original ndarray slice unchanged.
    def __init__(self,x):
        self.x=x
        self.first=None
    def __getitem__(self,index):
        value=self.x[index]
        if self.first is None:
            if index.dtype!=np.bool_ or index.shape!=(len(self.x),):
                raise ValueError('unexpected first fit selector')
            self.first=index.copy()
        return value

def fit(r,D,rows, actions, targets, speeds, design, train):
    cl259_core, cl298_core, cl243_core = r.cl259_core, r.cl298_core, r.cl243_core
    Grid, scenario_agg, CorrectionTable = r.Grid, r.scenario_agg, r.CorrectionTable
    folds = np.array([r["fold"] for r in rows])
    lengths = np.array([len(r["outside"]) for r in rows])
    ids = [r["id"] for r in rows]
    idx=np.arange(len(ids))
    dev=SimpleNamespace(n=len(ids),day=idx,rec=idx,v0=np.asarray(speeds),fold=folds,L=lengths,
                        repl=lengths>=1,window_id=ids,superset_index=np.array([r["index"] for r in rows]))
    y0 = np.stack([a["Y"][0] for a in actions])
    acts = {i: a for i, a in enumerate(actions) if lengths[i]}
    donor = cl259_core.first_donor(cl243_core.stratum_p3(dev.v0), dev.day, dev.v0, ids, dev.repl)
    result = cl298_core.score_ext(dev, design, y0, y0-np.stack(targets), acts, donor, Grid, scenario_agg,
        lambda fold: folds != fold, _debug=D, strict_tables=True, workers=1, log=lambda _: None,
        external=CorrectionTable(*train) if train is not None else None, n6_1se_units=cl298_core.scenario_units)
    return result

def scoring(main,tap,name,seed,ordered,db,meta,provider,short,stamp=None):
    r,need,prepare,reconcile,draws,common,profiles,swap_paths,VIEWS=(main.r,main.need,main.prepare,main.reconcile,main.draws,main.common,main.profiles,main.swap_paths,main.VIEWS)
    from .refit19 import refit
    identity=main.identity
    import policies,projected
    model=r.MODELS[name]
    scenes,actions,bases,targets,speeds,designs,census,history=[],[],[],[],[],[],[],[]
    count=0
    for m in ordered:
        w=m["id"]
        pack=prepare(m,db,model)
        ls,lw,valid,gt=provider.read(seed,w)
        need((ls,lw)==(seed,w) and valid.shape==(30,) and valid.dtype==bool,"outcome identity")
        census.append([w,bool(valid.all())])
        if not valid.all():continue
        s,b,a,x,t=r.score_prepared(m,pack,gt,model,len(scenes))
        count+=reconcile(s,pack,gt)
        rows,o,rot=pack[:3]
        n=len(s["slots"])-1
        a["deletion6"]=np.asarray([(p-o)@rot for k,p,_,_ in rows if k[0]=="D"]).reshape(n,6,30,2)
        a["replacement6"]=lambda m=m,o=o,rot=rot:swap_paths(db,meta,m,o,rot)
        b["Hdelall"]=max([0.]+[b["E"]-z for z in s["action_ade"][1:n+1]])
        for k in ("H","Hdel","Hcomb","Hdelall","H_nat"):
            b[k+"_eligible"]=b[k] if m["outside"] else None
        scenes.append(s);bases.append(b);actions.append(a);targets.append(t)
        speeds.append(m["speed"]);designs.append(x);history.append(m["history"])
    need(len(scenes)>4,"final support")
    M=draws.build_matrix(len(scenes))
    prefix=M[:common.PREFIX_ROWS]
    evidence=dict(draw=prefix[:2].copy(),masks={})
    stats=r.items18.cl197_bootstrap(bases,prefix)
    gate=r.items18.usability_gate(stats)
    if gate["n"]<=4:gate={"n":gate["n"],"pass":False}
    stats={k:v if v.get("n",5)>4 else {"n":v["n"]} for k,v in stats.items()}
    report,parts,donors=r.ratios(scenes,actions,targets,speeds,seed,M,bases)
    prof=profiles(history,actions,targets,speeds,M)
    projection=projected.seed(name,seed,scenes,actions,targets,speeds,donor_sha=donors)
    for view,key in zip(model.features,VIEWS):
        design=np.stack([d[view] for d in designs])
        table=meta.get("calibration") if key==VIEWS[0] else None
        train=r.training(table,name,seed,db.checkpoint)
        D={}
        observed=_Design(design)
        if stamp is not None:t0=monotonic_ns()
        result=fit(r,D,scenes,actions,targets,speeds,observed,train)
        if stamp is not None:stamp("fit",t0,monotonic_ns())
        evidence['masks'][key]=observed.first
        if stamp is not None:t0=monotonic_ns()
        refit(r,design,scenes,actions,speeds,targets,D,result)
        if stamp is not None:stamp("refit",t0,monotonic_ns())
        if stamp is not None:t0=monotonic_ns()
        tap(key,D,result,scenes,actions,targets)
        if stamp is not None:stamp("tap",t0,monotonic_ns())
        del D
        if key==VIEWS[0]:main=design
        for i,row in enumerate(scenes):
            c=float(result.baseline[i]); n=float(result.totals["N6|F0"][i]); s=float(result.totals["S|F0"][i])
            j=int(result.s_choice[i])
            swaps=[k for k in row["actions"] if k[0]=="R"]
            need(-1<=j<len(swaps) and (j>=0)==bool(result.acted["S|F0"][i]),"choice")
            row[key]=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c,W3=None if train is None else float(result.external[i]),
                S_action=swaps[j] if j>=0 else None,S_abstain=j<0,
                other_totals={k:float(v[i]) for k,v in result.totals.items() if k not in ("N6|F0","S|F0","baseline")})
    need(not short and name=="DenseTNT","full synthetic E9 only")
    if stamp is not None:stamp("score_both")
    extra=retained_controls(policies,scenes,actions,targets,speeds,main,r.fit,history,seed)
    if stamp is not None:stamp("controls")
    ids=[x["id"] for x in scenes]
    return dict(_tap24=evidence,model=name,seed=seed,census=census,scenes=scenes,summary=stats,gate=gate,placebos=report,
            donor_sha=donors,projection=projection,controls=extra,profiles=prof,checked=count,
            W3_status="available" if scenes[0][VIEWS[0]]["W3"] is not None else "pending",ordered_ids_sha256=common.ids_digest(ids),
            fold_sha=identity([[s["id"],s["fold"]] for s in scenes]),bootstrap=dict(seed=common.MATRIX_SEED,
            shape=list(M.shape),sha=draws.matrix_digest(M)),pwADE="unavailable",probability_F1="unavailable"),parts


def first_kept(policies,d, lab, seed, cfg, uniform):
    core,report,avg,check=policies.core,policies.report,policies.avg,policies.check
    si = core.SYSTEMS.index(seed)
    out = {"S0": dict(report(np.zeros(d.n)), acted=0, rate=0.0),
           "R_swap": dict(report(uniform), acted=int(d.repl.sum()), rate=avg(d.repl))}
    def add(name, acts):
        cells = core.components(d, lab, si, acts)
        check(not (acts.g & ~d.repl).any(), "ineligible action")
        out[name] = dict(report(cells["U"]), acted=int(acts.g.sum()), rate=avg(acts.g),
                         selected_mean_mm=avg(cells["U"][acts.g]),
                         components_mm={k: avg(v) for k, v in cells.items() if k != "U"})
    add("H_cv_zero", core.apply_threshold(d, "swap", d.hcv_s, d.hcv_row, 0., d.repl_eval))
    for name in ("H_cv",):
        fits = []
        x = core.nested(d, lab, si, name, cfg, fits)
        add(name, x["oof"])
        out[name]["fits"] = len(fits)
        out[name]["outer_folds"] = len(x["selections"])
        out[name]["exploratory"] = name == "G_rank"
    # Preserve the CPU process settings established by the first omitted fit.
    core.setup_torch(cfg)
    return out

def retained_controls(policies,scenes, actions, targets, speeds, design, fit, history, seed):
    check,tables,second,paired=policies.check,policies.tables,policies.second,policies.paired
    check(len(scenes) == len(actions) == len(targets) == len(speeds) == len(history) and
          np.shape(design) == (len(scenes), 29), "policy inputs")
    d, lab, uniform, b = tables(scenes, history, seed)
    d.v0 = np.asarray(speeds)
    r = fit(scenes, actions, targets, speeds, design, None)
    k1 = second(scenes, r)
    k2, k7 = paired(scenes, b)
    cfg=policies.core.Config()
    return dict(scope="E9 retained controls",seed=int(seed),n=d.n,n_eligible=int(d.repl.sum()),
                first=first_kept(policies,d,lab,seed,cfg,uniform),K1=k1,K2=k2,K7=k7)
