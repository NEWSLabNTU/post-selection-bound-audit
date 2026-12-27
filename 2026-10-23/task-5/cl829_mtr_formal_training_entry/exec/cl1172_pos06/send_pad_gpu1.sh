set -eu
# 241: the measurement for the last batches (CL1172 section 1 item 5) on GPU1 beside the twin, in tmux; own folder, no labels, deletes nothing, no signal
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; [ ! -e launch_pad_gpu1.py ]; [ ! -e pad ]
cat > launch_pad_gpu1.py <<'PY'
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
PY
tmux new-session -d -s mtr06_pad -c $X/pos06 "/usr/bin/python3 -I -B launch_pad_gpu1.py $X/pos06 2>&1 | tee pad_job.log"
ps -o pid,etime,args -u thsxw | grep "cl1005_multiobj/[w]omd" | cut -c1-260; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
sleep 60; cat pad_job.log; tail -n 3 pad/pad.log | cut -c1-300; head -n 12 pad/PAD.txt | cut -c1-420; tail -n 2 job.log | cut -c1-200; tail -n 2 $X/run_s06/queue.log | cut -c1-200; echo "SEND_END $(date -Iseconds)"
