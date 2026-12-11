"""One-off, local only: estimate A candidates that pass the history check but lack a timeline-valid future, from saved segment bounds."""
import bisect
import csv
import json
from pathlib import Path

RUN = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1")
T = {}
for path in sorted((RUN / "preflight").glob("timeline_full_run01_b*of4/stdout.json")):
    for item in json.loads(path.read_bytes())["recordings"]:
        T[item["recording_id"]] = item["timeline"]
rows = list(csv.DictReader(open(RUN / "roles/role_allocation_run03/parents.csv", newline="")))


def count(t):
    seg = t["segment_bounds"]
    starts = [s[0] for s in seg]
    ok = extra = none = 0
    k = 0
    last = t["last_frame_us"]
    while t["origin_us"] + k * 5000000 <= last:
        d = t["origin_us"] + k * 5000000
        k += 1
        i = bisect.bisect_right(starts, d) - 1
        if i < 0 or d > seg[i][1]:
            none += 1      # inside a gap: no anchor frame
        elif d - 2000000 < seg[i][0]:
            none += 1      # history incomplete: excluded in every role
        elif d + 3000000 <= seg[i][1]:
            ok += 1
        else:
            extra += 1     # history fine, future incomplete: kept only in A
    return ok, extra, none


for role in ("A", "D0", "V0"):
    P = [r["recording_id"] for r in rows if r["role"] == role]
    res = [count(T[p]) for p in P]
    ok = sum(r[0] for r in res); extra = sum(r[1] for r in res); none = sum(r[2] for r in res)
    print(role, "parents", len(P), "future ok", ok, "probe valid", sum(T[p]["valid_anchors"] for p in P), "history ok future missing", extra, "share %.2f%%" % (100.0 * extra / max(ok, 1)), "no anchor or history", none, "segments", sum(T[p]["segments"] for p in P), "max extra in one parent", max(r[1] for r in res))
for p in ("2021.05.24.16.02.47_veh-35", "2021.05.24.17.57.11_veh-35"):
    print(p, count(T[p]))
