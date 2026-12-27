"""CL1017-33 candidate: read-only V/R on one already committed zero segment."""
import argparse
import json
import sqlite3
from collections import Counter
from pathlib import Path
import numpy as np

p = argparse.ArgumentParser()
for name in ("index", "windows", "segment", "original"):
    p.add_argument("--" + name, type=Path, required=True)
p.add_argument("--seed", type=int, required=True)
p.add_argument("--checkpoint-sha", required=True)
p.add_argument("--entry-sha", required=True)
a = p.parse_args()
regular = a.segment / "receipt.json"
receipt = json.loads(regular.read_text())
ids = a.windows.read_text().splitlines()
assert ids and len(ids) == len(set(ids)) == receipt["windows"]
assert (receipt["model"], receipt["seed"], receipt["predictor"], receipt["n0_sha256"]) == (
    "ndpnet", a.seed, "model", a.entry_sha)
wanted = {"N2_0", "N1_0", "N1b_0"}
assert set(receipt["arms"]) == wanted
index = {w["window_id"]: w for w in map(json.loads, a.index.read_text().splitlines())}
assert len(index) == 5858

def opened(path):
    con = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    con.execute("PRAGMA query_only=ON")
    meta = {k: json.loads(v) for k, v in con.execute("SELECT key,value FROM metadata")}
    for field, value in dict(model="ndpnet", seed=a.seed, checkpoint_sha256=a.checkpoint_sha).items():
        assert meta[field] == value, field
    return con, meta

old, meta = opened(a.original)
assert meta["xy_shape"] == [6,60,2]
db = {}
for name in wanted:
    db[name], m = opened(a.segment / (name + ".sqlite"))
    assert m["amplitude"] == 0 and m["n0_sha256"] == a.entry_sha
    assert m["product"] == name[:-2] and m["xy_shape"] == [6,30,2]
    assert m["action_table_sha256"] == meta["action_table_sha256"]
    assert m["action_code_sha256"] == meta["action_code_sha256"]
    assert db[name].execute("SELECT COUNT(*) FROM landed").fetchone()[0] == 0

def keys(n, l):
    return {"S0"} | {f"D:{i}" for i in range(1,n+1)} | {f"O:{i}" for i in range(1,n+1)} | {
        f"R:{i}:{j}" for i in range(1,n+1) for j in range(l)}

def zero_rows(con, window):
    return {key:(top, xy, sc) for key, top, xy, sc in con.execute(
        "SELECT key,top_index,xy30,scores FROM rows WHERE window_id=?", (window,))}

counts = Counter({name:0 for name in wanted})
max_xy, max_score = 0., 0.
for window in ids:
    w = index[window]
    n, l = len(w["roster"])-1, len(w["outside"])
    ref = {key:(top, np.frombuffer(xy,"<f8").reshape(6,60,2)[:,:30,:].copy(), score)
           for key, top, xy, score in old.execute(
               "SELECT action,top_index,xy60,scores FROM predictions WHERE window_id=?", (window,))}
    assert set(ref) == keys(n,l), window
    v = zero_rows(db["N2_0"],window)
    assert set(v) == set(ref), window
    for key, (top, xy, score) in v.items():
        e_top, e_xy, e_score = ref[key]
        assert (top,xy,score)==(e_top,e_xy.tobytes(),e_score),(window,key,"V")
    counts["N2_0"] += len(v)
    e_top,e_xy,e_score = ref["S0"]
    for name, expected in (("N1_0",{f"N1:{i}:{j}" for i in range(1,n+1) for j in range(l)}),
                           ("N1b_0",{f"N1b:{j}" for j in range(n*l)})):
        rows=zero_rows(db[name],window)
        assert set(rows)==expected,(window,name)
        for key,(top,xy,score) in rows.items():
            d=float(np.max(np.abs(np.frombuffer(xy,"<f8").reshape(6,30,2)-e_xy)))
            sd=float(np.max(np.abs(np.frombuffer(score,"<f8")-np.frombuffer(e_score,"<f8"))))
            assert top==e_top and np.isfinite(sd) and d<=1e-3,(window,key,"R")
            max_xy,max_score=max(max_xy,d),max(max_score,sd)
        counts[name]+=len(rows)
for name, c in counts.items():
    assert db[name].execute("SELECT COUNT(*) FROM rows").fetchone()[0] == c == receipt["arms"][name]["rows"]
print(json.dumps(dict(status="PASS", seed=a.seed, windows=len(ids), rows=counts,
                      r_max_abs_xy=max_xy, r_max_abs_score=max_score),sort_keys=True))

