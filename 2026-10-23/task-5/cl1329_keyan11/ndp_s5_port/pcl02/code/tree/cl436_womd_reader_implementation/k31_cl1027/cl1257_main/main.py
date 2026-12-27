"""CL1257 T1 candidate from CL1114. Pre-reservation input stage only in this dispatch."""
import r9_input as adapter
import basis1308,dual1308
import json,sys,math,re,hashlib
from pathlib import Path
from contextlib import ExitStack
import numpy as np
H=Path(__file__).resolve().parents[1]/"cl1114_h"
sys.path[:0]=[str(H.parent/"cl1084_g/candidate"),str(H/"policies"),str(H/"projection")]
import reader_r2 as r,ledger as l
r.dependencies()
import cl247_core as profile
from reader_r2 import require as need, common, draws, encode, sha
SEEDS=common.SEEDS
VIEWS=("F0-29","F0-36-weight6")

def identity(a):
    return sha(encode(a))

def code():
    import policies,projected
    projected.PS.load_core()
    import paper1309
    files=[__file__,paper1309.__file__,basis1308.__file__,dual1308.__file__,adapter.__file__,adapter.r.__file__,l.__file__,r.__file__,policies.__file__,projected.__file__,policies.core.__file__,policies.fx.__file__]
    import adapter_r3
    import gain20, tables21, executed29, tables29, paper23, paper_routes23, paper24, paper29
    import receipt_args, receive30, same_pass, parent30
    files.extend(mod.__file__ for mod in (adapter_r3,gain20,tables21,executed29,tables29,
        paper23,paper_routes23,paper24,paper29,receipt_args,receive30,same_pass,parent30))
    import fixed_history_pc
    files.append(fixed_history_pc.__file__)
    bound={Path(f).relative_to(H.parents[2]).as_posix():l.digest(Path(f)) for f in files}
    members={line[66:]:line[:64] for line in r.DEV.with_suffix(".tar.sha256").read_text("utf8").splitlines()}
    for k in ["cl131/__init__.py","cl131/cache_build.py","cl131/common.py","cl131/ledger.py","cl131/model_adapter.py","cl131/native_rows.py","cl131/scoring.py","cl131/semantics.py","cl298/analysis_core.py","cl298/cl240_core.py","cl298/cl243_core.py","cl298/cl244_core.py","cl298/cl245_core.py","cl298/cl247_core.py","cl298/cl248_core.py","cl298/cl253_core.py","cl298/cl259_core.py","cl298/cl298_core.py","frozen/cl155_posthoc.py","frozen/cl172_analysis.py","frozen/cl172_sampler.py","frozen/statistics_core.py","womdr/__init__.py","womdr/common.py","womdr/draws.py","womdr/endpoints.py","womdr/inputs.py","womdr/item11.py","womdr/items18.py","womdr/projection_bindings.py","womdr/projection_sign.py","womdr/projection_sign_joint.py","womdr/step1a.py","womdr/wrappers.py","womdr/writers.py","frozen/cl485_core.py","frozen/cl474_core.py","cl298/menu28.c","cl298/menu28.so"]:
        p=r.DEV/k
        need(l.digest(p)==members[k],"core digest")
        bound[p.relative_to(H.parents[2]).as_posix()]=members[k]
    return bound


