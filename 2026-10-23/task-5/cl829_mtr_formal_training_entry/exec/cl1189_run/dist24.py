"""Distribution of the largest difference of the six modes over the windows above 1e-3 m, from the stored check lines. usage: python -I -B dist24.py CHECK.jsonl"""
import json, sys
from pathlib import Path
L = {}
for x in Path(sys.argv[1]).read_text().splitlines():
    d = json.loads(x); L[d["ordinal"]] = d
R = sorted((d["R"]["max_six_m"], k, d["R"]["rows"] % 128 or 128, d["R"]["rows"], d["R"]["top1_differs"], d["R"].get("rows_six_above_1e-4", d["R"].get("six_above_1e-4"))) for k, d in L.items() if d.get("R"))
bad = [r for r in R if r[0] > 1e-3]
v = [r[0] * 1e3 for r in bad]
q = lambda p: v[min(len(v) - 1, int(p * len(v)))]
print("DIST windows with N1 rows %d, above 1 mm %d, Top-1 only %d, both %d" % (len(R), len(bad), sum(r[4] > 0 and r[0] <= 1e-3 for r in R), sum(r[4] > 0 for r in bad)))
med = (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2 if len(v) % 2 == 0 else v[len(v) // 2]
print("DIST of the windows above 1 mm, in mm: smallest %.3f, median %.3f, largest %.3f" % (v[0], med, v[-1]))
b = [1, 1.5, 2, 3, 4, 5]
print("DIST counts", "; ".join("%g-%g mm %d" % (lo, hi, sum(lo < x <= hi for x in v)) for lo, hi in zip(b, b[1:])))
print("DIST every difference above 1e-4 m lies in the last batch only: %s" % all(r[5] == r[2] for r in R if r[0] > 1e-4))
for r in bad: print("WINDOW ordinal %d six modes %.3f mm, last batch %d of %d rows" % (r[1], r[0] * 1e3, r[2], r[3]))
for k in (1078, 760): print("CASE ordinal %d six modes %.3f mm, 64 queries %.3f mm, Top-1 rows %d" % (k, L[k]["R"]["max_six_m"] * 1e3, L[k]["R"]["max_64_m"] * 1e3, L[k]["R"]["top1_differs"]))
