#!/usr/bin/env python3
"""Read-only nuPlan training-candidate census for Task A.

Single-process by design. It opens only allowlisted train_pool_v2 DB members in
SQLite immutable/query-only mode, never reads maps, and never writes H5.
"""
from __future__ import annotations

import argparse
import bisect
import csv
import gzip
import hashlib
import io
import json
import os
import pathlib
import sqlite3
import sys
import time
import types
from collections import Counter, defaultdict
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple

import numpy as np

STEPS_S = (2, 4, 6, 8, 10, 12, 16, 20)
NATIVE_US = 50_000
HALF_US = 25_000
MODEL_US = 100_000
ANCHOR_RAW_INDEX = 40
RAW_WINDOW = 161
MODEL_WINDOW = 81
CAP = 500


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            b = f.read(8 << 20)
            if not b:
                return h.hexdigest()
            h.update(b)


def canon(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canon(value)).hexdigest()


def atomic_json(path: pathlib.Path, value: Any) -> None:
    tmp = path.with_name("." + path.name + ".next.tmp")
    if tmp.exists():
        raise RuntimeError(f"residual temp file exists: {tmp}")
    with tmp.open("xb") as f:
        f.write(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True).encode("utf-8") + b"\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def deterministic_gzip_text(path: pathlib.Path):
    raw = path.open("xb")
    gz = gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0)
    text = io.TextIOWrapper(gz, encoding="utf-8", newline="")
    return raw, gz, text


def load_vendor(unitraj_root: pathlib.Path, metadrive_root: pathlib.Path, scenarionet_root: pathlib.Path) -> None:
    for root in (str(scenarionet_root), str(metadrive_root), str(unitraj_root)):
        if root not in sys.path:
            sys.path.insert(0, root)
    # Match the accepted V3 harness: load only the required UniTraj package path.
    for name, path in (("unitraj", unitraj_root / "unitraj"), ("unitraj.datasets", unitraj_root / "unitraj" / "datasets")):
        if name not in sys.modules:
            module = types.ModuleType(name)
            module.__path__ = [str(path)]
            module.__package__ = name
            sys.modules[name] = module


