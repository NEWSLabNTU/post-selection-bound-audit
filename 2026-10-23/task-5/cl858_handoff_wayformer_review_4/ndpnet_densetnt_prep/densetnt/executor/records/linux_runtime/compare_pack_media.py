"""Time the same formal one-shard physical-order sample on NAS and local NVMe."""
import hashlib
import json
import os
from pathlib import Path
import sys
import time

base = Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202")
run = base/"run02"
formal = run/"densetnt/formal"
nas_root = Path("/home/thsxw/labdrive_home")
nas = nas_root/"ndpnet_densetnt_dense_packs_20261202"
local = Path("/mnt/renegade/ndpnet_densetnt_dense_packs_20261202")
pack = "training-00008.sqlite"
for key in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","TMPDIR"):
    os.environ[key]=str(run)
os.environ.update(MPLBACKEND="Agg",CUDA_VISIBLE_DEVICES="",PYTHONDONTWRITEBYTECODE="1")
sys.path[:0]=[str(formal),str(formal/"native"),str(run/"shared")]
from womd_dense import OrderedTrainingSet


def copy(input_path, folder):
    folder.mkdir(mode=0o700,exist_ok=True)
    dst=folder/pack
    sha=hashlib.sha256()
    if dst.exists():
        with dst.open("rb") as stream:
            for block in iter(lambda:stream.read(4194304),b""):
                sha.update(block)
        return sha.hexdigest()
    start=time.monotonic()
    temp=folder/(pack+".partial")
    with input_path.open("rb") as source,temp.open("xb") as handle:
        for block in iter(lambda:source.read(4194304),b""):
            sha.update(block)
            handle.write(block)
        handle.flush()
        os.fsync(handle.fileno())
    temp.rename(dst)
    print("COPY",str(input_path),str(dst),dst.stat().st_size,time.monotonic()-start,sha.hexdigest(),flush=True)
    return sha.hexdigest()


source_order = nas_root/"ndpnet_densetnt_womd_train_20261202/membership_v1/order_20261006.jsonl"
selection = Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json")
selected = set(tuple(pair) for pair in json.loads(selection.read_bytes())["selected_ids"])
order = run/"ordered_512_shard00008.jsonl"
rows=[]
with source_order.open("rb") as source:
    for line in source:
        row=json.loads(line)
        if row["root_id"]=="training-00008" and (row["scenario_id"],str(row["center_objects_id"])) in selected:
            rows.append(line)
            if len(rows)==512:
                break
assert len(rows)==512
order.write_bytes(b"".join(rows))
print("ORDER",len(rows),hashlib.sha256(order.read_bytes()).hexdigest(),flush=True)
mount=[r.split() for r in Path("/proc/self/mountinfo").read_text().splitlines() if r.split()[4]==str(nas_root)]
assert len(mount)==1 and mount[0][mount[0].index("-")+1:mount[0].index("-")+3]==["fuse.sshfs","thsxw@140.112.28.100:/home"]
assert os.path.ismount(local.parent) and not local.is_symlink() and not nas.is_symlink()
source_hash=copy(base/"cache"/pack,nas)
local_hash=copy(nas/pack,local)
assert source_hash==local_hash
for folder in (nas,local):
    path=folder/pack
    with path.open("rb") as stream:
        try:
            os.posix_fadvise(stream.fileno(),0,0,os.POSIX_FADV_DONTNEED)
            hint="requested"
        except OSError as error:
            hint=repr(error)
    info=path.stat()
    print("FILE",path,"logical",info.st_size,"allocated",info.st_blocks*512,"drop_file_cache_hint",hint,flush=True)
    for label in ("first","repeat"):
        sample=OrderedTrainingSet(folder,order)
        nbytes=valid_steps=0
        start=time.monotonic()
        for idx in range(len(sample)):
            item=sample[idx]
            nbytes+=item["matrix"].nbytes
            valid_steps+=int(item["labels_is_valid"].sum())
        duration=time.monotonic()-start
        for db,_ in sample.shards.values():
            db.close()
        print("READ",folder,label,len(sample),duration,len(sample)/duration,nbytes,valid_steps,flush=True)
    if folder==local:
        with path.open("rb") as f:
            digest=hashlib.sha256()
            for block in iter(lambda:f.read(4194304),b""):
                digest.update(block)
        assert digest.hexdigest()==source_hash
        print("FINAL_BYTES",source_hash,flush=True)