def bind(cfg,stack,fixture=None,*,dense=None):
    name=cfg["model"]
    model=r.MODELS[name]
    rehearsal=cfg["scope"]=="synthetic"
    need(rehearsal==(fixture is not None),"binding scope")
    if not rehearsal:
        need(cfg["scope"] in ("E9","T1"),"scope")
        if cfg["scope"]=="E9":
            need(cfg["plant"]["model"]==name and cfg["scientific_approval"]==identity(cfg["plant"]),"E9 parameters")
        need(l.digest(Path(__file__).with_name("train_refs.json"))==cfg["train_sha"],"training references")
        need(cfg["code"]==code(),"code")
        if name=="DenseTNT":
            need(dense is not None and dense.admit_reader(cfg,adapter) is True,"Dense B binding required")
    need(set(cfg["ledgers"])==set(map(str,SEEDS)),"three ledgers")
    native,cache,features=[Path(cfg[k]) for k in ("native","cache","features")]
    for k,p in zip(("roster","cache_sha","features_sha"),(native,cache,features)):
        need(l.digest(p)==cfg[k],k)
    frows=[]
    with features.open(encoding="utf8") as f:
        for line in f:
            x=json.loads(line)
            h=x["history"]
            for pre in ("s0","cand"):
                if pre=="cand" and not h["cand_ids"]:
                    continue
                k=pre+"_obj_trajs"
                h[k]=np.asarray(h[k],dtype=np.float64)
                # Infer the original mask dtype. The ordered check below still requires bool.
                h[k+"_mask"]=np.asarray(h[k+"_mask"])
            frows.append(x)
    by={x["id"]:x for x in frows}
    roster=l.roster(native,cache)
    need(set(roster)==set(by) and len(by)==len(frows),"history coverage")
    ordered=sorted(roster.values(),key=lambda x:x["index_number"])
    folds=[[m["id"],common.fold_of(m["id"])] for m in ordered]
    need(identity(folds)==cfg["folds"] and set(z[1] for z in folds)==set(range(5)),"folds")
    for m,(_,fold) in zip(ordered,folds):
        x=by[m["id"]]
        need(x["fold"]==fold and x["speed"]>=0 and math.isfinite(x["speed"]),"history")
        if not rehearsal:
            L=len(m["outside"])
            need((x["N"],x["L"],x["eligible_context"])==(len(m["slots"])-1+L,L,L>0),"context coverage")
        m.update(speed=x["speed"],context=r.finite(x["context"],(18,)),fold=fold)
        h=x["history"]
        for pre,ids in (("s0",m["slots"]),("cand",m["outside"])):
            label="slot_ids" if pre=="s0" else "cand_ids"
            need(h[label]==ids,"history order")
            k=pre+"_obj_trajs"
            n=32 if pre=="s0" else len(ids)
            if not n:
                h[k]=np.empty((0,21,39))
                h[k+"_mask"]=np.empty((0,21),bool)
                continue
            h[k]=r.finite(h[k],(n,21,39))
            mask=np.asarray(h[k+"_mask"])
            need(mask.shape==(n,21) and mask.dtype==bool and mask[:len(ids)].any(1).all(),"mask")
            h[k+"_mask"]=mask
        m["history"]=h
        cv=profile.cv_pred(h["s0_obj_trajs"][0,:,:2],h["s0_obj_trajs_mask"][0])
        t=m["heading"]
        rot=np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]])
        m["cv"]=None if cv is None else cv@rot.T+m["origin"]
    if not rehearsal:
        need((len(ordered),sum(m["actions"] for m in ordered))==(5858,3299254),"production counts")
    if rehearsal:
        need(tuple(fixture)==tuple(SEEDS),"fixture seeds")
        for seed,(db,b) in fixture.items():
            need(db.name==name and db.seed==seed and db.checkpoint==b["checkpoint"]==cfg["ledgers"][str(seed)]["checkpoint"],"fixture identity")
        return ordered,fixture
    for k in ("source","clearance","positive_control"):
        need(re.fullmatch("[0-9a-f]{64}",cfg[k]) is not None,k)
    dbs={}
    for seed in SEEDS:
        b=cfg["ledgers"][str(seed)]
        db,pin=dense.real_stream(cfg,seed) if name=="DenseTNT" else adapter.real_stream(name,seed)
        need(b["manifest"]==(f'ndpnet_{seed}.manifest.json' if name=="NDPNet" else f'densetnt_{seed}_manifest.json'),"manifest name")
        need(l.digest(db.path.parent/b["manifest"])==b["manifest_sha"],"manifest")
        need(b["payload"]==pin and b["checkpoint"]==db.checkpoint,"main identity")
        need(b["accepted"]==identity([name,seed,pin,db.checkpoint,b["readback_sha"]]),"readback")
        if name=="NDPNet":
            summary=db.scan(roster,True,pin,actual_prepare=r.prepare_scene)
            need(summary==(3299254,3247,b["S0_F0_sha"]),"NDP S0/F0")
            need(identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered])==cfg["order_sha"],"NDP order")
        else:
            summary=db.scan(roster,True,pin)
        if name=="DenseTNT":
            need(summary==(3299254,3247,b["S0_F0_sha"]),"B4 input agreement")
            need(identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered])==cfg["order_sha"],"B4 order")
        need("calibration" not in b,"no embedded training values")
        dbs[seed]=db,dict(b)
    need(len({db.checkpoint for db,_ in dbs.values()})==3,"seed checkpoints")
    return ordered,dbs

