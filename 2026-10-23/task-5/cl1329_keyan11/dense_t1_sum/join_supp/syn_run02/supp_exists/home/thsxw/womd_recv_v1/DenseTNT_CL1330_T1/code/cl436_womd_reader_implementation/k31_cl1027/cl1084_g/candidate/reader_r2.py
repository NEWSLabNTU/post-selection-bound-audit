"""CL1084 PC candidate. Synthetic outcome path only. No real provider or persistent access marker."""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import json
import math
import os
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT.parents[1] / "s12/records/cl885_candidate_and_A/candidate/dev35"

sys.path[:0] = [str(DEV),str(DEV/"frozen"),str(DEV/"cl298")]
from types import SimpleNamespace
from womdr import draws, common, items18
import ledger
import statistics_core
import cl253_core

@dataclass(frozen=True)
class Model:
    slots: int
    adapter: str
    modes: int
    site: str
    features: tuple
    order: bool
    seeds: tuple = common.SEEDS

MODELS = {"DenseTNT": Model(31,"sqlite",6,"S6",("geometry","log"),True),
          "NDPNet": Model(31,"sqlite",6,"S5",("geometry","sigmoid"),True)}

def require(valid, reason):
    if not valid:
        raise ValueError(reason)


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode("utf8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def menu(slots, outside, model):
    n = len(slots) - 1
    require(0 <= n <= model.slots and (not outside or n == model.slots), "occupancy")
    ids = slots + outside
    require(len(set(ids)) == len(ids) and None not in ids, "duplicate actor")
    yield "S0", -1, -1
    for i in range(1, n + 1):
        yield "D", i, -1
    for i in range(1, n + 1):
        for j in range(len(outside)):
            yield "R", i, j
    if model.order:
        for i in range(1, n + 1):
            yield "O", i, -1



def features(meta, paths, scores, view):
    k = int(scores.argmax())
    geom = np.r_[paths[k, [9, 19, 29]].ravel(), paths[:, 29].std(axis=0)]
    if view != "geometry":
        weights = scores.copy()
        if view == "log":
            weights = np.exp(weights - weights.max())
        require(weights.min() >= 0 and weights.sum() > 0, "bad weights")
        if view == "prob":
            require(abs(weights.sum() - 1) <= 1e-6, "probability sum")
        else:
            weights /= weights.sum()
        geom = np.r_[weights, weights[k] - np.sort(weights)[-2], geom]
    length = len(meta["outside"])
    require(len(meta["context"]) == 18, "context width")
    return np.r_[meta["context"], (len(meta["slots"])-1 + length)/100, length/100, meta["speed"], geom]


@dataclass(frozen=True)
class Inputs:
    roster: list
    predictions: object
    train: object
    checkpoint: str


def finite(value, shape):
    a = np.array(value, dtype=float, copy=True)
    require(a.shape == shape and np.isfinite(a).all(), "nonfinite or shape")
    return a


def prepare_scene(meta, rows, model):
    expected = list(menu(meta["slots"], meta["outside"], model))
    angle = meta["heading"] if model.adapter == "sqlite" else 0.
    c, s = math.cos(angle), math.sin(angle)
    rot = np.array([[c, -s], [s, c]])
    origin = meta["origin"] if model.adapter == "sqlite" else np.zeros(2)
    checked = []
    for pos, (key, xy, scores, top) in enumerate(rows):
        require(pos < len(expected) and key == expected[pos], "menu identity")
        xy = finite(xy, (model.modes, 30, 2))
        scores = finite(scores, (model.modes,))
        require(isinstance(top, (int, np.integer)) and not isinstance(top, bool)
                and top == int(scores.argmax()), "top1")
        if model.adapter == "wf":
            require(scores.min() >= 0 and abs(scores.sum()-1) <= 1e-6, "probability sum")
        if "sigmoid" in model.features:
            require(scores.min() >= 0 and scores.max() <= 1 and scores.sum() > 0, "sigmoid")
        if pos == 0:
            native = (xy - origin) @ rot
            X = {v: finite(features(meta, native, scores, v), (29 if v == "geometry" else 36,))
                 for v in model.features}
        checked.append((key, xy, scores, int(top)))
    require(len(checked) == len(expected), "incomplete menu")
    return checked, origin, rot, native, X



def score_prepared(meta, prepared, gt, model, ordinal):
    slots, outside = meta["slots"], meta["outside"]
    require(model.slots==31 and len(prepared[0])==meta["actions"]==1+2*(len(slots)-1)+31*len(outside),"K31 scored")
    rows, origin, rot, native, X = prepared
    winning = rows[0][-1]
    require(gt.shape == (30, 2) and np.isfinite(gt).all(), "label shape")
    ade, order, paths, kind = [], [], [], []
    # CL1329 timing tree E: one stacked array for the row distances; same operations per element.
    J28 = M28 = None
    # T1 only. A dtype conversion with copy=True can preserve Fortran order.
    # Noncanonical inputs keep the original row-wise reductions below.
    if (type(gt) is np.ndarray and gt.dtype == np.float64 and len(rows) > 0 and
            gt.flags.c_contiguous and gt.flags.aligned and gt.strides == (16, 8) and
            all(type(x[1]) is np.ndarray and x[1].dtype == np.float64 and x[1].shape == (6, 30, 2)
                and x[1].flags.c_contiguous and x[1].flags.aligned and x[1].strides == (480, 16, 8)
                and type(x[3]) is int and 0 <= x[3] < 6 for x in rows)):
        XY28 = np.stack([x[1] for x in rows])
        TOP28 = XY28[np.arange(len(rows)), [x[3] for x in rows]]
        J28 = (1000 * np.linalg.norm(TOP28 - gt, axis=2).mean(axis=1)).tolist()
        M28 = (1000 * np.linalg.norm(XY28 - gt, axis=3).mean(axis=2)).tolist()
        del XY28, TOP28
    for pos28, (key, xy, scores, top) in enumerate(rows):
        J = J28[pos28] if J28 is not None else float(1000 * np.linalg.norm(xy[top] - gt, axis=1).mean())
        if key[0] == "O":
            order.append(J)
            continue
        paths.append((xy[top] - origin) @ rot)
        kind.append(("S0", "D", "R").index(key[0]))
        ade.append(J)
    n, L = len(slots)-1, len(outside)
    D = (ade[0] - np.asarray(ade[n+1:])).reshape(model.slots, L)
    deletion = ade[0] - np.asarray(ade[1:n+1])
    best = max(0., float(D.max())) if L else 0.
    winner = None
    if best > 0:
        i, j = min(np.argwhere(D == best), key=lambda ij: (ij[0], str(outside[ij[1]]).encode()))
        winner = [int(i)+1, int(j)]
    cv = float(1000*np.linalg.norm(meta["cv"] - gt, axis=1).mean()) if meta["cv"] is not None else None
    base = dict(E=ade[0], H=best, Hdel=max(0., float(deletion.max())) if L else 0.,
                model_minus_CV=None if cv is None else ade[0]-cv, W=max(0., -float(D.min())) if L else 0.)
    base["Hcomb"] = max(best, base["Hdel"])
    base.update(statistics_core.additive(D, ordinal)[0])
    base.update(statistics_core.candidate_alignment(D, deletion, ordinal))
    public = dict(id=meta["id"], index=meta["index_number"], fold=common.fold_of(meta["id"]),
                  slots=slots, outside=outside, ade=ade, order_ade=order,
                  winner=winner, U32=base.get("alignment_abstain_U32"))
    action = dict(Y=np.array(paths), kind=np.array(kind), M6=native, k0=winning, row_offset=0)
    public.update(lexical=meta["lexical"],actions=[list(x[0]) for x in rows],top1=[x[3] for x in rows],
                  mode_ade=M28 if M28 is not None else [(1000*np.linalg.norm(x[1]-gt,axis=2).mean(axis=1)).tolist() for x in rows],
                  abstain=winner is None)
    public["minADE6"] = [min(v) for v in public["mode_ade"]]
    public["action_ade"]=ade+order
    del public["ade"],public["order_ade"]
    public["alignment"]={k:v for k,v in base.items() if k.startswith("alignment_")}
    base["H_nat"]=ade[0]-public["minADE6"][0]
    return public, base, action, X, (gt-origin) @ rot



def dependencies():
    # Only Python 3.9 needs postponed annotation evaluation for the unchanged module.
    if sys.version_info < (3,10) and "analysis_core" not in sys.modules:
        import __future__, importlib.util
        path = DEV/"cl298/analysis_core.py"
        spec = importlib.util.spec_from_file_location("analysis_core",path)
        m = importlib.util.module_from_spec(spec)
        sys.modules["analysis_core"] = m
        exec(compile(path.read_bytes(),str(path),"exec",flags=__future__.annotations.compiler_flag),m.__dict__)
    global cl243_core, cl259_core, cl298_core, CorrectionTable, C
    import cl243_core, cl259_core, cl298_core, cl240_core as C
    from analysis_core import CorrectionTable


class Grid:
    SEL_TOL_MM = 1e-6
    @staticmethod
    def grid_thresholds(s):
        # Contract D5. Preserve duplicate thresholds and grid position.
        rates=(.01,.02,.05,.10,.15,.25,.35,.50,.75)
        middle=np.quantile(s,[1-x for x in rates]).tolist() if len(s) else [math.inf]*9
        return enumerate([math.inf]+middle+[-math.inf,0.])


def scenario_agg(dev,values,keep=None):
    x=np.asarray(values,float)
    require(x.shape==(dev.n,), "scenario count")
    return {"mean":float((x if keep is None else x[keep]).mean())}


def fit(rows, actions, targets, speeds, design, train):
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
        lambda fold: folds != fold, strict_tables=True, workers=1, log=lambda _: None,
        external=CorrectionTable(*train) if train is not None else None, n6_1se_units=cl298_core.scenario_units)
    return result


