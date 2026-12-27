"""PC overhead of per-seed F0 given in-memory S0. Synthetic only, no scoring."""
import time,sys,json,hashlib
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"cl1084_g/candidate"))
import reader_r2 as r
data=here/"records/try02/h0.jsonl"
rows=[json.loads(x) for x in data.read_bytes().splitlines()]
assert len(rows)==60 and sum(x["eligible_context"] for x in rows)==33
print("shared PC mock bytes linear extrapolation",data.stat().st_size*5858/60)
lines=(here/"records/PC_02.txt").read_text("utf8").splitlines()
for line in lines:
    if line.startswith("TIMING "):
        t=json.loads(line[7:])
        assert t["sha256"]==hashlib.sha256(data.read_bytes()).hexdigest()
        print("mock producer seconds x 5858/60",t["seconds"]*5858/60)
print("action expansion PC seconds x 3247/33",float(next(x for x in lines if x.startswith("CPU action")).split()[5])*3247/33)
for seed in r.common.SEEDS:
    rng=np.random.default_rng(seed)
    a=rng.normal(size=(60,6,30,2));q=rng.normal(size=(60,6))
    times=[]
    for j in range(5):
        t=time.perf_counter()
        parts=[]
        for row,paths,scores in zip(rows,a,q):
            s=dict(context=row["context"],speed=row["speed"],slots=row["history"]["slot_ids"],outside=row["history"]["cand_ids"])
            parts.append([r.features(s,paths,scores,k) for k in ("geometry","log")])
        times.append(time.perf_counter()-t)
        assert all(x.shape==(29,) and y.shape==(36,) and np.isfinite(x).all() and np.isfinite(y).all() for x,y in parts)
    print(seed,"F0 dual view PC seconds for 60",times,"median seconds x 5858/60",np.median(times)*5858/60,
          "in RAM, no additional file","raw 29+36 float64 bytes for 3247 prefilter candidates",3247*(29+36)*8)
print("synthetic rows observed",len(rows),"expected",60)