def prepare(m,db,model):
    return r.prepare_scene(m,db.window(m),model)

def stage(name,ordered,dbs,reference):
    # Common hand-off. Stop before the first provider call, even on PC.
    need(tuple(dbs)==tuple(SEEDS),"seed order")
    rows=0
    for seed,(db,_) in dbs.items():
        for m in ordered:
            pack=prepare(m,db,r.MODELS[name])
            reference(seed,m,pack)
            rows+=len(pack[0])
    return rows

def reconcile(scene,pack,y):
    # Alternate reduction uses scalar Euclidean distances, physical identities and original world rows.
    rows=pack[0]
    need(len(rows)==len(scene["action_ade"])==len(scene["mode_ade"]),"length")
    for k,(key,xy,scores,_) in enumerate(rows):
        top=max(range(6),key=scores.__getitem__)
        need(list(key)==scene["actions"][k] and top==scene["top1"][k],"key")
        j=[math.fsum(math.hypot(a-b,c-d) for (a,c),(b,d) in zip(mode,y))*1000/30 for mode in xy]
        for p,q in zip(j+[j[top],min(j)],scene["mode_ade"][k]+[scene["action_ade"][k],scene["minADE6"][k]]):
            need(math.isclose(p,q,rel_tol=1e-12,abs_tol=1e-8),"independent ADE")
    return len(rows)

def profiles(history,actions,targets,speeds,M):
    t=np.array([r.C.speed_tier(v) for v in speeds])
    a=[]; cv=[]
    for h in history:
        xy=h["s0_obj_trajs"][0,:,:2]; m=h["s0_obj_trajs_mask"][0]
        a.append(profile.a0_tier(profile.a0_est(xy[:,0],m)))
        p=profile.cv_pred(xy,m)
        cv.append(np.full((30,2),np.nan) if p is None else p)
    a=np.array(a)
    cells=[("all",np.ones(len(a),bool))]+[("p%d"%i,t==i) for i in range(3)]
    cells+=[("p%da%d"%(i,k),(t==i)&(a==k)) for i in range(3) for k in range(3)]
    out=dict(training="pending",mix="unavailable",a0_missing=int((a<0).sum()))
    D=draws.Draws(M)
    for label,p in (("CV",cv),("top1",[s["Y"][0] for s in actions])):
        for ti in (9,19,29):
            error=(np.stack(p)-np.stack(targets))[:,ti,0]
            for key,keep in cells:
                x=np.where(keep,error,np.nan)
                u=int(np.isfinite(x).sum())
                row={"n":u}
                if u>4:
                    band,bad=draws.strict_band(draws.mean_draws(D,x,len(M))[0],"A95")
                    row.update(mean_m=float(np.nanmean(x)),median_m=float(np.nanmedian(x)),A95=band,undefined=int(bad))
                out[label+"_"+str(ti+1)+"_"+key]=row
    return out

def swap_paths(db,meta,m,origin,rot):
    return np.asarray([(p-origin)@rot for k,p,_,_ in db.window(m) if k[0]=="R"]).reshape(-1,6,30,2)

