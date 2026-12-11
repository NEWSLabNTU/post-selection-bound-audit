"""Retry failed DenseTNT shards and reconcile all packs against the real seed lists."""
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import time

run=Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03")
formal=run/"densetnt/formal"
output=Path("/mnt/renegade/ndpnet_densetnt_dense_packs_20261202")
raw=Path("/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training")
cohort=Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202")
for key in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","TMPDIR"):
    os.environ[key]=str(run)
os.environ.update(CUDA_VISIBLE_DEVICES="",MPLBACKEND="Agg",PYTHONNOUSERSITE="1",PYTHONDONTWRITEBYTECODE="1",
                  OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",NUMEXPR_NUM_THREADS="1")
sys.path[:0]=[str(formal),str(formal/"native"),str(run/"shared")]
table=(raw/"SHA256SUMS_RAW_TRAIN.txt").read_bytes()
assert hashlib.sha256(table).hexdigest()=="a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
all_shards=sorted(line.split()[-1].split("-")[-3] for line in table.decode().splitlines())
assert len(set(all_shards))==len(all_shards)==100
final=sys.argv[1:]==["final"]
shards=[s for s in all_shards if not (output/("training-"+s+".sqlite")).exists()] if final else sys.argv[1:]
assert shards or final
assert set(shards).issubset(all_shards)


def build(shard):
    start=time.monotonic()
    completed=subprocess.run([sys.executable,"-B",str(formal/"womd_dense.py"),"build","--raw",str(raw),
        "--selection",str(cohort/"shards"/(shard+".json")),"--descriptor",str(run/"scenario_descriptor_set.pb"),
        "--output",str(output)],cwd=run,text=True,capture_output=True)
    print("CAPACITY_BUILD",shard,completed.returncode,round(time.monotonic()-start,2),
          completed.stdout.strip(),completed.stderr[-3400:],flush=True)
    return completed.returncode==0


with concurrent.futures.ThreadPoolExecutor(max_workers=3 if final else 1) as pool:
    results=list(pool.map(build,shards))
if not all(results):
    raise RuntimeError("unresolved explicit shard(s): "+",".join(x for x,ok in zip(shards,results) if not ok))
if final:
    from womd_dense import OrderedTrainingSet
    total=logical=allocated=0
    for shard in all_shards:
        path=output/("training-"+shard+".sqlite")
        s=path.stat()
        logical+=s.st_size
        allocated+=s.st_blocks*512
        with sqlite3.connect(path.as_uri()+"?mode=ro&immutable=1",uri=True) as db:
            binding,count=db.execute("SELECT selection,members FROM metadata").fetchone()
            assert count==db.execute("SELECT COUNT(*) FROM members").fetchone()[0]
            assert binding==hashlib.sha256((cohort/"shards"/(shard+".json")).read_bytes()).hexdigest()
        total+=count
        print("FINAL_SHARD",shard,count,s.st_size,s.st_blocks*512,flush=True)
    for seed in (20261006,20261007,20261008):
        ds=OrderedTrainingSet(output,cohort/"final"/("order_"+str(seed)+".jsonl"))
        assert len(ds)==total
        rows=[ds[i] for i in range(16)]
        assert all(x["labels_is_valid"][-1] for x in rows)
        print("SEED",seed,len(ds),ds.rows[0],len(rows),sum(x["matrix"].nbytes for x in rows),flush=True)
        for db,_ in ds.shards.values():
            db.close()
        del ds
    print("ALL_PACKS",json.dumps(dict(shards=len(all_shards),members=total,logical=logical,allocated=allocated,
          available=os.statvfs(output).f_bavail*os.statvfs(output).f_frsize,folder=str(output))),flush=True)
