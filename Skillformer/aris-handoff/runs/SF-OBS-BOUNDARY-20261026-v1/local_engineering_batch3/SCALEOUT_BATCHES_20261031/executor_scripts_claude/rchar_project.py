"""One-off, local only: project rchar for later batches from the saved receipts.  Connects to nothing, opens no array."""
import csv
import json
import sys
from pathlib import Path

H = Path(r"D:\Codex\Skillformer\aris-handoff")
sys.path.insert(0, str(H / "tools"))
import formal_scaleout_driver_v11 as driver

ROOT = H / "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031"
RUN = H / "runs/SF-OBS-BOUNDARY-20261026-v1"
points = []
for batch in ("calib01", "calib02", "calib03"):
    for folder in sorted(p for p in (ROOT / batch / "BATCH_EXTRACT_ATTEMPT1").iterdir() if p.is_dir()):
        r = json.loads((folder / "parent_receipt.json").read_bytes())
        res = r["resource"]
        lim = r["limits"]
        points.append((r["parent_log"], r["role"], r["records"], r["exclusion_count"], lim["shard_bytes"], lim["map_bytes"], res["rchar"], lim["rchar"], res["read_bytes"], lim["read_bytes"], res["output_bytes"], lim["output_bytes"]))
print("parent role records excl shard map rchar rchar_limit ratio read read_limit output output_limit")
for p in points:
    print(p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7], "%.3f" % (p[6] / p[7]), p[8], p[9], p[10], p[11])


def solve(rows, values):
    """Ordinary least squares with plain Gaussian elimination."""
    n = len(rows[0])
    a = [[sum(r[i] * r[j] for r in rows) for j in range(n)] for i in range(n)]
    b = [sum(r[i] * v for r, v in zip(rows, values)) for i in range(n)]
    for i in range(n):
        pivot = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[pivot] = a[pivot], a[i]
        b[i], b[pivot] = b[pivot], b[i]
        for k in range(i + 1, n):
            f = a[k][i] / a[i][i]
            a[k] = [x - f * y for x, y in zip(a[k], a[i])]
            b[k] -= f * b[i]
    out = [0.0] * n
    for i in reversed(range(n)):
        out[i] = (b[i] - sum(a[i][j] * out[j] for j in range(i + 1, n))) / a[i][i]
    return out


models = {
    "records+shard": lambda p: [p[2], p[4]],
    "const+records": lambda p: [1.0, p[2]],
    "const+records+shard": lambda p: [1.0, p[2], p[4]],
}
values = [p[6] for p in points]
fits = {}
for name, f in models.items():
    fits[name] = solve([f(p) for p in points], values)
    print(name, ["%.4g" % c for c in fits[name]], "fit errors %", ["%.0f" % (100 * (sum(c * x for c, x in zip(fits[name], f(p))) - p[6]) / p[6]) for p in points])
print("per-record rchar by parent MB", ["%.2f" % (p[6] / p[2] / 1e6) for p in points])
rows = {r["recording_id"]: r for r in csv.DictReader(open(RUN / "roles/role_allocation_run03/parents.csv", newline=""))}
T = {}
for path in sorted((RUN / "preflight").glob("timeline_full_run01_b*of4/stdout.json")):
    for item in json.loads(path.read_bytes())["recordings"]:
        T[item["recording_id"]] = item
sources = json.loads((ROOT / "batch_sources_v1.json").read_bytes())
print("sources keys", list(sources)[:12])
for parent in ("2021.09.13.13.20.43_veh-45", "2021.05.24.16.02.47_veh-35", "2021.06.12.11.48.53_veh-35", "2021.05.24.17.57.11_veh-35", "2021.05.21.11.47.54_veh-27", "2021.06.30.20.54.27_veh-38"):
    row = rows[parent]
    item = T[parent]
    shard = sum(s["size_bytes"] for s in item["shards"])
    records = int(row["valid_anchors_provisional"])
    grid = int(row["grid_points"])
    maps = {"las_vegas": 523767808, "singapore": 317575168, "pittsburgh": 186761216}
    limit = None
    if row["city"] in maps:
        limit = driver.derive_limits(row["role"], grid, shard, maps[row["city"]])
    print(parent, row["role"], row["city"], "records", records, "grid", grid, "shard", shard, "limits", {k: limit[k] for k in ("rchar_limit", "read_bytes_limit", "output_cap_bytes")} if limit else None)
    for name, f in models.items():
        probe = (parent, row["role"], records, 0, shard)
        estimate = sum(c * x for c, x in zip(fits[name], f(probe)))
        print("    ", name, "rchar estimate %.2f GB" % (estimate / 1e9), ("ratio %.2f" % (estimate / limit["rchar_limit"])) if limit else "")
