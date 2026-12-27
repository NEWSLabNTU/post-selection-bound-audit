"""CL1114 H-2, private in-memory adapter. Registration r3 K3a/K3b, K4/K5, R1-1/2/5.
No predictor, label provider, persistent output, or noise branch.
"""
from pathlib import Path
from types import SimpleNamespace
import hashlib
import importlib.util
import math
import sys
import numpy as np

DEV = Path(__file__).resolve().parents[3] / "s12/records/cl885_candidate_and_A/candidate/dev35"
for p in (DEV, DEV/"frozen", DEV/"cl298"):
    if str(p) not in sys.path:
        sys.path.insert(0,str(p))
from womdr import common as C, draws, projection_sign as PS, projection_sign_joint as PJ
from womdr import projection_bindings as PB, step1a, writers, item11
import cl172_analysis as additive

SITE = {"NDPNet": 5, "DenseTNT": 6}
WIDTH = 31


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def private_wrappers():
    # Import a private copy of the dev35 code. Change only its local width parameter.
    spec = importlib.util.spec_from_file_location("womdr._k31_pair", DEV/"womdr/wrappers.py")
    wr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wr)
    wr.K = WIDTH
    return wr


WR = private_wrappers()


def hook_rows(row, action):
    n, L = len(row["slots"])-1, len(row["outside"])
    r = action["replacement6"]
    r = r() if callable(r) else r
    need(np.shape(r)==(n*L,6,30,2) and np.shape(action["deletion6"])==(n,6,30,2), "projection menu")
    traj = np.concatenate([action["M6"][None], action["deletion6"], r], axis=0)
    kinds = np.r_[0, np.ones(n,int), np.full(n*L,2,int)]
    need(np.array_equal(action["kind"], kinds),"projection order")
    k = np.asarray(row["top1"][:len(kinds)],dtype=int)
    need(np.all((0<=k) & (k<6)) and k[0]==action["k0"],"projection winner")
    need(np.array_equal(traj[np.arange(len(k)),k],action["Y"]),"projection selected paths")
    # Both frozen consumers use scores only through argmax. This index encoding
    # preserves the previously validated first maximum, never a probability output.
    return traj, np.eye(6)[k], kinds


