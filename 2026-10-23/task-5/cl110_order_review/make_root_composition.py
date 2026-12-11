"""Per-root composition table from task_D_v0_5_batch_plan/outputs/batch_index.csv.

Read-only on the input. Writes ROOT_COMPOSITION.md and ROOT_COMPOSITION.csv next to this script.
Usage: python -I make_root_composition.py <path to batch_index.csv>
"""
import csv, hashlib, os, sys
from collections import OrderedDict

src = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
src_sha = hashlib.sha256(open(src, "rb").read()).hexdigest()
CITIES = ["boston", "las_vegas", "pittsburgh", "singapore"]

rows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
by = OrderedDict()
for r in rows:
    by.setdefault(r["batch_id"], []).append(r)

def date_of(rec):  # recording_id starts with YYYY.MM.DD.
    return rec["recording_id"][:10]

out = []
tot_city = {c: 0 for c in CITIES}
tot_t = tot_a = 0
for bid, rs in by.items():
    t = sum(int(r["target_count"]) for r in rs)
    a = sum(int(r["anchor_count"]) for r in rs)
    ct = {c: sum(int(r["target_count"]) for r in rs if r["city"] == c) for c in CITIES}
    other = t - sum(ct.values())
    if other:
        sys.exit("unexpected city in %s" % bid)
    dates = sorted({date_of(r) for r in rs})
    recs = {r["recording_id"] for r in rs}
    if len(recs) != len(rs):
        sys.exit("a recording repeats in %s" % bid)
    out.append(OrderedDict([
        ("batch_id", bid), ("recordings", len(rs)), ("anchors", a), ("targets", t),
        *[("share_" + c, ct[c] / t) for c in CITIES],
        ("date_min", dates[0]), ("date_max", dates[-1]), ("distinct_dates", len(dates)),
    ]))
    for c in CITIES:
        tot_city[c] += ct[c]
    tot_t += t
    tot_a += a

all_dates = sorted({date_of(r) for r in rows})
with open(os.path.join(here, "ROOT_COMPOSITION.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(list(out[0].keys()))
    for o in out:
        w.writerow([("%.4f" % v) if isinstance(v, float) else v for v in o.values()])

lines = []
lines.append("Source: `task_D_v0_5_batch_plan/outputs/batch_index.csv`, SHA-256 %s, %d data rows (one row per recording)." % (src_sha, len(rows)))
lines.append("City shares are shares of `target_count` within the batch. Dates are the first 10 characters of `recording_id` (YYYY.MM.DD).")
lines.append("")
lines.append("| batch_id | recordings | anchors | targets | boston | las_vegas | pittsburgh | singapore | date min | date max | distinct dates |")
lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|")
for o in out:
    lines.append("| %s | %d | %d | %d | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %s | %s | %d |" % (
        o["batch_id"], o["recordings"], o["anchors"], o["targets"],
        *[100 * o["share_" + c] for c in CITIES], o["date_min"], o["date_max"], o["distinct_dates"]))
lines.append("| **all** | %d | %d | %d | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %s | %s | %d |" % (
    len(rows), tot_a, tot_t, *[100 * tot_city[c] / tot_t for c in CITIES], all_dates[0], all_dates[-1], len(all_dates)))
lines.append("")
with open(os.path.join(here, "ROOT_COMPOSITION.md"), "w", newline="\n", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\n".join(lines))
