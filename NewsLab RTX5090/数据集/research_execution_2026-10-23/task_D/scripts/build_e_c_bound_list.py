#!/usr/bin/env python3
"""Bind Task A's fixed 32-anchor cost pilot to Task C's conversion contract."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sqlite3
from pathlib import Path


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def digest(value: object) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()


def hex_token(value: object) -> str:
    return value.hex() if isinstance(value, bytes) else bytes(value).hex()


def bind(source: dict[str, str], dbroot: Path) -> dict:
    rel = Path(source["member_path"])
    db = (dbroot / rel).resolve()
    if rel.is_absolute() or ".." in rel.parts or dbroot.resolve() not in db.parents or not db.is_file():
        raise ValueError(f"unsafe or missing DB member: {rel}")
    con = sqlite3.connect("file:" + str(db) + "?mode=ro", uri=True)
    try:
        con.execute("PRAGMA query_only=ON")
        lidar = con.execute("SELECT token FROM lidar WHERE channel='MergedPointCloud' ORDER BY token").fetchall()
        if len(lidar) != 1:
            raise ValueError(f"expected one merged lidar in {db}")
        rows = con.execute(
            "SELECT token,timestamp FROM lidar_pc WHERE lidar_token=? ORDER BY timestamp,token",
            (lidar[0][0],),
        ).fetchall()
        versions = [row[0] for row in con.execute("SELECT DISTINCT map_version FROM log")]
    finally:
        con.close()
    tokens = [hex_token(row[0]) for row in rows]
    timestamps = [int(row[1]) for row in rows]
    anchor_token = source["actual_anchor_token"].lower()
    hits = [i for i, (token, ts) in enumerate(zip(tokens, timestamps))
            if token.lower() == anchor_token and ts == int(source["actual_anchor_timestamp_us"])]
    if len(hits) != 1:
        raise ValueError(f"anchor identity occurrence count is {len(hits)} for {source['anchor_id']}")
    index = hits[0]
    if index < 40 or index + 120 >= len(rows):
        raise ValueError(f"anchor lacks registered [-2,+6] source carrier: {source['anchor_id']}")
    sampled_ts = timestamps[index - 40:index + 121:2]
    sampled_tokens = tokens[index - 40:index + 121:2]
    if digest(sampled_ts) != source["model_timestamps_sha256"]:
        raise ValueError(f"A model timestamp hash mismatch: {source['anchor_id']}")
    if len(versions) != 1 or not versions[0]:
        raise ValueError(f"map_version is not unique for {db}: {versions}")
    desired = f"{source['recording_id']}__task_E_cost__{source['actual_anchor_timestamp_us']}"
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
        "task_a_anchor_id": source["anchor_id"],
        "task_e_scenario_id": desired,
        "autobot_predicted_targets": int(source["autobot_predicted_targets"]),
        "wayformer_predicted_targets": int(source["wayformer_predicted_targets"]),
        "eligible_vehicle_track_ids": json.loads(source["eligible_vehicle_track_ids_json"]),
        "cost_stratum": source["cost_stratum"],
    }


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--task-a-csv", type=Path, required=True)
    p.add_argument("--task-a-csv-sha256", required=True)
    p.add_argument("--dbroot", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    observed = file_hash(args.task_a_csv)
    if observed != args.task_a_csv_sha256.lower():
        raise ValueError(f"Task A list hash mismatch: {observed}")
    with args.task_a_csv.open("r", encoding="utf-8-sig", newline="") as f:
        source = list(csv.DictReader(f))
    identities = {(row["recording_id"], int(row["actual_anchor_timestamp_us"])) for row in source}
    if len(source) != 32 or len(identities) != 32:
        raise ValueError("Task A cost list must contain 32 unique anchors")
    rows = [bind(row, args.dbroot) for row in source]
    obj = {
        "schema": "task-d-task-e-c-bound-list-v0.1",
        "kind": "task_e_cost_pilot",
        "source_task": "task_A",
        "source_csv": str(args.task_a_csv.resolve()),
        "source_csv_sha256": observed,
        "identity_key": ["recording_id", "actual_anchor_timestamp_us"],
        "same_anchor_set_for_both_models": True,
        "rows": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "rows": len(rows), "output_sha256": file_hash(args.output)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
