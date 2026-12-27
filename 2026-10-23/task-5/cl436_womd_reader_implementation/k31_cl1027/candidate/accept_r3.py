"""CL1027 planned positive and one-fault checks. Run with a new records subdirectory."""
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
    path = root / name
    src = f.Source(path)
    sys.addaudithook(audit)
    rejects("R3 injected open", lambda: open(path/"noise.invalid"), PermissionError, "noise access")
    windows = f.roster(seed)
    r.run_seed(path, name, seed, windows, src, lambda meta: f.sql_fixture(meta, name, seed),
               (np.arange(1., 10.), np.zeros((10, 30, 2))))
    eq("R3/R5 synthetic lookups with prior receipt", src.calls, len(windows))
    rejects("R5 duplicate", lambda: r.run_seed(path, name, seed, windows, src, None), FileExistsError)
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
    path = root / name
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
    out = r.joint(path, name)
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


def execute():
    root.mkdir()
    baseline()
    broken = root/"interrupted"
    src = f.Source(broken, fail=True)
    def interrupted():
        r.run_seed(broken, name, SEEDS[0], f.roster(SEEDS[0]), src, None)
    rejects("R5 after access", interrupted, RuntimeError, "planted interruption")
    rejects("R5 retry after failure", interrupted, FileExistsError)
    eq("R5 no second read", src.calls, 1)
    eq("R5 retained record", list(inventory(broken)), [f"{SEEDS[0]}.access"])
    for seed in SEEDS[:2]:
        run_child(seed)
    rejects("R7 two complete", lambda: r.joint(root/name, name), FileNotFoundError, str(SEEDS[2]))
    run_child(SEEDS[2])
    check_products()
    print("RESULT: PASS")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        execute()
    elif sys.argv[2] in ("baseline", "compat"):
        legacy_pc.run(root, sys.argv[2] == "compat")
    else:
        single(int(sys.argv[2]))
