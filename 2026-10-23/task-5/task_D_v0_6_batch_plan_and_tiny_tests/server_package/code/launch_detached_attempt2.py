#!/usr/bin/env python3
import json, os, subprocess
from pathlib import Path
root=Path("/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10")
if not root.is_dir(): raise SystemExit("isolation root missing")
pid_path=root/"logs/attempt2_controller.pid"
if pid_path.exists() or (root/"logs/attempt2_controller.exitcode").exists(): raise SystemExit("refuse existing attempt2 state")
stdout=(root/"logs/attempt2_controller.stdout").open("xb",buffering=0)
stderr=(root/"logs/attempt2_controller.stderr").open("xb",buffering=0)
with open(os.devnull,"rb") as stdin:
    proc=subprocess.Popen(["bash",str(root/"run_attempt2.sh")],cwd=str(root),stdin=stdin,stdout=stdout,stderr=stderr,start_new_session=True,close_fds=True)
pid_path.write_text(str(proc.pid)+"\n",encoding="ascii")
print(json.dumps({"status":"STARTED","attempt":2,"pid":proc.pid,"stdin":"/dev/null","stdout":str(root/"logs/attempt2_controller.stdout"),"stderr":str(root/"logs/attempt2_controller.stderr"),"start_new_session":True}))
