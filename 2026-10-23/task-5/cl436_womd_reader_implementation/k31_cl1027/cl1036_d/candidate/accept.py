"""CL1036 planned positive and one-fault checks. Run with a new records subdirectory."""
import os
import sys
from pathlib import Path
for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"
os.environ["CUDA_VISIBLE_DEVICES"] = ""

import json
import subprocess
from unittest.mock import patch
import numpy as np
import reader as r
import fixture as f
import legacy_pc_r2 as legacy_pc
import __future__
import importlib.util
if sys.version_info < (3, 10):
    source = r.DEV / "cl298/analysis_core.py"
    spec = importlib.util.spec_from_file_location("analysis_core", source)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    exec(compile(source.read_bytes(), str(source), "exec",
                 flags=__future__.annotations.compiler_flag), module.__dict__)

SEEDS = r.common.SEEDS
name = "NDPNet"
root = r.ROOT / "records" / sys.argv[1]


def eq(label, actual, expected):
    print(label, "observed", actual, "expected", expected, flush=True)
    assert actual == expected, label


def rejects(label, fn, error, phrase=""):
    try:
        fn()
    except error as exc:
        assert phrase in str(exc), str(exc)
        eq(label, type(exc).__name__, error.__name__)
    else:
        raise AssertionError(label)


def run_child(task):
    subprocess.run([sys.executable, "-B", "-X", "utf8", __file__, root.name, str(task)], check=True)


def inventory(folder):
    return {p.relative_to(folder).as_posix():r.sha(p.read_bytes()) for p in sorted(folder.rglob("*")) if p.is_file()}


def baseline():
    run_child("baseline")
    run_child("compat")
    old, new = inventory(root/"baseline"), inventory(root/"compat")
    assert old and "seed/20261006/SEED_AGGREGATES.json" in old
    for file, digest in old.items():
        eq("R1 " + file, new.get(file), digest)
    eq("R1 all products", len(new), len(old))
    rejects("R1 one changed byte", lambda: r.require(r.sha((root/"compat/run/STATUS.json").read_bytes()+b"x")
            == old["run/STATUS.json"], "product"), ValueError)
    bad = r.Model(31, "dev35", 6, "S1", ("prob",), True)
    rejects("R1 14-slot input under K31", lambda: list(r.menu(list(range(15)), [72], bad)), ValueError, "occupancy")


def audit(event, args):
    if event == "open" and "noise" in str(args[0]).lower():
        raise PermissionError("noise access")


def single(seed):
    path = root / name / 'main'
    src = f.Source(path)
    sys.addaudithook(audit)
    rejects("R3 injected open", lambda: open(path/"noise.invalid"), PermissionError, "noise access")
    batch = original()
    windows = batch[seed].roster
    r.run_seed(root, name, seed, batch, src)
    eq("R3/R5 synthetic lookups with prior receipt", src.calls, len(windows))
    rejects("R5 duplicate", lambda: r.run_seed(root, name, seed, batch, src), FileExistsError)
    eq("R5 repeat added lookups", src.calls, len(windows))


def scan_product(obj):
    forbidden = {"truth", "gt", "xy", "frame_error", "trajectory", "residual", "validity_bits"}
    if isinstance(obj, dict):
        assert forbidden.isdisjoint(obj)
        for value in obj.values():
            scan_product(value)
    elif isinstance(obj, list):
        assert not (len(obj) == 30 and all(isinstance(x, (float, int)) for x in obj))
        for value in obj:
            scan_product(value)
    elif isinstance(obj, (float, int)):
        assert obj != f.MARK


def verify_scene(row, meta, seed):
    assert (row["id"], row["index"], row["fold"]) == (meta["id"], meta["index_number"], r.common.fold_of(meta["id"]))
    n, L = len(meta["slots"])-1, len(meta["outside"])
    j0 = 2000 + 125*(seed-20261006) + meta["number"]*15.625
    assert row["ade"][0] == j0
    assert row["slots"] == meta["slots"] and row["outside"] == meta["outside"]
    assert len(row["ade"]) == 1+n+31*L and row["order_ade"] == [j0]*n
    for i in range(1, n+1):
        assert row["ade"][i] == j0 + 1000*i/64
        for j in range(L):
            observed = j0 - row["ade"][1+n+(i-1)*L+j]
            assert observed == 1000*((i-16)/64-j/1024)
    assert row["winner"] == ([31, 0] if L else None)
    assert row["U32"] == (234.375 if L >= 32 else None)
    for view in ("geometry", "sigmoid"):
        gain = row[view]
        assert abs(gain["W4"] + gain["W2"] - gain["W1"]) < 1e-9
        if not L:
            assert gain["W4"] == gain["W2"] == 0