def scoring(name,seed,ordered,db,meta,provider,short):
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
    stats=r.items18.cl197_bootstrap(bases,M[:common.PREFIX_ROWS])
    gate=r.items18.usability_gate(stats)
    if gate["n"]<=4:gate={"n":gate["n"],"pass":False}
    stats={k:v if v.get("n",5)>4 else {"n":v["n"]} for k,v in stats.items()}
    report,parts,donors=r.ratios(scenes,actions,targets,speeds,seed,M,bases)
    prof=profiles(history,actions,targets,speeds,M)
    prof["calibration_disposition"]=meta["training_status"]
    prof["training"]=meta["training_profile"]
    projection=projected.seed(name,seed,scenes,actions,targets,speeds,donor_sha=donors)
    for view,key in zip(model.features,VIEWS):
        design=np.stack([d[view] for d in designs])
        table=meta.get("calibration") if key==VIEWS[0] else None
        train=r.training(table,name,seed,db.checkpoint)
        result=r.fit(scenes,actions,targets,speeds,design,train)
        if key==VIEWS[0]:main=design
        for i,row in enumerate(scenes):
            c=float(result.baseline[i]); n=float(result.totals["N6|F0"][i]); s=float(result.totals["S|F0"][i])
            j=int(result.s_choice[i])
            swaps=[k for k in row["actions"] if k[0]=="R"]
            need(-1<=j<len(swaps) and (j>=0)==bool(result.acted["S|F0"][i]),"choice")
            row[key]=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c,W3=None if train is None else float(result.external[i]),
                S_action=swaps[j] if j>=0 else None,S_abstain=j<0,
                other_totals={k:float(v[i]) for k,v in result.totals.items() if k not in ("N6|F0","S|F0","baseline")})
    extra=(policies.smoke if short else policies.run)(scenes,actions,targets,speeds,main,r.fit,history,seed=seed)
    ids=[x["id"] for x in scenes]
    return dict(model=name,seed=seed,census=census,scenes=scenes,summary=stats,gate=gate,placebos=report,
            donor_sha=donors,projection=projection,controls=extra,profiles=prof,checked=count,
            W3_status="available" if scenes[0][VIEWS[0]]["W3"] is not None else "pending",ordered_ids_sha256=common.ids_digest(ids),
            fold_sha=identity([[s["id"],s["fold"]] for s in scenes]),bootstrap=dict(seed=common.MATRIX_SEED,
            shape=list(M.shape),sha=draws.matrix_digest(M)),pwADE="unavailable",probability_F1="unavailable"),parts

def align(name,products):
    need([p["seed"] for p in products]==list(SEEDS),"three complete")
    ref=products[0]
    for p in products:
        need(p["model"]==name and all(p[k]==ref[k] for k in ("census","fold_sha","ordered_ids_sha256","bootstrap","binding")),"seed binding")
        need([s["id"] for s in p["scenes"]]==[w for w,ok in p["census"] if ok],"joint windows")
        for a,b in zip(ref["scenes"],p["scenes"]):
            need(all(a[k]==b[k] for k in ("id","index","fold","slots","outside","actions")),"menu join")
            for v in VIEWS:
                z=b[v]
                need(all(math.isclose(z[k],u,abs_tol=1e-9) for k,u in
                    (("W4",z["N6"]-z["C_eval"]),("W2",z["S"]-z["N6"]),("W1",z["S"]-z["C_eval"]))),"paired arms")

def ws(P,M,pooled):
    D=draws.Draws(M)
    out={}
    delta=.01*np.mean([np.mean([s["action_ade"][0] for s in p["scenes"]]) for p in P]) if pooled else None
    for view in VIEWS:
        out[view]={"W3":{"status":"pending"}}
        fields=["C_eval","N6","S","W1","W2","W4"]
        if view==VIEWS[0] and all(p["W3_status"]=="available" for p in P):fields.append("W3")
        extras=list(P[0]["scenes"][0][view]["other_totals"])
        for key in fields+extras:
            x=np.mean([[s[view][key] if key in fields else s[view]["other_totals"][key]-s[view]["C_eval"]
                       for s in p["scenes"]] for p in P],axis=0)
            point=float(x.mean())
            band,bad=draws.strict_band(draws.mean_draws(D,x,len(M))[0],"A95")
            z=dict(point=point,A95=band,undefined=int(bad))
            if key.startswith("W") and pooled and band:
                z["state"]={"jia":"A","yi":"B","bing":"C","ding":"D","wu":"E"}[r.cl253_core.state(point,*band,delta)]
            out[view][key if key in fields else key+" minus C_eval"]=z
    return dict(delta_mm=delta,views=out)

