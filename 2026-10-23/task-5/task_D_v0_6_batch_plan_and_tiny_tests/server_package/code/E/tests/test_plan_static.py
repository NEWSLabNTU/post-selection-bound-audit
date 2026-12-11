#!/usr/bin/env python3
"""Validate the frozen tiny selection and machine-readable plan without server access."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", required=True)
    parser.add_argument("--tiny-batches", required=True)
    parser.add_argument("--a-manifest", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    tiny_path = Path(args.tiny_batches)
    tiny_batches = json.loads(tiny_path.read_text(encoding="utf-8"))
    selected = [row for batch in tiny_batches for row in batch["anchors"]]
    selected_by_anchor = {(r["recording_id"], int(r["actual_anchor_timestamp_us"])): r for r in selected}
    found = {}
    with gzip.open(args.a_manifest, "rt", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            key = (row["recording_id"], int(row["actual_anchor_timestamp_us"]))
            if key in selected_by_anchor:
                found[key] = row
    if set(found) != set(selected_by_anchor):
        raise SystemExit("selection anchor absent from A manifest")
    for key, row in selected_by_anchor.items():
        source = found[key]
        if row["actual_anchor_token"] != source["actual_anchor_token"]:
            raise SystemExit("fixed D token mismatch {}".format(key))
        if int(row["expected_target_count"]) != int(source["eligible_vehicle_target_count"]):
            raise SystemExit("fixed D target count mismatch {}".format(key))
        if json.loads(row["eligible_vehicle_track_ids_json"]) != json.loads(source["eligible_vehicle_track_ids_json"]):
            raise SystemExit("fixed D target identity list mismatch {}".format(key))
    if len(selected) != 4 or sum(int(x["expected_target_count"]) for x in selected) != 78:
        raise SystemExit("fixed D microtest must contain four anchors and 78 targets")
    batch_dirs = plan["batch_directories"]
    if [item["test_batch_id"] for item in batch_dirs] != ["isolated-tiny-01", "isolated-tiny-02"]:
        raise SystemExit("plan must contain exactly the two fixed batch directories in order")
    if [int(item["expected_targets"]) for item in batch_dirs] != [42, 36]:
        raise SystemExit("batch directory expected totals must be 42/36")
    if int(plan["execution"]["calls_per_model"]) != 1:
        raise SystemExit("each model must call BaseDataset exactly once")
    checks = []
    for model in ("autobot", "wayformer"):
        case = plan["models"][model]
        cfg = case["dataset_config"]
        lengths = [len(cfg[k]) for k in ("train_data_path", "starting_frame", "max_data_num")]
        lengths.append(len(case["expected_target_records_per_data_path"]))
        if len(set(lengths)) != 1 or lengths[0] != 2:
            raise SystemExit("each model call must receive two directory-indexed values")
        if cfg["train_data_path"] != [item["path"] for item in batch_dirs]:
            raise SystemExit("each model must receive both batch directories in one call")
        if cfg["load_data_workers"] != 1 or cfg["starting_frame"] != [0, 0]:
            raise SystemExit("worker/starting-frame constraint mismatch")
        if case["expected_target_records_per_data_path"] != [42, 36]:
            raise SystemExit("expected per-directory records must be 42/36")
        if any(int(limit) < expected for limit, expected in zip(cfg["max_data_num"], [42, 36])):
            raise SystemExit("max_data_num would truncate a fixed batch")
        if int(case["expected_data_loaded_records"]) != 78:
            raise SystemExit("combined data_loaded expectation must be 78")
        if cfg["use_cache"] is not False or cfg["overwrite_cache"] is not False:
            raise SystemExit("cache policy mismatch")
        checks.append({"model": model, "single_load_data_call": True, "input_directories": 2, "status": "PASS"})
    result = {
        "schema": "task-e-read-plan-static-test-v0.1", "status": "PASS", "checks": checks,
        "selected_anchors": 4, "selected_targets_per_model": 78,
        "expected_targets_by_batch": [42, 36],
        "model_calls": {"autobot": 1, "wayformer": 1},
        "a_manifest_sha256": sha256(Path(args.a_manifest)),
        "tiny_batches_sha256": sha256(tiny_path), "plan_sha256": sha256(Path(args.plan)),
    }
    out = Path(args.output)
    if out.exists():
        raise SystemExit("refuse existing test output")
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "output": str(out)}))


if __name__ == "__main__":
    main()

