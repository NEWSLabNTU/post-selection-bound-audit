"""How many of the last free curve rows of seed 06 one place on 241 should take, from the state read at 12:19 to 12:22 on 12-14 (43 shared rows free, 133 in row 37, 139 in its own row 07 reg_0p1m seg_1500_2250).
Extrapolation from measured speeds, no measurement. usage: python -I -B plan_rows_r4.py V133 V139 V241 START241(HH:MM)"""
import heapq
import sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cl1138_gpu1/s08_move"))
from move_count import SEG

v133, v139, v241 = map(float, sys.argv[1:4])
T0 = datetime(2026, 12, 14, 12, 22)
start = (datetime(2026, 12, 14, *map(int, sys.argv[4].split(":"))) - T0).total_seconds()
segs = list(SEG); low, high = segs[:4], segs[4:][::-1]; tab = low + high
curve = [2 * SEG[g][1] for a in (1, 2, 3) for g in tab]
reg = lambda g: SEG[g][0] + 2 * SEG[g][1]
own = [reg(low[3])] + [SEG[g][0] for _ in (7, 6) for g in low]
b139 = max(0, reg(low[2]) / v139 - (T0 - datetime(2026, 12, 14, 11, 49, 2)).total_seconds())
b133 = max(0, 2 * SEG[high[0]][1] / v133 - (T0 - datetime(2026, 12, 14, 12, 15, 12)).total_seconds())
c06, c08 = curve[5:], curve
assert len(c06) + len(c08) == 43
hm = lambda s: (T0 + timedelta(seconds=s)).strftime("%m-%d %H:%M")


def end(n):
    mine, shared, mov = own[:], c06[:19 - n] + c08, c06[19 - n:] if n else []
    free = [(b139, "139"), (b133, "133"), (start, "241")]
    heapq.heapify(free); last = {}
    while free:
        t, h = heapq.heappop(free)
        src = mov if h == "241" else mine if h == "139" and mine else shared
        if src:
            t += src.pop(0) / {"133": v133, "139": v139, "241": v241}[h] + 25
            last[h] = t; heapq.heappush(free, (t, h))
    return max(last.values()), last


best = min(range(20), key=lambda n: end(n)[0])
print("PLAN_R4 133 %.0f 139 %.0f 241 %.0f rows/s from %s: without 241 %s; best %d rows %s; 7 rows %s; 8 rows %s (241 itself until %s)" % (v133, v139, v241, sys.argv[4], hm(end(0)[0]), best, hm(end(best)[0]), hm(end(7)[0]), hm(end(8)[0]), hm(end(8)[1]["241"])))
