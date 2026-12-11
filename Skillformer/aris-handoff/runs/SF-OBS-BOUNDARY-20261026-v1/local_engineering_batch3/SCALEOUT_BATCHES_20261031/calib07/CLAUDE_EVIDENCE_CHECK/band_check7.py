"""One-off, local only: count grid points near segment edges, within the 150 ms sampling tolerance, from saved segment bounds.  Connects to nothing."""
import csv
import json
from pathlib import Path

RUN = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1")
ROOT = RUN / "local_engineering_batch3/SCALEOUT_BATCHES_20261031"
T = {}
for path in sorted((RUN / "preflight").glob("timeline_full_run01_b*of4/stdout.json")):
    for item in json.loads(path.read_bytes())["recordings"]:
        T[item["recording_id"]] = item["timeline"]
rows = {r["recording_id"]: r for r in csv.DictReader(open(RUN / "roles/role_allocation_run03/parents.csv", newline=""))}
got = []
for batch in ("calib01", "calib02", "calib03", "calib05", "calib06", "calib07"):
    for folder in sorted(p for p in (ROOT / batch / "BATCH_EXTRACT_ATTEMPT1").iterdir() if p.is_dir()):
        r = json.loads((folder / "parent_receipt.json").read_bytes())
        got.append((r["parent_log"], r["records"], r["exclusion_count"], r["resource"]["rchar"], r["limits"]["rchar"]))


def bands(t):
    seg = t["segment_bounds"]
    origin, last = t["origin_us"], t["last_frame_us"]
    strict = future_band = history_band = both = other = 0
    k = 0
    while origin + k * 5000000 <= last:
        d = origin + k * 5000000
        k += 1
        inside = [(a, b) for a, b in seg if a - 150000 < d < b + 150000]
        if not inside:
            other += 1
            continue
        a, b = inside[0]
        hist_ok = d - 2000000 >= a
        fut_ok = d + 3000000 <= b
        hist_near = d - 2000000 > a - 75000
        fut_near = d + 3000000 < b + 150000
        if hist_ok and fut_ok:
            strict += 1
        elif hist_ok and fut_near:
            future_band += 1
        elif fut_ok and hist_near:
            history_band += 1
        elif hist_near and fut_near:
            both += 1
        else:
            other += 1
    return k, strict, future_band, history_band, both, other


print("parent records excl sum | grid strict future_band history_band both other | rchar ratio")
for p, n, e, rc, lim in got:
    b = bands(T[p])
    print(p, n, e, n + e, "|", *b, "| %.3f" % (rc / lim), "| records-strict", n - b[1], "| frozen grid", rows[p]["grid_points"])