def preflight(name, batch, selected):
    """PC only. Resolve every prediction before the first access. Retain the selected snapshot."""
    from copy import deepcopy
    dependencies()
    model = MODELS[name]
    require(model.slots==31,"K31 preflight")
    require(set(batch) == set(model.seeds) and model.features, "seed set or undefined views")
    h = hashlib.sha256(encode([name, model.seeds]))
    roster_key = None
    for seed in model.seeds:
        raw = batch[seed]
        require(isinstance(raw.checkpoint, str) and raw.checkpoint and callable(raw.predictions), "binding")
        ordered = sorted(deepcopy(raw.roster), key=lambda m: m["index_number"])
        require(len({r["id"] for r in ordered}) == len({r["index_number"] for r in ordered})
                == len(ordered) > common.SUPPRESS_AT, "roster")
        key = []
        scenes = []
        speeds = []
        h.update(encode([seed, raw.checkpoint, raw.train is not None]))
        for m in ordered:
            wid, index = m["id"], m["index_number"]
            require(isinstance(wid, str) and wid and type(index) is int and 0 <= index < 2**63
                    and m["checkpoint"] == raw.checkpoint, "binding")
            fold = common.fold_of(wid)
            require(m.get("fold", fold) == fold and 0 <= fold < 5, "fold")
            require(all(isinstance(x, (str, int)) and str(x) for x in m["slots"]+m["outside"]), "actor")
            m["speed"] = float(finite(m["speed"], ()))
            require(m["speed"] >= 0, "speed")
            m["context"] = finite(m["context"], (18,))
            if model.adapter == "sqlite":
                m["heading"] = float(finite(m["heading"], ()))
                m["origin"] = finite(m["origin"], (2,))
            if m["cv"] is not None:
                m["cv"] = finite(m["cv"], (30, 2))
            key.append([wid, index, fold, m["slots"], m["outside"], m["lexical"]])
            speeds.append(m["speed"])
            h.update(encode([key[-1], m["speed"], m["context"].tolist(), m.get("heading"),
                             np.asarray(m.get("origin")).tolist(), np.asarray(m["cv"]).tolist()]))
            pack = prepare_scene(m, raw.predictions(deepcopy(m)), model)
            for action, xy, scores, top in pack[0]:
                h.update(encode([action, top]))
                h.update(xy.tobytes())
                h.update(scores.tobytes())
            if seed == selected:
                scenes.append((m, pack))
        require({row[2] for row in key} == set(range(5)), "fold coverage")
        require(roster_key is None or key == roster_key, "cross-seed roster")
        roster_key = key

        train = training(raw.train,name,seed,raw.checkpoint)
        if train is not None:
            CorrectionTable(*train)(np.asarray(speeds))
            for field in train: h.update(field.tobytes())
        if seed == selected: snapshot = scenes,train
    return snapshot,h.hexdigest()


