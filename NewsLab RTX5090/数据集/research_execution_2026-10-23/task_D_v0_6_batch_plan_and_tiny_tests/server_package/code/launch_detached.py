#!/usr/bin/env python3
import json, os, subprocess
from pathlib import Path

root=Path("/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10")
if not root.is_dir():
    raise SystemExit("isolation root missing")
(root/"logs").mkdir(exist_ok=True)
pid_path=root/"logs/controller.pid"
if pid_path.exists() or (root/"logs/controller.exitcode").exists():
    raise SystemExit("refuse existing controller state")
stdout=(root/"logs/controller.stdout").open("xb", buffering=0)
stderr=(root/"logs/controller.stderr").open("xb", buffering=0)
with open(os.devnull,"rb") as stdin:
    proc=subprocess.Popen(["bash",str(root/"run_all.sh")],cwd=str(root),stdin=stdin,stdout=stdout,stderr=stderr,start_new_session=True,close_fds=True)
pid_path.write_text(str(proc.pid)+"\n",encoding="ascii")
print(json.dumps({"status":"STARTED","pid":proc.pid,"stdin":"/dev/null","stdout":str(root/"logs/controller.stdout"),"stderr":str(root/"logs/controller.stderr"),"start_new_session":True}))
