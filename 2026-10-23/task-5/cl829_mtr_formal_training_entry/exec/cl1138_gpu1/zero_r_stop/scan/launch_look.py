"""Runs tail_size.py with the environment zero_queue.py gives its programs (its own env(), config of 241 GPU1), in its own work folder. usage: /usr/bin/python3 -I -B launch_look.py FOLDER STEP"""
import json, subprocess, sys
from pathlib import Path
R = Path("/home/thsxw/mtr_formal_241/cl1138_gpu1")
sys.path.insert(0, str(R / "pkg"))
import zero_queue as Q
F = Path(sys.argv[1])
c = json.loads((R / "pkg/CONFIG_241.json").read_bytes())
c["work"] = str(F)
q = Q.Queue("241look", c)
assert q.free_mib() >= 12288
with open(F / "look.log", "xb") as f:
    rc = subprocess.run(q.argv("06", F / "tail_size.py", [], False), cwd=c["runtime"]["06"], env=q.env("06", {"LOOK_RUNTIME": c["runtime"]["06"], "LOOK_STEP": sys.argv[2], "LOOK_OUT": str(F / "LOOK.txt")}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
print("LOOK_RC", rc)
