"""CL490 single-pass step 2. No real seed can open before its registration receipt."""
from datetime import datetime, timezone, timedelta
import hashlib
import json
from pathlib import Path
import sys

import check_step1 as step1
import cl474_run as old
import cl485_core as K
import report as r474
import compare_a as A
import check_b as B

BASE = Path(__file__).resolve().parent
SEEDS = (20261006,20261007,20261008)
PURPOSE = "CL490 anchor step 2, frozen v0.10"
R474 = Path("/home/thsxw/cl474")
PREVIOUS = Path("/home/thsxw/cl488/delivery_v1/run_241")
np = K.np


def native(o):
    return json.loads(json.dumps(o,allow_nan=False))


def write(name, value):
    with Path(name).open("x",encoding="utf-8") as out:
        json.dump(value,out,indent=2,ensure_ascii=False,allow_nan=False)
        out.write("\n")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(path):
    return json.loads(Path(path).read_bytes())


def timestamp():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")


def bind():
    frozen = read(BASE/"freeze_check.json")
    hashes = {Path(k).name:v for k,v in frozen["seven_bound_files"].items()}
    for module in (K,K.ref,old.C):
        assert sha(module.__file__) == hashes[Path(module.__file__).name]
    past = read(PREVIOUS/"bindings.json")
    for module in (old,r474):
        assert sha(module.__file__) == past[Path(module.__file__).name]
    manifest = {n:h for h,n in (s.split("  ",1) for s in
                (PREVIOUS/"RUN_OUTPUT_SHA256.txt").read_text().splitlines())}
    for n in ("new_dry.json","reference_dry.json"):
        assert sha(PREVIOUS/n) == manifest[n]
    actual = sha(R474/"RESULTS_CL474.json")
    assert actual == frozen["reference_sha256"]
    return read(R474/"RESULTS_CL474.json")


def receipt(seed):
    print("REGISTER",seed,flush=True)
    line = sys.stdin.readline()
    token = json.loads(line)
    body = token["entry"].encode("utf-8")
    assert token["seed"] == seed and str(seed) in token["entry"] and PURPOSE in token["entry"]
    assert hashlib.sha256(body).hexdigest() == token["sha256"]
    write(f"preregister_{seed}.json",token)


class TruthCalls:
    def __init__(self):
        from cl131 import scoring
        self.counts = dict(H5Truth=0,check_split=0)
        self.permit = False
        init, gate = scoring.H5Truth.__init__, scoring.check_split
        def tracked_init(instance,*args,**kwargs):
            if not self.permit or self.counts["H5Truth"] != 0 or args[0] != "dev":
                raise RuntimeError("unregistered or repeated truth open")
            self.counts["H5Truth"] += 1
            return init(instance,*args,**kwargs)
        def tracked_gate(*args,**kwargs):
            self.counts["check_split"] += 1
            return gate(*args,**kwargs)
        scoring.H5Truth.__init__ = tracked_init
        scoring.check_split = tracked_gate


def seed_run(cfg,s,dry,tracker):
    seed = s["system"]
    index = old.L._ledger_rows(s["ledger"])
    wids = sorted(index)[::cfg["dryrun"]["stride"] if dry else 1]
    wq = old.R.read_wq(s["wq"])
    audit = {}
    if not dry:
        receipt(seed)
        tracker.counts = dict(H5Truth=0,check_split=0)
        tracker.permit = True
    try:
        ys, bases, tops, j0, obs, digest = old.get_truth(cfg,s,wids,index,dry,audit)
    finally:
        if not dry:
            tracker.permit=False
            write(f"gate_{seed}.json",dict(seed=seed,purpose=PURPOSE,reader="cl474_run.get_truth",
                                           calls=tracker.counts,end=timestamp()))
    if not dry:
        assert tracker.counts == dict(H5Truth=1,check_split=1)
    refdir = old.DEPLOY/"dry_out" if dry else old.DEPLOY.parent/"real/out"
    anchor = old.anchor(refdir/f"PER_WINDOW_s{seed}.csv",wids,obs,s["no"],dry)
    modes=K.ref.best_mode(old.C.ade_mm(bases,ys[:,None]),tops)
    ix=np.arange(len(wids))
    directions={"top1":K.ref.unit(bases[ix,tops]-ys),"min6":K.ref.unit(bases[ix,modes]-ys)}
    pools=old.C.donor_pools([old.C.speed_tier(wq[w]["v0_mps"]) for w in wids],
                            [wq[w]["vehicle_day"] for w in wids],j0,wids)
    agg=K.Seed()
    draw_hash=hashlib.sha256()
    for k,w in enumerate(wids):
        pool=pools[k]
        draws=pool[old.C.stream(s["no"],k).integers(0,len(pool),size=old.C.R_DONOR)] if len(pool) else np.array([],dtype=np.int64)
        draw_hash.update(draws.astype("<i8").tobytes())
        arrays,side=old.L.load_shard(s["ledger"],index[w])
        assert side["window_id"]==w
        agg.add(w,arrays["traj"],arrays["probs"],ys[k],arrays["a_type"],int(wq[w]["L_w"]),
                {m:dirs[draws] for m,dirs in directions.items()})
        if (k+1)%500==0:
            print("metrics",seed,k+1,flush=True)
    point,tables=agg.finish()
    boot=K.bootstrap(agg.rows,0)
    return native(dict(metrics=tables,donor_sha256=draw_hash.hexdigest(),truth_sha256=digest,anchor=anchor)),native(point),boot


