"""PC synthetic H-2 gate. No ledger, history or future files."""
import json
import sys
from pathlib import Path
import hashlib
import numpy as np
import policies as p
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"cl1084_g/candidate"))
import reader_r2 as reader
reader.dependencies()
seed = 20261006
seen = []


def expect(name, got, want):
    print(name, "observed", got, "expected", want, flush=True)
    if isinstance(want, float):
        assert abs(got - want) < 1e-8
    else:
        assert got == want
    seen.append(name)


def negative(name, fn, why):
    try:
        fn()
    except ValueError as e:
        expect(name, str(e), why)
    else:
        expect(name, "not rejected", why)


def data():
    scenes, actions, targets, speeds, design, history = [], [], [], [], [], []
    folds = [0] * 5
    j = -1
    while len(scenes) < 31:
        j += 1
        wid = "mock" + str(j)
        f = reader.common.fold_of(wid)
        if len(scenes) < 30 and folds[f] >= 6:
            continue
        sign = (-1) ** folds[f]
        folds[f] += 1
        l = 2 if len(scenes) < 30 else 0
        slots, outside = ["e"] + [str(k) for k in range(31)], ["z", "a"][:l]
        keys = list(reader.menu(slots, outside, reader.MODELS["DenseTNT"]))
        v = [1000.] + [900.]*31 + ([500.]*60+[250.,250.] if l else []) + [850.]*31
        s = dict(id=wid,index=j,slots=slots,outside=outside,actions=keys,action_ade=v,
                 fold=f, winner=[31,1] if l else None)
        scenes.append(s)
        y = np.zeros((len(v)-31, 30, 2))
        y[:,:,0] = (np.array(v[:-31])[:,None] / 1000. - 1.) * sign
        a = dict(Y=y,kind=np.array([0]+[1]*31+[2]*31*l),M6=np.zeros((6,30,2)),k0=0,row_offset=0)
        actions.append(a)
        targets.append(np.tile([-sign,0.], (30,1)))
        speeds.append(4.)
        design.append(np.r_[sign,np.zeros(28)])
        t, c = np.zeros((32,21,39)), np.zeros((l,21,39))
        t[:,:,0] = np.arange(32)[:,None]
        if l:
            c[:,:,0] = [[2.],[1.]]
        t[:,:,34], c[:,:,34] = 1., 1.
        history.append(dict(slot_ids=slots,cand_ids=outside,s0_obj_trajs=t,cand_obj_trajs=c,
                        s0_obj_trajs_mask=np.ones((32,21),bool),cand_obj_trajs_mask=np.ones((l,21),bool)))
    design = np.stack(design)
    fit = reader.fit(scenes, actions, targets, speeds, design, None)
    for i, s in enumerate(scenes):
        k = int(fit.s_choice[i])
        s["F0-29"] = dict(S_action=None if k < 0 else ["R", k//2+1, k%2],
                          C_eval=float(fit.baseline[i]), N6=float(fit.totals["N6|F0"][i]),
                          S=float(fit.totals["S|F0"][i]))
    return scenes, actions, targets, speeds, design, history, fit


def gate():
    for path in (Path(p.__file__), Path(__file__), p._LIB/"core.py", p._LIB/"features_v1.py", Path(reader.__file__)):
        print("sha256", path.name, hashlib.sha256(path.read_bytes()).hexdigest())
    ss, aa, tt, vv, xx, hh, r = data()
    o = p.smoke(ss, aa, tt, vv, xx, reader.fit, hh, seed=seed, geometry_result=r)
    json.dumps(o, allow_nan=False)
    a = o["first"]
    expect("D1 S0", a["S0"]["mean_mm"], 0.)
    expect("D1 uniform", a["R_swap"]["mean_mm"], 30*(60*500+2*750)/62/31)
    expect("D2 Hcv", a["H_cv_zero"]["mean_mm"], 30*750/31)
    x, xd, score, ix, b = p.features(ss[0], hh[0])
    expect("D2 pair", [score,ix,b],[30.,61,61])
    expect("D2 no-score", p.features(ss[0], dict(hh[0],cand_obj_trajs_mask=np.tile([True]*19+[False,True],(2,1))))[2], None)
    expect("D3 rank", x[0,1], 32/33)
    expect("D3 shapes", [x.shape,xd.shape],[(62,111),(31,43)])
    expect("D4 registered source budgets", [p.core.Config().budgets,p.core.Config().batch],[(1000,3000,10000),8192])
    expect("D4 PC short path", o["training"]["budgets"],[1,2,3])
    for name in ("G_direct","P_del","G_rank"):
        expect("D4 "+name,[a[name]["fits"],a[name]["outer_folds"]],[25,5])
    expect("D5 grid",len(p.core.grid_thresholds([2.,2.])),12)
    expect("D5 empty",all(np.isposinf(q[1]) for q in p.core.grid_thresholds([])),True)
    expect("D5 strict",int(p.core.apply_threshold(type("D",(),{"n":1}),"del",np.array([1.]),
                np.array([7]),1.,np.array([0])).g.sum()),0)
    expect("K1 N6",o["K1"]["arms"]["N6|F0"]["mean_mm"],float(np.mean(r.totals["N6|F0"])))
    expect("K1 S",o["K1"]["arms"]["S|F0"]["mean_mm"],float(np.mean(r.totals["S|F0"])))
    expect("K2 boundary",o["K2"]["boundary"]["mean_mm"],750.)
    expect("K2 order",o["K2"]["order_mean"]["mean_mm"],150.)
    expect("K7 hindsight",o["K7"]["hindsight"]["selected"],30)
    expect("K7 hindsight paired",o["K7"]["hindsight"]["all_mm"]["JO-JR"],600*30/31)
    expect("K7 S",o["K7"]["S"]["selected"],int((r.s_choice>=0).sum()))
    expect("K7 S nonempty",o["K7"]["S"]["selected"]>4,True)
    expect("K7 S raw",o["K7"]["S"]["all_mm"]["J0-JR"],sum(1000-s["action_ade"][32+j]
                        for s,j in zip(ss,r.s_choice) if j>=0)/31)
    expect("H X mean",abs(p.x_summary(ss,aa)[0,0]),(60*.5+2*.75)/62)
    expect("H X sd",p.x_summary(ss,aa)[0,60],np.sqrt(60*2)*.25/62)
    expect("H shared cost",o["hypothetical_only"]["Next-B"]["queries"]["S_X"],30*62)
    expect("Suppression",p.report(np.arange(4)),{"n":4,"mean_mm":None})
    negative("D1 mutation",lambda:p.action_map(dict(ss[0], actions=ss[0]["actions"][:-1])), "physical order")
    negative("D2 mutation",lambda:p.features(ss[0],dict(hh[0],s0_obj_trajs_mask=np.zeros((32,21),bool))),"history")
    negative("D3 mutation",lambda:p.features(ss[0],dict(hh[0],cand_ids=["a","z"])),"history identity")
    negative("D4-5 mutation",lambda:p.tables([dict(ss[0],fold=(ss[0]["fold"]+1)%5)]+ss[1:],hh,seed),"fold identity")
    negative("K1 mutation",lambda:p.second([dict(ss[0],**{"F0-29":dict(ss[0]["F0-29"],S=1e4)})]+ss[1:],r),"round-two totals")
    negative("K2 mutation",lambda:p.paired([dict(ss[0],actions=ss[0]["actions"][:-1]+[("O",0,-1)])]+ss[1:],[]),"physical order")
    negative("K7 mutation",lambda:p.paired([dict(ss[0],winner=[31,0])]+ss[1:],[]),"hindsight identity")
    bad=aa[0]["kind"].copy()
    bad[-1]=1
    negative("H mutation",lambda:p.x_summary(ss,[dict(aa[0],kind=bad)]+aa[1:]),"summary coverage")
    print("PASS",len(seen),"checks. CPU synthetic 31 scenarios, 30 eligible, single seed, short steps only.")


if __name__ == "__main__":
    gate()
