"""Free space of 133 after the DenseTNT ledger ended: how much of its fall our own segments explain, and whether the remaining own
segments fit with a reserve of 0. Inputs: records/ssh133_84_reserve_before.txt and ssh133_85_reserve_set.txt (SPACE_GATE lines).
Usage: python -B space_left_r1.py RECORDS_DIR OUT"""
import json, re, sys
from pathlib import Path
R, out = Path(sys.argv[1]), []
def say(s): out.append(s); print(s)
txt = (R / "ssh133_84_reserve_before.txt").read_text(encoding="utf-8").splitlines()
gates, log = [], None
for l in txt:
    if l.startswith("LOG "): log = l.split()[1]
    if l.startswith("SPACE_GATE ") and log and "womd06" not in log: gates.append([log.split("/")[0][10:16], json.loads(l[11:]), None])
    m = re.match(r"NOISE_SEGMENT_START .* (\S+)$", l)
    if m and gates and gates[-1][2] is None: gates[-1][2] = m.group(1)[11:16]
g2 = [json.loads(l[l.index("SPACE_GATE ") + 11:]) for l in (R / "ssh133_85_reserve_set.txt").read_text(encoding="utf-8").splitlines() if "SPACE_GATE " in l]
size = {}
for who, g, _ in gates:
    for m in g["measured_segments"]: size[m["actions"]] = m["bytes"]
for g in g2:
    for m in g["measured_segments"]: size[m["actions"]] = m["bytes"]
bpa = max(b / a for a, b in size.items())
tot = 0
for (w, a, t), (_, b, u) in zip(gates, gates[1:]):
    own = size.get(a["segment_actions"], int(a["segment_actions"] * bpa)); fall = a["free"] - b["free"]; tot += fall - own
    say("FALL %s to %s: free fell %.3f GB, our segment of %d actions is %.3f GB, rest %.3f GB" % (t, u, fall / 1e9, a["segment_actions"], own / 1e9, (fall - own) / 1e9))
say("FALL_REST %s to %s in all %.3f GB" % (gates[0][2], gates[-1][2], tot / 1e9))
seg = [("5250-5858", 319303), ("4500-5250", 378429), ("3750-4500", 372582), ("3000-3750", 404388)]
PRIOR, N2 = 47415.0, 15812.0
for reserve in (29016860839, 0):
    free = gates[-1][1]["free"] - size[378429]; n = ok = 0; stop = None
    todo = [("07 0.1 m", s, a, bpa, bpa) for s, a in seg[2:]] + [(x, s, a, N2, PRIOR if i < 2 else N2) for x in ("07 N2 0.01 m", "06 N2 0.01 m") for i, (s, a) in enumerate(seg)]
    for name, s, a, real, gate in todo:
        n += 1; need = reserve + a * gate
        if free < need and stop is None: stop = "stops before seed %s %s (free %.1f, gate %.1f GB)" % (name, s, free / 1e9, need / 1e9)
        if stop is None: ok += 1; free -= a * real
    say("LEFT reserve %.1f GB: %d of %d remaining own segments pass, %s" % (reserve / 1e9, ok, n, stop or "all; free at the end %.1f GB" % (free / 1e9)))
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
