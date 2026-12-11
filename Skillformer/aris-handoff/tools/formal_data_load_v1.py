"""R03 numeric loader for separately stored input and D0/V0 target artifacts.

The input API has no target-file argument and never opens a target artifact.
This separation is also used by input-only K selection. B is always rejected.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from formal_data_boundary_v1 import (BoundaryError, add_control_arguments, argument_entries,
                                     canonical, digest, load_scope, read_verified, require)

INPUT_KEYS = frozenset({"record_id", "parent_log", "anchor_timestamp_us", "agents", "matrix",
                        "agent_valid_mask", "map_valid_mask", "history_pose_timestamps_us",
                        "ego_global_pose"})


def numeric(value, shape_tail, name):
    array = np.asarray(value)
    require(array.dtype.kind in "fiu" and array.ndim == len(shape_tail) + 1,
            name + " is not a numeric array")
    require(array.shape[1:] == shape_tail and np.isfinite(array).all(), name + " shape/finiteness differs")
    return array.astype(np.float32, copy=True)


def validate_input_record(row, allowed_parents):
    require(set(row) == INPUT_KEYS, "input record has missing fields or forbidden extra channels")
    require(row["parent_log"] in allowed_parents, "input record parent outside frozen role")
    require(type(row["anchor_timestamp_us"]) is int and row["anchor_timestamp_us"] > 0,
            "invalid anchor timestamp")
    require(row["record_id"] == digest(canonical({"parent_log": row["parent_log"],
                                                "anchor_timestamp_us": row["anchor_timestamp_us"]})),
            "record ID differs from parent/anchor")
    agents = numeric(row["agents"], (20, 9), "agents")
    matrix = numeric(row["matrix"], (20, 32), "matrix")
    require(1 <= len(agents) <= 20 and len(matrix) <= 75, "registered input budget exceeded")
    masks = {}
    for name, values in (("agent_valid_mask", agents), ("map_valid_mask", matrix)):
        mask = np.asarray(row[name])
        require(mask.dtype == np.bool_ and mask.shape == values.shape[:2], name + " differs")
        require(np.all(values[~mask] == 0), "invalid input positions must be zero")
        masks[name] = mask.copy()
    require(masks["agent_valid_mask"][0].all(), "ego history must be valid")
    require(np.all(agents[1:, :, 4] == 0), "neighbor identity must not enter model features")
    stamps = row["history_pose_timestamps_us"]
    require(len(stamps) == 20 and all(type(v) is int for v in stamps), "history pose timestamps missing")
    require(all(0 < b - a <= 150000 for a, b in zip(stamps, stamps[1:])), "history pose gaps invalid")
    require(stamps[-1] <= row["anchor_timestamp_us"], "history includes future pose")
    require(row["anchor_timestamp_us"] - 2000000 <= stamps[0] < row["anchor_timestamp_us"] - 1850000,
            "history does not start in the explicitly registered sampling interval")
    pose = np.asarray(row["ego_global_pose"], dtype=np.float64)
    require(pose.shape == (3,) and np.isfinite(pose).all(), "invalid anchor pose")
    return dict(row, agents=agents, matrix=matrix, ego_global_pose=pose, **masks)


def decode_inputs(data, *, role, allowed_parents, freeze_sha256):
    require(role in {"D0", "V0", "A"}, "B input loading is unavailable")
    bundle = json.loads(data)
    require(set(bundle) == {"schema", "role", "freeze_sha256", "control_sha256", "sampling_rule", "future_validity", "records"},
            "input artifact contains unapproved channels")
    require(bundle.get("schema") == "skillformer_formal_inputs_v1" and bundle.get("role") == role,
            "input artifact role/schema differs")
    require(bundle.get("freeze_sha256") == freeze_sha256, "input artifact freeze differs")
    expected_validity = "UNCHECKED_A_INPUT_ONLY" if role == "A" else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED"
    require(bundle.get("future_validity") == expected_validity, "input validity provenance differs")
    rows = [validate_input_record(row, allowed_parents) for row in bundle["records"]]
    keys = [row["record_id"] for row in rows]
    require(len(keys) == len(set(keys)), "duplicate input record ID")
    require(keys == sorted(keys), "input records must use canonical ID order")
    return rows


def load_inputs(path, expected_sha256, *, role, allowed_parents, freeze_sha256):
    """Call from an authenticated role gate; no target/future parameter exists."""
    require(role in {"D0", "V0", "A"}, "B input loading is unavailable")
    return decode_inputs(read_verified(path, expected_sha256), role=role,
                         allowed_parents=set(allowed_parents), freeze_sha256=freeze_sha256)


def load_targets(path, expected_sha256, *, role, input_records, freeze_sha256):
    # R03 permits targets only for fitting/selection roles. A and B fail before open.
    require(role in {"D0", "V0"}, "targets are available only to D0/V0")
    bundle = json.loads(read_verified(path, expected_sha256))
    require(bundle.get("schema") == "skillformer_formal_targets_v1" and bundle.get("role") == role,
            "target artifact role/schema differs")
    require(bundle.get("freeze_sha256") == freeze_sha256, "target artifact freeze differs")
    anchors = {row["record_id"]: row["anchor_timestamp_us"] for row in input_records}
    require(len(anchors) == len(input_records), "duplicate input identities")
    targets = {}
    for row in bundle["records"]:
        require(set(row) == {"record_id", "xy", "pose_timestamps_us"}, "invalid target schema")
        key = row["record_id"]
        require(key not in targets and key in anchors, "target identity is duplicated or unrequested")
        xy = np.asarray(row["xy"], dtype=np.float32)
        times = row["pose_timestamps_us"]
        require(xy.shape == (30, 2) and np.isfinite(xy).all(), "target must be finite 30x2 meters")
        require(len(times) == 30 and all(type(v) is int for v in times)
                and 0 < times[0] - anchors[key] <= 150000 and times[-1] <= anchors[key] + 3150000
                and all(0 < b - a <= 150000 for a, b in zip(times, times[1:])), "future pose gaps/anchor invalid")
        targets[key] = xy
    require(set(targets) == set(anchors), "target/input valid-record sets differ")
    return targets


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--inputs-sha256", required=True)
    add_control_arguments(parser)
    args = parser.parse_args(argv)
    try:
        scope = load_scope(argument_entries(args))
        rows = load_inputs(args.inputs, args.inputs_sha256, role=scope.role,
                           allowed_parents=scope.parents, freeze_sha256=scope.input_hashes["freeze"])
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical({"role": scope.role, "records": len(rows), "targets_read": False}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