def training(table,name,seed,ck):
    # D6: invalid / zero placeholder is unavailable, not a model fit.
    if table is None: return None
    try:
        if (table["model"],table["seed"],table["checkpoint"])!=(name,seed,ck): return None
        counts=np.asarray(table["support"])
        if counts.shape!=(10,) or counts.dtype.kind not in "iu" or np.min(counts)<5: return None
        cuts=finite(table["cuts"],(9,))
        values=finite(table["values"],(10,30,2))
        if cuts[0]<.5 or np.any(np.diff(cuts)<0) or not np.any(values): return None
        return cuts,values
    except (ValueError,KeyError,TypeError):
        return None


def ratios(scenes,actions,targets,speeds,seed,M,bases):
    # Item 12a. Orient donor residuals in each SDC frame. Shared draws for both menus.
    ids=[s["id"] for s in scenes]
    n=len(ids)
    E=np.stack([a["Y"][0]-t for a,t in zip(actions,targets)])
    j0=np.array([b["E"] for b in bases])
    pools=C.donor_pools([C.speed_tier(v) for v in speeds],list(range(n)),j0,ids)
    numer={m+"_"+p:np.full(n,np.nan) for m in ("swap","native") for p in ("donor","sign","rot")}
    den={"swap":np.array([b["H"] for b in bases]),"native":np.array([b["H_nat"] for b in bases])}
    drawn=[]
    for i,(row,a) in enumerate(zip(scenes,actions)):
        rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence(
            [20261118,12,common.SEED_INDEX[seed],row["lexical"]])))
        pool=np.asarray(pools[i],int)
        donors=pool[rng.integers(0,len(pool),size=20)] if len(pool) else np.array([],int)
        drawn.append(donors)
        row["donor_indices"]=donors.tolist()
        fields={"sign":-E[i],"rot":np.stack([C.rot(E[i],1),C.rot(E[i],3)])}
        if len(donors): fields["donor"]=C.scaled_donor_fields(E[donors],j0[i])
        for p,ep in fields.items():
            y=a["Y"]
            h=C.window_hw(C.gains(y,0,y[0]-ep),a["kind"],len(row["outside"]))[0]
            numer["swap_"+p][i]=float(np.mean(h))
            numer["native_"+p][i]=float(np.mean(cl253_core.hnat_placebo(a["M6"],a["k0"],ep)))
    D=draws.Draws(M)
    parts,report={},{}
    for key,num in numer.items():
        d=den[key.split("_")[0]]
        u=int(np.isfinite(num).sum())
        q=dict(support=[u,n],empty_pool=n-u if key.endswith("_donor") else 0)
        report[key]=q
        if min(u,n)<=common.SUPPRESS_AT:
            q["state"]="suppressed"
            continue
        sn=math.fsum(num[np.isfinite(num)].tolist())
        sd=math.fsum(d.tolist())
        rd,(sx,cx,sy,cy)=draws.ratio_of_means_draws(D,num,d,len(M))
        parts[key]=np.vstack(([sn,u,sd,n],np.column_stack((sx,cx,sy,cy))))
        band,bad=draws.strict_band(rd,"A95")
        q.update(point=(sn/u)/(sd/n) if sd else None,interval=band,undefined_draws=int(bad),
                 state="defined" if sd else "zero denominator")
    for key in ("H","Hcomb"):
        x=np.array([b[key] for b in bases])
        _,(sx,cx,sy,cy)=draws.ratio_of_means_draws(D,x,j0,common.PREFIX_ROWS)
        parts[key+"_over_E"]=np.vstack(([math.fsum(x),n,math.fsum(j0),n],np.column_stack((sx,cx,sy,cy))))
    return report,parts,common.donor_sequence_sha256(ids,drawn)


