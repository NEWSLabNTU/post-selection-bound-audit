#!/usr/bin/env python3
import argparse, csv, gzip, json
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--manifest", type=Path, required=True)
p.add_argument("--tiny", type=Path, required=True)
p.add_argument("--output", type=Path, required=True)
a = p.parse_args()
tiny = json.loads(a.tiny.read_text(encoding="utf-8"))
ordered = []
for batch in tiny:
    for row in batch["anchors"]:
        ordered.append((batch["test_batch_id"], row["recording_id"], int(row["actual_anchor_timestamp_us"])))
with gzip.open(a.manifest, "rt", encoding="utf-8-sig", newline="") as handle:
    manifest = list(csv.DictReader(handle))
by_id = {(r["recording_id"], int(r["actual_anchor_timestamp_us"])): r for r in manifest}
rows = []
for batch_id, recording_id, timestamp in ordered:
    row = dict(by_id[(recording_id, timestamp)])
    row["test_batch_id"] = batch_id
    rows.append(row)
if len(rows) != 4 or len({(r["recording_id"], r["actual_anchor_timestamp_us"]) for r in rows}) != 4:
    raise SystemExit("fixed tiny selection did not resolve to four unique A rows")
if [int(r["eligible_vehicle_target_count"]) for r in rows] != [7, 35, 29, 7]:
    raise SystemExit("A target counts differ from fixed 7/35/29/7")
a.output.parent.mkdir(parents=True, exist_ok=True)
with a.output.open("x", encoding="utf-8") as handle:
    json.dump({"schema": "task-d-a-bound-tiny-source-v0.1", "rows": rows}, handle, indent=2, sort_keys=True)
    handle.write("\n")
