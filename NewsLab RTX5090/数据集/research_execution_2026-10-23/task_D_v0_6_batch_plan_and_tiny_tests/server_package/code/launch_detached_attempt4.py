#!/usr/bin/env python3
import json
import os
import subprocess
from pathlib import Path


parent = Path("/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10")
root = parent / "attempt4"
if root.exists():
    raise SystemExit("refuse existing attempt4 root")
root.mkdir()
(root / "logs").mkdir()
out = (root / "logs/controller.stdout").open("xb", buffering=0)
err = (root / "logs/controller.stderr").open("xb", buffering=0)
with open(os.devnull, "rb") as stdin:
    proc = subprocess.Popen(
        ["bash", str(parent / "run_attempt4.sh")],
        cwd=str(parent), stdin=stdin, stdout=out, stderr=err,
        start_new_session=True, close_fds=True,
    )
(root / "logs/controller.pid").write_text(str(proc.pid) + "\n", encoding="utf-8")
print(json.dumps({
    "status": "STARTED", "attempt": 4, "pid": proc.pid,
    "stdin": "/dev/null", "stdout": str(root / "logs/controller.stdout"),
    "stderr": str(root / "logs/controller.stderr"), "start_new_session": True,
}))
