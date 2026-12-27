"""Candidate supervisor; staging the file does not authorize running it."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

def sha(p):
    with Path(p).open("rb") as f:
        h=hashlib.sha256()
        for block in iter(lambda:f.read(8*1024*1024),b""):
            h.update(block)
        return h.hexdigest()

def log(event, **fields):
    print(json.dumps(dict(event=event,at=time.strftime("%Y-%m-%dT%H:%M:%S%z"),**fields)),flush=True)

def tail(p, size=256*1024):
    with Path(p).open("rb") as f:
        f.seek(max(0,f.seek(0,2)-size))
        return f.read().decode("utf-8",errors="replace")

def exact_exit(spec, abort_if_missing=False):
    p=Path(spec["exit"])
    if not p.is_file():
        if abort_if_missing:
            raise RuntimeError(f"missing exit receipt {p}")
        return False
    assert p.read_text().strip() == spec["exit_ok"],str(p)
    assert spec["marker"] in tail(spec["log"]),spec["marker"]
    r=json.loads(Path(spec["receipt"]).read_text())
    for k,v in spec["receipt_fields"].items():
        assert r.get(k)==v,(k,r.get(k),v)
    return True

def counter(spec):
    counts=re.findall(r"^NDP_LEDGER_PROGRESS windows=(\d+) actions=(\d+)\b",tail(spec["log"]),re.M)
    assert counts,"missing 08 committed counter"
    wins,acts=map(int,counts[-1])
    assert 0<=wins<=5858 and 0<=acts<=3299254
    return wins,acts

def gpu_pids(uuid):
    cmd=["nvidia-smi","-i",uuid,"--query-compute-apps=pid","--format=csv,noheader,nounits"]
    return {int(x) for x in subprocess.check_output(cmd,text=True).split()}

def identify(pid, args08):
    p=Path("/proc")/str(pid)
    try:
        argv=(p/"cmdline").read_bytes().split(b"\0")
        return p.stat().st_uid==os.getuid() and all(str(x).encode() in argv for x in args08)
    except FileNotFoundError:
        return False

def bound_items(config):
    for path,digest in config["sha256"].items():
        assert sha(path)==digest,path

def space(ctx):
    v=os.statvfs(ctx["storage_root"])
    assert v.f_bavail*v.f_frsize>=ctx["required_free_at_start_bytes"],ctx["storage_root"]

def call_seg(segment, maybe_sample):
    p=subprocess.Popen(segment["command"])
    while p.poll() is None:
        maybe_sample()
        time.sleep(5)
    assert p.returncode==0,segment["windows_file"]
    v=subprocess.check_output(segment["verify"],text=True,env=dict(os.environ,CUDA_VISIBLE_DEVICES=""))
    result=json.loads(v)
    assert result["status"]=="PASS",segment["windows_file"]
    log("NDP_NOISE_SEGMENT_PASS",windows_file=segment["windows_file"],**result)
    return result

def execute(cfg, parsed):
    rel=Path(parsed.release)
    assert sha(rel)==parsed.release_sha,"release bytes changed"
    released=json.loads(rel.read_text())
    assert released["config_sha256"]==sha(parsed.config)
    assert released["supervisor_sha256"]==sha(__file__)
    assert released["approved"] is True
    bound_items(cfg)
    os.environ.update(cfg["env"])
    ids=[json.loads(x)["window_id"] for x in Path(cfg["input_index"]).read_text().splitlines()]
    assert len(ids)==len(set(ids))==5858
    for phase in ("zero","positive"):
        assert [w for part in cfg["slices"][phase] for w in part]==ids
    end=time.monotonic()+cfg["wait_limit_seconds"]
    s07,s08=cfg["main07"],cfg["main08"]
    pitch=cfg["poll_seconds"]
    while time.monotonic()<end:
        if exact_exit(s07):
            gp=gpu_pids(cfg["gpu_uuid"])
            if len(gp)==1 and identify(next(iter(gp)),cfg["worker08_exact_argv_tokens"]):
                worker=next(iter(gp))
                break
            if exact_exit(s08):
                raise RuntimeError("08 terminal before authorized parallel start")
        time.sleep(pitch)
    else:
        raise RuntimeError("handoff wait expired")
    jobs=cfg["seeds"]
    assert [j["seed"] for j in jobs]==[20261006,20261007,20261008]
    space(jobs[0])
    with Path(cfg["start_token"]).open("x") as f:
        f.write(parsed.release_sha+"\n");f.flush();os.fsync(f.fileno())
    log("NDP_NOISE_START",release_sha256=parsed.release_sha)
    t0=time.monotonic()
    w0,a0=counter(s08)
    sampled=False
    hold=False
    def sample():
        nonlocal sampled,hold
        if sampled or time.monotonic()-t0<3600:
            return
        try:
            if exact_exit(s08):
                log("NDP08_DONE_BEFORE_ONE_HOUR")
            else:
                assert identify(worker,cfg["worker08_exact_argv_tokens"]),"08 worker changed"
                w,a=counter(s08)
                dt=time.monotonic()-t0
                assert w>=w0 and a>=a0
                rate=(a-a0)/dt
                hold=rate < .6*107960/5396
                log("NDP08_ONE_HOUR",actions=a-a0,elapsed=dt,rate=rate,hold=hold)
        except (OSError,ValueError,AssertionError):
            hold=True
            log("NDP08_ONE_HOUR_UNVERIFIED",hold=hold)
        sampled=True
    for job in jobs:
        if job["seed"]==20261008:
            while not exact_exit(s08):
                time.sleep(pitch)
        space(job)
        for phase in ("zero","positive"):
            totals=Counter()
            observed=0
            arms=cfg["arms"][phase]
            for k,ids_segment in enumerate(cfg["slices"][phase],1):
                sample()
                if hold:
                    log("NDP_NOISE_PAUSED_AT_SEGMENT_BOUNDARY")
                    while not exact_exit(s08):
                        time.sleep(pitch)
                    hold=False
                    log("NDP_NOISE_RESUMES_AFTER_NDP08_READBACK")
                seg_dir=Path(job["out"])/phase/f"{k:04d}"
                seg_spec=Path(cfg["runtime"])/f"seed{job['seed']}_{phase}_{k:04d}.txt"
                with seg_spec.open("x") as f:
                    f.write("\n".join(ids_segment)+"\n")
                env_python=[cfg["python"],"-B"]
                run=env_python+[cfg["entry"],"--model","ndpnet","--seed",str(job["seed"]),
                    "--checkpoint",job["checkpoint"],"--inputs",str(Path(cfg["input_index"]).parent),
                    "--output",str(seg_dir),"--arms",arms,"--windows",str(seg_spec),"--device","cuda:0"]
                verify=env_python+[cfg["check"][phase],"--index",cfg["input_index"],"--windows",str(seg_spec),
                    "--segment",str(seg_dir),"--seed",str(job["seed"]),"--checkpoint-sha",job["checkpoint_sha"],
                    "--entry-sha",cfg["sha256"][cfg["entry"]]]
                if phase=="zero":
                    verify+=["--original",job["original"]]
                x=call_seg({"command":run,"verify":verify,"windows_file":str(seg_spec)},sample)
                assert x["seed"]==job["seed"] and x["windows"]==len(ids_segment)
                totals.update(x["rows"])
                observed+=x["windows"]
            assert observed==5858 and dict(totals)==cfg["totals"][phase]
            log("NDP_NOISE_PHASE_PASS",seed=job["seed"],phase=phase,windows=observed,rows=totals)

parser=argparse.ArgumentParser()
parser.add_argument("--config",required=True)
parser.add_argument("--release",required=True)
parser.add_argument("--release-sha",required=True)
a=parser.parse_args()
if __name__=="__main__":
    execute(json.loads(Path(a.config).read_text()),a)

