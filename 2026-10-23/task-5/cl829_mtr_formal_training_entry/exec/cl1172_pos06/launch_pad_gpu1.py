"""Runs pad_tail.py with the environment zero_queue.py gives its programs, on GPU1 beside the certificate twin (card 0 is in use by the multi-object WOMD run); the folder pad is then taken, so run_gpu0.sh does not measure again. usage: /usr/bin/python3 -I -B launch_pad_gpu1.py FOLDER"""
import json, subprocess, sys
from pathlib import Path
P = Path(sys.argv[1])
sys.path.insert(0, str(P / "pkg"))
import zero_queue as Q
c = json.loads((P / "pkg/CONFIG_POS06.json").read_bytes())
(P / "pad").mkdir()
c.update(work=str(P / "pad"), gpu_uuid="GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581", dense_pattern=None)
q = Q.Queue("241pad", c)
q.card(0)
with open(P / "pad/pad.log", "xb") as f:
    rc = subprocess.run(q.argv("06", P / "pad_tail.py", [], False), cwd=c["runtime"]["06"], env=q.env("06", {"LOOK_RUNTIME": c["runtime"]["06"], "LOOK_STEP": "29", "LOOK_OUT": str(P / "pad/PAD.txt")}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
q.log("PAD_RC", rc)
sys.exit(rc)
