"""CL488 step 1 only. Run in a fresh output directory on 241."""
import hashlib
import json
import os
from pathlib import Path
import platform
import struct
import sys
import unittest


def write(name, value):
    with open(name, "x", encoding="utf-8") as out:
        json.dump(value, out, allow_nan=False, indent=2, ensure_ascii=False)
        out.write("\n")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def bind():
    base = Path("/home/thsxw/cl474")
    local = Path(__file__).resolve().parent
    registration = (local / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md").read_bytes()
    manifest = {name: digest for digest,name in (line.split("  ",1) for line in
                (base/"SHA256SUMS_CL474.txt").read_text().splitlines())}
    import re
    bound = dict(re.findall(r"\| `([\w.]+)` \| `([a-f0-9]{64})` \|", registration.decode()))
    checks = {"registration": hashlib.sha256(registration).hexdigest()}
    assert checks["registration"] == "3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"
    for name in ("cl474_core.py","cl474_run.py","report.py","config.json","preflight.py"):
        digest = sha(base/"code"/name)
        assert digest == manifest["code/"+name] and (name not in bound or digest == bound[name]), name
        checks[name] = digest
    old240 = Path(json.loads((base/"code/config.json").read_text())["cl240"])
    assert sha(old240/"cl240_core.py") == bound["cl240_core.py"]
    checks["cl240_core.py"] = bound["cl240_core.py"]
    checks["deployed_config_dry.json"] = sha(old240/"config_dry.json")
    return checks


def guard():
    from cl131 import common, scoring
    counts = dict(H5Truth=0,check_split=0,h5_open=0)
    def blocked(key):
        def stop(*args, **kwargs):
            counts[key] += 1
            raise AssertionError("forbidden truth access: "+key)
        return stop
    # Guard class construction and both module bindings; also block the H5 reader
    # and Python file opens with an HDF5 extension throughout tests and both paths.
    scoring.H5Truth = blocked("H5Truth")
    common.check_split = scoring.check_split = blocked("check_split")
    sys.modules["h5py"] = None
    def audit(event,args):
        if event == "open" and isinstance(args[0],(str,bytes)) and os.fsdecode(args[0]).lower().endswith((".h5",".hdf5")):
            blocked("h5_open")()
    sys.addaudithook(audit)
    return counts


def calculate(cfg, seed):
    import cl474_run as old
    import cl485_core as K
    C, np = old.C, K.np
    index = old.L._ledger_rows(seed["ledger"])
    wids = sorted(index)[::cfg["dryrun"]["stride"]]
    wq = old.R.read_wq(seed["wq"])
    ys, bases, tops, j0, observed, digest = old.get_truth(cfg,seed,wids,index,True,{})
    anchor = old.anchor(old.DEPLOY/"dry_out"/("PER_WINDOW_s%d.csv"%seed["system"]),wids,observed,seed["no"],True)
    modes = K.ref.best_mode(C.ade_mm(bases,ys[:,None]),tops)
    ix = np.arange(len(wids))
    directions = {"top1":K.ref.unit(bases[ix,tops]-ys), "min6":K.ref.unit(bases[ix,modes]-ys)}
    pools = C.donor_pools([C.speed_tier(wq[w]["v0_mps"]) for w in wids],
                          [wq[w]["vehicle_day"] for w in wids],j0,wids)
    agg = K.Seed()
    draw_hash = hashlib.sha256()
    for k,w in enumerate(wids):
        pool = pools[k]
        draws = pool[C.stream(seed["no"],k).integers(0,len(pool),size=C.R_DONOR)] if len(pool) else np.array([],dtype=np.int64)
        draw_hash.update(draws.astype("<i8").tobytes())
        arrays,side = old.L.load_shard(seed["ledger"],index[w])
        assert side["window_id"] == w
        agg.add(w, arrays["traj"],arrays["probs"],ys[k],arrays["a_type"],int(wq[w]["L_w"]),
                {m:dirs[draws] for m,dirs in directions.items()})
    point,tables = agg.finish()
    boot = K.bootstrap(agg.rows,0)
    return dict(anchor=anchor,donor_sha256=draw_hash.hexdigest(),truth_sha256=digest,metrics=tables),point,boot


def compare(expected, actual):
    counts, differences = {}, []
    def visit(a,b,path):
        if type(a) != type(b):
            differences.append([path,"type",type(a).__name__,type(b).__name__])
        elif isinstance(a,dict):
            if set(a)!=set(b):
                differences.append([path,"keys",sorted(set(a)^set(b))])
            for k in sorted(set(a)&set(b)):
                visit(a[k],b[k],path+"."+k)
        elif isinstance(a,list):
            if len(a)!=len(b):
                differences.append([path,"length",len(a),len(b)])
            for i,(x,y) in enumerate(zip(a,b)):
                visit(x,y,path+"."+str(i))
        else:
            counts[type(a).__name__] = counts.get(type(a).__name__,0)+1
            equal = struct.pack(">d",a)==struct.pack(">d",b) if isinstance(a,float) else a==b
            if not equal:
                differences.append([path,a,b])
    visit(expected,actual,"$")
    return dict(leaves_by_type=counts,total=sum(counts.values()),differences=differences)


def packet(seeds):
    import report as old_report
    mean = old_report.average([s["metrics"] for s in seeds.values()])
    return dict(seeds=seeds,seed_mean=mean,primary_p=mean["min6"]["delete"]["sign"]["1"]["all"]["action"]["hit"])


def main():
    binding = bind()
    guard_counts = guard()
    try:
        import cl474_run as old
        import cl485_core as K
        import test_cl485_core as tests
        import report as old_report
        print("host",platform.node(),"python",sys.version,"numpy",K.np.__version__,flush=True)
        for module in (old,old_report,old.K,K.ref,old.C):
            assert sha(module.__file__) == binding[Path(module.__file__).name]
        write("bindings.json",binding)
        suite = unittest.defaultTestLoader.loadTestsFromModule(tests)
        tested = unittest.TextTestRunner(verbosity=2,failfast=True).run(suite)
        if not tested.wasSuccessful():
            raise SystemExit(2)
        cfg = old.config(True)
        print("synthetic passed",tested.testsRun,"dryrun",cfg["dryrun"],flush=True)
        refs = {}
        for s in cfg["seeds"]:
            print("reference dry",s["system"],flush=True)
            refs[str(s["system"])] = old.analyze(cfg,s,True,{})
        write("reference_dry.json",packet(refs))
        candidate,points,boots = {},{},[]
        for s in cfg["seeds"]:
            name = str(s["system"])
            print("candidate dry",name,flush=True)
            candidate[name],points[name],boot = calculate(cfg,s)
            boots.append(boot)
        write("candidate_dry.json",packet(candidate))
        check = compare(json.loads(Path("reference_dry.json").read_text()),json.loads(Path("candidate_dry.json").read_text()))
        write("comparison.json",check)
        print("comparison",check["total"],"leaves; differences",len(check["differences"]),flush=True)
        if check["differences"]:
            raise SystemExit(3)
        site = K.site_summary(list(points.values()),boots)
        for p,boot in zip(points.values(),boots):
            p["intervals"] = K.intervals(boot[1])
        write("new_dry.json",dict(data="synthetic dry targets only",stride=cfg["dryrun"]["stride"],
                                  seeds=points,site=site))
    finally:
        write("gate_calls.json",guard_counts)
        print("truth guards",guard_counts,flush=True)
        if any(guard_counts.values()):
            raise SystemExit(4)


if __name__ == "__main__":
    main()