def evaluate(name,seed,batch,provider,enter,out):
    """PC-only exercise. enter is an in-memory testing sentinel, no access record."""
    require(seed in common.SEEDS and provider.synthetic is True and callable(provider.read),"synthetic only")
    require(not out.exists(),"new output directory")
    (ordered,train),binding=preflight(name,batch,seed)
    model=MODELS[name]
    enter()
    scenes, actions, bases, targets, speeds, designs, census = [], [], [], [], [], [], []
    for meta, prepared in ordered:
        wid = meta["id"]
        label_seed, label_id, valid, gt = provider.read(seed, wid)
        require((label_seed, label_id) == (seed, wid) and valid.shape == (30,) and valid.dtype == bool, "pairing")
        census.append([wid, bool(valid.all())])
        if not valid.all():
            continue
        public, base, act, X, target = score_prepared(meta, prepared, gt, model, len(scenes))
        scenes.append(public)
        bases.append(base)
        actions.append(act)
        targets.append(target)
        speeds.append(meta["speed"])
        designs.append(X)
    require(len(scenes) > common.SUPPRESS_AT, "small cohort")
    matrix = draws.build_matrix(len(scenes))
    stats = items18.cl197_bootstrap(bases, matrix[:common.PREFIX_ROWS])
    gate = items18.usability_gate(stats)
    report,parts,donors=ratios(scenes,actions,targets,speeds,seed,matrix,bases)
    for view in model.features:
        result=fit(scenes,actions,targets,speeds,np.stack([d[view] for d in designs]),train)
        key="F0-29" if view=="geometry" else "F0-36-weight6"
        for i,row in enumerate(scenes):
            c=float(result.baseline[i])
            n=float(result.totals["N6|F0"][i])
            s=float(result.totals["S|F0"][i])
            a=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c,
                   W3=None if train is None else float(result.external[i]))
            if view=="geometry":
                j=int(result.s_choice[i])
                swap_keys=[k for k in row["actions"] if k[0]=="R"]
                require(-1<=j<len(swap_keys) and (j>=0)==bool(result.acted["S|F0"][i]),"policy identity")
                a["S_action"]=swap_keys[j] if j>=0 else None
                a["S_abstain"]=j<0
                a["other_totals"]={k:float(v[i]) for k,v in result.totals.items()
                                   if k not in ("N6|F0","S|F0","baseline")}
            row[key]=a
    ids=[x["id"] for x in scenes]
    stats={k:v if v.get("n",len(ids))>4 else {"n":v["n"]} for k,v in stats.items()}
    if gate["n"]<=4: gate={"n":gate["n"],"pass":False}
    out.mkdir()
    path=out/"components.npz"
    np.savez_compressed(path,**parts)
    product=dict(model=name,seed=seed,scope="synthetic only",binding=binding,census=census,
                 gate=gate,scenes=scenes,summary=stats,placebos=report,donor_sha=donors,
                 W3_status="pending" if train is None else "available",
                 ordered_ids_sha256=common.ids_digest(ids),fold_sha=sha(encode([[s["id"],s["fold"]] for s in scenes])),
                 bootstrap=dict(seed=common.MATRIX_SEED,shape=matrix.shape,sha=draws.matrix_digest(matrix)),
                 components=dict(sha=ledger.digest(path),rows="point then draw index in order",
                                 columns=["numerator_sum","numerator_count","denominator_sum","denominator_count"]),
                 pwADE="unavailable",probability_F1="unavailable")
    with (out/"main.json").open("xb") as stream:stream.write(encode(product))

def connect(stack, name, files, native, cache, features_by_id, train_by_seed):
    """Bind the three SQL sources. No outcome inputs here."""
    rows=ledger.roster(native,cache)
    require(set(rows)==set(features_by_id) and set(files)==set(common.SEEDS),"coverage")
    batch={}
    for seed,(path,receipt,receipt_sha) in files.items():
        db,meta,total=ledger.open_db(path,receipt,receipt_sha,native,name.lower(),seed,True)
        stack.callback(db.close)
        require(total==sum(m["actions"] for m in rows.values()),"action count")
        windows=[]
        for wid,m in rows.items():
            data=features_by_id[wid]
            require(set(data)=={"context","cv","speed","fold"},"feature fields")
            windows.append(dict(**m,**data,checkpoint=meta["checkpoint_sha256"]))
        batch[seed]=Inputs(windows,lambda r,db=db,meta=meta:ledger.window(db,meta,r),
                           train_by_seed.get(seed),meta["checkpoint_sha256"])
    return batch
