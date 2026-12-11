"""Build all selected DenseTNT packs on 118 with three single-thread CPU workers."""
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import time

base=Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202")
run=base/"run02"
formal=run/"densetnt/formal"
raw=Path("/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training")
cohort=Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202")
out=Path("/mnt/renegade/ndpnet_densetnt_dense_packs_20261202")
if not os.path.ismount(out.parent) or not out.is_dir() or out.is_symlink():
    raise RuntimeError("verified local model pack destination unavailable")
for key in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","TMPDIR"):
    os.environ[key]=str(run)
os.environ.update(CUDA_VISIBLE_DEVICES="",MPLBACKEND="Agg",PYTHONNOUSERSITE="1",PYTHONDONTWRITEBYTECODE="1",
                  OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",NUMEXPR_NUM_THREADS="1")
sys.path[:0]=[str(formal),str(formal/"native"),str(run/"shared")]


def one(shard):
    start=time.monotonic()
    result=subprocess.run([sys.executable,"-B",str(formal/"womd_dense.py"),"build","--raw",str(raw),
                           "--selection",str(cohort/"shards"/(shard+".json")),"--descriptor",
                           str(run/"scenario_descriptor_set.pb"),"--output",str(out)],cwd=run,
                          capture_output=True,text=True)
    if result.returncode:
        print("FAILED",shard,result.returncode,result.stderr[-3500:],flush=True)
        return False
    file=out/("training-"+shard+".sqlite")
    with sqlite3.connect(file.as_uri()+"?mode=ro&immutable=1",uri=True) as db:
        binding,count=db.execute("SELECT selection,members FROM metadata").fetchone()
    assert binding==hashlib.sha256((cohort/"shards"/(shard+".json")).read_bytes()).hexdigest()
    print("BUILT",shard,count,file.stat().st_size,round(time.monotonic()-start,2),flush=True)
    return True


table=(raw/"SHA256SUMS_RAW_TRAIN.txt").read_bytes()
assert hashlib.sha256(table).hexdigest()=="a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
shards=sorted(line.split()[-1].split("-")[-3] for line in table.decode().splitlines())
assert len(set(shards))==len(shards)==100
assert (out/"training-00008.sqlite").is_file()
started=time.monotonic()
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as workers:
    jobs={workers.submit(one,shard):shard for shard in shards}
    failed=[jobs[job] for job in concurrent.futures.as_completed(jobs) if not job.result()]
if failed:
    raise RuntimeError("unbuilt shards: "+",".join(sorted(failed)))
from womd_dense import OrderedTrainingSet
total=logical=allocated=0
for shard in shards:
    path=out/("training-"+shard+".sqlite")
    st=path.stat()
    logical+=st.st_size
    allocated+=st.st_blocks*512
    with sqlite3.connect(path.as_uri()+"?mode=ro&immutable=1",uri=True) as db:
        total+=db.execute("SELECT members FROM metadata").fetchone()[0]
for seed in (20261006,20261007,20261008):
    ds=OrderedTrainingSet(out,cohort/"final"/("order_"+str(seed)+".jsonl"))
    assert len(ds)==total
    first=[ds[i] for i in range(16)]
    assert all(x["labels_is_valid"][-1] for x in first)
    print("SEED",seed,"members",len(ds),"read_batch",len(first),"first_physical_key",ds.rows[0],
          "matrix_bytes",sum(x["matrix"].nbytes for x in first),flush=True)
    for db,_ in ds.shards.values():
        db.close()
    del ds
print("ALL_PACKS",json.dumps(dict(shards=len(shards),members=total,logical=logical,allocated=allocated,
      wall_seconds=time.monotonic()-started,folder=str(out))),flush=True)