def bindings():
    b = PB.product_bindings()
    b["k31_adapter_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return writers._clean(b)


def seed(name, seed, scenes, actions, targets, speeds, donor_sha=None):
    """Invoke immediately after item 12a. Pass donor_sha from that call when available.
    The caller also stores donor_sha separately for the independent joint check.
    """
    index = SITE[name]
    seq = dict(item12_sha256=donor_sha, hook_sha256=None, equal=False, draws=None)
    doc = dict(analysis="projection_sign_S%d"%index, status="failed", seed=seed,
               site_index=index, donor_sequence=seq)
    stage = "prepare"
    try:
        K = PS.load_core()
        doc["bindings"] = bindings()
        stage = "compute"
        ids = [s["id"] for s in scenes]
        n = len(ids)
        need(n==len(actions)==len(targets)==len(speeds) and seed in C.SEEDS,"projection alignment")
        if donor_sha is None:
            seq["item12_sha256"] = C.donor_sequence_sha256(ids,[s["donor_indices"] for s in scenes])
        base = np.array([a["M6"] for a in actions],dtype=float)
        top = np.array([a["k0"] for a in actions],dtype=int)
        y = np.asarray(targets,dtype=float)
        best = K.ref.best_mode(K.ref.C.ade_mm(base,y[:,None]),top)
        dirs = {key:K.ref.unit(base[np.arange(n),k]-y) for key,k in (("top1",top),("min6",best))}
        accumulator, sup, used = K.Seed(), PS.Support(), []
        for i,(row,a) in enumerate(zip(scenes,actions)):
            d = np.asarray(row["donor_indices"],dtype=np.int64)
            need(d.shape in ((0,),(20,)) and np.all((0<=d)&(d<n)),"donors")
            before = {k:v.copy() for k,v in accumulator.extra.items()}
            traj, scores, kind = hook_rows(row,a)
            accumulator.add(ids[i],traj,scores,y[i],kind,len(row["outside"]),{k:t[d] for k,t in dirs.items()})
            used.append(d)
            sup.add(accumulator,ids[i],before)
        seq.update(hook_sha256=C.donor_sequence_sha256(ids,used),draws=sum(map(len,used)))
        seq["equal"] = seq["hook_sha256"] == seq["item12_sha256"]
        if not seq["equal"]:
            raise C.Stop("donor_sequence_mismatch","projection")
        point,tables = accumulator.finish()
        boot_ids,reps = K.bootstrap(accumulator.rows,index)
        need(boot_ids==sorted(ids,key=C.utf8_key),"bootstrap order")
        suppressed = {}
        nd = int(accumulator.companions["min6"]["delete"].full.best_n)
        point = PS.publish_point(point,sup,nd,suppressed)
        companion,cs = PS.publish_companion(accumulator,tables,suppressed)
        intervals,replicates = PS.publish_intervals(K,reps,sup,suppressed)
        doc.update(point=point,companion=companion,intervals=intervals,replicates=replicates,
                   support=dict(sup.n,deletion=nd,companion=cs),suppressed=suppressed,
                   order_sha256=C.ids_digest(ids),bootstrap_order_sha256=C.ids_digest(boot_ids),
                   status="complete",failure=None)
    except Exception as exc:
        doc["failure"] = dict(stage=stage,category=PS.category_of(exc))
    return writers._clean(doc)


def load_projection(name, p, ids):
    try:
        x = p["projection"]
        if x["status"]!="complete":
            return None,x["failure"]["category"]
        seq=x["donor_sequence"]
        if not (seq["equal"] is True and seq["item12_sha256"]==seq["hook_sha256"]==p["donor_sha"]):
            return None,"donor_sequence_mismatch"
        if not (x["site_index"]==SITE[name] and x["analysis"]=="projection_sign_S%d"%SITE[name]
                and x["seed"]==p["seed"] and x["bindings"]==bindings()
                and x["order_sha256"]==C.ids_digest(ids)
                and x["bootstrap_order_sha256"]==C.ids_digest(sorted(ids,key=C.utf8_key))):
            return None,"projection_identity"
        return x,None
    except Exception as exc:
        return None,PS.category_of(exc)


def site(name,products,ids,passers):
    index = SITE[name]
    try:
        loaded = {p["seed"]:load_projection(name,p,ids) for p in products}
        words = PJ.wording()
        result = PJ.build(PS.load_core(),words,ids,passers,loaded)
        result.update(analysis="projection_sign_S%d"%index,site_index=index,bindings=bindings())
        details = result["site"]
        clause = details["sentence_B_clause"]
        if clause:
            line = ("On the WOMD evaluation set, the %s architecture gave mean loss-side sign agreement "
                    "that %s (L = %s)."%(name,clause,details["mean"]["primary"]["L"]))
            details["reading_text"] = " ".join(filter(None,[line,details["qualifier_text"],details["label"]]))
        return writers._clean(result)
    except Exception as exc:
        return dict(analysis="projection_sign_S%d"%index,site_index=index,status="failed",
                    failure=dict(stage="reading",category=PS.category_of(exc)))



class Windows:
    """Materialise the CL168 tuples of only the queried scene from approved scalar products."""
    def __init__(self, scenes):
        self.scenes = {row["id"]:row for row in scenes}

    def __getitem__(self,key):
        x = self.scenes[key]
        slots, outside, ade = x["slots"],x["outside"],x["action_ade"]
        n,L = len(slots)-1,len(outside)
        need(0<=n<=WIDTH and (not L or n==WIDTH) and len(x["actions"])==len(ade)==1+2*n+n*L,
             "K31 dimensions")
        need(len(set(map(str,list(slots)+list(outside))))==len(slots)+L,"physical roster")
        need(np.isfinite(ade).all(),"action ADE")
        expected = [("S0",-1,-1)] + [("D",i,-1) for i in range(1,n+1)]
        expected.extend(("R",i,j) for i in range(1,n+1) for j in range(L))
        expected.extend(("O",i,-1) for i in range(1,n+1))
        need(all(tuple(a)==b for a,b in zip(x["actions"],expected)),"K31 action identity")
        return [(k,str_idx,str(slots[str_idx]) if k else "",str(outside[j]) if k==2 else "",
                 j,ade[z],ade[0]-ade[z])
                for z,(op,str_idx,j) in enumerate(expected[:1+n+n*L])
                for k in (("S0","D","R").index(op),)]


def ledger(p):
    actions = Windows(p["scenes"])
    windows = {}
    for row in p["scenes"]:
        sid = row["id"]
        data = actions[sid]
        win,_ = step1a.original_winner(data)
        expected = None if win is None else [win[1],win[4]]
        need(row["winner"]==expected and row["abstain"] is (win is None),"saved original winner")
        h = 0. if win is None else win[-1]
        n = len(row["slots"])-1
        windows[sid] = dict(L_w=len(row["outside"]),n_occ=n,J_S0_mm=data[0][-2],H_w_mm=h,
                            H_top1=h,max_G_del_mm=max((a[-1] for a in data[1:n+1]),default=0.),
                            best_swap=-1 if win is None else data.index(win))
    t = p["summary"]
    return dict(label=str(p["seed"]),actions=actions,windows=windows,
                t1={"H (oracle headroom)":t["H"]["mean"],
                    "H^del (policy-legal deletion oracle)":t["Hdel"]["mean"]})


def k31_tables(store,k,window):
    row = store[k]
    n,L = window["n_occ"],window["L_w"]
    ade = np.asarray(row["action_ade"][:1+n+n*L],float)
    d = ade[0]-ade[1:]
    return {"top1":d[n:].reshape(n,L)},{"top1":d[:n]}


A172 = SimpleNamespace(full_fit=additive.full_fit,b7_window=additive.b7_window,
                       spearman=additive.spearman,window_tables=k31_tables)


def summary(res):
    tables = []
    for entry in res["tables"]:
        row = entry.copy()
        row["item"] = row["item"].replace("14*L_w","31*L_w").replace("14 slots","31 slots")
        if row["n_scenes"]<=C.SUPPRESS_AT:
            row = {k:row[k] for k in ("table","direction","item","stat","n_scenes","n_na_scenes")}
            row.update(suppressed_small_cell=True)
        tables.append(row)
    return dict(tables=tables,checks=res["checks"],recon=res["recon"])


def pair(a,b,led,products,ids,M,m_mm):
    r = WR.cl168_run(led[a],led[b],m_mm,ids,M[:C.PREFIX_ROWS])
    v = r["values"]
    t3 = {"23":v["T3|st|mean"],"32":v["T3|ts|mean"],
          "22":led[a]["t1"]["H (oracle headroom)"],"33":led[b]["t1"]["H (oracle headroom)"]}
    r176 = WR.cl176_run(A172,a,b,(ids,products[a]["scenes"]),(ids,products[b]["scenes"]),
                        led[a]["windows"],led[b]["windows"],ids,t3,v["T4|same"],
                        M[:C.PREFIX_ROWS],both_target=v["T4|both_abstain"])
    out = dict(cl168=summary(r),cl176=summary(r176),item11=item11.item11(r["rows"]))
    q = {}
    for src,dst,d,t in ((a,b,"st","t"),(b,a,"ts","s")):
        num = np.array([row["g_"+d] for row in r["rows"]])
        den = np.array([row["H_"+t] for row in r["rows"]])
        rd,(sn,cn,sd,cd) = draws.ratio_of_means_draws(draws.Draws(M),num,den,len(M))
        prefix = step1a.compare_prefix(r["series"][d],rd,sn,cn)
        point = WR.ratio(WR.smean(num),WR.smean(den))
        q[(src,dst)] = (dict(point=point,A98=draws.strict_band(rd,"A98")[0],prefix_check=prefix),rd)
    return out,q


def joint(name,products,matrix=None):
    """Only the registered three-seed branch. Input completion and file hashes checked by host."""
    need(name in SITE and tuple(p["seed"] for p in products)==tuple(C.SEEDS),"three seeds in order")
    ids = [row["id"] for row in products[0]["scenes"]]
    need(len(ids)>C.SUPPRESS_AT and len(set(ids))==len(ids),"distinct support")
    M = draws.build_matrix(len(ids)) if matrix is None else matrix
    need(M.shape==(C.TOTAL_ROWS,len(ids)),"shared matrix shape")
    sha = draws.matrix_digest(M)
    for p in products:
        need(p["model"]==name and [row["id"] for row in p["scenes"]]==ids
             and p["ordered_ids_sha256"]==C.ids_digest(ids) and p["bootstrap"]["sha"]==sha,"joint roster")
        for a,b in zip(products[0]["scenes"],p["scenes"]):
            need((a["slots"],a["outside"],a["fold"])==(b["slots"],b["outside"],b["fold"]),
                 "physical identity")
    ps = {p["seed"]:p for p in products}
    passing = [s for s in C.SEEDS if ps[s]["gate"]["pass"] is True]
    label = "two of three registered seeds pass" if len(passing)==2 else None
    ref = C.REFERENCE_SEED if C.REFERENCE_SEED in passing or not passing else min(passing)
    m_mm = .01*ps[ref]["summary"]["E"]["mean"]
    led = {s:ledger(ps[s]) for s in passing} if len(passing)>=2 else {}
    pairs,missing,q = {},[],{}
    for a,b in C.PAIRS:
        key = "%d-%d"%(a,b)
        if a not in led or b not in led:
            missing.append(key)
            continue
        result,ratios = pair(a,b,led,ps,ids,M,m_mm)
        result.update(source=a,target=b,label=label)
        pairs[key]=result
        q.update(ratios)
    ordinary = {}
    for b in C.SEEDS:
        incoming = [(a,q[(a,b)]) for a in C.SEEDS if (a,b) in q]
        terms = {"Q_%d"%a:stats for a,(stats,_) in incoming}
        if len(incoming)==2:
            (_, (u,x)),(_, (v,y)) = incoming
            t = None if u["point"] is None or v["point"] is None else (u["point"]+v["point"])/2
            terms["T"] = dict(point=t,A98=draws.strict_band((x+y)/2,"A98")[0])
        else:
            terms["T"] = dict(point=None,A98=None,reason="two passing incoming sources required")
        terms.update(archive_only=b not in passing,label=label)
        ordinary[str(b)]=terms
    return writers._clean(dict(pairs=pairs,missing_pairs=missing,ordinary=ordinary,reference_seed=ref,
                               m_mm=m_mm,passing=passing,label=label,projection=site(name,products,ids,passing)))