def check_products():
    path = root / name / 'main'
    expected = {f"{seed}.{suffix}" for seed in SEEDS for suffix in ("access", "complete", "json")}
    eq("R4 complete allowlist", sorted(inventory(path)), sorted(expected))
    for p in sorted(path.iterdir()):
        scan_product(json.loads(p.read_bytes()))
    rejects("R4 marker", lambda: scan_product(dict(extra=f.MARK)), AssertionError)
    rejects("R4 per-frame vector", lambda: scan_product(dict(extra=[1.]*30)), AssertionError)
    for seed in SEEDS:
        doc = json.loads((path/f"{seed}.json").read_bytes())
        rows = doc["scenes"]
        meta = f.roster(seed)[::-1][:35]
        eq("R6 scene support", len(rows), len(meta))
        eq("R6 CV gate", doc["gate"]["pass"], True)
        for row, item in zip(rows, meta):
            verify_scene(row, item, seed)
        eq("R2/R6 all replacement cells", sum(len(row["ade"])-len(row["slots"]) for row in rows),
           31*sum(len(m["outside"]) for m in meta))
        rejects("R6 shifted scene", lambda: verify_scene(rows[0], meta[1], seed), AssertionError)
        rejects("R6 swapped seed", lambda: verify_scene(rows[0], meta[0], SEEDS[(SEEDS.index(seed)+1)%3]), AssertionError)
        change = list(rows[0]["ade"])
        change[32] = 2*change[0] - change[32]
        rejects("R6 reversed sign", lambda: verify_scene(dict(rows[0], ade=change), meta[0], seed), AssertionError)
        flat = rows[0]["ade"]
        transpose = np.asarray(flat[32:]).reshape(31,32).T.ravel().tolist()
        rejects("R2 transpose", lambda: verify_scene(dict(rows[0], ade=flat[:32]+transpose), meta[0], seed), AssertionError)
    for model in ("Wayformer", "MTR", "DenseTNT"):
        m = f.roster(SEEDS[0])[-2]
        spec = r.MODELS[model]
        if model == "DenseTNT":
            inputs = list(f.sql_fixture(m, model, SEEDS[0]))
            gt = np.tile([f.MARK,0.], (30,1))
        else:
            inputs = list(f.npz_fixture(m, model, SEEDS[0]))
            gt = np.zeros((30,2))
        pub, _, _, features, _ = r.score_scene(m, inputs, gt, spec, 1)
        eq("R2 native "+model, pub["ade"][0], 2015.625 if model == "DenseTNT" else 0.)
        eq("R2 views "+model, [len(v) for v in features.values()], [29,36] if model == "DenseTNT" else
           ([36] if model == "Wayformer" else []))
        damaged = list(inputs)
        damaged[32] = (("R", 2, 0), *inputs[32][1:])
        rejects("R2 wrong physical slot", lambda: r.score_scene(m, damaged, gt, spec, 1), ValueError, "menu identity")
    eq("R6 planted contrast sign", r.contrasts(7,11,8), {"W4":4,"W2":-3,"W1":1})
    isolated()
    out = only_main()
    scan_product(out)
    eq("R7 three passers", out["passers"], list(SEEDS))
    for view, readings in out["views"].items():
        for key, value in readings.items():
            series = [[s[view][key] for s in json.loads((path/f"{seed}.json").read_bytes())["scenes"]] for seed in SEEDS]
            series = np.array(series).mean(0)
            index = np.random.default_rng(20261115).integers(0, len(series), size=(20000,len(series)))
            target = np.quantile(series[index].mean(axis=1), [.025,.975])
            eq("R7 "+view+" "+key+" point", value["point"], float(series.mean()))
            print("interval observed", value["band"], "expected", target)
            np.testing.assert_allclose(value["band"], target, atol=1e-9, rtol=0)


def original():
    return {k:r.Inputs(f.roster(k), lambda m, k=k: f.sql_fixture(m, name, k),
                  (np.arange(1.,10.), np.zeros((10,30,2))), f"synthetic-{k}") for k in SEEDS}


