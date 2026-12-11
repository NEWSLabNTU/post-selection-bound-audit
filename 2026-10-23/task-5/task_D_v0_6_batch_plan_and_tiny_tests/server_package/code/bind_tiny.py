#!/usr/bin/env python3
import argparse, hashlib, json, sqlite3
from pathlib import Path

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()

def hex_token(value):
    return value.hex() if isinstance(value, bytes) else bytes(value).hex()

def bind(source, dbroot):
    rel = Path(source["member_path"])
    db = (dbroot / rel).resolve()
    if rel.is_absolute() or ".." in rel.parts or dbroot.resolve() not in db.parents or not db.is_file():
        raise ValueError("unsafe or missing DB member: {}".format(rel))
    con = sqlite3.connect("file:" + str(db) + "?mode=ro", uri=True)
    try:
        con.execute("PRAGMA query_only=ON")
        lidar = con.execute("SELECT token FROM lidar WHERE channel='MergedPointCloud' ORDER BY token").fetchall()
        rows = con.execute("SELECT token,timestamp FROM lidar_pc WHERE lidar_token=? ORDER BY timestamp,token", (lidar[0][0],)).fetchall()
        versions = [r[0] for r in con.execute("SELECT DISTINCT map_version FROM log")]
    finally:
        con.close()
    tokens = [hex_token(r[0]) for r in rows]
    timestamps = [int(r[1]) for r in rows]
    hits = [i for i, (token, ts) in enumerate(zip(tokens, timestamps)) if token.lower() == source["actual_anchor_token"].lower() and ts == int(source["actual_anchor_timestamp_us"])]
    if len(hits) != 1:
        raise ValueError("anchor occurrence count {}".format(len(hits)))
    index = hits[0]
    sampled_ts = timestamps[index - 40:index + 121:2]
    sampled_tokens = tokens[index - 40:index + 121:2]
    if len(sampled_ts) != 81 or digest(sampled_ts) != source["model_timestamps_sha256"]:
        raise ValueError("registered timestamp carrier mismatch")
    if len(versions) != 1 or not versions[0]:
        raise ValueError("map version not unique")
    return {
        "recording_id": source["recording_id"],
        "actual_anchor_timestamp_us": int(source["actual_anchor_timestamp_us"]),
        "actual_anchor_token": source["actual_anchor_token"],
        "start_token": tokens[index - 40],
        "start_timestamp_us": timestamps[index - 40],
        "end_timestamp_us": timestamps[index + 120],
        "member_path": source["member_path"],
        "map_version": str(versions[0]),
        "expected_timestamps_sha256": source["model_timestamps_sha256"],
        "expected_tokens_sha256": digest(sampled_tokens),
        "test_batch_id": source["test_batch_id"],
        "eligible_vehicle_target_count": int(source["eligible_vehicle_target_count"]),
        "eligible_vehicle_track_ids_json": source["eligible_vehicle_track_ids_json"],
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--dbroot", type=Path, required=True)
    p.add_argument("--output-dir", type=Path, required=True)
    a = p.parse_args()
    source = json.loads(a.source.read_text(encoding="utf-8"))["rows"]
    bound = [bind(row, a.dbroot) for row in source]
    a.output_dir.mkdir(parents=True, exist_ok=False)
    for batch_id in ("isolated-tiny-01", "isolated-tiny-02"):
        rows = [r for r in bound if r["test_batch_id"] == batch_id]
        if len(rows) != 2:
            raise ValueError("{} does not have two rows".format(batch_id))
        out = a.output_dir / (batch_id + ".cbound.json")
        out.write_text(json.dumps({"schema": "task-d-c-bound-tiny-v0.1", "rows": rows}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "rows": len(bound)}))

if __name__ == "__main__":
    main()
