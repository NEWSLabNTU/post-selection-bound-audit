#!/usr/bin/env python3
"""Bind Task B's locked CSV to Task C's immutable legacy JSON field contract.

This does not select, filter, reorder, or alter any registered anchor identity.
It maps renamed fields and read-only recomputes the two values Task C requires
but Task B did not publish: map_version and the sampled 81-token digest.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sqlite3
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def canon(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canon(value)).hexdigest()


def token_hex(value: object) -> str:
    if isinstance(value, bytes):
        return value.hex()
    return bytes(value).hex()


def smoke_positions(n: int, count: int) -> list[int]:
    if n < count:
        raise ValueError(f"cannot select {count} smoke anchors from {n} locked rows")
    result = [((2 * i + 1) * n) // (2 * count) for i in range(count)]
    if len(set(result)) != count:
        raise AssertionError("integer smoke positions are not unique")
    return result


def inspect_row(source: dict[str, str], dbroot: Path) -> dict:
    rel = Path(source["canonical_member_path"])
    if rel.is_absolute() or ".." in rel.parts or rel.suffix != ".db":
        raise ValueError(f"unsafe canonical member path: {rel}")
    db = (dbroot / rel).resolve()
    if dbroot.resolve() not in db.parents or not db.is_file():
        raise FileNotFoundError(db)
    conn = sqlite3.connect("file:" + str(db) + "?mode=ro", uri=True)
    try:
        conn.execute("PRAGMA query_only=ON")
        merged = conn.execute(
            "SELECT token FROM lidar WHERE channel='MergedPointCloud' ORDER BY token"
        ).fetchall()
        if len(merged) != 1:
            raise ValueError(f"expected one MergedPointCloud lidar in {db}, found {len(merged)}")
        native = conn.execute(
            """
            SELECT lp.token, lp.timestamp, lp.scene_token
            FROM lidar_pc AS lp
            WHERE lp.lidar_token=? AND lp.timestamp BETWEEN ? AND ?
            ORDER BY lp.timestamp, lp.token
            """,
            (merged[0][0], int(source["start_timestamp_us"]), int(source["end_timestamp_us"])),
        ).fetchall()
        versions = [row[0] for row in conn.execute("SELECT DISTINCT map_version FROM log")]
    finally:
        conn.close()
    if len(native) != 161:
        raise ValueError(f"expected 161 native rows for {source['anchor_id']}, found {len(native)}")
    timestamps = [int(row[1]) for row in native]
    tokens = [token_hex(row[0]) for row in native]
    scenes = [token_hex(row[2]) for row in native]
    if tokens[0].lower() != source["start_token"].lower() or tokens[-1].lower() != source["end_token"].lower():
        raise ValueError(f"start/end token mismatch for {source['anchor_id']}")
    if timestamps[40] != int(source["actual_anchor_timestamp_us"]):
        raise ValueError(f"native frame 40 is not registered anchor for {source['anchor_id']}")
    if tokens[40].lower() != source["canonical_actual_anchor_token"].lower():
        raise ValueError(f"anchor token mismatch for {source['anchor_id']}")
    native_hash = digest([[ts, tok, scene] for ts, tok, scene in zip(timestamps, tokens, scenes)])
    if native_hash != source["source_native_window_sha256"]:
        raise ValueError(f"native source window hash mismatch for {source['anchor_id']}")
    sampled_timestamps = timestamps[::2]
    sampled_tokens = tokens[::2]
    if digest(sampled_timestamps) != source["sampled_81_timestamps_sha256"]:
        raise ValueError(f"sampled timestamp hash mismatch for {source['anchor_id']}")
    if len(versions) != 1 or not versions[0]:
        raise ValueError(f"expected one nonempty map_version in {db}, got {versions}")
    return {
        "recording_id": source["recording_id"],
        "actual_anchor_timestamp_us": int(source["actual_anchor_timestamp_us"]),
        "actual_anchor_token": source["canonical_actual_anchor_token"],
        "start_token": source["start_token"],
        "start_timestamp_us": int(source["start_timestamp_us"]),
        "end_timestamp_us": int(source["end_timestamp_us"]),
        "member_path": source["canonical_member_path"],
        "map_version": str(versions[0]),
        "expected_timestamps_sha256": source["sampled_81_timestamps_sha256"],
        "expected_tokens_sha256": digest(sampled_tokens),
        "task_b_anchor_id": source["anchor_id"],
        "task_b_cap_selected_index": int(source["cap_selected_index"]),
        "task_b_mapping_delta_us": int(source["mapping_delta_us"]),
        "task_b_ego_minus2_plus3_sha256": source["ego_minus2_plus3_sha256"],
    }


def write_manifest(path: Path, kind: str, source_csv: Path, source_sha: str,
                   source_rows: int, positions: list[int], rows: list[dict]) -> None:
    obj = {
        "schema": "task-d-c-bound-anchor-list-v0.1",
        "kind": kind,
        "source_task": "task_B",
        "source_csv": str(source_csv.resolve()),
        "source_csv_sha256": source_sha,
        "source_csv_rows": source_rows,
        "selection_rule": "ALL_IN_LOCKED_ORDER" if kind == "dev" else
                          f"floor((2*i+1)*N/(2*{len(rows)})), i=0..{len(rows)-1}",
        "source_positions": positions,
        "identity_key": ["recording_id", "actual_anchor_timestamp_us"],
        "field_binding_only": True,
        "rows": rows,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--task-b-csv", type=Path, required=True)
    p.add_argument("--task-b-csv-sha256", required=True)
    p.add_argument("--dbroot", type=Path, required=True)
    p.add_argument("--smoke-output", type=Path, required=True)
    p.add_argument("--dev-output", type=Path, required=True)
    p.add_argument("--smoke-count", type=int, default=16)
    p.add_argument("--expected-rows", type=int, required=True)
    args = p.parse_args()
    observed = sha256_file(args.task_b_csv)
    if observed != args.task_b_csv_sha256.lower():
        raise ValueError(f"Task B CSV hash mismatch: {observed}")
    with args.task_b_csv.open("r", encoding="utf-8-sig", newline="") as handle:
        source = list(csv.DictReader(handle))
    identities = [(row["recording_id"], int(row["actual_anchor_timestamp_us"])) for row in source]
    if len(source) != args.expected_rows or len(set(identities)) != len(source):
        raise ValueError("Task B locked list count/identity uniqueness mismatch")
    positions = smoke_positions(len(source), args.smoke_count)
    smoke_set = set(positions)
    dev_rows: list[dict] = []
    smoke_rows: list[dict] = []
    for index, row in enumerate(source):
        bound = inspect_row(row, args.dbroot)
        dev_rows.append(bound)
        if index in smoke_set:
            smoke_rows.append(bound)
    if len(smoke_rows) != args.smoke_count:
        raise AssertionError("smoke binding count mismatch")
    write_manifest(args.dev_output, "dev", args.task_b_csv, observed, len(source),
                   list(range(len(source))), dev_rows)
    write_manifest(args.smoke_output, "smoke", args.task_b_csv, observed, len(source),
                   positions, smoke_rows)
    print(json.dumps({
        "status": "PASS",
        "source_rows": len(source),
        "smoke_rows": len(smoke_rows),
        "smoke_positions": positions,
        "smoke_sha256": sha256_file(args.smoke_output),
        "dev_sha256": sha256_file(args.dev_output),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
