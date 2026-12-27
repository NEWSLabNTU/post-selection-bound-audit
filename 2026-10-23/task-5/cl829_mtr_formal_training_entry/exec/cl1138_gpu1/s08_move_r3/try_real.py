"""computed() on a saved reading of 241. usage: python -I -B try_real.py READING"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import move_count as M, drive_s08 as D
t = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace"); r = M.parse(t)
print("REAL STEP06 %d NEND06 %d DONE06 %s" % (len(r["STEP06"]), len(r["NEND06"]), r["DONE06"]))
for g, (p, s) in M.computed(dict(r, DONE06=["x ZQ_ROW_DONE zero 06 " + k for k in M.SEG])).items(): print("REAL segment %s: %d passes in %.0f s of finished steps, %.1f per s ; a whole segment has %d" % (g, p, s, p / s, M.ZERO[g]))
print("REAL", M.main(r, r, dict(r, STOP_ALL=["none"]))); print("REAL DRIVE", D.decide(t))
