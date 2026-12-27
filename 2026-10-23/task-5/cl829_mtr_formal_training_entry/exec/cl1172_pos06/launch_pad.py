"""Runs pad_tail.py with the environment zero_queue.py gives its programs, on the card of CONFIG_POS06.json, after its card rule. usage: /usr/bin/python3 -I -B launch_pad.py FOLDER"""
import json, subprocess, sys
from pathlib import Path
P = Path(sys.argv[1])
sys.path.insert(0, str(P / "pkg"))
import zero_queue as Q
c = json.loads((P / "pkg/CONFIG_POS06.json").read_bytes())
(P / "pad").mkdir()
c["work"] = str(P / "pad")
q = Q.Queue("241pad", c)
q.card(0)
with open(P / "pad/pad.log", "xb") as f:
    rc = subprocess.run(q.argv("06", P / "pad_tail.py", [], False), cwd=c["runtime"]["06"], env=q.env("06", {"LOOK_RUNTIME": c["runtime"]["06"], "LOOK_STEP": "29", "LOOK_OUT": str(P / "pad/PAD.txt")}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
q.log("PAD_RC", rc)
sys.exit(rc)
