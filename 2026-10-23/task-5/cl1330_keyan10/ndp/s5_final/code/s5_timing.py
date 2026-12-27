"""Private S5 interface only. No launcher, outcome source, file access, K6 decision or T1 entry.
External host must bind the synthetic plan, control instance, ordered inputs, provenance,
isolation and comparison tolerance. One instance per draw/plant. Never serialize this object.
Source pins relative to task-5 (main and adapter_r3 are in cl1330_ndp/tree/.../cl1257_main):
main.py         9b8a0f7507b62f51b6a1ee7480e460da2121d653c9e72c4769632689f7aaffa6
adapter_r3.py   f7084f43d4b397c3703cd4f47109c94baed00912e5d19859f92e98aeebc9ce58
cl1303_keyan10_mainlines/womd/independent.py bd861b52f2688d01e3a152749c9c51a2fbd74a1107e90b9ebe6e5e7e92e31021
"""
import math
from hashlib import sha256
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
VIEWS = ("F0-29", "F0-36-weight6")


def require(ok):
    if not ok:
        raise ValueError("S5 comparison incomplete or inconsistent")


def counts(m):
    L = len(m["outside"])
    N = len(m["slots"]) - 1 + L
    require(m.get("N", N) == N and m.get("L", L) == L)
    return dict(m, N=N, L=L)


def target_id(y):
    y = np.asarray(y, dtype="<f8")
    require(y.shape == (30, 2) and np.isfinite(y).all())
    return sha256(y.tobytes()).digest()


def key(m):
    return m["id"], m["fold"], tuple(m["slots"]), tuple(m["outside"])


def reference(oracle, stream):
    # Independently bound R9 rows and artificial world coordinates. No reader fit/design input.
    keys, speeds, bases, menus, features, targets, stamps, cv = ([] for _ in range(8))
    for meta, records, world in stream:
        m = counts(meta)
        b, x, menu = oracle.reconstruct(m, records)
        c, s = math.cos(m["heading"]), math.sin(m["heading"])
        stamps.append(target_id(world))
        local = (np.asarray(world, float) - m["origin"]) @ np.array([[c, -s], [s, c]])
        h = m["history"]
        cv.append(oracle.check_cv(h["s0_obj_trajs"][0, :, :2], h["s0_obj_trajs_mask"][0], b, local))
        keys.append(key(m))
        speeds.append(m["speed"])
        bases.append(b)
        features.append(x)
        menus.append(menu)
        targets.append(local)
    ids = [k[0] for k in keys]
    fits = {v: oracle.fit_view(ids, speeds, np.stack([x[i] for x in features]),
                               bases, targets, menus.__getitem__) for i, v in enumerate(VIEWS)}
    return keys, stamps, cv, fits


