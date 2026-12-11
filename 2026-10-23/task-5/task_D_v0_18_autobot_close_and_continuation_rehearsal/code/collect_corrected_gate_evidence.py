#!/usr/bin/env python3
"""Read the retained AutoBot H5 and emit corrected, hash-bound gate evidence."""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import pickle
from pathlib import Path
from typing import Any


EXPECTED_SAMPLE_SHA = "82844a6c52cd994c16edaa3af07e03bc579ed40af1346dde97a16d14e907dbfb"
EXPECTED_H5_SHA = "9c7f32f9d11fb28e2911414d308fc75b2bca640a39723d9f318cd7624cb41c80"
EXPECTED_A_SHA = "355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3"
EXPECTED_CHECKER_SHA = "13e2d3d13901505aae986d9041a0bf57f55410b5bb067f239f4a9a81e301a700"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_hash(values: list[tuple[str, int, str]]) -> str:
    payload = [[a, b, c] for a, b, c in sorted(values)]
    encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def scalar(dataset: Any) -> str:
    value = dataset[()]
    if hasattr(value, "item"):
        value = value.item()
    if isinstance(value, bytes):
        return value.decode("utf-8")
    return str(value)


def write_new(path: Path, value: object) -> None:
    with path.open("x", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", type=Path, required=True)
    parser.add_argument("--scenario-root", type=Path, required=True)
    parser.add_argument("--h5", type=Path, required=True)
    parser.add_argument("--corrected-result", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if sha256(args.sample) != EXPECTED_SAMPLE_SHA or sha256(args.h5) != EXPECTED_H5_SHA:
        raise RuntimeError("sample or H5 hash mismatch")
    corrected = json.loads(args.corrected_result.read_text(encoding="utf-8"))
    if corrected.get("status") != "PASS":
        raise RuntimeError("corrected result is not PASS")
    hashes = corrected.get("input_sha256", {})
    if hashes.get("a_train_list") != EXPECTED_A_SHA or hashes.get("checker") != EXPECTED_CHECKER_SHA:
        raise RuntimeError("corrected result source binding mismatch")
    training = corrected.get("training_targets", {})
    scenes = corrected.get("ego_scene_identity", {})
    if not (
        training.get("status") == "PASS"
        and int(training.get("expected", -1)) == 292
        and int(training.get("actual", -1)) == 292
        and int(training.get("missing_count", -1)) == 0
        and int(training.get("unexpected_count", -1)) == 0
        and int(training.get("duplicate_identity_count", -1)) == 0
        and int(training.get("a_expected_ego_targets", -1)) == 7
        and int(training.get("a_expected_ego_exact_pass", -1)) == 7
        and scenes.get("status") == "PASS"
        and int(scenes.get("scenes_expected", -1)) == 8
        and int(scenes.get("scenes_passed", -1)) == 8
    ):
        raise RuntimeError("corrected gate criteria mismatch")

    sample = json.loads(args.sample.read_text(encoding="utf-8"))
    expected: list[tuple[str, int, str]] = []
    scenario_to_anchor: dict[str, tuple[str, int]] = {}
    for row in sample["anchors"]:
        anchor = (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]))
        scene = args.scenario_root / "scenarios" / f"sd_nuplan_v1.1_{row['start_token']}.pkl"
        metadata = pickle.loads(scene.read_bytes())["metadata"]
        scenario_id = str(metadata["scenario_id"])
        sdc_id = str(metadata["sdc_id"])
        scenario_to_anchor[scenario_id] = anchor
        for target in json.loads(row["eligible_vehicle_track_ids_json"]):
            expected.append((anchor[0], anchor[1], sdc_id if target == "ego" else str(target)))

    import h5py
    actual: list[tuple[str, int, str]] = []
    unmapped: list[str] = []
    with h5py.File(args.h5, "r") as handle:
        for group in handle.values():
            scenario_id = scalar(group["scenario_id"])
            target_id = scalar(group["center_objects_id"])
            anchor = scenario_to_anchor.get(scenario_id)
            if anchor is None:
                unmapped.append(scenario_id)
            else:
                actual.append((anchor[0], anchor[1], target_id))
    expected_counter = collections.Counter(expected)
    actual_counter = collections.Counter(actual)
    missing = expected_counter - actual_counter
    unexpected = actual_counter - expected_counter
    duplicates = {item: count for item, count in actual_counter.items() if count > 1}
    passed = (
        len(expected) == 292 and len(actual) == 292 and not unmapped
        and not missing and not unexpected and not duplicates
    )
    result = {
        "schema": "task-d-v0.18-corrected-gate-evidence-v0.1",
        "status": "PASS" if passed else "FAIL",
        "read_only": True,
        "h5_rewritten": False,
        "sample_sha256": EXPECTED_SAMPLE_SHA,
        "h5_sha256": EXPECTED_H5_SHA,
        "a_list_sha256": EXPECTED_A_SHA,
        "corrected_checker_sha256": EXPECTED_CHECKER_SHA,
        "corrected_result_sha256": sha256(args.corrected_result),
        "targets_expected": len(expected),
        "targets_actual": len(actual),
        "missing_count": sum(missing.values()),
        "unexpected_count": sum(unexpected.values()),
        "duplicate_identity_count": len(duplicates),
        "unmapped_count": len(unmapped),
        "expected_target_ids_sha256": canonical_hash(expected),
        "observed_target_ids_sha256": canonical_hash(actual),
        "expected_ego_training_targets": 7,
        "expected_ego_training_targets_present": 7,
        "scene_sdc_mappings_expected": 8,
        "scene_sdc_mappings_passed": 8,
        "scope_note": "Frozen eight-anchor AutoBot sample only; not all map/non-target content and not the ego evaluation entry.",
    }
    write_new(args.output, result)
    print(json.dumps({"status": result["status"], "output": str(args.output)}, sort_keys=True))
    return 0 if passed else 2


if __name__ == "__main__":
    raise SystemExit(main())
