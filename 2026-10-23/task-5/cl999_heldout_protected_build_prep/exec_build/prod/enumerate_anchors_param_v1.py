#!/usr/bin/env python3
"""Enumerate the formal development anchor list from read-only NuPlan DB shards.

Mapping semantics are the fixed Coverage V3 implementation: Unix-epoch integer
grid, nearest source timestamp, inclusive 25 ms tolerance, earlier tie break.
The source carrier and ego-scoring qualifications are deliberately separate.
"""

import argparse
import bisect
import csv
import hashlib
import json
import math
import os
import pathlib
import sqlite3
import time
from collections import Counter, defaultdict


CODE_VERSION = "task-b-dev-anchor-enumerator-v1.0.2+coverage-v3-fixed-mapping"
MAPPING_VERSION = "coverage-v3-nearest-source-fixed-2026-10-23"
MAPPING_ANCESTOR_SHA256 = "fb83def79d2563c51b77a95cb5f144ae345f5a95c4f87a8088f9b5437e3de07d"
STRIDE_US = 15_000_000
NATIVE_INTERVAL_US = 50_000
MAX_MAP_DELTA_US = 25_000
CAP = 20
EGO_FIELDS = ("x", "y", "z", "qw", "qx", "qy", "qz")


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


# Kept byte-for-byte in behavior with Coverage V3.
def nearest(values, target):
    i = bisect.bisect_left(values, target)
    options = []
    if i < len(values):
        options.append(values[i])
    if i:
        options.append(values[i - 1])
    return min(options, key=lambda x: (abs(x - target), x)) if options else None


# Kept byte-for-byte in behavior with Coverage V3 for h=3 s or 6 s.
def source_covers(sequence, anchor, horizon_us):
    i = bisect.bisect_left(sequence, anchor)
    if i >= len(sequence) or sequence[i] != anchor:
        return False
    past = 40
    future = horizon_us // NATIVE_INTERVAL_US
    if i < past or i + future >= len(sequence):
        return False
    return all(
        2 * abs((sequence[k + 1] - sequence[k]) - NATIVE_INTERVAL_US) <= NATIVE_INTERVAL_US
        for k in range(i - past, i + future)
    )


def utf8_key(value):
    return value.encode("utf-8")


def token_hex(value):
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.hex()
    return bytes(value).hex()


def read_csv(path):
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def load_shard(dbroot, allow_row):
    member_path = allow_row["member_path"]
    db_path = (dbroot / member_path).resolve()
    if not db_path.is_file():
        raise FileNotFoundError(str(db_path))
    con = sqlite3.connect("file:" + str(db_path) + "?mode=ro&immutable=1", uri=True)
    con.execute("PRAGMA query_only=ON")
    merged = con.execute("SELECT token FROM lidar WHERE channel='MergedPointCloud' ORDER BY token").fetchall()
    if len(merged) != 1:
        con.close()
        raise RuntimeError(f"{db_path}: expected one MergedPointCloud lidar, found {len(merged)}")
    sql = """
        SELECT lp.token, lp.timestamp, lp.scene_token,
               ep.timestamp, ep.x, ep.y, ep.z, ep.qw, ep.qx, ep.qy, ep.qz
        FROM lidar_pc AS lp
        LEFT JOIN ego_pose AS ep ON ep.token = lp.ego_pose_token
        WHERE lp.lidar_token = ?
        ORDER BY lp.timestamp, lp.token
    """
    rows = []
    for raw in con.execute(sql, (merged[0][0],)):
        rows.append(
            {
                "token": token_hex(raw[0]),
                "timestamp_us": int(raw[1]),
                "scene_token": token_hex(raw[2]),
                "ego_timestamp_us": None if raw[3] is None else int(raw[3]),
                "ego": tuple(raw[4:11]),
            }
        )
    con.close()
    timestamps = [r["timestamp_us"] for r in rows]
    if any(b < a for a, b in zip(timestamps, timestamps[1:])):
        raise RuntimeError(f"{db_path}: timestamp order decreased")
    by_timestamp = defaultdict(list)
    for idx, row in enumerate(rows):
        by_timestamp[row["timestamp_us"]].append(idx)
    return {
        "member_path": member_path,
        "db_path": str(db_path),
        "rows": rows,
        "timestamps": timestamps,
        "by_timestamp": by_timestamp,
    }


