"""Read-only dynamic target/SDC checker used by the continuation controller.

Native H5 is the real-data reader. JSON target tables are allowed only for
explicit synthetic fixtures. Neither reader performs preprocessing or writes H5.
"""
from __future__ import annotations

import collections
import argparse
import json
import pickle
import os
from pathlib import Path

from frozen_sample_expectations import build_expectations, file_sha256


def read_bound(binding: dict, label: str) -> Path:
    path = Path(binding["path"]).resolve(strict=True)
    if file_sha256(path) != binding["sha256"]:
        raise ValueError(f"{label} hash mismatch")
    return path


def scalar(dataset) -> str:
    value = dataset[()]
    if hasattr(value, "item"):
        value = value.item()
    return value.decode("utf-8") if isinstance(value, bytes) else str(value)


def evaluate(*, batch: dict, synthetic: bool) -> dict:
    sample_path = read_bound(batch["sample"], "sample")
    a_path = read_bound(batch["a_targets"], "A targets")
    identities_path = read_bound(batch["identities"], "batch identities")
    ids = json.loads(identities_path.read_text(encoding="utf-8"))
    members = [(str(row[0]), int(row[1])) for row in ids]
    if len(set(members)) != len(members):
        raise ValueError("duplicate batch identity")
    sample = json.loads(sample_path.read_text(encoding="utf-8"))
    expectation = build_expectations(
        a_list=a_path, a_sha256=batch["a_targets"]["sha256"], sample=sample,
        batch_id=batch["batch_id"], batch_identities=set(members),
    )
    manifest_path = read_bound(batch["scene_manifest"], "scene manifest")
    scene_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if scene_manifest["batch_id"] != batch["batch_id"]:
        raise ValueError("scene manifest belongs to another batch")
    scene_by_identity = {}
    for item in scene_manifest["scenes"]:
        key = (str(item["recording_id"]), int(item["actual_anchor_timestamp_us"]))
        if key in scene_by_identity:
            raise ValueError("duplicate scene identity")
        scene_by_identity[key] = item
    if set(scene_by_identity) != set(members):
        raise ValueError("complete scene manifest does not match the batch")
    # Verify every manifest artifact before deriving the sample's input mappings.
    for item in scene_by_identity.values():
        read_bound(item, "scene artifact")
    conversion_rows = {}
    needs_binding = any('start_token' not in row for row in sample['anchors'])
    if needs_binding:
        cb_path = read_bound(batch['conversion_binding'], 'conversion binding')
        cb = json.loads(cb_path.read_text(encoding='utf-8'))
        if cb.get('schema') != 'task-d-train-c-bound-v0.1' or cb.get('batch_id') != batch['batch_id']:
            raise ValueError('conversion binding schema/batch mismatch')
        for row in cb['rows']:
            identity = (str(row['recording_id']), int(row['actual_anchor_timestamp_us']))
            if identity in conversion_rows:
                raise ValueError('duplicate conversion binding identity')
            conversion_rows[identity] = row
        if set(conversion_rows) != set(members):
            raise ValueError('conversion binding membership mismatch')
    mapping, sdc_ids, scene_checks = {}, {}, []
    for row in sample["anchors"]:
        key = (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]))
        start_token = row.get('start_token')
        if start_token is None:
            cb = conversion_rows[key]
            if str(cb['actual_anchor_token']) != str(row['actual_anchor_token']):
                raise ValueError('conversion binding actual anchor token mismatch')
            if cb['expected_timestamps_sha256'] != row['model_timestamps_sha256']:
                raise ValueError('conversion binding model timestamps mismatch')
            if json.loads(cb['eligible_vehicle_track_ids_json']) != json.loads(row['eligible_vehicle_track_ids_json']):
                raise ValueError('conversion binding targets differ from frozen sample')
            start_token = cb['start_token']
            if not isinstance(start_token, str) or not start_token:
                raise ValueError('conversion binding lacks scenario start token')
        item = scene_by_identity[key]
        with Path(item["path"]).open("rb") as handle:
            scene = pickle.load(handle)
        metadata = scene["metadata"]
        scenario_id, sdc_id = str(metadata["scenario_id"]), str(metadata["sdc_id"])
        if scenario_id != str(start_token) or scenario_id in mapping:
            raise ValueError("missing, duplicate or ambiguous scenario-to-anchor mapping")
        mapping[scenario_id], sdc_ids[key] = key, sdc_id
        track = scene["tracks"].get(sdc_id)
        tm = track.get("metadata", {}) if track else {}
        state = track.get("state", {}) if track else {}
        lengths = {name: len(value) for name, value in state.items()}
        expected_length = int(batch["model_window_frames"])
        checks = {
            "recording": str(metadata["log_name"]).startswith(key[0] + "_"),
            "canonical_sdc": sdc_id == "ego",
            "track_present": track is not None,
            "track_type": bool(track and track.get("type") == "VEHICLE"),
            "object_id": str(tm.get("object_id")) == sdc_id,
            "nuplan_id": str(tm.get("nuplan_id")) == "ego",
            "metadata_type": tm.get("type") == "VEHICLE",
            "track_length": int(tm.get("track_length", -1)) == expected_length,
            "state_lengths": bool(lengths) and all(n == expected_length for n in lengths.values()),
        }
        scene_checks.append({"identity": list(key), "scenario_id": scenario_id,
                             "sdc_id": sdc_id, "checks": checks, "pass": all(checks.values())})
    expected = collections.Counter(
        (rid, ts, sdc_ids[(rid, ts)] if target == "ego" else target)
        for rid, ts, target in expectation["training_identities"]
    )
    targets_path = read_bound(batch["target_artifact"], "target artifact")
    kind = batch["target_artifact"]["format"]
    if kind == "synthetic_target_table_json":
        if not synthetic:
            raise ValueError("synthetic target reader is forbidden for real data")
        document = json.loads(targets_path.read_text(encoding="utf-8"))
        if document.get("synthetic") is not True:
            raise ValueError("synthetic target fixture must be explicitly labelled")
        records = [(str(row["scenario_id"]), str(row["center_objects_id"]))
                   for row in document["records"]]
    elif kind == "native_h5":
        import h5py
        with h5py.File(targets_path, "r") as handle:
            records = [(scalar(group["scenario_id"]), scalar(group["center_objects_id"]))
                       for group in handle.values()]
    else:
        raise ValueError("unsupported target artifact format")
    actual, unmapped = collections.Counter(), []
    for scenario_id, target in records:
        if scenario_id not in mapping:
            unmapped.append([scenario_id, target])
        else:
            rid, ts = mapping[scenario_id]
            actual[(rid, ts, target)] += 1
    missing, unexpected = expected - actual, actual - expected
    duplicates = {key: count for key, count in actual.items() if count > 1}
    ego_keys = [(rid, ts, sdc_ids[(rid, ts)]) for rid, ts, target
                in expectation["training_identities"] if target == "ego"]
    ego_present = sum(actual[key] == 1 for key in ego_keys)
    passed_sdc = sum(item["pass"] for item in scene_checks)
    passed = (not missing and not unexpected and not duplicates and not unmapped
              and ego_present == len(ego_keys) and passed_sdc == len(scene_checks))
    rows = [{"identity": list(key), "expected": expected[key], "actual": actual[key]}
            for key in sorted(set(expected) | set(actual))]
    return {
        "status": "PASS" if passed else "FAIL", "synthetic": synthetic,
        "batch_id": batch["batch_id"], "targets_expected": sum(expected.values()),
        "targets_actual": sum(actual.values()), "missing_count": sum(missing.values()),
        "unexpected_count": sum(unexpected.values()), "duplicate_identity_count": len(duplicates),
        "unmapped_count": len(unmapped), "identity_count_table": rows,
        "expected_ego_training_targets": len(ego_keys),
        "expected_ego_training_targets_present": ego_present,
        "scene_sdc_status": "PASS" if passed_sdc == len(scene_checks) else "FAIL",
        "scene_sdc_mappings_expected": len(scene_checks), "scene_sdc_mappings_passed": passed_sdc,
        "scene_sdc_evidence": scene_checks, "sample_sha256": batch["sample"]["sha256"],
        "a_sha256": batch["a_targets"]["sha256"], "h5_rewritten": False,
        "scenario_identity_source": 'HASH_BOUND_C_CONVERSION_ROWS' if needs_binding else 'EXISTING_FROZEN_START_TOKEN',
        "conversion_binding_sha256": batch.get('conversion_binding', {}).get('sha256') if needs_binding else None,
        "cheap_identity_check": {
            "status": "PASS", "expected_count": len(members),
            "published_count": len(scene_by_identity), "missing_count": 0,
            "extra_count": 0, "duplicate_expected_count": 0,
            "duplicate_published_count": 0, "outputs_committed": True,
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--batch-id", required=True)
    args = parser.parse_args()
    if file_sha256(args.plan) != args.plan_sha256:
        raise ValueError("checker plan hash mismatch")
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    # Read-only artifact validation is not writer/ledger authorization. The writer
    # independently checks D's external approval before any production write.
    if plan["mode"] not in {"SYNTHETIC_ISOLATION", "REAL_SNAPSHOT_ISOLATION", "READ_ONLY_PRODUCTION"}:
        raise ValueError("unsupported read-only checker mode")
    selected = [row for row in plan["batches"] if row["batch_id"] == args.batch_id]
    if len(selected) != 1:
        raise ValueError("checker batch identity is ambiguous")
    result = evaluate(batch=selected[0], synthetic=plan["mode"] == "SYNTHETIC_ISOLATION")
    result["checker_execution"] = {"pid": os.getpid(), "code_sha256": file_sha256(Path(__file__)),
                                   "plan_sha256": args.plan_sha256}
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