def before():
    from dataclasses import replace
    first, _, third = SEEDS
    for fault, reason in [("duplicate", "roster"), ("missing", "incomplete menu"),
                          ("table", "Invalid external"), ("top", "top1"), ("cv", "nonfinite"),
                          ("cross", "cross-seed roster")]:
        base = root/"pre"/fault
        src = f.Source(base/name/"main")
        batch = original()
        item = batch[third]
        if fault == "duplicate":
            batch[first].roster[1]["id"] = batch[first].roster[0]["id"]
        elif fault == "table":
            item.train[0][2] = -1
        elif fault == "cv":
            item.roster[0]["cv"][0, 0] = np.nan
        elif fault == "cross":
            item.roster[0]["index_number"] += 1
        else:
            def damaged(m):
                if m["number"] == 39 and fault == "missing":
                    return
                for key, xy, scores, top in item.predictions(m):
                    yield key, xy, scores, 0 if m["number"] == 39 and key[0] == "S0" else top
            batch[third] = replace(item, predictions=damaged)
        rejects("R9/R10 "+fault, lambda: r.run_seed(base, name, first, batch, src), ValueError, reason)
        eq("R9/R10 "+fault+" files/calls", (inventory(base),src.calls), ({},0))


class Stub:
    synthetic = True
    identity = f.Source.identity
    def __init__(self, base):
        self.base = base
        self.calls = []

    def touch(self, seed, purpose):
        rec = json.loads((self.base/name/purpose/f"{seed}.access").read_bytes())
        assert (rec["model"], rec["seed"], rec["purpose"]) == (name,seed,purpose)
        self.calls.append((seed,purpose))


def isolated():
    stub = Stub(root)
    def attempt(seed, purpose, model=name, missing=False):
        manifest = {k:dict(model=model, seed=k, purpose=purpose, ready=True,
                       digest=r.sha(r.encode([model,k,purpose,"synthetic"]))) for k in SEEDS}
        if missing:
            del manifest[SEEDS[2]]
        r.secondary(root, model, seed, purpose, stub, manifest)
    main = inventory(root/name/"main")
    rejects("R8 wrong model/no main", lambda: attempt(SEEDS[0],"noise","DenseTNT"), FileNotFoundError)
    rejects("R8 missing third stub", lambda: attempt(SEEDS[0],"noise",missing=True), ValueError, "secondary roster")
    for k in SEEDS:
        rejects("R8 early curve", lambda: attempt(k,"curve"), FileNotFoundError)
        for use in ("noise","curve"):
            prior = inventory(root/name)
            attempt(k,use)
            after = inventory(root/name)
            eq("R8 isolated "+str(k)+use, sorted(set(after)-set(prior)),
               sorted(f"{use}/{k}.{ext}" for ext in ("access","json","complete")))
            assert all(after[p] == digest for p,digest in prior.items())
            doc = r.completed(root,name,k,use)
            assert doc["scored"] is False
            scan_product(doc)
            rejects("R8 duplicate "+use, lambda: attempt(k,use), FileExistsError)
            assert after == inventory(root/name)
    eq("R8 touch order",stub.calls,[(k,u) for k in SEEDS for u in ("noise","curve")])
    eq("R8 main unchanged",inventory(root/name/"main")==main, True)
    eq("R8 separate receipts",len({r.completed(root,name,k,u)["receipt"] for k in SEEDS
                                     for u in ("main","noise","curve")}),9)


def only_main():
    opened = []
    real = Path.open
    def observe(path, mode="r", *args, **kw):
        if "r" in mode:
            opened.append(path.relative_to(root).as_posix())
        return real(path, mode, *args, **kw)
    with patch.object(Path, "open", observe):
        result = r.joint(root,name)
    eq("R8 joint input paths", sorted(opened),
       sorted(f"{name}/main/{k}.{s}" for k in SEEDS for s in ("access","json","complete")))
    return result


