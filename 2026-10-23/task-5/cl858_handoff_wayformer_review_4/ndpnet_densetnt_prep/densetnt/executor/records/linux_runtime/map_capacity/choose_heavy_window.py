"""Choose the greatest compressed-input total among the real full minibatches of each seed."""
import json
from pathlib import Path
import sqlite3

cache=Path("/mnt/renegade/ndpnet_densetnt_dense_packs_20261202")
cohort=Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final")
out=Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/seed_heavy_windows.json")
sizes={}
for pack in sorted(cache.glob("training-*.sqlite")):
    with sqlite3.connect(pack.as_uri()+"?mode=ro&immutable=1",uri=True) as db:
        for scene,center,compressed in db.execute("SELECT scene,center,length(data) FROM members"):
            sizes[pack.stem,scene,center]=compressed
assert len(sizes)==387903
windows={}
for seed in (20261006,20261007,20261008):
    greatest=-1
    subtotal=0
    with (cohort/("order_"+str(seed)+".jsonl")).open() as seq:
        for i,line in enumerate(seq):
            row=json.loads(line)
            subtotal+=sizes[(row["root_id"],row["scenario_id"],int(row["center_objects_id"]))]
            if i%16==15:
                if subtotal>greatest:
                    greatest=subtotal
                    best=i//16
                subtotal=0
    n=i+1
    assert n==len(sizes)
    start=16*max(0,min(best-3,n//16-8))
    windows[str(seed)]={"start":start,"stop":start+128,"heaviest_batch":best,
                        "compressed_bytes":greatest,"full_batches":n//16}
with out.open("x") as f:
    json.dump(windows,f,sort_keys=True)
print("HIGH_LOAD_WINDOWS",json.dumps(windows,sort_keys=True),flush=True)
