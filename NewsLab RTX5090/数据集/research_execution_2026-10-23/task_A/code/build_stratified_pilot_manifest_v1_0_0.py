#!/usr/bin/env python3
"""Select the same 32 cost-stratified pilot anchors for AutoBot and Wayformer."""
import argparse
import csv
import gzip
import hashlib
import json
import pathlib


def rank(row, stratum):
    key = f"task-e-cost-pilot-v1|{stratum}|{row['recording_id']}|{row['actual_anchor_timestamp_us']}"
    return hashlib.sha256(key.encode("utf-8")).hexdigest()


ap = argparse.ArgumentParser()
ap.add_argument("--cache", type=pathlib.Path, required=True)
ap.add_argument("--pilot-recordings", type=pathlib.Path, required=True)
ap.add_argument("--out", type=pathlib.Path, required=True)
a = ap.parse_args()
with gzip.open(a.cache, "rt", encoding="utf-8", newline="") as f:
    rows = [r for r in csv.DictReader(f) if int(r["eligible_vehicle_target_count"]) > 0]
with a.pilot_recordings.open("r", encoding="utf-8", newline="") as f:
    pilot = {r["recording_id"]: r for r in csv.DictReader(f) if r["source_split"] == "train_pool_v2"}
rows = [r for r in rows if r["recording_id"] in pilot]
rows.sort(key=lambda r: (int(r["eligible_vehicle_target_count"]), r["recording_id"].encode(), int(r["actual_anchor_timestamp_us"])))
if len(rows) < 32:
    raise RuntimeError(f"need at least 32 eligible anchors, got {len(rows)}")

# Rank-based quartiles have equal anchor counts even when target counts are tied.
groups = []
for q in range(4):
    lo = q * len(rows) // 4
    hi = (q + 1) * len(rows) // 4
    group = rows[lo:hi]
    selected = sorted(group, key=lambda r: rank(r, q))[:8]
    groups.append((q, group, selected))

fields = [
    "cost_stratum", "stratum_population", "stratum_min_predicted_targets", "stratum_max_predicted_targets",
    "selection_rank_sha256", "vehicle_day", "recording_id", "anchor_id", "nominal_grid_timestamp_us",
    "actual_anchor_timestamp_us", "actual_anchor_token", "member_path", "autobot_predicted_targets",
    "wayformer_predicted_targets", "eligible_vehicle_track_ids_json", "cache_key", "cache_namespace_sha256",
    "model_timestamps_sha256", "pilot_city", "pilot_recording_rank_within_city", "recording_uncompressed_db_bytes",
]
with a.out.open("x", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
    for q, group, selected in groups:
        counts = [int(r["eligible_vehicle_target_count"]) for r in group]
        for r in sorted(selected, key=lambda x: (x["recording_id"].encode(), int(x["actual_anchor_timestamp_us"]))):
            p = pilot[r["recording_id"]]
            w.writerow({
                "cost_stratum": f"Q{q + 1}", "stratum_population": len(group),
                "stratum_min_predicted_targets": min(counts), "stratum_max_predicted_targets": max(counts),
                "selection_rank_sha256": rank(r, q), "vehicle_day": r["vehicle_day"],
                "recording_id": r["recording_id"], "anchor_id": r["anchor_id"],
                "nominal_grid_timestamp_us": r["nominal_grid_timestamp_us"],
                "actual_anchor_timestamp_us": r["actual_anchor_timestamp_us"],
                "actual_anchor_token": r["actual_anchor_token"], "member_path": r["member_path"],
                "autobot_predicted_targets": r["eligible_vehicle_target_count"],
                "wayformer_predicted_targets": r["eligible_vehicle_target_count"],
                "eligible_vehicle_track_ids_json": r["eligible_vehicle_track_ids_json"],
                "cache_key": r["cache_key"], "cache_namespace_sha256": r["cache_namespace_sha256"],
                "model_timestamps_sha256": r["model_timestamps_sha256"],
                "pilot_city": p["city"], "pilot_recording_rank_within_city": p["rank_within_city"],
                "recording_uncompressed_db_bytes": p["uncompressed_db_bytes"],
            })
print(json.dumps({"rows": 32, "recordings": len({r['recording_id'] for _, _, s in groups for r in s}),
                  "sha256": hashlib.sha256(a.out.read_bytes()).hexdigest()}))
