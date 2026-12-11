"""Own GPU 1 for DenseTNT 06 then 07, and release 07 only after reading the final 06 checkpoint."""
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

local=Path(__file__).resolve().parent
sys.path.insert(0,str(local))
from seed_preflight import CardBusy, check_card, cohort, launch, verify

SEEDS=(20261006,20261007)

def write_receipt(path,values):
    with path.open("x") as out:
        json.dump(values,out)


def start_child(name,argv,pass_fds=()):
    with (launch/(name+".log")).open("x") as log:
        child=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,
                               cwd=local,start_new_session=True,close_fds=True,pass_fds=pass_fds)
    identity=dict(pid=child.pid,start_ticks=Path(f"/proc/{child.pid}/stat").read_text().split()[21],
         boot=Path("/proc/sys/kernel/random/boot_id").read_text().strip(),argv=argv,
         time=datetime.datetime.now().astimezone().isoformat())
    write_receipt(launch/(name+".launch.json"),identity)
    print("LAUNCHED",name,json.dumps(identity),flush=True)
    return child


def read_checkpoint(mode,seed):
    import torch
    checkpoint=launch/(mode+"_"+str(seed))/"last.pt"
    state=torch.load(checkpoint,map_location="cpu",weights_only=False)
    reference=cohort/"final" if mode=="formal" else launch/"one_center"
    digest=hashlib.sha256((reference/("order_"+str(seed)+".jsonl")).read_bytes()).hexdigest()
    count,updates=(387903,24244) if mode=="formal" else (1,1)
    expected=dict(seed=seed,order_sha256=digest,members=count,batch_size=16,updates_per_epoch=updates)
    steps=[int(v["step"].item()) for v in state["optimizer"]["state"].values()]
    if state["epoch"]!=30 or state["run"]!=expected or not steps or max(steps)!=30*updates or not state["model"]:
        raise ValueError("final checkpoint does not certify the requested seed and order")
    record=dict(epoch=state["epoch"],run=state["run"],bytes=checkpoint.stat().st_size,
        checkpoint_sha256=hashlib.sha256(checkpoint.read_bytes()).hexdigest(),adam_max_step=max(steps),
        tensors=len(state["model"]),allocated=state["peak_allocated_bytes"],reserved=state["peak_reserved_bytes"])
    print("READ_CHECKPOINT",json.dumps(record),flush=True)
    return record


def supervise(mode,lock_descriptor):
    os.fstat(lock_descriptor)
    for key in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","CUDA_CACHE_PATH","TORCH_HOME","TMPDIR"):
        os.environ[key]=str(launch/"runtime_cache")
    for seed in SEEDS:
        while True:
            try:
                check_card()
                break
            except CardBusy:
                if seed!=SEEDS[1] or mode!="formal":
                    raise
                print("GPU1_BUSY_BEFORE_SECOND_SEED",flush=True)
                time.sleep(60)
        name=mode+"_"+str(seed)
        worker=local/"seed_worker.py"
        child=start_child(name,[sys.executable,"-I","-B",str(worker),mode,str(seed)])
        rc=child.wait()
        if mode!="formal":
            print("WORKER_LOG",name,(launch/(name+".log")).read_text(),flush=True)
        if rc:
            raise RuntimeError((seed,rc))
        receipt=read_checkpoint(mode,seed)
        receipt["exit_code"]=rc
        write_receipt(launch/(name+".complete.json"),receipt)
    print("SERIAL_COMPLETE",mode,flush=True)


def start(mode):
    verify()
    (launch/"runtime_cache").mkdir(mode=0o700,exist_ok=True)
    if mode=="rehearsal":
        (launch/"one_center").mkdir(mode=0o700)
        for seed in SEEDS:
            name="order_"+str(seed)+".jsonl"
            with (cohort/"final"/name).open("rb") as src,(launch/"one_center"/name).open("xb") as out:
                out.write(src.readline())
    lock=os.open(launch/"gpu1.serial.lock",os.O_RDWR|os.O_CREAT,0o600)
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    child=start_child(mode+"_supervisor",[sys.executable,"-I","-B",str(local/"seed_control.py"),"supervise",mode,str(lock)],(lock,))
    os.close(lock)
    if mode=="rehearsal":
        rc=child.wait(timeout=300)
        print("SUPERVISOR_LOG",(launch/"rehearsal_supervisor.log").read_text(),flush=True)
        if rc:
            raise RuntimeError(rc)
        resume=start_child("rehearsal_resume",[sys.executable,"-I","-B",str(local/"seed_worker.py"),"rehearsal-resume",str(SEEDS[0])])
        rc=resume.wait(timeout=120)
        print("RESUME_LOG",(launch/"rehearsal_resume.log").read_text(),flush=True)
        if rc:
            raise RuntimeError(rc)


def status():
    for name in ("formal_supervisor","formal_20261006","formal_20261007"):
        path=launch/(name+".launch.json")
        if not path.exists():
            print("PENDING",name,flush=True)
            continue
        info=json.loads(path.read_bytes())
        proc=Path("/proc")/str(info["pid"])
        live=proc.is_dir() and (proc/"stat").read_text().split()[21]==info["start_ticks"] and Path("/proc/sys/kernel/random/boot_id").read_text().strip()==info["boot"]
        log=launch/(name+".log")
        print("STATUS",name,json.dumps(dict(live=live,identity=info,log=str(log),tail=log.read_text()[-12000:])),flush=True)
    print("COMPUTE",subprocess.check_output(["nvidia-smi","--query-compute-apps=gpu_uuid,pid,used_memory","--format=csv,noheader"],text=True),flush=True)


mode=sys.argv[1]
if mode=="start":
    start("formal")
elif mode=="rehearse":
    start("rehearsal")
elif mode=="supervise" and sys.argv[2] in ("formal","rehearsal"):
    supervise(sys.argv[2],int(sys.argv[3]))
elif mode=="status":
    status()
else:
    raise ValueError(mode)