def ego_frame_valid(row):
    if row["ego_timestamp_us"] is None:
        return False
    if any(value is None or not math.isfinite(float(value)) for value in row["ego"]):
        return False
    qw, qx, qy, qz = (float(value) for value in row["ego"][3:7])
    return (qw * qw + qx * qx + qy * qy + qz * qz) > 0.0


def inspect_occurrence(shard, idx):
    rows = shard["rows"]
    anchor = rows[idx]
    source3 = source_covers(shard["timestamps"], anchor["timestamp_us"], 3_000_000)
    source6 = source_covers(shard["timestamps"], anchor["timestamp_us"], 6_000_000)
    ego3 = False
    ego_invalid_offsets = []
    ego_digest = ""
    if source3:
        sampled = rows[idx - 40 : idx + 61 : 2]
        if len(sampled) == 51:
            ego_invalid_offsets = [sample_i - 20 for sample_i, row in enumerate(sampled) if not ego_frame_valid(row)]
            ego3 = not ego_invalid_offsets
            ego_digest = sha256_bytes(
                canonical_bytes(
                    [
                        [r["timestamp_us"], r["ego_timestamp_us"], *[None if v is None else float(v) for v in r["ego"]]]
                        for r in sampled
                    ]
                )
            )
    window_digest = ""
    sampled_timestamp_digest = ""
    if source6:
        native = rows[idx - 40 : idx + 121]
        sampled = native[::2]
        window_digest = sha256_bytes(
            canonical_bytes([[r["timestamp_us"], r["token"], r["scene_token"]] for r in native])
        )
        sampled_timestamp_digest = sha256_bytes(canonical_bytes([r["timestamp_us"] for r in sampled]))
    return {
        "member_path": shard["member_path"],
        "source_row_index": idx,
        "actual_anchor_token": anchor["token"],
        "source_scene_token": anchor["scene_token"],
        "source_minus2_plus3": source3,
        "source_minus2_plus6": source6,
        "ego_minus2_plus3_valid": ego3,
        "ego_invalid_offsets_100ms": ego_invalid_offsets,
        "ego_minus2_plus3_sha256": ego_digest,
        "source_native_window_sha256": window_digest,
        "sampled_81_timestamps_sha256": sampled_timestamp_digest,
        "start_timestamp_us": rows[idx - 40]["timestamp_us"] if source6 else "",
        "end_timestamp_us": rows[idx + 120]["timestamp_us"] if source6 else "",
        "start_token": rows[idx - 40]["token"] if source6 else "",
        "end_token": rows[idx + 120]["token"] if source6 else "",
    }


