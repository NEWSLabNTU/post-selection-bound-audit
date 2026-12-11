#!/usr/bin/env python3
"""One-shot, identity-bound recording-boundary stop watcher."""
import argparse, hashlib, json, os, pathlib, signal, sys, time

def fsync_jsonl(path, row):
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), **row}, sort_keys=True) + "\n")
        f.flush(); os.fsync(f.fileno())

def proc(pid, expected_start, root):
    d = pathlib.Path("/proc") / str(pid)
    if not d.exists(): return None
    s = (d / "stat").read_text().split()
    uid = next(x for x in (d / "status").read_text().splitlines() if x.startswith("Uid:")).split()[1]
    cmd = (d / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
    if int(s[21]) != expected_start or int(uid) != os.getuid() or "gate_s_full_launcher.py" not in cmd or str(root) not in cmd:
        raise RuntimeError("target identity changed")
    return {"state": s[2], "start": int(s[21]), "uid": uid, "cmd": cmd}

def wait_state(pid, expected_start, root, states, seconds=10):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        p = proc(pid, expected_start, root)
        if p is None or p["state"] in states: return p
        time.sleep(.02)
    raise RuntimeError("target did not enter expected state")

def read_events(path):
    rows=[]
    for line in path.read_text(errors="replace").splitlines():
        try: rows.append(json.loads(line))
        except json.JSONDecodeError: pass
    return rows

def clean_boundary(root, complete):
    runtime=root/"runtime/gate_s_full_v0_1"
    writer=root/"data/scenarionet/nuplan_train_dev_v2_full_v0_1"
    rows=read_events(runtime/"run_events.jsonl")
    tail=rows[-1] if rows else None
    state=json.loads((writer/"budget_state.json").read_text())
    staging=writer/".staging"
    entries=sorted(p.name for p in staging.iterdir()) if staging.is_dir() else []
    rid=str(complete.get("recording_id")); published=state.get("published",{})
    manifest=writer/"published"/rid/"recording_manifest.json"
    checks={
        "tail_is_target_complete": bool(tail and tail.get("event")=="recording_complete" and tail.get("ordinal")==complete.get("ordinal") and tail.get("recording_id")==rid),
        "reservations_empty": not state.get("reservations"),
        "staging_empty": not entries,
        "published_in_ledger": rid in published,
        "manifest_exists": manifest.is_file(),
    }
    return all(checks.values()), checks, len(published), entries, tail

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--root",type=pathlib.Path,required=True); ap.add_argument("--pid",type=int,required=True); ap.add_argument("--start",type=int,required=True)
    a=ap.parse_args(); root=a.root.resolve(); runtime=root/"runtime/gate_s_full_v0_1"; events=runtime/"run_events.jsonl"
    log=runtime/"boundary_stop_watcher.jsonl"; receipt=runtime/"boundary_stop_receipt.json"
    lock=runtime/"boundary_stop_watcher.lock"
    fd=os.open(lock,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,f"pid={os.getpid()}\n".encode()); os.fsync(fd)
    try:
        p=proc(a.pid,a.start,root)
        if not p or p["state"] not in ("T","t"): raise RuntimeError("target is not stopped at arm time")
        baseline=read_events(events); baseline_complete=max((int(x["ordinal"]) for x in baseline if x.get("event")=="recording_complete"),default=0)
        fsync_jsonl(log,{"action":"ARMED","target_pid":a.pid,"target_start":a.start,"baseline_complete_ordinal":baseline_complete,"events_size":events.stat().st_size})
        os.kill(a.pid,signal.SIGCONT); fsync_jsonl(log,{"action":"SIGCONT","reason":"resume current recording after watcher armed"})
        seen=baseline_complete
        while True:
            p=proc(a.pid,a.start,root)
            if p is None: raise RuntimeError("target exited before boundary watcher termination")
            rows=read_events(events)
            candidates=[x for x in rows if x.get("event")=="recording_complete" and int(x.get("ordinal",0))>seen]
            if not candidates:
                time.sleep(.02); continue
            complete=min(candidates,key=lambda x:int(x["ordinal"])); seen=int(complete["ordinal"])
            os.kill(a.pid,signal.SIGSTOP); stopped=wait_state(a.pid,a.start,root,{"T","t"})
            if stopped is None: raise RuntimeError("target exited during SIGSTOP confirmation")
            clean,checks,published_count,staging_entries,tail=clean_boundary(root,complete)
            fsync_jsonl(log,{"action":"SIGSTOP_BOUNDARY_CHECK","complete":complete,"checks":checks,"published_count":published_count,"staging_entries":staging_entries,"tail":tail})
            if not clean:
                os.kill(a.pid,signal.SIGCONT); fsync_jsonl(log,{"action":"SIGCONT","reason":"boundary not clean; wait for next complete","after_ordinal":seen})
                continue
            # SIGINT is inherited ignored in this nohup run. SIGTERM is default.
            os.kill(a.pid,signal.SIGTERM); fsync_jsonl(log,{"action":"SIGTERM","reason":"clean committed boundary; SIGINT ignored"})
            os.kill(a.pid,signal.SIGCONT); fsync_jsonl(log,{"action":"SIGCONT","reason":"deliver pending SIGTERM"})
            exited=wait_state(a.pid,a.start,root,set(),seconds=60)
            if exited is not None: raise RuntimeError("target did not exit after SIGTERM+SIGCONT")
            final=None
            for _ in range(300):
                f=runtime/"final_exit_code"
                if f.is_file(): final=f.read_text().strip(); break
                time.sleep(.1)
            state=json.loads((root/"data/scenarionet/nuplan_train_dev_v2_full_v0_1/budget_state.json").read_text())
            result={"schema":"boundary-stop-receipt-v1","last_complete":complete,"published_count":len(state.get("published",{})),"reservations":state.get("reservations",{}),"staging_entries":sorted(p.name for p in (root/"data/scenarionet/nuplan_train_dev_v2_full_v0_1/.staging").iterdir()),"final_exit_code":final,"events_tail":read_events(events)[-4:],"target_exited":True}
            tmp=receipt.with_suffix(".json.tmp")
            with tmp.open("x") as f: json.dump(result,f,indent=2,sort_keys=True);f.write("\n");f.flush();os.fsync(f.fileno())
            os.replace(tmp,receipt); d=os.open(runtime,os.O_RDONLY);os.fsync(d);os.close(d)
            fsync_jsonl(log,{"action":"COMPLETE","receipt":str(receipt),"final_exit_code":final,"published_count":result["published_count"]})
            return 0
    except BaseException as e:
        fsync_jsonl(log,{"action":"WATCHER_FAILED","error":type(e).__name__,"message":str(e)[:2000]})
        raise
    finally:
        os.close(fd)

if __name__=="__main__": raise SystemExit(main())
