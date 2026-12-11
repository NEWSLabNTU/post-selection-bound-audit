"""Run the formal CPU builder and read back one physical row from its completed shard."""
import json
import os
from pathlib import Path
import pickle
import sqlite3
import subprocess
import sys
import zlib

base = Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202")
run = base/sys.argv[1]
formal = run/"densetnt/formal"
raw = Path("/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training")
selection = Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json")
output = base/"cache"
env = os.environ.copy()
for key in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","TMPDIR"):
    env[key]=str(run)
env.update(PYTHONDONTWRITEBYTECODE="1",CUDA_VISIBLE_DEVICES="",MPLBACKEND="Agg",PYTHONNOUSERSITE="1")
subprocess.run([sys.executable,"-B",str(formal/"womd_dense.py"),"build","--raw",str(raw),
                "--selection",str(selection),"--output",str(output),"--descriptor",str(run/"scenario_descriptor_set.pb")],
               cwd=run,env=env,check=True)
sys.path[:0]=[str(formal/"native"),str(formal),str(run/"shared")]
os.environ.update(env)
final=output/"training-00008.sqlite"
with sqlite3.connect(final.as_uri()+"?mode=ro&immutable=1",uri=True) as db:
    binding,count,grid=db.execute("SELECT selection,members,goals FROM metadata").fetchone()
    n=db.execute("SELECT COUNT(*) FROM members").fetchone()[0]
    scene,key,payload=db.execute("SELECT scene,center,data FROM members ORDER BY scene,center LIMIT 1").fetchone()
    ex=pickle.loads(zlib.decompress(payload))
    print("FORMAL_READBACK",json.dumps(dict(file=str(final),bytes=final.stat().st_size,members=n,expected=count,
          selection_sha256=binding,scene=scene,center=key,actors=ex["actor_ids"],matrix=list(ex["matrix"].shape),
          valid_steps=int(ex["labels_is_valid"].sum()),endpoint=bool(ex["labels_is_valid"][-1]),goals=len(pickle.loads(grid)))),flush=True)
    assert n==count and ex["actor_ids"][0]==key and ex["labels_is_valid"][-1]