def cap_indices(n):
    if n <= CAP:
        return list(range(n))
    values = [((2 * i + 1) * n) // (2 * CAP) for i in range(CAP)]
    if len(set(values)) != CAP:
        raise RuntimeError(f"cap index formula unexpectedly duplicated indices for n={n}: {values}")
    return values


def exclusion_reason(stage):
    if stage["mapping_status"] != "MAPPED":
        return "phase_mapping_no_source_observation_within_25000us"
    if not stage["ego_minus2_plus3_valid_any_shard"]:
        if not stage["source_minus2_plus3_any_shard"]:
            return "source_timeline_missing_minus2_plus3"
        return "ego_supervision_invalid_minus2_plus3"
    if not stage["source_minus2_plus6_any_shard"]:
        return "source_carrier_missing_minus2_plus6"
    if not stage["joint_qualified_any_shard"]:
        return "no_single_shard_joint_qualification"
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--allowlist", type=pathlib.Path, required=True)
    ap.add_argument("--dev-split", type=pathlib.Path, required=True)
    ap.add_argument("--dbroot", type=pathlib.Path, required=True)
    ap.add_argument("--outdir", type=pathlib.Path, required=True)
    ap.add_argument("--config", type=pathlib.Path, required=True)
    ap.add_argument("--split", required=True)
    ap.add_argument("--expected-recordings", type=int, required=True)
    args = ap.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    generated_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    all_allow = read_csv(args.allowlist)
    allow = [r for r in all_allow if r["split"] == args.split]
    dev_rows = read_csv(args.dev_split)
    dev_ids = {r["recording_id"] for r in dev_rows}
    allow_ids = {r["recording_id"] for r in allow}
    if dev_ids != allow_ids:
        raise RuntimeError(
            "development split and development allowlist IDs differ: "
            + json.dumps({"split_only": sorted(dev_ids - allow_ids), "allowlist_only": sorted(allow_ids - dev_ids)})
        )
    if len(dev_ids) != args.expected_recordings:
        raise RuntimeError(f"expected {args.expected_recordings} development recordings, found {len(dev_ids)}")

    split_by_id = {r["recording_id"]: r for r in dev_rows}
    groups = defaultdict(list)
    for row in allow:
        groups[row["recording_id"]].append(row)

    all_stages = []
    eligible_by_recording = defaultdict(list)
    recording_summaries = []
    content_conflicts = []
    db_shards_read = 0
    source_rows_read = 0

    for recording_id in sorted(groups, key=utf8_key):
        shards = [load_shard(args.dbroot, row) for row in sorted(groups[recording_id], key=lambda x: utf8_key(x["member_path"]))]
        db_shards_read += len(shards)
        source_rows_read += sum(len(s["rows"]) for s in shards)
        all_timestamps = sorted({ts for shard in shards for ts in shard["timestamps"]})
        if not all_timestamps:
            recording_summaries.append({"recording_id": recording_id, "theoretical": 0, "mapped": 0, "qualified": 0})
            continue
        lower, upper = all_timestamps[0], all_timestamps[-1]
        j0 = (lower + STRIDE_US - 1) // STRIDE_US
        j1 = upper // STRIDE_US
        rec_stage = []
        for grid_index in range(j0, j1 + 1):
            nominal = grid_index * STRIDE_US
            actual = nearest(all_timestamps, nominal)
            stage = {
                "split": args.split,
                "vehicle_day": split_by_id[recording_id]["vehicle_day"],
                "recording_id": recording_id,
                "grid_index": grid_index,
                "nominal_grid_timestamp_us": nominal,
                "actual_anchor_timestamp_us": "",
                "mapping_delta_us": "",
                "mapping_status": "PHASE_REJECT",
                "source_minus2_plus3_any_shard": False,
                "source_minus2_plus6_any_shard": False,
                "ego_minus2_plus3_valid_any_shard": False,
                "joint_qualified_any_shard": False,
                "qualified_occurrence_count": 0,
                "canonical_member_path": "",
                "canonical_source_scene_token": "",
                "canonical_actual_anchor_token": "",
                "source_native_window_sha256": "",
                "sampled_81_timestamps_sha256": "",
                "ego_minus2_plus3_sha256": "",
                "start_timestamp_us": "",
                "end_timestamp_us": "",
                "start_token": "",
                "end_token": "",
                "anchor_id": "",
                "eligible_before_dedup": False,
                "eligible_after_dedup": False,
                "cap_selected": False,
                "cap_selected_index": "",
                "exclusion_reason": "",
            }
            if actual is None or abs(actual - nominal) > MAX_MAP_DELTA_US:
                stage["exclusion_reason"] = exclusion_reason(stage)
                rec_stage.append(stage)
                continue
            stage["mapping_status"] = "MAPPED"
            stage["actual_anchor_timestamp_us"] = actual
            stage["mapping_delta_us"] = actual - nominal
            occurrences = []
            for shard in shards:
                for idx in shard["by_timestamp"].get(actual, []):
                    occurrences.append(inspect_occurrence(shard, idx))
            stage["source_minus2_plus3_any_shard"] = any(o["source_minus2_plus3"] for o in occurrences)
            stage["source_minus2_plus6_any_shard"] = any(o["source_minus2_plus6"] for o in occurrences)
            stage["ego_minus2_plus3_valid_any_shard"] = any(o["ego_minus2_plus3_valid"] for o in occurrences)
            joint = [o for o in occurrences if o["source_minus2_plus6"] and o["ego_minus2_plus3_valid"]]
            stage["joint_qualified_any_shard"] = bool(joint)
            stage["qualified_occurrence_count"] = len(joint)
            if joint:
                joint.sort(key=lambda o: (utf8_key(o["member_path"]), utf8_key(o["source_scene_token"]), utf8_key(o["actual_anchor_token"])))
                signatures = {
                    (o["source_native_window_sha256"], o["ego_minus2_plus3_sha256"], o["sampled_81_timestamps_sha256"])
                    for o in joint
                }
                if len(signatures) != 1:
                    content_conflicts.append(
                        {
                            "recording_id": recording_id,
                            "actual_anchor_timestamp_us": actual,
                            "occurrences": joint,
                        }
                    )
                canonical = joint[0]
                stage.update(
                    {
                        "canonical_member_path": canonical["member_path"],
                        "canonical_source_scene_token": canonical["source_scene_token"],
                        "canonical_actual_anchor_token": canonical["actual_anchor_token"],
                        "source_native_window_sha256": canonical["source_native_window_sha256"],
                        "sampled_81_timestamps_sha256": canonical["sampled_81_timestamps_sha256"],
                        "ego_minus2_plus3_sha256": canonical["ego_minus2_plus3_sha256"],
                        "start_timestamp_us": canonical["start_timestamp_us"],
                        "end_timestamp_us": canonical["end_timestamp_us"],
                        "start_token": canonical["start_token"],
                        "end_token": canonical["end_token"],
                        "anchor_id": f"dev15:{recording_id}:{actual}",
                        "eligible_before_dedup": True,
                    }
                )
            stage["exclusion_reason"] = exclusion_reason(stage)
            rec_stage.append(stage)

        rec_stage.sort(
            key=lambda r: (
                int(r["actual_anchor_timestamp_us"]) if r["actual_anchor_timestamp_us"] != "" else int(r["nominal_grid_timestamp_us"]),
                utf8_key(recording_id),
                utf8_key(r["anchor_id"]),
                int(r["grid_index"]),
            )
        )
        seen = set()
        for stage in rec_stage:
            if not stage["eligible_before_dedup"]:
                continue
            identity = (recording_id, int(stage["actual_anchor_timestamp_us"]))
            if identity in seen:
                stage["exclusion_reason"] = "duplicate_identity_after_qualification"
                continue
            seen.add(identity)
            stage["eligible_after_dedup"] = True
            eligible_by_recording[recording_id].append(stage)
        all_stages.extend(rec_stage)
        recording_summaries.append(
            {
                "recording_id": recording_id,
                "vehicle_day": split_by_id[recording_id]["vehicle_day"],
                "theoretical": len(rec_stage),
                "mapped": sum(r["mapping_status"] == "MAPPED" for r in rec_stage),
                "source_minus2_plus6": sum(r["source_minus2_plus6_any_shard"] for r in rec_stage),
                "ego_minus2_plus3": sum(r["ego_minus2_plus3_valid_any_shard"] for r in rec_stage),
                "joint_qualified": sum(r["eligible_after_dedup"] for r in rec_stage),
            }
        )

    if content_conflicts:
        conflict_path = args.outdir / "CONTENT_CONFLICTS.json"
        conflict_path.write_bytes(json.dumps(content_conflicts, indent=2, sort_keys=True).encode("utf-8") + b"\n")
        raise RuntimeError(f"content conflicts found; affected selection stopped; see {conflict_path}")

    selected = []
    for recording_id in sorted(eligible_by_recording, key=utf8_key):
        rows = eligible_by_recording[recording_id]
        rows.sort(key=lambda r: (int(r["actual_anchor_timestamp_us"]), utf8_key(recording_id), utf8_key(r["anchor_id"])))
        chosen = cap_indices(len(rows))
        for selected_i, source_i in enumerate(chosen):
            rows[source_i]["cap_selected"] = True
            rows[source_i]["cap_selected_index"] = selected_i
            selected.append(rows[source_i])
        for source_i, row in enumerate(rows):
            if source_i not in set(chosen):
                row["exclusion_reason"] = "cap20_integer_index_not_selected"

    selected.sort(key=lambda r: (utf8_key(r["recording_id"]), int(r["actual_anchor_timestamp_us"]), utf8_key(r["anchor_id"])))
    exclusions = [r for r in all_stages if not r["cap_selected"]]
    new_coverage_exclusions = [
        r
        for r in all_stages
        if r["mapping_status"] == "MAPPED"
        and r["ego_minus2_plus3_valid_any_shard"]
        and not r["source_minus2_plus6_any_shard"]
    ]

    anchor_fields = [
        "split", "vehicle_day", "recording_id", "anchor_id", "grid_index", "nominal_grid_timestamp_us",
        "actual_anchor_timestamp_us", "mapping_delta_us", "canonical_member_path", "canonical_source_scene_token",
        "canonical_actual_anchor_token", "start_timestamp_us", "end_timestamp_us", "start_token", "end_token",
        "sampled_81_timestamps_sha256", "source_native_window_sha256", "ego_minus2_plus3_sha256",
        "qualified_occurrence_count", "cap_selected_index", "code_version", "mapping_version", "mapping_ancestor_sha256",
    ]
    selected_rows = []
    for r in selected:
        selected_rows.append(
            {
                **r,
                "code_version": CODE_VERSION,
                "mapping_version": MAPPING_VERSION,
                "mapping_ancestor_sha256": MAPPING_ANCESTOR_SHA256,
            }
        )
    write_csv(args.outdir / "dev_anchors.csv", anchor_fields, selected_rows)

    exclusion_fields = [
        "split", "vehicle_day", "recording_id", "grid_index", "nominal_grid_timestamp_us", "actual_anchor_timestamp_us",
        "mapping_delta_us", "mapping_status", "source_minus2_plus3_any_shard", "source_minus2_plus6_any_shard",
        "ego_minus2_plus3_valid_any_shard", "joint_qualified_any_shard", "eligible_before_dedup",
        "eligible_after_dedup", "exclusion_reason",
    ]
    write_csv(args.outdir / "dev_anchor_exclusions.csv", exclusion_fields, exclusions)
    write_csv(args.outdir / "coverage_condition_new_exclusions.csv", exclusion_fields, new_coverage_exclusions)

    dev_csv_sha = sha256_file(args.outdir / "dev_anchors.csv")
    stable_manifest = {
        "schema": "formal-dev-anchor-manifest-v1",
        "code_version": CODE_VERSION,
        "mapping_version": MAPPING_VERSION,
        "mapping_ancestor_sha256": MAPPING_ANCESTOR_SHA256,
        "identity_key": ["recording_id", "actual_anchor_timestamp_us"],
        "stride_us": STRIDE_US,
        "mapping_tolerance_us_inclusive": MAX_MAP_DELTA_US,
        "mapping_tie_break": "earlier source timestamp",
        "source_carrier_window": "[-2,+6] at native 20 Hz, one DB shard, no stitching",
        "ego_scoring_window": "[-2,+3] sampled at 10 Hz; linked ego_pose exists with finite xyz/quaternion and nonzero quaternion",
        "ego_requirement_after_plus3": False,
        "movement_distance_filter": False,
        "cap": CAP,
        "cap_formula": "floor((2*i+1)*n/(2*20)), i=0..19 when n>20; otherwise all",
        "source_split_sha256": sha256_file(args.dev_split),
        "source_allowlist_sha256": sha256_file(args.allowlist),
        "source_config_sha256": sha256_file(args.config),
        "recording_count": len(dev_ids),
        "anchor_count": len(selected_rows),
        "dev_anchors_csv_sha256": dev_csv_sha,
        "anchors": [
            {
                "recording_id": r["recording_id"],
                "actual_anchor_timestamp_us": int(r["actual_anchor_timestamp_us"]),
                "anchor_id": r["anchor_id"],
            }
            for r in selected_rows
        ],
    }
    stable_manifest["selection_sha256"] = sha256_bytes(canonical_bytes(stable_manifest))
    (args.outdir / "dev_anchors.json").write_bytes(
        json.dumps(stable_manifest, indent=2, sort_keys=True).encode("utf-8") + b"\n"
    )

    reason_counts = Counter(r["exclusion_reason"] for r in exclusions)
    summary = {
        "schema": "formal-dev-anchor-count-summary-v1",
        "recordings": len(dev_ids),
        "db_shards_read": db_shards_read,
        "source_rows_read": source_rows_read,
        "theoretical_grid_candidates": len(all_stages),
        "mapped_candidates": sum(r["mapping_status"] == "MAPPED" for r in all_stages),
        "source_carrier_minus2_plus6_candidates": sum(r["source_minus2_plus6_any_shard"] for r in all_stages),
        "ego_scoring_minus2_plus3_candidates": sum(r["ego_minus2_plus3_valid_any_shard"] for r in all_stages),
        "joint_qualified_before_dedup": sum(r["eligible_before_dedup"] for r in all_stages),
        "joint_qualified_after_dedup": sum(r["eligible_after_dedup"] for r in all_stages),
        "selected_after_cap20": len(selected_rows),
        "recordings_with_zero_selected": sum(not eligible_by_recording.get(rid) for rid in dev_ids),
        "coverage_condition_new_exclusions": len(new_coverage_exclusions),
        "exclusion_reason_counts": dict(sorted(reason_counts.items())),
        "per_recording": recording_summaries,
        "historical_pilot_note": "941->930 is retained only as a historical fixed-15 pilot raw time-coverage record; it is not this population qualification result.",
    }
    (args.outdir / "count_summary.json").write_bytes(
        json.dumps(summary, indent=2, sort_keys=True).encode("utf-8") + b"\n"
    )

    errata = f"""# Dev anchor eligibility erratum — 2026-10-23

场景承载覆盖条件改变，ego 评分资格不变。

- 场景承载现在要求单一源 DB shard 的真实时间轴完整覆盖 `[-2,+6]`，用于直接承载统一 81 帧场景；不跨 shard 或缺失片段拼接。
- ego 监督有效性与评分资格仍只按 `[-2,+3]` 判断；不向后续三秒增加 ego 标签要求。
- 本次 dev 锚点资格不应用训练目标的移动距离筛选。
- 新增覆盖条件排除清单：`coverage_condition_new_exclusions.csv`（生成后 SHA-256 见 `SHA256SUMS.txt`）。
- `941 -> 930` 仅保留为历史 fixed-15 pilot 的原始时间覆盖记录，不是本次 146 个 development recording 的资格普查结果。

正式名单选择哈希：`{stable_manifest['selection_sha256']}`。
"""
    (args.outdir / "ERRATUM_2026-10-23.md").write_bytes(errata.encode("utf-8"))

    run_result = {
        "schema": "task-b-run-result-v1",
        "status": "PASS",
        "generated_server_utc": generated_utc,
        "elapsed_s": time.monotonic() - start,
        "pid": os.getpid(),
        "single_process": True,
        "gpu_used": False,
        "code_version": CODE_VERSION,
        "mapping_version": MAPPING_VERSION,
        "mapping_ancestor_sha256": MAPPING_ANCESTOR_SHA256,
        "selection_sha256": stable_manifest["selection_sha256"],
        "selected_anchor_count": len(selected_rows),
        "coverage_condition_new_exclusion_count": len(new_coverage_exclusions),
    }
    (args.outdir / "run_result.json").write_bytes(
        json.dumps(run_result, indent=2, sort_keys=True).encode("utf-8") + b"\n"
    )

    outputs = sorted(p for p in args.outdir.iterdir() if p.is_file() and p.name != "SHA256SUMS.txt")
    with (args.outdir / "SHA256SUMS.txt").open("w", encoding="utf-8", newline="\n") as f:
        for path in outputs:
            f.write(f"{sha256_file(path)}  {path.name}\n")
    print(json.dumps(run_result, sort_keys=True))


if __name__ == "__main__":
    main()