def signal_case(mode):
    base = root/mode
    def data(seed):
        rows = f.roster(seed)[::-1][:20]
        for m in rows:
            m.update(speed=2., outside=[100], context=np.zeros(18))
        train = np.zeros((10,30,2))
        if mode != "zero" or seed != SEEDS[0]:
            train[:,:,0] = .25
        return r.Inputs(rows, predictions, (np.arange(1.,10.), train), f"synthetic-{seed}")
    def predictions(m):
        odd = (m["number"]//5)%2
        scores = [.8,.05,.04,.03,.02,.01] if odd else [.4,.3,.2,.1,.05,.02]
        for key in r.menu(m["slots"],m["outside"],r.MODELS[name]):
            shift = (.25 if key[1]%2 else -.25) if key[0]=="R" else 0.
            yield key, np.tile([f.MARK+2+shift,0.],(6,30,1)), scores, 0
    batch = {k:data(k) for k in SEEDS}
    signs = {m["id"]:1-2*((m["number"]//5)%2) for m in batch[SEEDS[0]].roster}
    class Signal(f.Source):
        identity = "synthetic-balanced"
        def read(self, seed, wid):
            s,w,valid,gt = super().read(seed,wid)
            gt[:,0] += .5*signs[wid]
            return s,w,valid,gt
    actual = r.view_matrices
    def matrices(designs, views):
        x = actual(designs,views)
        eq("R11 distinct design counts", [len(np.unique(x[v],axis=0)) for v in views], [1,2])
        return dict(zip(views, reversed(list(x.values())))) if mode=="swap" else x
    def direction(values):
        assert values["sigmoid"]["W4"] > values["geometry"]["W4"] + 1e-9
    def table(values):
        assert all(abs(v["W3"]-250.) <= 1e-9 for v in values.values())
    for k in SEEDS if mode=="signal" else SEEDS[:1]:
        with patch.object(r,"view_matrices",matrices):
            r.run_seed(base,name,k,batch,Signal(base/name/"main"))
        doc = r.completed(base,name,k,"main")
        scan_product(doc)
        eq("R11 "+mode+" support/gate", (len(doc["scenes"]),doc["gate"]["pass"]), (20,True))
        values = {v:{w:float(np.mean([row[v][w] for row in doc["scenes"]]))
                     for w in ("W4","W2","W3")} for v in ("geometry","sigmoid")}
        print("R11",mode,k,"observed",values,"expected W4 sigmoid > geometry unless swap, W3 250 unless zero",flush=True)
        if mode=="swap":
            rejects("R11 swapped matrices",lambda: direction(values),AssertionError)
            assert values["geometry"]["W4"] > values["sigmoid"]["W4"] + 1e-9
        else:
            direction(values)
        if mode=="zero":
            rejects("R11 zero table",lambda: table(values),AssertionError)
            assert all(v["W3"]==0 for v in values.values())
        else:
            table(values)
            assert all(row[v]["W3"]==250. for row in doc["scenes"] for v in values)
    if mode=="signal":
        out = r.joint(base,name)
        scan_product(out)
        eq("R11 joint passers",out["passers"],list(SEEDS))
        points = {v:{k:d["point"] for k,d in readings.items()} for v,readings in out["views"].items()}
        print("R11 joint observed", points, "expected W4 sigmoid > geometry and W3 250")
        direction(points)
        table(points)
        for v,readings in out["views"].items():
            eq("R11 "+v+" W3 interval",list(readings["W3"]["band"]),[250.,250.])


def execute():
    root.mkdir()
    baseline()
    before()
    broken = root/"interrupted"
    src = f.Source(broken/name/"main", fail=True)
    def interrupted():
        r.run_seed(broken, name, SEEDS[0], original(), src)
    rejects("R5 after access", interrupted, RuntimeError, "planted interruption")
    rejects("R5 retry after failure", interrupted, FileExistsError)
    eq("R5 no second read", src.calls, 1)
    eq("R5 retained record", list(inventory(broken/name/"main")), [f"{SEEDS[0]}.access"])
    for seed in SEEDS[:2]:
        run_child(seed)
    rejects("R7 two complete", lambda: r.joint(root, name), FileNotFoundError, str(SEEDS[2]))
    run_child(SEEDS[2])
    check_products()
    for mode in ("signal","swap","zero"):
        run_child(mode)
    print("RESULT: PASS")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        execute()
    elif sys.argv[2] in ("baseline", "compat"):
        legacy_pc.run(root, sys.argv[2] == "compat")
    elif sys.argv[2] in ("signal","swap","zero"):
        signal_case(sys.argv[2])
    else:
        single(int(sys.argv[2]))
