"""Derived from a02 S5 in-memory adapter. Tap the synthetic fit and actual inner selector."""
from s5_timing import counts,require,target_id,VIEWS
import numpy as np
from .capture import _Design,fit

def _scoring(self,seed,ordered,db,meta,provider):
    K=self.main
    name,short="NDPNet",False
    r,draws,common,need=K.r,K.draws,K.common,K.need
    prepare,reconcile,swap_paths,profiles,identity=K.prepare,K.reconcile,K.swap_paths,K.profiles,K.identity
    stamps=self.refs[seed][0]
    import policies,projected
    model=r.MODELS[name]
    scenes,actions,bases,targets,speeds,designs,census,history=[],[],[],[],[],[],[],[]
    count=0
    for ordinal,original in enumerate(ordered):
        m=counts(original)
        w=m["id"]
        pack=prepare(m,db,model)
        ls,lw,valid,gt=provider.read(seed,w)
        need((ls,lw)==(seed,w) and valid.shape==(30,) and valid.dtype==bool,"outcome identity")
        census.append([w,bool(valid.all())])
        require(valid.all() and target_id(gt)==stamps[ordinal])
        s,b,a,x,t=r.score_prepared(m,pack,gt,model,len(scenes))
        count+=reconcile(s,pack,gt)
        del s["mode_ade"],s["minADE6"]
        if not hasattr(self,"physical"):
            self.physical={}
        require(self.physical.setdefault(w,s["actions"])==s["actions"])
        s["actions"]=self.physical[w]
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
    self.draw=M[:2].copy()
    stats=r.items18.cl197_bootstrap(bases,M[:common.PREFIX_ROWS])
    gate=r.items18.usability_gate(stats)
    if gate["n"]<=4:gate={"n":gate["n"],"pass":False}
    stats={k:v if v.get("n",5)>4 else {"n":v["n"]} for k,v in stats.items()}
    report,parts,donors=r.ratios(scenes,actions,targets,speeds,seed,M,bases)
    prof=profiles(history,actions,targets,speeds,M)
    prof["calibration_disposition"]=meta["training_status"]
    prof["training"]=meta["training_profile"]
    projection=projected.seed(name,seed,scenes,actions,targets,speeds,donor_sha=donors)
    require(projection["status"]=="complete")
    for a in actions:
        del a["replacement6"],a["deletion6"]
    bootstrap=dict(seed=common.MATRIX_SEED,shape=list(M.shape),sha=draws.matrix_digest(M))
    del M
    for view,key in zip(model.features,VIEWS):
        self.runtime.mark("fit_"+key,seed)
        design=np.stack([d[view] for d in designs])
        table=meta.get("calibration") if key==VIEWS[0] else None
        train=r.training(table,name,seed,db.checkpoint)
        D={}
        observed=_Design(design)
        result=fit(r,D,scenes,actions,targets,speeds,observed,train,self.refs[seed][2][key])
        self.capture(seed,key,observed.first,D,result,scenes,actions,targets)
        del D,observed
        self.boundary.compare_private(self,self.pin,seed,key,result,scenes)
        if key==VIEWS[0]:main,geometry=design,result
        for i,row in enumerate(scenes):
            c=float(result.baseline[i]); n=float(result.totals["N6|F0"][i]); s=float(result.totals["S|F0"][i])
            j=int(result.s_choice[i])
            swaps=[k for k in row["actions"] if k[0]=="R"]
            need(-1<=j<len(swaps) and (j>=0)==bool(result.acted["S|F0"][i]),"choice")
            row[key]=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c,W3=None if train is None else float(result.external[i]),
                S_action=swaps[j] if j>=0 else None,S_abstain=j<0,
                other_totals={k:float(v[i]) for k,v in result.totals.items() if k not in ("N6|F0","S|F0","baseline")})
    # With geometry_result, policies._run uses actions and targets only for length.
    # Keep those two lists the same length. Drop paths before X_oi is allocated.
    for a in actions:
        a.clear()
    self.runtime.mark("policies",seed)
    from .s5_controls_pc import retained
    require(self.runtime.scope=="E9" and name=="NDPNet")
    extra=retained(policies,scenes,actions,targets,speeds,main,history,seed=seed,
                   geometry_result=geometry,scope=self.runtime.scope,model=name)
    require(extra["seed"]==seed and extra["n"]==len(scenes) and
            set(extra["first"])=={"S0","R_swap","H_cv_zero","H_cv"} and
            set(extra)=={"scope","seed","n","n_eligible","first","K1","K2","K7"})
    ids=[x["id"] for x in scenes]
    return dict(model=name,seed=seed,census=census,scenes=scenes,summary=stats,gate=gate,placebos=report,
            donor_sha=donors,projection=projection,controls=extra,profiles=prof,checked=count,
            W3_status="available" if scenes[0][VIEWS[0]]["W3"] is not None else "pending",ordered_ids_sha256=common.ids_digest(ids),
            fold_sha=identity([[s["id"],s["fold"]] for s in scenes]),bootstrap=bootstrap,pwADE="unavailable",probability_F1="unavailable"),parts
