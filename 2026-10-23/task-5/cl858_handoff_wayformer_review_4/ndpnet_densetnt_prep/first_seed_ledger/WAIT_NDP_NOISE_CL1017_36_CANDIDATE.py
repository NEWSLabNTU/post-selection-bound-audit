"""Candidate supervisor; staging the file does not authorize running it."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import math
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

def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode()

def exclusive(path,obj):
    with Path(path).open("xb") as f:
        f.write(canonical(obj)); f.flush(); os.fsync(f.fileno())

def claim(root, sid, ids, slot):
    assert re.fullmatch(r"[a-zA-Z0-9_]+",sid),sid
    p=Path(root)/f"{sid}.claim.json"
    exclusive(p,dict(segment=sid,slot=slot,windows_sha256=hashlib.sha256(canonical(ids)).hexdigest(),
                     windows=len(ids),claimed_utc=datetime.now(timezone.utc).isoformat()))
    return p

def complete(root,sid,ids,products,rows,wall_seconds,peak_mib,total_bytes):
    c=Path(root)/f"{sid}.claim.json"
    assert c.is_file() and peak_mib>=0 and wall_seconds>0
    p=Path(root)/f"{sid}.done.json"
    exclusive(p,dict(segment=sid,slot=json.loads(c.read_text())["slot"],claim_sha256=sha(c),
                     windows_sha256=hashlib.sha256(canonical(ids)).hexdigest(),windows=len(ids),
                     products_sha256=products,rows=rows,seconds=wall_seconds,peak_mib=peak_mib,total_bytes=total_bytes,
                     completed_utc=datetime.now(timezone.utc).isoformat()))
    return confirmed(root,sid,ids,products,rows)

def confirmed(root,sid,ids,products,rows,path=None):
    c=Path(root)/f"{sid}.claim.json"
    item=json.loads((path or Path(root)/f"{sid}.done.json").read_text())
    expected={"segment":sid,"slot":json.loads(c.read_text())["slot"],"claim_sha256":sha(c),
              "windows_sha256":hashlib.sha256(canonical(ids)).hexdigest(),"windows":len(ids),
              "products_sha256":products,"rows":rows}
    assert set(item)==set(expected)|{"seconds","peak_mib","total_bytes","completed_utc"}
    assert all(item[k]==v for k,v in expected.items()),sid
    assert isinstance(item["slot"],int) and item["slot"]>=1
    assert math.isfinite(item["seconds"]) and item["seconds"]>0
    assert type(item["peak_mib"]) is int and item["peak_mib"]>=0
    assert type(item["total_bytes"]) is int and item["total_bytes"]>0
    assert datetime.fromisoformat(item["completed_utc"]).tzinfo is not None
    return item

def gpu_mem(uuid):
    head=["nvidia-smi","-i",uuid]
    free=int(subprocess.check_output(head+["--query-gpu=memory.free","--format=csv,noheader,nounits"],text=True).strip())
    pids=subprocess.check_output(head+["--query-compute-apps=pid,used_memory","--format=csv,noheader,nounits"],text=True)
    mem={}
    for line in pids.splitlines():
        pid,mib=map(int,line.split(","))
        mem[pid]=mib
    return free,mem

def cpu_available():
    def values():
        x=list(map(int,Path("/proc/stat").read_text().splitlines()[0].split()[1:9]))
        return sum(x),x[3]+x[4]
    n=len(os.sched_getaffinity(0))
    q=Path("/sys/fs/cgroup/cpu.max")
    if q.is_file():
        cap,period=q.read_text().split()
        if cap!="max": n=min(n,int(cap)/int(period))
    else:
        q=Path("/sys/fs/cgroup/cpu/cpu.cfs_quota_us")
        if q.is_file() and int(q.read_text())>0:
            n=min(n,int(q.read_text())/int(q.with_name("cpu.cfs_period_us").read_text()))
    a,b=values()
    time.sleep(.35)
    c,d=values()
    return min(n*(d-b)/max(1,c-a),max(0,n-os.getloadavg()[0]))

def per_arm(stage, windows, table):
    n=sum(len(table[w]["roster"])-1 for w in windows)
    draws=sum((len(table[w]["roster"])-1)*len(table[w]["outside"]) for w in windows)
    if stage=="zero":
        return {"N1_0":draws,"N1b_0":draws,"N2_0":len(windows)+2*n+draws}
    return {"N1_0.1":draws,"N1b_0.1":draws,"N2_0.01":len(windows)+n+draws,"N2_0.1":len(windows)+n+draws}

def run_block(cfg,job,stage,k,windows,slot,table,live_pid):
    start=time.monotonic()
    rt=Path(cfg["runtime"])
    sid=f"seed{job['seed']}_{stage}_{k:04d}"
    claim(rt,sid,windows,slot)
    log("NDP_NOISE_CLAIM",segment=sid,slot=slot,windows=len(windows))
    spec=rt/f"{sid}.txt"
    with spec.open("x") as f: f.write("\n".join(windows)+"\n")
    out=Path(job["out"])/stage/f"{k:04d}"
    entry=cfg["entry"]; index=cfg["input_index"]; py=[cfg["python"],"-B"]
    run=py+[entry,"--model","ndpnet","--seed",str(job["seed"]),"--checkpoint",job["checkpoint"],
            "--inputs",str(Path(index).parent),"--output",str(out),"--arms",cfg["arms"][stage],
            "--windows",str(spec),"--device","cuda:0"]
    verify=py+[cfg["check"][stage],"--index",index,"--windows",str(spec),"--segment",str(out),
               "--seed",str(job["seed"]),"--checkpoint-sha",job["checkpoint_sha"],"--entry-sha",cfg["sha256"][entry]]
    if stage=="zero": verify+=["--original",job["original"]]
    peak=0
    with (rt/f"{sid}.log").open("x") as lf:
        p=subprocess.Popen(run,stdout=lf,stderr=subprocess.STDOUT)
        live_pid[slot]=p.pid
        while p.poll() is None:
            try:
                _,m=gpu_mem(cfg["gpu_uuid"])
                peak=max(peak,m.get(p.pid,0))
            except (OSError,ValueError,subprocess.SubprocessError):
                pass
            try: p.wait(timeout=2)
            except subprocess.TimeoutExpired: pass
        assert p.returncode==0,(sid,p.returncode)
    chk=json.loads(subprocess.check_output(verify,env=dict(os.environ,CUDA_VISIBLE_DEVICES=""),text=True))
    products=json.loads((out/"receipt.json").read_text())
    expected=per_arm(stage,windows,table)
    assert chk["status"]=="PASS" and chk["seed"]==job["seed"] and chk["windows"]==len(windows)
    assert chk["rows"]==expected,{sid:chk}
    proof=complete(rt,sid,windows,sha(out/"receipt.json"),expected,time.monotonic()-start,peak,
                   sum(v["sqlite_bytes"] for v in products["arms"].values()))
    log("NDP_NOISE_SEGMENT_PASS",segment=sid,slot=slot,peak_mib=peak,
        actions=sum(expected.values()),seconds=proof["seconds"],actions_per_second=sum(expected.values())/proof["seconds"])
    return proof

def next_block(jobs, ready, states):
    # Prefer the first currently eligible stage. A blocked positive may yield to a ready next zero.
    for j in jobs:
        seed=j["seed"]
        if not ready[seed]: continue
        for stage in ("zero","positive"):
            if stage=="positive" and not states[seed,"zero"]["passed"]:
                continue
            s=states[seed,stage]
            if s["next"]<s["count"]:
                return j,stage,s
    return None

def execute(cfg, parsed):
    rel=Path(parsed.release)
    assert sha(rel)==parsed.release_sha,"release bytes changed"
    a=json.loads(rel.read_text())
    assert a["config_sha256"]==sha(parsed.config) and a["supervisor_sha256"]==sha(__file__) and a["approved"] is True
    bound_items(cfg)
    os.environ.update(cfg["env"])
    idx=[json.loads(x) for x in Path(cfg["input_index"]).read_text().splitlines()]
    table={x["window_id"]:x for x in idx}
    ids=[x["window_id"] for x in idx]
    assert len(ids)==len(table)==5858
    for stage,slices in cfg["slices"].items():
        assert [w for ids_part in slices for w in ids_part]==ids
        assert per_arm(stage,ids,table)==cfg["totals"][stage]
    s07,s08=cfg["main07"],cfg["main08"]
    pitch=cfg["poll_seconds"]
    end=time.monotonic()+cfg["wait_limit_seconds"]
    worker08=None
    while time.monotonic()<end:
        if exact_exit(s07):
            free,mem=gpu_mem(cfg["gpu_uuid"])
            own=[pid for pid in mem if identify(pid,cfg["worker08_exact_argv_tokens"])]
            if len(mem)==1 and len(own)==1:
                worker08=own[0];break
            if exact_exit(s08):
                raise RuntimeError("08 terminal before authorized handoff; report")
        time.sleep(pitch)
    else: raise RuntimeError("handoff expired")
    jobs=cfg["seeds"]
    assert [j["seed"] for j in jobs]==[20261006,20261007,20261008]
    rt=Path(cfg["runtime"])
    exclusive(cfg["start_token"],dict(release_sha256=parsed.release_sha))
    log("NDP_NOISE_ARMED",release_sha256=parsed.release_sha)
    pol=cfg["parallel"]
    states={(j["seed"],stage):dict(next=0,count=len(cfg["slices"][stage]),done=0,totals=Counter(),
                                    passed=False,bytes=0) for j in jobs for stage in ("zero","positive")}
    total=sum(sum(polarm.values()) for polarm in cfg["totals"].values())*len(jobs)
    t0=None; last=None; prev08=None; prev_total=0; finished=0; peak=0; cap=pol["with08"]
    stop=None; paused=False; disk_ready=set(); disk_deferred=set(); active={}; live_pid={}; first=False
    with ThreadPoolExecutor(max_workers=pol["after08"]) as pool:
        while True:
            for f,(j,stage,slot,k) in list(active.items()):
                if not f.done(): continue
                del active[f]
                live_pid.pop(slot,None)
                st=states[j["seed"],stage]
                try:
                    x=f.result()
                    st["done"]+=1;st["bytes"]+=x["total_bytes"];st["totals"].update(x["rows"])
                    finished+=sum(x["rows"].values());peak=max(peak,x["peak_mib"])
                    if st["done"]==st["count"]:
                        assert dict(st["totals"])==cfg["totals"][stage]
                        st["passed"]=True
                        log("NDP_NOISE_PHASE_PASS",seed=j["seed"],phase=stage,rows=st["totals"])
                except Exception as e:
                    stop="segment failed"
                    log("NDP_NOISE_STOP",reason=stop,slot=slot,error=repr(e))
            if finished==total: 
                log("NDP_NOISE_ALL_PASS",actions=finished);return 0
            if stop:
                if not active: return 2
                time.sleep(1);continue
            done08=exact_exit(s08)
            if done08:
                paused=False;cap=pol["after08"]
            now=time.monotonic()
            if last is not None and now-last>=3600:
                elapsed=now-last
                rate=(finished-prev_total)/elapsed
                nleft=total-finished
                eta=time.time()+nleft/rate if rate>0 else None
                log("NDP_NOISE_ONE_HOUR",actions=finished-prev_total,elapsed=elapsed,
                    aggregate_actions_per_second=rate,remaining=nleft,
                    eta_utc=datetime.fromtimestamp(eta,timezone.utc).isoformat() if eta else None)
                if not done08:
                    if identify(worker08,cfg["worker08_exact_argv_tokens"]):
                        w,c=counter(s08);assert c>=prev08
                        rate08=(c-prev08)/elapsed
                        prev08=c
                        if rate08<pol["floor08"]:
                            # Base reduction on the number actually in flight if admission set a lower cap.
                            current=max(1,min(cap,max(len(active),pol["last_admitted"])))
                            if current>1: cap=current-1
                            else: cap=1;paused=True
                        log("NDP08_ONE_HOUR",rate=rate08,elapsed=elapsed,cap=cap,paused=paused)
                    else:
                        paused=True;log("NDP08_IDENTITY_UNVERIFIED",paused=True)
                if first and (eta is None or eta>pol["deadline_epoch"]):
                    log("NDP_NOISE_FORECAST_LATE",aggregate_actions_per_second=rate,remaining=nleft,
                        eta_utc=datetime.fromtimestamp(eta,timezone.utc).isoformat() if eta else None,current_workers=len(active))
                first=False;last=now;prev_total=finished;pol["last_admitted"]=0
                if stop: continue
            ready={20261006:True,20261007:True,20261008:done08}
            nxt=next_block(jobs,ready,states)
            if not paused and nxt is not None and len(active)<cap:
                j,stage,st=nxt
                free,mem=gpu_mem(cfg["gpu_uuid"])
                if done08 or identify(worker08,cfg["worker08_exact_argv_tokens"]):
                    model_peak=peak or pol["ledger_proxy_mib"]
                    margin=max(pol["min_margin_mib"],math.ceil(model_peak*pol["margin_fraction"]))
                    idle=cpu_available()
                    reserved=sum(max(0,model_peak-mem.get(live_pid.get(rec[2]),0)) for rec in active.values())
                    # Require completed real-noise peak evidence before any extra concurrent process.
                    if (not active or peak>0) and free-reserved>=model_peak+margin and idle>=1:
                        seed=j["seed"]
                        if seed not in disk_ready:
                            f=os.statvfs(j["storage_root"])
                            reserve=j["required_free_at_start_bytes"]
                            for other in jobs:
                                key=other["seed"]
                                if key in disk_ready and other["storage_root"]==j["storage_root"] and key!=seed and not states[key,"positive"]["passed"]:
                                    used=sum(states[key,q]["bytes"] for q in ("zero","positive"))
                                    reserve+=max(0,other["required_free_at_start_bytes"]-used)
                            if f.f_bavail*f.f_frsize<reserve:
                                if active:
                                    if seed not in disk_deferred:
                                        log("NDP_NOISE_DISK_ADMISSION_DEFERRED",seed=seed,required_bytes=reserve)
                                        disk_deferred.add(seed)
                                    time.sleep(1);continue
                                stop="disk reserve not met"
                                log("NDP_NOISE_STOP",reason=stop,seed=seed,required_bytes=reserve);continue
                            disk_ready.add(seed)
                            disk_deferred.discard(seed)
                        k=st["next"]+1
                        slot=next(i for i in range(1,pol["after08"]+1) if i not in {x[2] for x in active.values()})
                        if last is None:
                            last=time.monotonic();t0=last;first=True
                            if not done08: prev08=counter(s08)[1]
                        st["next"]=k
                        f=pool.submit(run_block,cfg,j,stage,k,cfg["slices"][stage][k-1],slot,table,live_pid)
                        active[f]=(j,stage,slot,k)
                        pol["last_admitted"]=max(pol["last_admitted"],len(active))
                        log("NDP_NOISE_ADMIT",slot=slot,k=len(active),cap=cap,free_mib=free,
                            peak_basis_mib=model_peak,margin_mib=margin,pending_reserve_mib=reserved,idle_cores=idle)
                elif not active:
                    log("NDP_NOISE_STOP",reason="active 08 process identity is missing or changed")
                    return 2
            time.sleep(1 if active else min(pitch,10))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--config",required=True)
    p.add_argument("--release",required=True)
    p.add_argument("--release-sha",required=True)
    a=p.parse_args()
    sys.exit(execute(json.loads(Path(a.config).read_text()),a))