def primary(p):
    tier="≥ 0.90" if p>=.9 else "0.75 ≤ p < 0.90" if p>=.75 else "p < 0.75"
    return dict(p=p,tier=tier)


def run(mode):
    real = bind()
    dry474, dry485 = (read(PREVIOUS/n) for n in ("reference_dry.json","new_dry.json"))
    dry = mode == "dry"
    if dry:
        counts = step1.guard()
        tracker = None
    else:
        assert mode == "real" and read(BASE/"dry/PASSED.json")["passed"]
        tracker = TruthCalls()
    try:
        if dry:
            a=A.pretest(real)
            write("pretest_A.json",a)
            assert a["passed"], "A stored-data controls"
            b=B.pretest(dry474,dry485)
            write("pretest_B.json",b)
            assert b["passed"], "B stored-data controls"
            from fractions import Fraction
            candidates={}
            for s,r in real["seeds"].items():
                v=r["metrics"]["min6"]["delete"]["sign"]["1"]["all"]
                n=v["actions"]
                h=round(n*v["action"]["hit"])
                b0=round(n*v["action"]["majority"])
                candidates[s]=[dict(P=p,L=str(Fraction(h-p,n-p)) if n!=p else None) for p in (b0,n-b0)]
            write("reference_candidates.json",candidates)
        cfg=old.config(dry)
        assert tuple(s["system"] for s in cfg["seeds"]) == SEEDS
        ref=dry474 if dry else real
        seeds,points,boots={},{},[]
        for s in cfg["seeds"]:
            key=str(s["system"])
            print("seed begin",mode,key,timestamp(),flush=True)
            actual,point,boot=seed_run(cfg,s,dry,tracker)
            a=step1.compare(A.seed_fields(ref["seeds"][key]),A.seed_fields(actual))
            write(f"A_{key}.json",a)
            assert not a["differences"], "A seed "+key
            b=B.run(ref["seeds"][key],point)
            write(f"B_{key}.json",b)
            assert b["passed"], "B seed "+key
            seeds[key],points[key]=actual,point
            boots.append(boot)
            write(f"seed_{key}.json",dict(cl474=actual,v010=point,intervals=K.intervals(boot[1])))
            print("seed passed A B",key,timestamp(),flush=True)
        mean=r474.average([v["metrics"] for v in seeds.values()])
        packet=dict(seeds=seeds,seed_mean=mean,primary=primary(mean["min6"]["delete"]["sign"]["1"]["all"]["action"]["hit"]))
        if dry:
            ref=dict(ref,primary=primary(ref["primary_p"]))
        full=A.check(ref,packet)
        write("A_full.json",full)
        assert not full["differences"], "A full"
        site=K.site_summary(list(points.values()),boots)
        for point,boot in zip(points.values(),boots):
            point["intervals"]=K.intervals(boot[1])
        if dry:
            other=step1.compare(dict(seeds=dry485["seeds"],site=dry485["site"]),native(dict(seeds=points,site=site)))
            write("dry_v010_comparison.json",other)
            assert not other["differences"], "dry v0.10 outputs"
            assert not any(counts.values())
        write("RESULTS_CL490.json",dict(mode=mode,**packet,v010=dict(seeds=points,site=site)))
        write("PASSED.json",dict(passed=True,mode=mode))
    finally:
        if dry:
            write("dry_gate_calls.json",counts)


if __name__ == "__main__":
    run(sys.argv[1])