class S5:
    def __init__(self, main, boundary, oracle, runtime, config, pin, *, eps):
        require(config["model"] == "NDPNet" and config["scope"] == "E9")
        require(tuple(main.SEEDS) == SEEDS and tuple(main.VIEWS) == VIEWS)
        require(tuple(main.r.MODELS["NDPNet"].features) == ("geometry", "sigmoid"))
        require(math.isfinite(eps) and eps >= 0 and pin == main.identity(config))
        require(runtime.verify(pin, config) is True)
        self.receipt = boundary.before(runtime, config, pin)
        require(runtime.verified_evidence(pin, config, stage="plan") is True)
        self.main, self.boundary, self.oracle, self.runtime = main, boundary, oracle, runtime
        self.pin, self.eps = pin, eps
        self.refs, self.checked = {}, []
        self.finished = False

    def commit_inputs_and_reference(self, pin, receipt):
        # Host must authenticate this separate stream for this exact instance before observation.
        require(pin == self.pin and receipt is self.receipt and not self.refs)
        for seed in SEEDS:
            keys, stamps, cv, fits = reference(self.oracle, self.runtime.reference_windows(pin, seed))
            if seed == SEEDS[0]:
                self.keys = keys
            require(keys == self.keys)
            self.refs[seed] = stamps, cv, fits
        return True

    def seed(self, seed, ordered, db, meta, provider):
        require(tuple(self.refs) == SEEDS and len(self.checked) == 2 * SEEDS.index(seed))
        require(db.seed == seed and db.name == "NDPNet" and meta["training_status"] == "pending_control")
        require(meta.get("calibration") is None and meta["training_profile"] == "not applicable to K6")
        require(self.runtime.source_matches(self.pin, seed, provider, "synthetic_only") is True)
        require([key(m) for m in ordered] == self.keys)
        p, parts = _scoring(self, seed, ordered, db, meta, provider)
        p.update(scope="E9", binding=self.pin)
        return p, parts

    def compare_fit(self, pin, seed, view, result, scenes):
        require(pin == self.pin and tuple(self.refs) == SEEDS)
        require([(s, v) for s in SEEDS for v in VIEWS][len(self.checked)] == (seed, view))
        require([key(m) for m in scenes] == self.keys)
        self.oracle.compare_fold(result, self.refs[seed][2][view], self.eps)
        self.checked.append((seed, view))
        return True

    def same(self, actual, expected):
        a, b = np.asarray(actual, float), np.asarray(expected, float)
        require(a.shape == b.shape and np.isfinite(a).all() and np.all(np.abs(a - b) <= self.eps))

    def joint(self, products, parts):
        require(not self.finished and len(self.checked) == 6)
        require(tuple(p["seed"] for p in products) == SEEDS and set(parts) == set(SEEDS))
        require(all(p["scope"] == "E9" and p["binding"] == self.pin for p in products))
        report = self.main.joint("NDPNet", products, parts)
        require(self.compare_joint_inside(self.pin, report, products, parts) is True)
        return report

    def compare_joint_inside(self, pin, report, products, parts):
        require(pin == self.pin and not self.finished and len(self.checked) == 6)
        require(tuple(p["seed"] for p in products) == SEEDS and set(parts) == set(SEEDS))
        ids = [k[0] for k in self.keys]
        rows = self.main.draws.build_matrix(len(ids))
        self.oracle.compare_indices(rows, len(ids))
        digest = self.main.draws.matrix_digest(rows)
        passing = []
        for p in products:
            seed, scenes, g = p["seed"], p["scenes"], p["gate"]
            require(p["scope"] == "E9" and p["binding"] == pin and p["bootstrap"]["sha"] == digest)
            require([key(m) for m in scenes] == self.keys and p["W3_status"] == "pending")
            _, cv, fits = self.refs[seed]
            n, passed, stats = self.oracle.cv_gate(cv, rows)
            require((g["n"], g["pass"]) == (n, passed))
            if stats is not None:
                self.same([g["point"], g["low"], g["high"]], stats)
            if passed:
                passing.append(seed)
            for v, ref in fits.items():
                for field, name in (("C_eval", "C"), ("W1", "W1"), ("W2", "W2"), ("W4", "W4")):
                    self.same([m[v][field] for m in scenes], ref[name])
                for m, j in zip(scenes, ref["choice"]):
                    action = None if j < 0 else ["R", 1 + int(j) // len(m["outside"]), int(j) % len(m["outside"])]
                    require(m[v]["S_action"] == action and m[v]["S_abstain"] == (j < 0))
        require(report["model"] == "NDPNet" and report["gates"] == [p["gate"] for p in products])
        require(report["passing"] == passing and report["n_passing"] == len(passing))
        require(set(report["per_seed"]) == set(map(str, passing)) and ("views" in report) == (len(passing) >= 2))
        groups = [([s], report["per_seed"][str(s)]) for s in passing]
        if len(passing) >= 2:
            groups.append((passing, report))
        for seeds, group in groups:
            for v in VIEWS:
                for field in ("W1", "W2", "W4"):
                    values = [self.refs[s][2][v][field] for s in seeds]
                    point, band = self.oracle.joint(ids, values, rows)
                    obs = group["views"][v][field]
                    require(obs["undefined"] == 0)
                    self.same([obs["point"], *obs["A95"]], [point, *band])
        self.finished = True
        return True


# Isolated copy of the pinned scoring function only. No mutation of main or its globals.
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
        result=r.fit(scenes,actions,targets,speeds,design,train)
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
    extra=policies.run(scenes,actions,targets,speeds,main,r.fit,history,seed=seed,geometry_result=geometry)
    ids=[x["id"] for x in scenes]
    return dict(model=name,seed=seed,census=census,scenes=scenes,summary=stats,gate=gate,placebos=report,
            donor_sha=donors,projection=projection,controls=extra,profiles=prof,checked=count,
            W3_status="available" if scenes[0][VIEWS[0]]["W3"] is not None else "pending",ordered_ids_sha256=common.ids_digest(ids),
            fold_sha=identity([[s["id"],s["fold"]] for s in scenes]),bootstrap=bootstrap,pwADE="unavailable",probability_F1="unavailable"),parts
