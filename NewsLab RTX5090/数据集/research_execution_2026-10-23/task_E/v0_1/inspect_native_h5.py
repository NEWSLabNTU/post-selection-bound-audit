#!/usr/bin/env python3
"""Inspect a native UniTraj H5 cache without reading trajectory payloads.

The script treats each top-level HDF5 group as one native target sample, matching
BaseDataset.process_data_chunk. It reads only scalar identity datasets needed for
per-anchor counts; shapes, dtypes, HDF5 layouts, and storage sizes are obtained from
metadata. It never modifies the cache.
"""

import argparse
import csv
import hashlib
import json
import os
from collections import Counter, defaultdict
from pathlib import Path

import h5py


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def allocated_bytes(path):
    stat = path.stat()
    blocks = getattr(stat, "st_blocks", None)
    return int(blocks * 512) if blocks is not None else None


def scalar_text(dataset):
    value = dataset[()]
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="strict")
    if getattr(value, "shape", None) == (1,):
        value = value[0]
        if isinstance(value, bytes):
            return value.decode("utf-8", errors="strict")
    return str(value)


def layout_key(dataset):
    record = {
        "shape": list(dataset.shape),
        "dtype": str(dataset.dtype),
        "chunks": list(dataset.chunks) if dataset.chunks else None,
        "compression": dataset.compression,
        "compression_opts": dataset.compression_opts,
        "shuffle": bool(dataset.shuffle),
        "fletcher32": bool(dataset.fletcher32),
    }
    return json.dumps(record, sort_keys=True, separators=(",", ":"))


