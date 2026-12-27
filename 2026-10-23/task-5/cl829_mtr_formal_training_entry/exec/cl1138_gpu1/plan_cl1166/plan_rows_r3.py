"""CL1166 section 2 item 4, for the 80 positive noise rows alone (the zero rows wait for a ruling on check R): when the 45 shared rows nobody claimed and the own rows of 139 are computed,
if 241 takes n of the 21 curve rows of seed 06. Extrapolation from measured speeds, no measurement; 3600 s for preparing 241 are included.
usage: python -I -B plan_rows_r3.py V133(0 = stays stopped) V139 V241 LANES241 HH:MM"""
import heapq
import sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "s08_move"))
from move_count import SEG

v133, v139, v241, lanes = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
T0 = datetime(2026, 12, 14, *map(int, sys.argv[5].split(":")))
segs = list(SEG); low, high = segs[:4], segs[4:][::-1]; tab = low + high
curve = [2 * SEG[g][1] for a in (1, 2, 3) for g in tab]
reg = lambda g: SEG[g][0] + 2 * SEG[g][1]
own = [reg(g) for g in low[2:]] + [SEG[g][0] for _ in (7, 6) for g in low]
busy = max(0, reg(low[1]) / ((250 + v139) / 2) - (T0 - datetime(2026, 12, 14, 10, 45, 50)).total_seconds())
c06, c08 = curve[3:], curve
assert len(c06) + len(c08) == 45
hm = lambda s: (T0 + timedelta(seconds=s)).strftime("%m-%d %H:%M")


def end(n):
    mine, shared, mov = own[:], (c06[:21 - n] + c08), c06[21 - n:] if n else []
    free = [(busy, "139")] + ([(0, "133")] if v133 else []) + [(3600, "241")] * lanes
    heapq.heapify(free); last = {}
    while free:
        t, h = heapq.heappop(free)
        src = mov if h == "241" else mine if h == "139" and mine else shared
        if src:
            t += src.pop(0) / {"133": v133, "139": v139, "241": v241}[h] + 60
            last[h] = t; heapq.heappush(free, (t, h))
    return max(last.values()), last


base, best = end(0)[0], min(range(22), key=lambda n: end(n)[0])
print("PLAN 133 %s, 139 at %.0f, 241 at %.0f rows/s with %d places: all 80 rows computed %s without 241, %s with %d rows of seed 06 on 241 (saves %.1f h) ; start %s" % ("stays stopped" if not v133 else "at %.0f" % v133, v139, v241, lanes, hm(base), hm(end(best)[0]), best, (base - end(best)[0]) / 3600, T0.strftime("%H:%M")))
