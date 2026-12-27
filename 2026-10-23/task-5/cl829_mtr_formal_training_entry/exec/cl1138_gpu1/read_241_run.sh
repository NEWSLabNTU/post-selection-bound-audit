# CL1149: reading only, ends at once. The state of seed 06 on 241: waiter, then run.
/usr/bin/python3 -I -S -B - /home/thsxw/mtr_formal_241/cl1138_gpu1 <<'PY'
"""CL1149: one line about the waiter and the run of seed 06 on 241, from the files of cl1138_gpu1 only (the state of the Wayformer 07 chain is the one the waiter wrote down itself).
usage: python3 -I -S -B status_241.py ROOT      STATUS WAITING = nothing to report; every other word is reported."""
import json
import os
import re
import sys
from pathlib import Path

R = Path(sys.argv[1])
text = lambda p: (R / p).read_text(errors="replace") if (R / p).exists() else ""
w, q = text("wait.log"), text("run_s06/queue.log")
looks = [json.loads(x) for x in text("wait_decisions.jsonl").splitlines()[-10:] if x.endswith("}")]
pid = re.search(r"W_ARMED pid (\d+)", w)
alive = bool(pid) and os.path.exists("/proc/" + pid.group(1))
seen = [(x["seen"].get("chain"), x["seen"].get("chain_programs")) for x in looks]
if q:
    bad = [x for x in q.splitlines() if re.search(r"ZQ_STOP|ZQ_REPORT|ZQ_SPACE_LOW|ZQ_LEFT|ZQ_FILE_ERROR|RUN_REFUSED", x)]
    end = re.search(r"RUN_241_END rc (\d+)", q)
    s = "RUN_STOPPED" if bad or (end and end.group(1) != "0") else "RUN_FINISHED" if end else "RUNNING"
    s += " rows done %d | %s" % (q.count("ZQ_ROW_DONE"), (bad or q.splitlines())[-1][:300])
elif re.search("W_REFUSED|W_LIMIT|W_NOT_CONFIRMED", w):
    s = "WAITER_ENDED_WITHOUT_START | " + w.splitlines()[-1][:300]
elif "W_STARTED" in w:
    s = "STARTED_NO_LOG_YET | " + w.splitlines()[-1][:300]
elif not alive:
    s = "WAITER_NOT_ALIVE"
elif len(seen) >= 3 and all(c == "no EXIT.json" and n == 0 for c, n in seen[-3:]):
    s = "CHAIN_GONE_WITHOUT_END_MARK"
elif seen and seen[-1][0] not in ("no EXIT.json", "completed", None):
    s = "CHAIN_ENDED_" + str(seen[-1][0])
elif len(seen) == 10 and all(c == "completed" for c, _ in seen):
    s = "CHAIN_COMPLETED_BUT_HELD_BACK"
else:
    s = "WAITING"
print("STATUS", s, "| last look", json.dumps(looks[-1], sort_keys=True) if looks else "none", flush=True)
PY
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; echo "READ $(date -Iseconds)"; tail -n 4 "$R/wait.log" | cut -c1-320; [ -e "$R/run_s06/queue.log" ] && tail -n 12 "$R/run_s06/queue.log" | cut -c1-320
nvidia-smi -i 1 --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; echo READ_END