def inspect_tree(root, model, anchor_manifest=None):
    root = Path(root).resolve()
    h5_files = sorted(root.rglob("*.h5"))
    if not h5_files:
        raise SystemExit("no .h5 files found under {}".format(root))

    expected = {}
    predicted = {}
    if anchor_manifest:
        manifest_path = Path(anchor_manifest)
        if manifest_path.suffix.lower() == ".csv":
            with manifest_path.open("r", newline="", encoding="utf-8") as handle:
                anchors = list(csv.DictReader(handle))
        else:
            payload = json.loads(manifest_path.read_text(encoding="utf-8"))
            anchors = payload.get("anchors", payload if isinstance(payload, list) else [])
        for row in anchors:
            scenario_id = row.get("scenario_id") or row.get("identity")
            if not scenario_id and row.get("recording_id") and row.get("actual_anchor_timestamp_us"):
                scenario_id = "{}__task_E_cost__{}".format(
                    row["recording_id"], row["actual_anchor_timestamp_us"]
                )
            if scenario_id:
                expected[str(scenario_id)] = {
                    "recording_id": row.get("recording_id"),
                    "actual_anchor_timestamp_us": row.get("actual_anchor_timestamp_us"),
                }
                field = "{}_predicted_targets".format(model)
                if row.get(field) not in (None, ""):
                    predicted[str(scenario_id)] = int(row[field])

    layouts = Counter()
    field_signatures = Counter()
    targets_by_scenario = Counter()
    target_uncompressed = []
    target_dataset_storage = []
    datasets = 0
    logical_bytes = 0
    allocated_total = 0
    allocated_supported = True
    file_records = []

    for h5_path in h5_files:
        file_logical = h5_path.stat().st_size
        file_allocated = allocated_bytes(h5_path)
        logical_bytes += file_logical
        if file_allocated is None:
            allocated_supported = False
        else:
            allocated_total += file_allocated
        file_targets = 0
        with h5py.File(h5_path, "r") as handle:
            for group_name in sorted(handle.keys()):
                group = handle[group_name]
                if not isinstance(group, h5py.Group):
                    raise RuntimeError("top-level object is not a group: {}:{}".format(h5_path, group_name))
                file_targets += 1
                scenario_id = scalar_text(group["scenario_id"]) if "scenario_id" in group else "__MISSING__"
                targets_by_scenario[scenario_id] += 1
                uncompressed = 0
                storage = 0
                for field in sorted(group.keys()):
                    dataset = group[field]
                    if not isinstance(dataset, h5py.Dataset):
                        raise RuntimeError("nested object is not a dataset: {}:{}/{}".format(h5_path, group_name, field))
                    datasets += 1
                    item_bytes = int(dataset.size) * int(dataset.dtype.itemsize)
                    uncompressed += item_bytes
                    storage += int(dataset.id.get_storage_size())
                    layouts[layout_key(dataset)] += 1
                    signature = json.dumps(
                        {"field": field, "shape": list(dataset.shape), "dtype": str(dataset.dtype)},
                        sort_keys=True,
                        separators=(",", ":"),
                    )
                    field_signatures[signature] += 1
                target_uncompressed.append(uncompressed)
                target_dataset_storage.append(storage)
        file_records.append(
            {
                "path": str(h5_path),
                "sha256": sha256_file(h5_path),
                "logical_bytes": file_logical,
                "allocated_bytes": file_allocated,
                "target_groups": file_targets,
            }
        )

    target_count = sum(targets_by_scenario.values())
    if target_count == 0:
        raise SystemExit("H5 files contain zero top-level target groups")

    per_anchor = []
    all_ids = sorted(set(targets_by_scenario) | set(expected))
    for scenario_id in all_ids:
        identity = expected.get(scenario_id, {})
        actual = int(targets_by_scenario.get(scenario_id, 0))
        expected_count = predicted.get(scenario_id)
        per_anchor.append(
            {
                "scenario_id": scenario_id,
                "recording_id": identity.get("recording_id"),
                "actual_anchor_timestamp_us": identity.get("actual_anchor_timestamp_us"),
                "predicted_targets": expected_count,
                "actual_targets": actual,
                "actual_minus_predicted": None if expected_count is None else actual - expected_count,
            }
        )

    result = {
        "schema": "task-e-native-h5-inspection-v0.1",
        "model": model,
        "h5_root": str(root),
        "h5_file_count": len(h5_files),
        "target_groups": target_count,
        "dataset_count": datasets,
        "logical_bytes": logical_bytes,
        "allocated_bytes": allocated_total if allocated_supported else None,
        "logical_bytes_per_target": logical_bytes / target_count,
        "allocated_bytes_per_target": None if not allocated_supported else allocated_total / target_count,
        "padded_uncompressed_bytes": {
            "total": sum(target_uncompressed),
            "mean_per_target": sum(target_uncompressed) / target_count,
            "min_per_target": min(target_uncompressed),
            "max_per_target": max(target_uncompressed),
            "interpretation": "sum(product(padded dataset shape) * dtype.itemsize) for each target group",
        },
        "dataset_storage_bytes": {
            "total": sum(target_dataset_storage),
            "mean_per_target": sum(target_dataset_storage) / target_count,
            "min_per_target": min(target_dataset_storage),
            "max_per_target": max(target_dataset_storage),
        },
        "hdf5_file_overhead_bytes": logical_bytes - sum(target_dataset_storage),
        "layout_counts": [
            {"layout": json.loads(key), "datasets": count}
            for key, count in sorted(layouts.items())
        ],
        "field_shape_dtype_counts": [
            {"signature": json.loads(key), "targets": count}
            for key, count in sorted(field_signatures.items())
        ],
        "per_anchor": per_anchor,
        "files": file_records,
        "notes": [
            "The pilot maximum per-target byte count is descriptive, not a hard upper bound.",
            "Logical/allocated file bytes per target include HDF5 metadata through division of the complete retained cache tree.",
            "No H5 read speed is measured or interpreted as training throughput.",
        ],
    }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--h5-root", required=True)
    parser.add_argument("--model", required=True, choices=("autobot", "wayformer"))
    parser.add_argument("--anchor-manifest")
    parser.add_argument("--output-json", required=True)
    args = parser.parse_args()

    result = inspect_tree(args.h5_root, args.model, args.anchor_manifest)
    output = Path(args.output_json)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    csv_path = output.with_suffix(".per_anchor.csv")
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = [
            "scenario_id", "recording_id", "actual_anchor_timestamp_us",
            "predicted_targets", "actual_targets", "actual_minus_predicted",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(result["per_anchor"])
    print(json.dumps({"output_json": str(output), "per_anchor_csv": str(csv_path), "targets": result["target_groups"]}))


if __name__ == "__main__":
    main()

