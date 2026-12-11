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
    parser.add_argument("--selection", required=True)
    parser.add_argument("--a-manifest", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    with Path(args.selection).open("r", encoding="utf-8-sig", newline="") as handle:
        selected = list(csv.DictReader(handle))
    selected_by_anchor = {
        (r["recording_id"], int(r["actual_anchor_timestamp_us"])): r for r in selected
    }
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
        for field in ("actual_anchor_token", "eligible_vehicle_target_count", "eligible_vehicle_track_ids_json"):
            if row[field] != source[field]:
                raise SystemExit("selection mismatch {} {}".format(key, field))
    if len(selected) != 4 or sum(int(x["eligible_vehicle_target_count"]) for x in selected) != 4:
        raise SystemExit("selection must contain four one-target anchors")
    if len(plan["batches"]) != 2:
        raise SystemExit("plan must contain exactly two batches")
    checks = []
    for batch in plan["batches"]:
        rows = [row for row in selected if row["batch_id"] == batch["batch_id"]]
        if len(rows) != batch["anchors"] or sum(int(x["eligible_vehicle_target_count"]) for x in rows) != batch["expected_targets_per_model"]:
            raise SystemExit("batch selection count mismatch")
        for model in ("autobot", "wayformer"):
            case = batch["models"][model]
            cfg = case["dataset_config"]
            lengths = [len(cfg[k]) for k in ("train_data_path", "starting_frame", "max_data_num")]
            lengths.append(len(case["expected_target_records_per_data_path"]))
            if len(set(lengths)) != 1 or lengths[0] != 2:
                raise SystemExit("per-directory list mismatch")
            if cfg["load_data_workers"] != 1 or cfg["starting_frame"] != [0, 0]:
                raise SystemExit("worker/starting-frame constraint mismatch")
            if cfg["max_data_num"] != [1, 1] or case["expected_target_records_per_data_path"] != [1, 1]:
                raise SystemExit("max_data_num constraint mismatch")
            if cfg["use_cache"] is not False or cfg["overwrite_cache"] is not False:
                raise SystemExit("cache policy mismatch")
            checks.append({"batch_id": batch["batch_id"], "model": model, "status": "PASS"})
    result = {
        "schema": "task-e-read-plan-static-test-v0.1", "status": "PASS", "checks": checks,
        "selected_anchors": 4, "selected_targets": 4,
        "a_manifest_sha256": sha256(Path(args.a_manifest)),
        "selection_sha256": sha256(Path(args.selection)), "plan_sha256": sha256(Path(args.plan)),
    }
    out = Path(args.output)
    if out.exists():
        raise SystemExit("refuse existing test output")
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "output": str(out)}))


if __name__ == "__main__":
    main()

