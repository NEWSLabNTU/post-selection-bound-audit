"""One-off, local only: same-map interpolation for Pittsburgh parents and a next-step candidate list.  Connects to nothing."""
import csv
import json
from pathlib import Path

RUN = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1")
ROOT = RUN / "local_engineering_batch3/SCALEOUT_BATCHES_20261031"
MAPS = {"las_vegas": 523767808, "singapore": 317575168, "pittsburgh": 186761216, "boston": 254087168}
a = (58, 22495232, 290931724)
b = (205, 123047936, 976240287)
target = (527, 344297472)
limit = 2661105664
print("record ratio %.3f shard ratio %.3f" % ((target[0] - a[0]) / (b[0] - a[0]), (target[1] - a[1]) / (b[1] - a[1])))
for k in (0.0, 1.0, 2.0, 3.0, 4.0):
    slope = (b[2] - a[2] - k * (b[1] - a[1])) / (b[0] - a[0])
    const = a[2] - slope * a[0] - k * a[1]
    estimate = const + slope * target[0] + k * target[1]
    print("k", k, "per record MB %.2f const MB %.0f veh-45 estimate GB %.3f ratio %.3f" % (slope / 1e6, const / 1e6, estimate / 1e9, estimate / limit))
T = {}
for path in sorted((RUN / "preflight").glob("timeline_full_run01_b*of4/stdout.json")):
    for item in json.loads(path.read_bytes())["recordings"]:
        T[item["recording_id"]] = item
state = {}
for role in ("D0", "V0"):
    newest = sorted((ROOT / "ledgers" / role).glob("ledger_revision_*.json"))[-1]
    for e in json.loads(newest.read_bytes())["entries"]:
        state[e["parent_log"]] = e["state"]
rows = [r for r in csv.DictReader(open(RUN / "roles/role_allocation_run03/parents.csv", newline="")) if r["role"] in ("D0", "V0")]
out = []
for r in rows:
    p = r["recording_id"]
    if state.get(p) != "NOT_STARTED":
        continue
    n = int(r["valid_anchors_provisional"])
    shard = sum(s["size_bytes"] for s in T[p]["shards"])
    limit_p = 4 * (shard + MAPS[r["city"]]) + 512 * (1 << 20)
    worst = (21e6 + 4.66e6 * n) / limit_p
    worst2 = (89e6 + 1.9e6 * n + 4 * shard) / limit_p
    out.append((max(worst, worst2), p, r["role"], r["city"], n, shard // 1000000))
print("D0/V0 not started, 400-650 records, lowest same-slope ratio, smallest shard first among ratio under 0.75")
c = sorted((x for x in out if 400 <= x[4] <= 650 and x[0] < 0.75), key=lambda x: x[5])
for x in c[:8]:
    print("  %.2f %s %s %s records %d shard MB %d" % x)
print("count under 0.75", len(c), "all D0/V0 not started", len(out), "over 1.0", sum(1 for x in out if x[0] > 1.0), "over 0.9", sum(1 for x in out if x[0] > 0.9))
