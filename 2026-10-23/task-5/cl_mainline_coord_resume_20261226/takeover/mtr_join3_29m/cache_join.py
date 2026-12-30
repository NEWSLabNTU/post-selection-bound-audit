"""In-memory adapter used solely on synthetic development-format snippets.
Takes previously constructed Ledger or CachedLedger objects. No data path entry.
"""
from pathlib import Path
import sys
import numpy as np
import join3 as j

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent / "mtr_cache_29m/cache.py"
PIN = "6dd054a5a71d8170683c3ef313a9a08d2cc1e7dbae43a4dbd80986d70801e418"
if j.digest(CACHE.read_bytes()) != PIN:
    raise ValueError("changed cache source")
sys.path.insert(0,str(CACHE.parent))
try:
    import cache
finally:
    sys.path.pop(0)
if Path(cache.__file__).resolve() != CACHE:
    raise ValueError("wrong adapter import")

def stage_memory(books, windows):
    out = {}
    for mode in j.PACKINGS:
        out[mode] = {}
        for s in j.SYSTEMS:
            src = books[mode][s]
            j.require(type(src) in (j.ledger.Ledger,cache.CachedLedger), "unrecognised input")
            j.require(src.header["model"]["seed"] == s and src.header["packing"] == mode, "role")
            j.require(0 < len(src.windows) == len(windows) <= 64,"mock size")
            rows, preds = [], []
            for i, (row, w) in enumerate(zip(src.windows,windows)):
                j.require(row["window_id"] == w["window_id"] and
                          row["key"]["recording_id"].startswith("SYNTH-BRIDGE-"), "synthetic key")
                pred = src.read_predictions(row)
                pred.synthetic_kept_traj = pred[0][np.arange(len(pred[0]))[:,None],pred.kept]
                preds.append(pred)
                rows.append(dict(row,pos=i))
            out[mode][s] = j.SyntheticLedger(s,mode,rows,preds)
    return out

def run_statistics(raw):
    """Consume the synthetic scalar envelope, in a fresh interpreter per route.
    Do not reset the r2 DELTA lock in a process that already used it.
    """
    import json
    data = json.loads(raw)
    j.require(data["schema"] == list(j.j2.SCALARS),"schema")
    rows, scores = {}, {}
    for s in j.SYSTEMS:
        rows[s] = data["rows"][str(s)]
        chunks = data["scores"][str(s)]
        j.require(len(rows[s]) == len(chunks) == 3 and
                  all(w["recording"].startswith("SYNTH-BRIDGE-") for w in rows[s]),"synthetic rows")
        mats = [np.array(x[0],np.float64) for x in chunks]
        offsets = np.cumsum([0]+[m.shape[1] for m in mats],dtype=np.int64)
        arms = {name:np.array([x[1][name] for x in chunks],np.float64) for name in chunks[0][1]}
        scores[s] = (offsets,np.concatenate(mats,axis=1),arms)
    result = j.j2.statistics(rows, {str(s):[] for s in j.SYSTEMS}, scores, 10.)
    j.require(len(result["tables"]) == 16 and all(
        t["average"]["point"] is not None for t in result["tables"].values()),"statistical coverage")
    return j.encoded(result)
