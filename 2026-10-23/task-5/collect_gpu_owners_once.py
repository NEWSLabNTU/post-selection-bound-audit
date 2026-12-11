import hashlib
import json
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(r"D:\Codex\2026-10-23\task-5\task_D_batch6_recovery_approval_final_v0_2\execution_01")
STAMP = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
OUT = BASE / ("gpu_owner_snapshot_" + STAMP)
OUT.mkdir(exist_ok=False)
SSH = [
    "ssh", "-i", r"C:\Users\12254\.ssh\id_ed25519",
    "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
    "-o", r"UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts",
    "-o", "HostKeyAlgorithms=ssh-ed25519", "-o", "ConnectTimeout=15",
    "thsxw@10.4.42.243",
]
REMOTE = r'''
import json,re,subprocess,time
n=subprocess.run(['nvidia-smi'],capture_output=True,text=True)
pids=[]
for line in n.stdout.splitlines():
 m=re.match(r'^\|\s+\d+\s+\S+\s+\S+\s+(\d+)\s+',line)
 if m:pids.append(int(m.group(1)))
pids=sorted(set(pids))
ps=subprocess.run(['ps','-o','pid=,user=,uid=,comm=,etime=','-p',','.join(map(str,pids))],capture_output=True,text=True) if pids else None
print(json.dumps({'server_ns':time.time_ns(),'nvidia_exit':n.returncode,'nvidia_stdout':n.stdout,'nvidia_stderr':n.stderr,'gpu_pids':pids,'ps_exit':None if ps is None else ps.returncode,'ps_stdout':'' if ps is None else ps.stdout,'ps_stderr':'' if ps is None else ps.stderr},sort_keys=True))
'''
started = time.time_ns()
raw_out = OUT / "raw.stdout.json"
raw_err = OUT / "raw.stderr.txt"
with raw_out.open("xb") as out, raw_err.open("xb") as err:
    p = subprocess.Popen(
        SSH + ["env PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= /usr/bin/python3 -B -"],
        stdin=subprocess.PIPE, stdout=out, stderr=err,
    )
    p.communicate(REMOTE.encode("utf-8"))
finished = time.time_ns()
meta = {
    "local_started_utc": datetime.fromtimestamp(started / 1e9, timezone.utc).isoformat(),
    "local_finished_utc": datetime.fromtimestamp(finished / 1e9, timezone.utc).isoformat(),
    "exit_code": p.returncode,
    "remote_body_sha256": hashlib.sha256(REMOTE.encode()).hexdigest(),
}
(OUT / "QUERY_EXIT.json").write_text(json.dumps(meta, indent=2, sort_keys=True), encoding="utf-8")
manifest=[]
for q in sorted(OUT.iterdir()):
    if q.is_file() and q.name != "SHA256_MANIFEST.json":
        manifest.append({"path":q.name,"bytes":q.stat().st_size,"sha256":hashlib.sha256(q.read_bytes()).hexdigest()})
(OUT / "SHA256_MANIFEST.json").write_text(json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")
print(json.dumps({"output":str(OUT),"exit_code":p.returncode,"files":manifest},ensure_ascii=False,indent=2))
raise SystemExit(p.returncode)
