"""CL1166 section 2 item 4: when everything is computed, for the choices on the table. List scheduling: every card takes the next row of its list when it is free. Extrapolation from measured speeds, no measurement.
Passes per segment as in s08_move/move_count.py (SEG). usage: python -I -B plan_rows.py V133 V139 V241 TWIN133 TWIN139 TWIN241 [START HH:MM]   (passes per second; single actions per second)"""
import heapq
import sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "s08_move"))
from move_count import SEG, ZERO

v133, v139, v241, t133, t139, t241 = map(float, sys.argv[1:7])
T0 = datetime(2026, 12, 14, *map(int, (sys.argv[7] if len(sys.argv) > 7 else "12:30").split(":")))
GAP, ORDER = 60, 148468
segs = list(SEG)
low, high = segs[:4], segs[4:][::-1]
tab = low + high   # order of the shared table inside one set
curve = lambda s: [("curve " + s, a, g, 2 * SEG[g][1]) for a in ("amp1", "amp2", "amp3") for g in tab]
zero = lambda s: [("zero " + s, "", g, ZERO[g]) for g in segs]
order = lambda s: ("order " + s, "", "", None)
own139 = [("noise 07", "reg", g, SEG[g][0] + 2 * SEG[g][1]) for g in low[2:]] + [("noise " + s, "n2", g, SEG[g][0]) for s in ("07", "06") for g in low]
busy139 = (SEG[low[1]][0] + 2 * SEG[low[1]][1]) / 250 + datetime(2026, 12, 14, 10, 42, 17).timestamp() - T0.timestamp()   # the segment it is in, at the speed of the one before


def run(name, on133, g0, shared, table241, zero133139):
    """table241: rows for the 241 cards after seed 06; shared and zero133139: what 133 and 139 share, in order."""
    end, speed, twin = {}, {"133": v133, "139": v139, "241g1": v241, "241g0": v241}, {"133": t133, "139": t139, "241g1": t241, "241g0": t241}
    lists = {"139own": own139[:], "shared": shared[:], "zeros": zero133139[:], "t241": [order("06")] + zero("06") + table241}
    free = [(max(0, busy139), "139"), (0, "241g1")] + ([(0, "133")] if on133 else []) + ([(0, "241g0")] if g0 else [])
    heapq.heapify(free)
    while free:
        t, h = heapq.heappop(free)
        src = ["t241"] if h.startswith("241") else (["139own"] if h == "139" else []) + ["shared", "zeros"]
        for s in src:
            if lists[s]:
                r = lists[s].pop(0)
                d = (ORDER / twin[h] + ORDER / 55 + 600 if r[3] is None and r[0] != "order 06" else ORDER / twin[h] + 600 if r[3] is None else r[3] / speed[h]) + GAP
                end[r[0]] = max(end.get(r[0], 0), t + d)
                heapq.heappush(free, (t + d, h))
                break
    hm = lambda s: (T0 + timedelta(seconds=s)).strftime("%m-%d %H:%M")
    group = lambda *k: hm(max(v for x, v in end.items() if x.split(" ")[0] in k))
    by = lambda q: hm(max(v for x, v in end.items() if x.endswith(q)))
    print("%-64s | positive noise %s | all %s | seed 06 %s, 07 %s, 08 %s" % (name, group("noise", "curve"), hm(max(end.values())), by("06"), by("07"), by("08")))


c06, c08 = curve("06")[3:], curve("08")
assert len(c06) + len(c08) == 45
both = [order("07"), order("08")]
print("INPUT v133 %.0f v139 %.0f v241 %.0f passes/s per card; twin %.1f %.1f %.1f actions/s; start %s" % (v133, v139, v241, t133, t139, t241, T0))
run("1 133 stays stopped, nothing moved", False, False, c06 + c08, [], both + zero("07") + zero("08"))
run("2 133 on, nothing moved", True, False, c06 + c08, [], both + zero("07") + zero("08"))
for g0, w in ((False, "GPU1 only"), (True, "GPU0 and GPU1")):
    run("3 133 on, zero rows of 08 to 241 (%s)" % w, True, g0, c06 + c08, zero("08"), both + zero("07"))
    for n in (8, 16, 24):
        run("4 133 on, zero rows and last %d curve rows of 08 to 241 (%s)" % (n, w), True, g0, (c06 + c08)[:45 - n], zero("08") + c08[24 - n:], both + zero("07"))
    run("5 133 stays stopped, zero rows and 24 curve rows of 08 to 241 (%s)" % w, False, g0, c06, zero("08") + c08, both + zero("07"))
