"""Transport plus write-before-open authorization for a single fresh SSH process."""
from datetime import datetime, timezone, timedelta
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
SSH=["ssh","-T","-o","BatchMode=yes","-o","StrictHostKeyChecking=yes","-o","ConnectTimeout=15",
     "-o","ServerAliveInterval=20","thsxw@10.4.42.241"]
REMOTE="/home/thsxw/cl490"
SCRIPTS=["verify_freeze.py","compare_a.py","check_b.py","run_anchor.py","run_stage.sh","control.py"]
SEEDS=[20261006,20261007,20261008]
PURPOSE="CL490 anchor step 2, frozen v0.10"


def persist(path,data):
    with path.open("a+b") as f:
        f.seek(0)
        if data in f.read():
            raise RuntimeError("duplicate access record")
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    if data not in path.read_bytes():
        raise RuntimeError("access record readback failed")


def deploy():
    buf=io.BytesIO()
    with tarfile.open(fileobj=buf,mode="w:gz") as archive:
        for n in SCRIPTS+["freeze_check.json","source.sha256"]:
            archive.add(HERE/n,arcname=n)
    cmd=f"nvidia-smi >/dev/null && mkdir {REMOTE} && cd {REMOTE} && tar -xzf - && sha256sum -c source.sha256"
    subprocess.run(SSH+[cmd],input=buf.getvalue(),check=True)


def run(stage):
    log=HERE/("transport_"+stage+".log")
    opened=[]
    closed=[]
    if stage=="real":
        assert json.loads((HERE/"dry/PASSED.json").read_bytes())["passed"]
        assert all(v==0 for v in json.loads((HERE/"dry/dry_gate_calls.json").read_bytes()).values())
        assert (HERE/"dry/run.rc").read_text().strip()=="0"
    with log.open("xb") as saved, subprocess.Popen(SSH+[f"nvidia-smi >/dev/null && cd {REMOTE} && bash run_stage.sh {stage}"],
             stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT) as proc:
        try:
            for data in proc.stdout:
                saved.write(data)
                saved.flush()
                print(data.decode("utf-8","replace").rstrip(),flush=True)
                if data.startswith(b"REGISTER "):
                    seed=int(data.split()[1])
                    if stage!="real" or seed!=SEEDS[len(opened)] or opened!=closed:
                        raise RuntimeError("registration order / preceding comparisons")
                    stamp=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
                    entry=(f"\n- {stamp}，任务 CL490，种子 {seed}，打开前登记。目的：{PURPOSE}。"
                           f"读取方：241 的 run_anchor.py real → cl474_run.get_truth → H5Truth(dev, scoring) / check_split。\n")
                    record=entry.encode()
                    persist(ROOT/"cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md",record)
                    persist(HERE/"DEV_TRUTH_ACCESS_CL490.md",record)
                    token=dict(seed=seed,entry=entry,sha256=hashlib.sha256(record).hexdigest())
                    proc.stdin.write((json.dumps(token)+"\n").encode())
                    proc.stdin.flush()
                    opened.append(seed)
                if stage=="real" and data.startswith(b"seed passed A B "):
                    seed=int(data.split()[4])
                    assert opened[-1]==seed
                    record=(f"- {data.decode().split()[5]}，任务 CL490，种子 {seed}，本次开发集读取完成，"
                            "A 与 B 通过，种子分支返回码 0。\n").encode()
                    persist(ROOT/"cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md",record)
                    persist(HERE/"DEV_TRUTH_ACCESS_CL490.md",record)
                    closed.append(seed)
        finally:
            proc.stdin.close()
        rc=proc.wait()
    (HERE/("transport_"+stage+".rc")).write_bytes(f"{rc}\n".encode())
    if rc:
        raise SystemExit(rc)


def fetch(stage):
    # Only the named CL490 run directory and two source-verification logs.
    cmd=(f"nvidia-smi >/dev/null && cd {REMOTE} && tar -czf - "
         f"{stage} source_before_{stage}.log source_after_{stage}.log")
    packet=subprocess.run(SSH+[cmd],stdin=subprocess.DEVNULL,capture_output=True,check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(packet),mode="r:gz") as archive:
        for item in archive:
            if item.isdir():
                continue
            parts=Path(item.name).parts
            assert item.isfile() and not Path(item.name).is_absolute() and ".." not in parts
            assert parts[0] in (stage,f"source_before_{stage}.log",f"source_after_{stage}.log")
            target=HERE/item.name
            target.parent.mkdir(exist_ok=True)
            with target.open("xb") as out:
                out.write(archive.extractfile(item).read())


if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="deploy": deploy()
    elif mode=="fetch": fetch(sys.argv[2])
    elif mode in ("dry","real"): run(mode)
    else: raise ValueError(mode)