def average_ratios(parts):
    out={}
    for k in sorted(set.union(*(set(p) for p in parts))):
        if not all(k in p for p in parts):
            out[k]={"state":"incomplete"};continue
        with np.errstate(invalid="ignore",divide="ignore"):
            q=np.mean([(a/c)/(b/d) for a,c,b,d in [p[k].T for p in parts]],axis=0)
        band,bad=draws.strict_band(q[1:],"A95")
        out[k]=dict(point=float(q[0]) if np.isfinite(q[0]) else None,band=band,undefined=int(bad))
    return out

def joint(name,products,parts):
    import projected
    scopes={p["scope"] for p in products}
    need(scopes in ({"E9"},{"T1"}),"mixed or unknown reader origin")
    role=next(iter(scopes))
    align(name,products)
    M=draws.build_matrix(len(products[0]["scenes"]))
    need(draws.matrix_digest(M)==products[0]["bootstrap"]["sha"],"matrix")
    P=[p for p in products if p["gate"]["pass"]]
    n=len(P)
    label="two of three registered seeds pass" if n==2 else str(n)+" of three registered seeds pass"
    out=dict(model=name,gates=[p["gate"] for p in products],n_passing=n,label=label,
             passing=[p["seed"] for p in P],W3="available" if P and all(p["W3_status"]=="available" for p in P) else "pending",status="archive only" if not n else "seed only" if n==1 else "joint",
             scope=("K6 synthetic outcomes only. E9 is the internal plant code, not the contract truth placebo."
                    if role=="E9" else "T1 original input only. A04 noise and curves separated under T1-T4. No such reads here."),
             per_seed={str(p["seed"]):ws([p],M,False) for p in P})
    if n>=2:
        out.update(ws(P,M,True))
        out["mean_of_ratios"]=average_ratios([parts[p["seed"]] for p in P])
    out["_private_decomp"]=basis1308.combine(P,out,M,VIEWS[0],draws)
    out["extension"]=projected.joint(name,products,matrix=M)
    return out

def disclosure(out):
    # Minimal export. Pair and projection packs stay internal pending specific row approval.
    fields=("model","gates","n_passing","label","passing","W3","status","scope","per_seed","delta_mm","views","mean_of_ratios")
    result={k:out[k] for k in fields if k in out}
    def safe(x):
        if isinstance(x,dict):
            need(not (set(x)&{"scenes","gt","target","targets","paths","actions","Y","M6","history","residual","donor_indices","id","key","slot","S_action"}),"private")
            if "n" in x and x["n"]<=4:need(set(x)<={"n","pass"},"small cell")
            for v in x.values():safe(v)
        if isinstance(x,list):
            need(len(x)<=3,"vector")
            for v in x:safe(v)
    safe(result)
    return result

def private(out,p,parts):
    folder=out/str(p["seed"])
    folder.mkdir()
    rows=folder/"actions.jsonl"
    with rows.open("xb") as f:
        for s in p.pop("scenes"):
            need(set(s)==set("id index fold slots outside winner U32 lexical actions top1 mode_ade minADE6 action_ade abstain alignment donor_indices F0-29 F0-36-weight6".split()),"scene fields")
            f.write(encode(s)+b"\n")
    path=folder/"components.npz"
    np.savez_compressed(path,**parts)
    meta=folder/"seed.json"
    meta.write_bytes(encode(dict(p,rows=l.digest(rows),components=l.digest(path))))
    return l.digest(meta)

def accepted(out,seed,pin,binding):
    folder=out/str(seed)
    path=folder/"seed.json"
    need(l.digest(path)==pin,"signed seed")
    p=json.loads(path.read_bytes())
    rows=folder/"actions.jsonl"; comp=folder/"components.npz"
    need(p["binding"]==binding and p["seed"]==seed and l.digest(rows)==p["rows"] and l.digest(comp)==p["components"],"handoff")
    with rows.open("rb") as f:
        p["scenes"]=[json.loads(line) for line in f]
    with np.load(comp,allow_pickle=False) as z:parts=dict(z)
    return p,parts