def read_csv(path: pathlib.Path) -> List[Dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def open_ro(path: pathlib.Path) -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{path}?mode=ro&immutable=1", uri=True)
    con.execute("PRAGMA query_only=ON")
    con.row_factory = sqlite3.Row
    return con


def read_observations(db_path: pathlib.Path) -> List[Dict[str, Any]]:
    con = open_ro(db_path)
    try:
        lidar = con.execute("SELECT token FROM lidar WHERE channel='MergedPointCloud'").fetchone()
        if lidar is None:
            raise RuntimeError(f"MergedPointCloud lidar missing: {db_path}")
        rows = con.execute(
            "SELECT token,timestamp FROM lidar_pc WHERE lidar_token=? ORDER BY timestamp,token", (lidar[0],)
        ).fetchall()
        return [{"token": bytes(r["token"]).hex(), "timestamp_us": int(r["timestamp"])} for r in rows]
    finally:
        con.close()


def nearest(sorted_values: Sequence[int], target: int) -> int | None:
    i = bisect.bisect_left(sorted_values, target)
    choices = []
    if i < len(sorted_values):
        choices.append(sorted_values[i])
    if i:
        choices.append(sorted_values[i - 1])
    return min(choices, key=lambda x: (abs(x - target), x)) if choices else None


def enumerate_recording(recording_id: str, member_rows: Sequence[Mapping[str, str]], dbroot: pathlib.Path):
    shards: Dict[str, List[Dict[str, Any]]] = {}
    occurrences: Dict[int, List[Tuple[str, str]]] = defaultdict(list)
    for member in sorted(member_rows, key=lambda x: x["member_path"].encode("utf-8")):
        member_path = member["member_path"]
        db_path = (dbroot / member_path).resolve()
        if dbroot.resolve() not in db_path.parents:
            raise RuntimeError(f"DB path escape: {db_path}")
        obs = read_observations(db_path)
        shards[member_path] = obs
        for row in obs:
            occurrences[row["timestamp_us"]].append((row["token"], member_path))
    all_times = sorted(occurrences)
    if not all_times:
        return [], [], shards
    start_j = (all_times[0] + 2_000_000 - 1) // 2_000_000
    end_j = all_times[-1] // 2_000_000
    mapping_rows, windows = [], []
    seen_identity = set()
    for j in range(start_j, end_j + 1):
        nominal = j * 2_000_000
        actual = nearest(all_times, nominal)
        status = "MAPPED"
        detail = ""
        if actual is None or abs(actual - nominal) > HALF_US:
            mapping_rows.append({
                "recording_id": recording_id, "grid_index_2s": j,
                "nominal_grid_timestamp_us": nominal, "actual_anchor_timestamp_us": "",
                "status": "NO_OBSERVATION_WITHIN_HALF_INTERVAL", "detail": "",
            })
            continue
        token, member_path = min(
            occurrences[actual], key=lambda x: (bytes.fromhex(x[0]), x[1].encode("utf-8"))
        )
        identity = (recording_id, actual)
        obs = shards[member_path]
        lookup = {(r["token"], r["timestamp_us"]): i for i, r in enumerate(obs)}
        idx = lookup[(token, actual)]
        if identity in seen_identity:
            status = "DUPLICATE_IDENTITY"
        elif idx < ANCHOR_RAW_INDEX or idx + 120 >= len(obs):
            status = "NO_SINGLE_SHARD_81_FRAME_COVERAGE"
            detail = f"source_row_index={idx}; shard_rows={len(obs)}"
        else:
            raw = obs[idx - 40:idx + 121]
            gaps = np.diff(np.asarray([r["timestamp_us"] for r in raw], dtype=np.int64))
            if len(raw) != RAW_WINDOW or np.any(2 * np.abs(gaps - NATIVE_US) > NATIVE_US):
                status = "NATIVE_GAP_OUT_OF_TOLERANCE"
                detail = f"raw_rows={len(raw)}"
            else:
                sampled = raw[::2]
                if len(sampled) != MODEL_WINDOW or sampled[20]["timestamp_us"] != actual:
                    status = "MODEL_FRAME_MAPPING_MISMATCH"
                else:
                    seen_identity.add(identity)
                    windows.append({
                        "recording_id": recording_id,
                        "grid_index_2s": j,
                        "nominal_grid_timestamp_us": nominal,
                        "actual_anchor_timestamp_us": actual,
                        "actual_anchor_token": token,
                        "member_path": member_path,
                        "source_row_index": idx,
                        "model_tokens": [r["token"] for r in sampled],
                        "model_timestamps_us": [r["timestamp_us"] for r in sampled],
                        "model_timestamps_sha256": digest([r["timestamp_us"] for r in sampled]),
                    })
                    status = "WINDOW_COVERED"
        mapping_rows.append({
            "recording_id": recording_id, "grid_index_2s": j,
            "nominal_grid_timestamp_us": nominal, "actual_anchor_timestamp_us": actual,
            "status": status, "detail": detail,
        })
    return mapping_rows, windows, shards


CATEGORY_TO_MD = {
    "vehicle": "VEHICLE",
    "pedestrian": "PEDESTRIAN",
    "bicycle": "CYCLIST",
    "traffic_cone": "TRAFFIC_CONE",
    "barrier": "TRAFFIC_BARRIER",
}


def chunks(values: Sequence[bytes], size: int = 400):
    for i in range(0, len(values), size):
        yield values[i:i + size]


def load_frame_payloads(db_path: pathlib.Path, tokens_hex: Sequence[str]):
    tokens = sorted({bytes.fromhex(x) for x in tokens_hex})
    ego: Dict[str, Tuple[float, float, float]] = {}
    detections: Dict[str, List[Tuple[Any, ...]]] = defaultdict(list)
    con = open_ro(db_path)
    try:
        for batch in chunks(tokens):
            marks = ",".join("?" for _ in batch)
            for r in con.execute(
                f"SELECT lp.token AS lp_token,ep.x,ep.y,ep.z FROM lidar_pc lp "
                f"JOIN ego_pose ep ON ep.token=lp.ego_pose_token WHERE lp.token IN ({marks})", batch
            ):
                ego[bytes(r["lp_token"]).hex()] = (float(r["x"]), float(r["y"]), float(r["z"]))
            query = (
                "SELECT lp.token AS lp_token,c.name AS category_name,lb.track_token,"
                "lb.x,lb.y,lb.z FROM lidar_box lb "
                "JOIN track t ON t.token=lb.track_token "
                "JOIN category c ON c.token=t.category_token "
                "JOIN lidar_pc lp ON lp.token=lb.lidar_pc_token "
                f"WHERE lp.token IN ({marks}) ORDER BY lp.timestamp,lb.track_token"
            )
            for r in con.execute(query, batch):
                category = str(r["category_name"])
                if category not in CATEGORY_TO_MD:
                    continue
                detections[bytes(r["lp_token"]).hex()].append((
                    bytes(r["track_token"]).hex(), CATEGORY_TO_MD[category],
                    float(r["x"]), float(r["y"]), float(r["z"]),
                ))
    finally:
        con.close()
    missing_ego = [x.hex() for x in tokens if x.hex() not in ego]
    if missing_ego:
        raise RuntimeError(f"missing ego pose for {len(missing_ego)} requested lidar frames in {db_path}")
    return ego, detections


def scenario_for_window(window: Mapping[str, Any], ego, detections):
    tracks: Dict[str, Dict[str, Any]] = {}
    n = len(window["model_tokens"])
    for frame_idx, token in enumerate(window["model_tokens"]):
        for track_id, typ, x, y, z in detections.get(token, []):
            if track_id not in tracks:
                tracks[track_id] = {
                    "type": typ,
                    "state": {"position": np.zeros((n, 3), dtype=np.float64),
                              "valid": np.zeros(n, dtype=np.int8)},
                }
            elif tracks[track_id]["type"] != typ:
                raise RuntimeError(f"track type changed within window: {track_id}")
            tracks[track_id]["state"]["position"][frame_idx] = (x, y, z)
            tracks[track_id]["state"]["valid"][frame_idx] = 1
    ego_pos = np.asarray([ego[t] for t in window["model_tokens"]], dtype=np.float64)
    tracks["ego"] = {"type": "VEHICLE", "state": {"position": ego_pos, "valid": np.ones(n, dtype=np.int8)}}
    return {"tracks": tracks, "metadata": {"sdc_id": "ego"}}


def cap_indices(n: int, cap: int = CAP) -> List[int]:
    if n <= cap:
        return list(range(n))
    result = [((2 * i + 1) * n) // (2 * cap) for i in range(cap)]
    if len(set(result)) != cap:
        raise RuntimeError(f"registered cap indices are not unique: n={n}")
    return result


def emit_stride_outputs(output: pathlib.Path, eligible_rows, mapping_rows):
    counts = {}
    for step in STEPS_S:
        stride_us = step * 1_000_000
        mapping = [r for r in mapping_rows if int(r["nominal_grid_timestamp_us"]) % stride_us == 0]
        eligible = [r for r in eligible_rows if int(r["nominal_grid_timestamp_us"]) % stride_us == 0]
        by_day: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for row in eligible:
            by_day[row["vehicle_day"]].append(row)
        selected = []
        upper_bound = 0
        for day in sorted(by_day, key=lambda x: x.encode("utf-8")):
            rows = sorted(by_day[day], key=lambda r: (
                int(r["actual_anchor_timestamp_us"]),
                r["recording_id"].encode("utf-8"),
                r["anchor_id"].encode("utf-8"),
            ))
            selected.extend(rows[i] for i in cap_indices(len(rows)))
            upper_bound += sum(sorted((int(x["eligible_vehicle_target_count"]) for x in rows), reverse=True)[:CAP])
        selected = sorted(selected, key=lambda r: (
            r["vehicle_day"].encode("utf-8"), int(r["actual_anchor_timestamp_us"]),
            r["recording_id"].encode("utf-8"), r["anchor_id"].encode("utf-8"),
        ))
        path = output / f"train_anchors_stride_{step:02d}s_cap500.csv.gz"
        raw, gz, text = deterministic_gzip_text(path)
        try:
            fields = [
                "vehicle_day", "recording_id", "anchor_id", "nominal_grid_timestamp_us",
                "actual_anchor_timestamp_us", "actual_anchor_token", "member_path",
                "eligible_vehicle_target_count", "eligible_vehicle_track_ids_json",
                "cache_key", "cache_namespace_sha256", "model_timestamps_sha256",
            ]
            w = csv.DictWriter(text, fieldnames=fields, extrasaction="ignore")
            w.writeheader(); w.writerows(selected)
        finally:
            text.close(); raw.close()
        statuses = Counter(r["status"] for r in mapping)
        covered = statuses["WINDOW_COVERED"] + statuses["NO_ELIGIBLE_VEHICLE_TARGET"]
        counts[str(step)] = {
            "epoch_grid_candidates": len(mapping),
            "mapped_within_half_interval": len(mapping) - statuses["NO_OBSERVATION_WITHIN_HALF_INTERVAL"],
            "single_shard_81_frame_coverage": covered,
            "eligible_anchors_pre_cap": len(eligible),
            "eligible_anchors_post_cap": len(selected),
            "exact_vehicle_targets_post_cap": sum(int(x["eligible_vehicle_target_count"]) for x in selected),
            "vehicle_target_count_upper_bound_top500_per_vehicle_day": upper_bound,
            "upper_bound_basis": "every actual training target is in the production-qualified VEHICLE set for the same pre-cap eligible anchor; any cap500 choice contributes at most the sum of that vehicle-day's 500 largest such counts",
            "mapping_status_counts": dict(sorted(statuses.items())),
            "manifest": path.name,
            "manifest_sha256": sha256_file(path),
        }
    atomic_json(output / "stride_counts.json", {"schema": "task-a-stride-counts-v1.0.0", "steps_seconds": counts})
    return counts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("pilot", "full"), required=True)
    ap.add_argument("--dbroot", type=pathlib.Path, required=True)
    ap.add_argument("--allowlist", type=pathlib.Path, required=True)
    ap.add_argument("--train-recordings", type=pathlib.Path, required=True)
    ap.add_argument("--pilot-manifest", type=pathlib.Path, required=True)
    ap.add_argument("--member-results", type=pathlib.Path, required=True)
    ap.add_argument("--config", type=pathlib.Path, required=True)
    ap.add_argument("--unitraj-root", type=pathlib.Path, required=True)
    ap.add_argument("--metadrive-root", type=pathlib.Path, required=True)
    ap.add_argument("--scenarionet-root", type=pathlib.Path, required=True)
    ap.add_argument("--output", type=pathlib.Path, required=True)
    ap.add_argument("--limit-recordings", type=int)
    args = ap.parse_args()

    os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")
    load_vendor(args.unitraj_root, args.metadrive_root, args.scenarionet_root)
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    from eligibility_v1_0_0 import EXPECTED_BINDINGS, anchor_cache_key, cache_namespace, training_target_eligibility

    actual_unitraj_hash = sha256_file(args.unitraj_root / "unitraj" / "datasets" / "base_dataset.py")
    actual_metadrive_hash = sha256_file(args.metadrive_root / "metadrive" / "scenario" / "scenario_description.py")
    if actual_unitraj_hash != EXPECTED_BINDINGS.unitraj_base_dataset_sha256:
        raise RuntimeError("bound UniTraj base_dataset.py hash mismatch")
    if actual_metadrive_hash != EXPECTED_BINDINGS.metadrive_scenario_description_sha256:
        raise RuntimeError("bound MetaDrive scenario_description.py hash mismatch")
    config = json.loads(args.config.read_text("utf-8"))
    source_version = config["source_version"]
    for path, expected in (
        (args.allowlist, source_version["frozen_allowlist_sha256"]),
        (args.train_recordings, source_version["train_recordings_sha256"]),
        (args.member_results, source_version["member_results_sha256"]),
    ):
        if sha256_file(path) != expected:
            raise RuntimeError(f"frozen input hash mismatch: {path}")

    allow = [r for r in read_csv(args.allowlist) if r["split"] == "train_pool_v2"]
    allowed_by_rec: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    for row in allow:
        allowed_by_rec[row["recording_id"]].append(row)
    registered = read_csv(args.train_recordings)
    registered_ids = {r["recording_id"] for r in registered}
    if set(allowed_by_rec) != registered_ids:
        raise RuntimeError("train recording membership differs between frozen recording list and extraction allowlist")
    vehicle_day = {r["recording_id"]: r["vehicle_day"] for r in registered}
    if args.mode == "pilot":
        pilot = [r for r in read_csv(args.pilot_manifest) if r["source_split"] == "train_pool_v2"]
        rec_ids = [r["recording_id"] for r in pilot]
        missing = set(rec_ids) - registered_ids
        if missing:
            raise RuntimeError(f"pilot contains non-train recordings: {sorted(missing)}")
    else:
        rec_ids = sorted(registered_ids, key=lambda x: x.encode("utf-8"))
    if args.limit_recordings is not None:
        rec_ids = rec_ids[:args.limit_recordings]
    if not rec_ids:
        raise RuntimeError("empty recording selection")
    if args.output.exists():
        raise RuntimeError(f"refuse overwrite: {args.output}")
    args.output.mkdir(parents=False)

    model_cfg = config["model_equivalence"]["autobot"]
    namespace = cache_namespace(source_version, model_cfg)
    start = time.monotonic()
    total_selected_bytes = sum(int(x["uncompressed_db_bytes"]) for r in rec_ids for x in allowed_by_rec[r])
    full_train_bytes = sum(int(x["uncompressed_db_bytes"]) for x in allow)
    mapping_rows: List[Dict[str, Any]] = []
    eligible_rows: List[Dict[str, Any]] = []
    exclusion_counts = Counter()
    processed_bytes = 0

    cache_path = args.output / "eligibility_cache_2s.csv.gz"
    exclusion_path = args.output / "target_exclusions_2s.csv.gz"
    raw_cache, gz_cache, txt_cache = deterministic_gzip_text(cache_path)
    raw_exc, gz_exc, txt_exc = deterministic_gzip_text(exclusion_path)
    cache_fields = [
        "vehicle_day", "recording_id", "anchor_id", "grid_index_2s", "nominal_grid_timestamp_us",
        "actual_anchor_timestamp_us", "actual_anchor_token", "member_path", "source_row_index",
        "anchor_eligible", "eligible_vehicle_target_count", "eligible_vehicle_track_ids_json", "cache_key",
        "cache_namespace_sha256", "model_timestamps_sha256",
    ]
    exc_fields = [
        "recording_id", "actual_anchor_timestamp_us", "track_id", "object_type", "all_reasons_json",
        "valid_length", "track_length", "moving_distance_m", "anchor_valid", "future_valid_frames",
    ]
    cache_writer = csv.DictWriter(txt_cache, fieldnames=cache_fields, extrasaction="ignore"); cache_writer.writeheader()
    exc_writer = csv.DictWriter(txt_exc, fieldnames=exc_fields, extrasaction="ignore"); exc_writer.writeheader()
    try:
        for ordinal, rec_id in enumerate(rec_ids, start=1):
            rec_mapping, windows, _ = enumerate_recording(rec_id, allowed_by_rec[rec_id], args.dbroot)
            mapping_rows.extend(rec_mapping)
            by_member: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
            for w in windows:
                by_member[w["member_path"]].append(w)
            for member_path in sorted(by_member, key=lambda x: x.encode("utf-8")):
                member_windows = by_member[member_path]
                requested_tokens = [t for w in member_windows for t in w["model_tokens"]]
                ego, detections = load_frame_payloads(args.dbroot / member_path, requested_tokens)
                for w in member_windows:
                    result = training_target_eligibility(
                        scenario_for_window(w, ego, detections), w["model_timestamps_us"], ("VEHICLE",)
                    )
                    for row in result["diagnostic_exclusions"]:
                        reasons = list(row["all_reasons"])
                        exclusion_counts.update(reasons)
                        exc_writer.writerow({
                            "recording_id": rec_id,
                            "actual_anchor_timestamp_us": w["actual_anchor_timestamp_us"],
                            "track_id": row["track_id"], "object_type": row["object_type"],
                            "all_reasons_json": json.dumps(reasons, separators=(",", ":")),
                            "valid_length": row["valid_length"], "track_length": row["track_length"],
                            "moving_distance_m": format(row["moving_distance_m"], ".17g"),
                            "anchor_valid": int(row["anchor_valid"]),
                            "future_valid_frames": row["future_valid_frames"],
                        })
                    anchor_id = f"epoch_grid_us:{w['nominal_grid_timestamp_us']}"
                    row = {
                        "vehicle_day": vehicle_day[rec_id], "recording_id": rec_id, "anchor_id": anchor_id,
                        "grid_index_2s": w["grid_index_2s"],
                        "nominal_grid_timestamp_us": w["nominal_grid_timestamp_us"],
                        "actual_anchor_timestamp_us": w["actual_anchor_timestamp_us"],
                        "actual_anchor_token": w["actual_anchor_token"], "member_path": member_path,
                        "source_row_index": w["source_row_index"],
                        "anchor_eligible": int(result["target_count"] > 0),
                        "eligible_vehicle_target_count": result["target_count"],
                        "eligible_vehicle_track_ids_json": json.dumps(result["target_track_ids"], separators=(",", ":")),
                        "cache_namespace_sha256": namespace["sha256"],
                        "model_timestamps_sha256": w["model_timestamps_sha256"],
                    }
                    row["cache_key"] = anchor_cache_key(namespace["sha256"], rec_id, w["actual_anchor_timestamp_us"])
                    cache_writer.writerow(row)
                    if result["target_count"] == 0:
                        for m in reversed(rec_mapping):
                            if (m["nominal_grid_timestamp_us"] == w["nominal_grid_timestamp_us"] and
                                    m["status"] == "WINDOW_COVERED"):
                                m["status"] = "NO_ELIGIBLE_VEHICLE_TARGET"
                                break
                        continue
                    eligible_rows.append(row)
            processed_bytes += sum(int(x["uncompressed_db_bytes"]) for x in allowed_by_rec[rec_id])
            elapsed = time.monotonic() - start
            progress = {
                "schema": "task-a-progress-v1.0.0", "mode": args.mode,
                "recordings_done": ordinal, "recordings_total": len(rec_ids),
                "last_recording_id": rec_id, "elapsed_s": elapsed,
                "processed_source_bytes": processed_bytes, "selected_source_bytes": total_selected_bytes,
                "eligible_2s_anchors_so_far": len(eligible_rows),
                "measured_bytes_per_second": processed_bytes / elapsed if elapsed else None,
                "full_train_eta_seconds_from_measured_rate": (full_train_bytes / (processed_bytes / elapsed)) if processed_bytes and elapsed else None,
            }
            atomic_json(args.output / "progress.json", progress)
            print(json.dumps(progress, sort_keys=True), flush=True)
    finally:
        txt_cache.close(); raw_cache.close(); txt_exc.close(); raw_exc.close()

    mapping_path = args.output / "anchor_mapping_and_anchor_exclusions_2s.csv.gz"
    raw, gz, text = deterministic_gzip_text(mapping_path)
    try:
        fields = ["recording_id", "grid_index_2s", "nominal_grid_timestamp_us", "actual_anchor_timestamp_us", "status", "detail"]
        w = csv.DictWriter(text, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(mapping_rows)
    finally:
        text.close(); raw.close()
    counts = emit_stride_outputs(args.output, eligible_rows, mapping_rows)
    elapsed = time.monotonic() - start
    run = {
        "schema": "task-a-training-census-run-v1.0.0", "mode": args.mode,
        "started_recording_count": len(rec_ids), "completed_recording_count": len(rec_ids),
        "recording_ids": rec_ids, "elapsed_s": elapsed,
        "selected_source_bytes": total_selected_bytes,
        "measured_recordings_per_second": len(rec_ids) / elapsed,
        "measured_source_bytes_per_second": total_selected_bytes / elapsed,
        "full_train_source_bytes": full_train_bytes,
        "full_train_eta_seconds_from_measured_source_rate": full_train_bytes / (total_selected_bytes / elapsed),
        "eligibility_cache_namespace": namespace,
        "production_source_hashes": {
            "unitraj_base_dataset_sha256": actual_unitraj_hash,
            "metadrive_scenario_description_sha256": actual_metadrive_hash,
        },
        "maps_read": False, "gpu_used": False, "processes": 1,
        "thread_limits": {k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS")},
        "eligible_2s_anchors": len(eligible_rows),
        "target_exclusion_reason_counts": dict(sorted(exclusion_counts.items())),
        "stride_counts": counts,
    }
    atomic_json(args.output / "run_result.json", run)
    hashes = []
    for path in sorted(args.output.iterdir(), key=lambda x: x.name.encode("utf-8")):
        if path.name == "SHA256SUMS.txt" or not path.is_file():
            continue
        hashes.append(f"{sha256_file(path)}  {path.name}")
    (args.output / "SHA256SUMS.txt").write_text("\n".join(hashes) + "\n", encoding="utf-8")
    print(json.dumps({"status": "COMPLETED", "mode": args.mode, "elapsed_s": elapsed,
                      "eligible_2s_anchors": len(eligible_rows), "output": str(args.output)}), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

