"""CL1166 section 2 item 4, second version: the two lanes on GPU1 of 241 as they run since 11:29 (one computes the certificate twin of seed 06, one the zero segments), GPU0 as a third lane when it is free.
Extrapolation from measured speeds, no measurement. A lane takes the next row of its list when it is free.
usage: python -I -B plan_rows_r2.py V133 V139 V241 TWIN133 TWIN139 TWIN241 HH:MM   (passes per second per lane; single actions per second)"""
import heapq
import sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "s08_move"))
from move_count import SEG, ZERO

v133, v139, v241, t133, t139, t241 = map(float, sys.argv[1:7])
T0 = datetime(2026, 12, 14, *map(int, sys.argv[7].split(":")))
GAP, ORDER = 60, 148468
segs = list(SEG); low, high = segs[:4], segs[4:][::-1]; tab = low + high
curve = lambda s: [("curve " + s, 2 * SEG[g][1]) for a in (1, 2, 3) for g in tab]
zero = lambda s: [("zero " + s, ZERO[g]) for g in segs]
order = lambda s: [("order " + s, None)]
reg = lambda g: SEG[g][0] + 2 * SEG[g][1]
own139 = [("noise 07", reg(g)) for g in low[2:]] + [("noise " + s, SEG[g][0]) for s in ("07", "06") for g in low]
start = datetime(2026, 12, 14, 10, 45, 50)   # 10:42:17 on the clock of 139, which is about 3.5 minutes behind
busy139 = max(0, reg(low[1]) / ((250 + v139) / 2) - (T0 - start).total_seconds())
hm = lambda s: (T0 + timedelta(seconds=s)).strftime("%m-%d %H:%M")


def run(name, on133, gpu0, shared, after06):
    ahead = [("08", 1)]
    lists = {"own": own139[:], "shared": shared[:], "late": order("07") + order("08") + zero("07") + ([] if any(x[0] == "zero 08" for x in after06) else zero("08")), "z241": zero("06") + after06}
    twin06 = ORDER / t241 + 1500   # the rest of the 32-window check, then the twin
    lanes = [(busy139, "139"), (0, "241b"), (twin06, "241a")] + ([(0, "133")] if on133 else []) + ([(0, "241c")] if gpu0 else [])
    end = {"order 06": twin06}
    heapq.heapify(lanes)
    v, w = {"133": v133, "139": v139}, {"133": t133, "139": t139}
    while lanes:
        t, h = heapq.heappop(lanes)
        for src in (["z241"] if h[:3] == "241" else ["own", "shared", "late"] if h == "139" else ["shared", "late"]):
            if lists[src]:
                k, n = lists[src].pop(0)
                d = (2 * ORDER / w[h] if n is None else n / v.get(h, v241)) + GAP
                end[k] = max(end.get(k, 0), t + d); heapq.heappush(lanes, (t + d, h)); break
    last = lambda f: hm(max(x for k, x in end.items() if f(k)))
    print("%-58s| noise of the 80 rows %s | 06 %s | 07 %s | 08 %s | zero of 06 %s" % (name, last(lambda k: k[:5] in ("noise", "curve")), last(lambda k: k[-2:] == "06"), last(lambda k: k[-2:] == "07"), last(lambda k: k[-2:] == "08"), hm(end["zero 06"])))


c06, c08 = curve("06")[3:], curve("08")
assert len(c06) + len(c08) == 45
print("INPUT v133 %.0f v139 %.0f v241 %.0f passes/s per lane; twin %.1f %.1f %.1f actions/s; start %s" % (v133, v139, v241, t133, t139, t241, T0))
run("A 133 stays stopped, nothing moved", False, False, c06 + c08, [])
run("B 133 goes on, nothing moved", True, False, c06 + c08, [])
for g0 in (False, True):
    w = "GPU1" if not g0 else "GPU0+1"
    run("C 133 goes on, 8 zero rows of 08 on 241 " + w, True, g0, c06 + c08, zero("08"))
    run("D as C and the last 8 curve rows of 08 on 241 " + w, True, g0, c06 + c08[:16], zero("08") + c08[16:])
    run("E 133 stopped, zero and 24 curve rows of 08 on 241 " + w, False, g0, c06, zero("08") + c08)
