"""One-off, local only: which parents' rchar limits look tight, using two fits from four saved receipts.  Connects to nothing."""
import csv
import json
from pathlib import Path

RUN = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1")
L = RUN / "local_engineering_batch3/SCALEOUT_BATCHES_20261031/ledgers"
MAPS = {"las_vegas": 523767808, "singapore": 317575168, "pittsburgh": 186761216, "boston": 254087168}
MIB = 1 << 20
T = {}
for path in sorted((RUN / "preflight").glob("timeline_full_run01_b*of4/stdout.json")):
    for item in json.loads(path.read_bytes())["recordings"]:
        T[item["recording_id"]] = item
rows = [r for r in csv.DictReader(open(RUN / "roles/role_allocation_run03/parents.csv", newline="")) if r["role"] in ("D0", "V0", "A")]
state = {}
for role in ("D0", "V0"):
    newest = sorted((L / role).glob("ledger_revision_*.json"))[-1]
    for e in json.loads(newest.read_bytes())["entries"]:
        state[e["parent_log"]] = e["state"]
FITS = {"records+shard": (0.0, 4.279e6, 2.548), "const+records+shard": (8.143e7, 3.982e6, 1.853), "const+records": (1.718e8, 4.442e6, 0.0)}
out = []
for r in rows:
    p = r["recording_id"]
    shard = sum(s["size_bytes"] for s in T[p]["shards"])
    limit = 4 * (shard + MAPS[r["city"]]) + 512 * MIB
    n = int(r["valid_anchors_provisional"])
    ratios = {name: (c + b * n + k * shard) / limit for name, (c, b, k) in FITS.items()}
    out.append((p, r["role"], r["city"], n, shard, limit, ratios, state.get(p)))
for name in FITS:
    print(name, {t: sum(1 for x in out if x[6][name] > t) for t in (0.8, 1.0)}, "of", len(out), "max %.2f" % max(x[6][name] for x in out))
for role in ("D0", "V0", "A"):
    print(role, "over 1.0 by the middle fit", sum(1 for x in out if x[1] == role and x[6]["const+records+shard"] > 1.0), "of", sum(1 for x in out if x[1] == role))
out.sort(key=lambda x: -x[6]["const+records+shard"])
print("highest by the middle fit")
for x in out[:6]:
    print(" ", x[0], x[1], x[2], "records", x[3], "shard MB", x[4] // 1000000, {k: "%.2f" % v for k, v in x[6].items()}, x[7])
print("mid-size D0/V0 candidates, not started, records 200-320, middle fit under 0.7")
c = [x for x in out if x[1] in ("D0", "V0") and x[7] == "NOT_STARTED" and 200 <= x[3] <= 320 and x[6]["records+shard"] < 0.75]
c.sort(key=lambda x: x[4])
for x in c[:10]:
    print(" ", x[0], x[1], x[2], "records", x[3], "shard MB", x[4] // 1000000, {k: "%.2f" % v for k, v in x[6].items()})
print("count", len(c))
