"""What drive_s08.py would decide on a saved reading; and on the same reading after the paused instance 241g0 ended by its limit. usage: python -I -B try_decide.py READING"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cl1138_gpu1/s08_move_r2"))
import drive_s08 as D
t = Path(sys.argv[1]).read_text(encoding="utf-8")
print(D.decide(t))
zq = [k for k, x in enumerate(t.splitlines()) if x.startswith("ZQ ")]
L = t.splitlines(); L.insert(zq[-1] + 1, "ZQ 2026-12-14T17:24:00+0800 ZQ_STOP the card, the space or HOLD did not let the next step start for 21600 s : report")
print(D.decide("\n".join(L)))
