"""Test stand-in only: the lines of read_move_241.sh in one python process (on the PC the shell script needs 10 s). usage: python -I fast_read.py CL1138_FOLDER"""
import hashlib, re, sys, time
from pathlib import Path
R = Path(sys.argv[1]); out = []; L = lambda p: p.read_text(errors="replace").splitlines() if p.is_file() else []
for w in ("", "_gpu0", "_gpu1b"): out += ["ZQ%s " % w + x[:300] for x in L(R / ("run_s06" + w) / "queue.log") if re.search(r" ZQ_(CLAIMED|NO_ROW|DONE|STOP) |^RUN_241_" + ("END" if not w else ""), x)]
for w in ("", "_gpu0", "_gpu1b"):
    D = R / ("run_s06" + w); q = L(D / "queue.log"); out += ["STEP06 run_s06%s " % w + x[:110] for x in q if re.search(r" ZQ_(STEP|STEP_END) 06_seg_[0-9]+_[0-9]+ ", x)] + ["DONE06 " + x for x in q if " ZQ_ROW_DONE zero 06 " in x]
    for l in sorted((D / "logs").glob("06_seg_[0-9]*_[0-9][0-9].log")) if q else []:
        if "hostcheck" not in l.name: out += ["NEND06 run_s06%s %s " % (w, l.name) + x for x in L(l) if x.startswith("NOISE_END ")][-1:]
out += ["WAIT08 " + x[:400] for x in L(R / "s08/wait.log")[-5:]] + ["RUN08 " + x[:500] for x in L(R / "s08/run_s08/queue.log")]
if (R / "s08/ROWS_S08.json").is_file(): out.append("ROWS08 " + hashlib.sha256((R / "s08/ROWS_S08.json").read_bytes()).hexdigest())
print("\n".join(out + ["NOW08 %d" % time.time(), "READ_END " + time.strftime("%Y-%m-%dT%H:%M:%S%z")]))
