#!/usr/bin/env python3
"""Restart-safe Task A training-candidate census.

Version 1.0.2 keeps the v1.0.1 scientific computation unchanged while making
each recording an atomic checkpoint.  It can import only the recordings that a
closed v1.0.1 run's atomic progress.json confirms as complete.  The old output
is never modified.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import os
import pathlib
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, Iterable, List, Mapping, Sequence

import scan_training_candidates_v1_0_1 as base

SCHEMA = "task-a-training-census-v1.0.2"
CACHE_FIELDS = [
    "vehicle_day", "recording_id", "anchor_id", "grid_index_2s", "nominal_grid_timestamp_us",
    "actual_anchor_timestamp_us", "actual_anchor_token", "member_path", "source_row_index",
    "anchor_eligible", "eligible_vehicle_target_count", "eligible_vehicle_track_ids_json", "cache_key",
    "cache_namespace_sha256", "model_timestamps_sha256",
]
EXCLUSION_FIELDS = [
    "recording_id", "actual_anchor_timestamp_us", "track_id", "object_type", "all_reasons_json",
    "valid_length", "track_length", "moving_distance_m", "anchor_valid", "future_valid_frames",
]
MAPPING_FIELDS = [
    "recording_id", "grid_index_2s", "nominal_grid_timestamp_us", "actual_anchor_timestamp_us",
    "status", "detail",
]


def atomic_gzip_csv(path: pathlib.Path, fields: Sequence[str], rows: Iterable[Mapping[str, Any]]) -> None:
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}.{time.time_ns()}")
    raw = tmp.open("xb")
    gz = gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0)
    text = __import__("io").TextIOWrapper(gz, encoding="utf-8", newline="")
    try:
        writer = csv.DictWriter(text, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
        text.flush()
    finally:
        text.close()
    with tmp.open("rb") as f:
        os.fsync(f.fileno())
    os.replace(tmp, path)


def read_gzip_csv(path: pathlib.Path) -> List[Dict[str, str]]:
    with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def checkpoint_dir(root: pathlib.Path, ordinal: int) -> pathlib.Path:
    return root / "checkpoints" / f"rec_{ordinal:06d}"


def write_checkpoint(
    root: pathlib.Path,
    ordinal: int,
    recording_id: str,
    mapping_rows: Sequence[Mapping[str, Any]],
    cache_rows: Sequence[Mapping[str, Any]],
    exclusion_rows: Sequence[Mapping[str, Any]],
    source: str,
    processing_elapsed_s: float | None,
    source_bytes: int,
) -> Dict[str, Any]:
    final = checkpoint_dir(root, ordinal)
    if final.exists():
        raise RuntimeError(f"checkpoint already exists: {final}")
    staging = final.with_name(f".{final.name}.tmp.{os.getpid()}.{time.time_ns()}")
    staging.mkdir(parents=False)
    atomic_gzip_csv(staging / "mapping.csv.gz", MAPPING_FIELDS, mapping_rows)
    atomic_gzip_csv(staging / "cache.csv.gz", CACHE_FIELDS, cache_rows)
    atomic_gzip_csv(staging / "exclusions.csv.gz", EXCLUSION_FIELDS, exclusion_rows)
    reason_counts = Counter()
    for row in exclusion_rows:
        reason_counts.update(json.loads(str(row["all_reasons_json"])))
    meta = {
        "schema": SCHEMA + "-checkpoint",
        "ordinal": ordinal,
        "recording_id": recording_id,
        "source": source,
        "processing_elapsed_s": processing_elapsed_s,
        "source_bytes": source_bytes,
        "mapping_rows": len(mapping_rows),
        "cache_rows": len(cache_rows),
        "eligible_anchors": sum(int(str(x["anchor_eligible"])) for x in cache_rows),
        "exclusion_rows": len(exclusion_rows),
        "exclusion_reason_counts": dict(sorted(reason_counts.items())),
        "sha256": {
            "mapping.csv.gz": base.sha256_file(staging / "mapping.csv.gz"),
            "cache.csv.gz": base.sha256_file(staging / "cache.csv.gz"),
            "exclusions.csv.gz": base.sha256_file(staging / "exclusions.csv.gz"),
        },
    }
    base.atomic_json(staging / "checkpoint.json", meta)
    os.replace(staging, final)
    return meta


def load_checkpoints(root: pathlib.Path, rec_ids: Sequence[str]) -> List[Dict[str, Any]]:
    result: List[Dict[str, Any]] = []
    for ordinal, rec_id in enumerate(rec_ids, start=1):
        d = checkpoint_dir(root, ordinal)
        if not d.exists():
            break
        meta = json.loads((d / "checkpoint.json").read_text("utf-8"))
        if meta.get("schema") != SCHEMA + "-checkpoint" or meta.get("ordinal") != ordinal or meta.get("recording_id") != rec_id:
            raise RuntimeError(f"checkpoint identity mismatch: {d}")
        for name, expected in meta["sha256"].items():
            if base.sha256_file(d / name) != expected:
                raise RuntimeError(f"checkpoint hash mismatch: {d / name}")
        result.append(meta)
    extra = sorted((root / "checkpoints").glob("rec_*"))
    if len(extra) != len(result):
        raise RuntimeError("non-contiguous or extra committed checkpoints")
    return result


def mark_no_target(mapping_rows: List[Dict[str, Any]], cache_rows: Sequence[Mapping[str, Any]]) -> None:
    no_target = {
        (str(r["recording_id"]), int(r["nominal_grid_timestamp_us"]))
        for r in cache_rows if int(str(r["anchor_eligible"])) == 0
    }
    for row in mapping_rows:
        key = (str(row["recording_id"]), int(row["nominal_grid_timestamp_us"]))
        if key in no_target and row["status"] == "WINDOW_COVERED":
            row["status"] = "NO_ELIGIBLE_VEHICLE_TARGET"


def import_v1(root: pathlib.Path, old: pathlib.Path, rec_ids: Sequence[str], allowed_by_rec, dbroot: pathlib.Path) -> List[Dict[str, Any]]:
    progress = json.loads((old / "progress.json").read_text("utf-8"))
    completed = int(progress["recordings_done"])
    if completed < 0 or completed > len(rec_ids):
        raise RuntimeError("invalid v1.0.1 completed count")
    if completed and progress.get("last_recording_id") != rec_ids[completed - 1]:
        raise RuntimeError("v1.0.1 progress/list order mismatch")
    keep = set(rec_ids[:completed])
    cache_by_rec = defaultdict(list)
    exc_by_rec = defaultdict(list)
    unconfirmed_recordings = set()
    with gzip.open(old / "eligibility_cache_2s.csv.gz", "rt", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["recording_id"] in keep:
                cache_by_rec[row["recording_id"]].append(row)
            else:
                unconfirmed_recordings.add(row["recording_id"])
    with gzip.open(old / "target_exclusions_2s.csv.gz", "rt", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["recording_id"] in keep:
                exc_by_rec[row["recording_id"]].append(row)
            else:
                unconfirmed_recordings.add(row["recording_id"])
    imported = []
    for ordinal, rec_id in enumerate(rec_ids[:completed], start=1):
        mapping_rows, _windows, _ = base.enumerate_recording(rec_id, allowed_by_rec[rec_id], dbroot)
        covered = sum(row["status"] == "WINDOW_COVERED" for row in mapping_rows)
        if len(cache_by_rec[rec_id]) != covered:
            raise RuntimeError(
                f"closed v1.0.1 cache is incomplete for {rec_id}: cache_rows={len(cache_by_rec[rec_id])}, covered={covered}"
            )
        mark_no_target(mapping_rows, cache_by_rec[rec_id])
        source_bytes = sum(int(x["uncompressed_db_bytes"]) for x in allowed_by_rec[rec_id])
        imported.append(write_checkpoint(
            root, ordinal, rec_id, mapping_rows, cache_by_rec[rec_id], exc_by_rec[rec_id],
            "imported_closed_v1.0.1", None, source_bytes,
        ))
        print(json.dumps({"status": "IMPORTED", "ordinal": ordinal, "recording_id": rec_id}, sort_keys=True), flush=True)
    base.atomic_json(root / "import_v1_0_1.json", {
        "schema": SCHEMA + "-import",
        "source": str(old),
        "source_progress_sha256": base.sha256_file(old / "progress.json"),
        "confirmed_complete_recordings": completed,
        "ignored_unconfirmed_recordings": sorted(unconfirmed_recordings),
        "source_elapsed_s": progress.get("elapsed_s"),
    })
    return imported


def process_recording(rec_id, vehicle_day, member_rows, dbroot, namespace, eligibility_fn):
    started = time.monotonic()
    mapping_rows, windows, _ = base.enumerate_recording(rec_id, member_rows, dbroot)
    by_member = defaultdict(list)
    for window in windows:
        by_member[window["member_path"]].append(window)
    cache_rows, exclusion_rows = [], []
    for member_path in sorted(by_member, key=lambda x: x.encode("utf-8")):
        member_windows = by_member[member_path]
        requested_tokens = [t for w in member_windows for t in w["model_tokens"]]
        ego, detections = base.load_frame_payloads(dbroot / member_path, requested_tokens)
        for window in member_windows:
            result = eligibility_fn(base.scenario_for_window(window, ego, detections), window["model_timestamps_us"], ("VEHICLE",))
            for row in result["diagnostic_exclusions"]:
                exclusion_rows.append({
                    "recording_id": rec_id,
                    "actual_anchor_timestamp_us": window["actual_anchor_timestamp_us"],
                    "track_id": row["track_id"], "object_type": row["object_type"],
                    "all_reasons_json": json.dumps(list(row["all_reasons"]), separators=(",", ":")),
                    "valid_length": row["valid_length"], "track_length": row["track_length"],
                    "moving_distance_m": format(row["moving_distance_m"], ".17g"),
                    "anchor_valid": int(row["anchor_valid"]),
                    "future_valid_frames": row["future_valid_frames"],
                })
            anchor_id = f"epoch_grid_us:{window['nominal_grid_timestamp_us']}"
            row = {
                "vehicle_day": vehicle_day, "recording_id": rec_id, "anchor_id": anchor_id,
                "grid_index_2s": window["grid_index_2s"],
                "nominal_grid_timestamp_us": window["nominal_grid_timestamp_us"],
                "actual_anchor_timestamp_us": window["actual_anchor_timestamp_us"],
                "actual_anchor_token": window["actual_anchor_token"], "member_path": member_path,
                "source_row_index": window["source_row_index"],
                "anchor_eligible": int(result["target_count"] > 0),
                "eligible_vehicle_target_count": result["target_count"],
                "eligible_vehicle_track_ids_json": json.dumps(result["target_track_ids"], separators=(",", ":")),
                "cache_namespace_sha256": namespace["sha256"],
                "model_timestamps_sha256": window["model_timestamps_sha256"],
            }
            row["cache_key"] = eligibility_fn.__globals__["anchor_cache_key"](namespace["sha256"], rec_id, window["actual_anchor_timestamp_us"])
            cache_rows.append(row)
    mark_no_target(mapping_rows, cache_rows)
    return mapping_rows, cache_rows, exclusion_rows, time.monotonic() - started


def write_progress(root, mode, rec_ids, metas, total_bytes, elapsed_seed, session_start):
    done = len(metas)
    processed = sum(int(x["source_bytes"]) for x in metas)
    eligible = sum(int(x["eligible_anchors"]) for x in metas)
    session_elapsed = time.monotonic() - session_start
    overall_elapsed = elapsed_seed + session_elapsed
    recent = [x for x in metas[-8:] if x.get("processing_elapsed_s")]
    recent_rate = (sum(int(x["source_bytes"]) for x in recent) / sum(float(x["processing_elapsed_s"]) for x in recent)) if recent else None
    overall_rate = processed / overall_elapsed if overall_elapsed else None
    remaining = total_bytes - processed
    value = {
        "schema": SCHEMA + "-progress", "mode": mode,
        "recordings_done": done, "recordings_total": len(rec_ids),
        "last_recording_id": rec_ids[done - 1] if done else None,
        "eligible_2s_anchors_so_far": eligible,
        "processed_source_bytes": processed, "selected_source_bytes": total_bytes,
        "session_elapsed_s": session_elapsed, "overall_elapsed_s": overall_elapsed,
        "recent_bytes_per_second": recent_rate, "overall_bytes_per_second": overall_rate,
        "estimated_remaining_seconds_recent": remaining / recent_rate if recent_rate else None,
        "estimated_remaining_seconds_overall": remaining / overall_rate if overall_rate else None,
    }
    base.atomic_json(root / "progress.json", value)
    print(json.dumps(value, sort_keys=True), flush=True)
    return value


def aggregate(root: pathlib.Path, rec_ids: Sequence[str], metas, elapsed_s, namespace, hashes):
    mapping_rows, eligible_rows = [], []
    exclusion_counts = Counter()
    def iter_rows(name):
        for ordinal in range(1, len(rec_ids) + 1):
            for row in read_gzip_csv(checkpoint_dir(root, ordinal) / name):
                yield row
    for row in iter_rows("mapping.csv.gz"):
        mapping_rows.append(row)
    atomic_gzip_csv(root / "anchor_mapping_and_anchor_exclusions_2s.csv.gz", MAPPING_FIELDS, mapping_rows)
    def cache_iter():
        for row in iter_rows("cache.csv.gz"):
            if int(row["anchor_eligible"]):
                eligible_rows.append(row)
            yield row
    atomic_gzip_csv(root / "eligibility_cache_2s.csv.gz", CACHE_FIELDS, cache_iter())
    atomic_gzip_csv(root / "target_exclusions_2s.csv.gz", EXCLUSION_FIELDS, iter_rows("exclusions.csv.gz"))
    for meta in metas:
        exclusion_counts.update(meta["exclusion_reason_counts"])
    counts = base.emit_stride_outputs(root, eligible_rows, mapping_rows)
    run = {
        "schema": SCHEMA + "-run", "mode": "full",
        "completed_recording_count": len(rec_ids), "recording_ids": list(rec_ids),
        "overall_elapsed_s": elapsed_s, "processes": 1, "gpu_used": False, "maps_read": False,
        "eligible_2s_anchors": len(eligible_rows),
        "eligibility_cache_namespace": namespace,
        "production_source_hashes": hashes,
        "target_exclusion_reason_counts": dict(sorted(exclusion_counts.items())),
        "stride_counts": counts,
    }
    base.atomic_json(root / "run_result.json", run)
    lines = []
    for path in sorted(root.iterdir(), key=lambda x: x.name.encode("utf-8")):
        if path.is_file() and path.name != "SHA256SUMS.txt":
            lines.append(f"{base.sha256_file(path)}  {path.name}")
    (root / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("full",), required=True)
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
    ap.add_argument("--import-v1-output", type=pathlib.Path)
    ap.add_argument("--limit-recordings", type=int)
    args = ap.parse_args()

    os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")
    base.load_vendor(args.unitraj_root, args.metadrive_root, args.scenarionet_root)
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    from eligibility_v1_0_1 import EXPECTED_BINDINGS, cache_namespace, training_target_eligibility

    actual_hashes = {
        "unitraj_base_dataset_sha256": base.sha256_file(args.unitraj_root / "unitraj" / "datasets" / "base_dataset.py"),
        "metadrive_scenario_description_sha256": base.sha256_file(args.metadrive_root / "metadrive" / "scenario" / "scenario_description.py"),
    }
    if actual_hashes["unitraj_base_dataset_sha256"] != EXPECTED_BINDINGS.unitraj_base_dataset_sha256:
        raise RuntimeError("bound UniTraj base_dataset.py hash mismatch")
    if actual_hashes["metadrive_scenario_description_sha256"] != EXPECTED_BINDINGS.metadrive_scenario_description_sha256:
        raise RuntimeError("bound MetaDrive scenario_description.py hash mismatch")
    config = json.loads(args.config.read_text("utf-8"))
    source_version = config["source_version"]
    for path, expected in ((args.allowlist, source_version["frozen_allowlist_sha256"]), (args.train_recordings, source_version["train_recordings_sha256"]), (args.member_results, source_version["member_results_sha256"])):
        if base.sha256_file(path) != expected:
            raise RuntimeError(f"frozen input hash mismatch: {path}")
    allow = [r for r in base.read_csv(args.allowlist) if r["split"] == "train_pool_v2"]
    allowed_by_rec = defaultdict(list)
    for row in allow:
        allowed_by_rec[row["recording_id"]].append(row)
    registered = base.read_csv(args.train_recordings)
    registered_ids = {r["recording_id"] for r in registered}
    if set(allowed_by_rec) != registered_ids:
        raise RuntimeError("train recording membership differs from extraction allowlist")
    vehicle_day = {r["recording_id"]: r["vehicle_day"] for r in registered}
    rec_ids = sorted(registered_ids, key=lambda x: x.encode("utf-8"))
    if args.limit_recordings is not None:
        rec_ids = rec_ids[:args.limit_recordings]
    args.output.mkdir(parents=False, exist_ok=True)
    (args.output / "checkpoints").mkdir(exist_ok=True)
    namespace = cache_namespace(source_version, config["model_equivalence"]["autobot"])
    session_start = time.monotonic()
    elapsed_seed = 0.0
    metas = load_checkpoints(args.output, rec_ids)
    if not metas and args.import_v1_output:
        import_progress = json.loads((args.import_v1_output / "progress.json").read_text("utf-8"))
        elapsed_seed = float(import_progress.get("elapsed_s", 0.0))
        metas = import_v1(args.output, args.import_v1_output, rec_ids, allowed_by_rec, args.dbroot)
    elif (args.output / "import_v1_0_1.json").exists():
        source = json.loads((args.output / "import_v1_0_1.json").read_text("utf-8"))
        old_progress = json.loads((pathlib.Path(source["source"]) / "progress.json").read_text("utf-8"))
        elapsed_seed = float(old_progress.get("elapsed_s", 0.0))
    total_bytes = sum(int(x["uncompressed_db_bytes"]) for rec_id in rec_ids for x in allowed_by_rec[rec_id])
    write_progress(args.output, args.mode, rec_ids, metas, total_bytes, elapsed_seed, session_start)
    for ordinal in range(len(metas) + 1, len(rec_ids) + 1):
        rec_id = rec_ids[ordinal - 1]
        rows = process_recording(rec_id, vehicle_day[rec_id], allowed_by_rec[rec_id], args.dbroot, namespace, training_target_eligibility)
        source_bytes = sum(int(x["uncompressed_db_bytes"]) for x in allowed_by_rec[rec_id])
        metas.append(write_checkpoint(args.output, ordinal, rec_id, rows[0], rows[1], rows[2], "computed_v1.0.2", rows[3], source_bytes))
        write_progress(args.output, args.mode, rec_ids, metas, total_bytes, elapsed_seed, session_start)
    overall_elapsed = elapsed_seed + (time.monotonic() - session_start)
    aggregate(args.output, rec_ids, metas, overall_elapsed, namespace, actual_hashes)
    print(json.dumps({"status": "COMPLETED", "recordings": len(rec_ids), "output": str(args.output)}, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
