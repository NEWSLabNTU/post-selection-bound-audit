"""Read host identity, target card, physical order and complete pack inventory."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys

base=Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202")
runtime=base/"run03"
formal=runtime/"densetnt/formal"
cache=Path("/mnt/renegade/ndpnet_densetnt_dense_packs_20261202")
cohort=Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202")
launch=base/"serial_20261006_20261007"
card="GPU-911e7491-9515-5b40-860a-2a3e24c60be8"


class CardBusy(RuntimeError):
    pass


def check_card():
    info=subprocess.check_output(["nvidia-smi","--query-gpu=index,uuid,name,memory.total,memory.used,memory.free",
                                  "--format=csv,noheader,nounits"],text=True)
    rows=[[v.strip() for v in line.split(",")] for line in info.splitlines()]
    selected=next(r for r in rows if r[0]=="1" and r[1]==card)
    apps=subprocess.check_output(["nvidia-smi","--query-compute-apps=gpu_uuid,pid,used_memory",
                                 "--format=csv,noheader,nounits"],text=True)
    occupants=[row for row in apps.splitlines() if row.split(",")[0].strip()==card]
    duplicates=[]
    for proc in Path("/proc").glob("[0-9]*"):
        try:
            if proc.name==str(os.getpid()) or proc.stat().st_uid!=os.getuid():
                continue
            args=(proc/"cmdline").read_bytes().decode(errors="replace").strip("\0").split("\0")
        except (FileNotFoundError, ProcessLookupError, PermissionError):
            continue
        original=any(arg.endswith("/womd_dense.py") for arg in args) and "train" in args and any(seed in args for seed in ("20261006","20261007"))
        wrapped=any(arg.endswith("/seed_worker.py") for arg in args) and "formal" in args
        if original or wrapped:
            duplicates.append((proc.name,args))
    print("TARGET",json.dumps(dict(gpu=selected,compute=occupants,duplicate=duplicates)),flush=True)
    if duplicates:
        raise RuntimeError("requested seed is already running")
    if occupants:
        raise CardBusy("requested GPU 1 is occupied")


def verify():
    check_card()
    references={
        formal/"womd_dense.py":"77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09",
        formal/"scenario_to_m2i.py":"c6be75c165b4528ee1b4057859c80516c4fce2c5fbf8b846b4a46f2f02bd2355",
        formal/"native/utils_cython.cpython-310-x86_64-linux-gnu.so":"ed24a156c39f6b7a81c09a9a74cb7a9c2a39ed6d9548b6f220484c10fb9178e3",
        formal/"native/modeling/decoder.py":"e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589",
        formal/"densetnt.yaml":"b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d",
        runtime/"shared/womd_roster.py":"b46d21d9cb7b74051b8b768170430544a74023842fb31643733f164baa663761",
        cohort/"final/order_20261007.jsonl":"2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611",
        cohort/"final/order_20261006.jsonl":"0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d"}
    for path,expected in references.items():
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        if digest!=expected:
            raise ValueError(str(path))
        print("INPUT",path,digest,flush=True)
    count=logical=0
    packs=sorted(cache.glob("training-*.sqlite"))
    for pack in packs:
        shard=pack.stem.split("-")[1]
        with sqlite3.connect(pack.as_uri()+"?mode=ro&immutable=1",uri=True) as db:
            selection,rows=db.execute("SELECT selection,members FROM metadata").fetchone()
        assert selection==hashlib.sha256((cohort/"shards"/(shard+".json")).read_bytes()).hexdigest()
        count+=rows
        logical+=pack.stat().st_size
    assert (len(packs),count,logical)==(100,387903,42949128192)
    assert all(not (launch/("formal_"+str(seed))).exists() for seed in (20261006,20261007))
    print("PREFLIGHT",json.dumps(dict(executable=sys.executable,version=sys.version,shards=len(packs),
          members=count,bytes=logical,output_root=str(launch),free_output=shutil.disk_usage(base).free)),flush=True)


if __name__=="__main__":
    verify()