def execute(cfg,pin,runtime,out,short=False,fixture=None):
    if fixture is not None:
        need(cfg["scope"]=="synthetic" and pin==identity(cfg) and runtime is None and out is None,"input check")
        with ExitStack() as stack:
            ordered,dbs=bind(cfg,stack,fixture[0])
            return stage(cfg["model"],ordered,dbs,fixture[1])
    need(cfg["scope"]=="T1" and cfg["model"]=="NDPNet" and cfg.get("review_only") is False,"NDP T1 only")
    # Dormant until signed activation. Never enter a reservation during CL1257.
    need(cfg["scope"] in ("T1","E9") and runtime is not None and runtime.released(pin,cfg),"release required")
    # runtime is a trusted external capability: verify signed manifest and per-stage evidence,
    # reserve atomically once, supply per-seed context and irrevocable acceptance. No retries.
    need(pin==identity(cfg) and not out.exists(),"release")
    need(not short,"full budget only")
    need(runtime.scope==cfg["scope"] and runtime.verify(pin,cfg) is True,"authorization")
    # Resolve the existing authorized in-process table recipient before access.
    import paper1309
    import adapter_r3
    import parent30
    parent30.require_refs(cfg)
    adapter_r3.before(runtime,cfg,pin)
    need(runtime.verified_evidence(pin,cfg,stage="K6_pass") is True,"S5 measured evidence")
    need(set(cfg["training_status"])==set(map(str,SEEDS)),"training scope")
    receive=runtime.paper_summary
    need(callable(receive),"same-call paper recipient")
    with ExitStack() as stack:
        dense=runtime.dense_binding if cfg["model"]=="DenseTNT" else None
        ordered,dbs=bind(cfg,stack,dense=dense)
        need(pin==identity(cfg),"binding changed")
        for seed,(db,b) in dbs.items():
            if cfg["model"]=="DenseTNT":
                b["calibration"]=dense.bound_table(r,cfg["train_sha"],cfg["model"],seed,db.checkpoint)
            else:
                status=cfg["training_status"][str(seed)]
                need(runtime.training_disposition(pin,seed,status) is True,"training disposition")
                if status=="available":
                    table=runtime.bound_table(cfg["train_sha"],cfg["model"],seed,db.checkpoint)
                    need(r.training(table,cfg["model"],seed,db.checkpoint) is not None,"training mismatch")
                    b["calibration"]=table
                else:
                    need(status in ("pending_absent","pending_invalid"),"no dummy calibration")
                    b["calibration"]=None
                b["training_status"]=status
                b["training_profile"]=adapter_r3.consume_training(runtime,pin,seed,db.checkpoint,"T1")
        out.mkdir(mode=0o700)
        receipts={}
        for seed in SEEDS:
            with runtime.reserve(pin,seed,cfg["scope"]) as source:
                need(runtime.source_matches(pin,seed,source,"signed_main") is True,"source domain")
                p,z=scoring(cfg["model"],seed,ordered,*dbs[seed],source,short)
                p.update(binding=pin,scope=cfg["scope"])
                receipts[seed]=private(out,p,z)
                runtime.accept(seed,receipts[seed])
                del p,z
    products=[];parts={}
    for seed in SEEDS:
        p,parts[seed]=accepted(out,seed,receipts[seed],pin)
        products.append(p)
    j=joint(cfg["model"],products,parts)
    private_decomp=j.pop("_private_decomp")
    # Original seed receipts, support, independent check and paired indices have closed.
    # Assemble before JSON emission. Never place the new columns in either JSON.
    paper=paper1309.build(j,private_decomp)
    j["receipts"]=receipts
    (out/"joint.json").write_bytes(encode(j))
    (out/"restricted_summary.json").write_bytes(encode(disclosure(j)))
    # Acknowledge the complete authorized internal table before joint success.
    need(receive(pin,paper) is True,"paper summary not consumed")
    import tables29
    # Preserve the signed primary handoff even if supplemental arithmetic fails.
    try:
        receive.side21=tables29.t1(products,j,1e-9)
    except (ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError) as error:
        receive.side21=None
        receive.side21_error=type(error).__name__
    j["_private_decomp"]=private_decomp
    return j
