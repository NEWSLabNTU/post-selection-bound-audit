"""R03 numeric loader for separately stored input and D0/V0 target artifacts.

The input API has no target-file argument and never opens a target artifact.
This separation is also used by input-only K selection. B is always rejected.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from formal_data_boundary_v3 import (BoundaryError, add_control_arguments, argument_entries,
                                     canonical, digest, load_controls, read_verified, require,
                                     validate_frozen_roles, validate_tools)
from formal_time_grid_v3 import record_timing, validate_times

AUTHORIZATION_KEYS = ("formal_data_extraction", "formal_training", "calibration_pilot", "input_only_K")

INPUT_KEYS = frozenset({"record_id", "parent_log", "anchor_timestamp_us", "agents", "matrix",
                        "agent_valid_mask", "map_valid_mask", "history_pose_timestamps_us",
                        "ego_global_pose", "anchor_pose_timestamp_us", "history_lidar_timestamps_us"})


def numeric(value, shape_tail, name):
    array = np.asarray(value)
    if array.size == 0 and array.shape == (0,):
        array = np.empty((0,) + shape_tail, dtype=np.float32)
    require(array.dtype.kind in "fiu" and array.ndim == len(shape_tail) + 1,
            name + " is not a numeric array")
    require(array.shape[1:] == shape_tail and np.isfinite(array).all(), name + " shape/finiteness differs")
    return array.astype(np.float32, copy=True)


def validate_input_record(row, allowed_parents):
    require(set(row) == INPUT_KEYS, "input record has missing fields or forbidden extra channels")
    require(row["parent_log"] in allowed_parents, "input record parent outside frozen role")
    anchor, history, _ = record_timing(row)
    reason = validate_times(anchor, history=history)
    require(reason is None, reason)
    require(row["record_id"] == digest(canonical({"parent_log": row["parent_log"],
                                                "anchor_timestamp_us": row["anchor_timestamp_us"]})),
            "record ID differs from parent/anchor")
    agents = numeric(row["agents"], (20, 9), "agents")
    matrix = numeric(row["matrix"], (20, 32), "matrix")
    require(1 <= len(agents) <= 20 and len(matrix) <= 60, "implemented input budget exceeded")
    masks = {}
    for name, values in (("agent_valid_mask", agents), ("map_valid_mask", matrix)):
        mask = np.asarray(row[name])
        if mask.size == 0 and values.shape[0] == 0:
            mask = np.empty(values.shape[:2], dtype=bool)
        require(mask.dtype == np.bool_ and mask.shape == values.shape[:2], name + " differs")
        require(np.all(values[~mask] == 0), "invalid input positions must be zero")
        masks[name] = mask.copy()
    require(masks["agent_valid_mask"][0].all(), "ego history must be valid")
    require(np.all(agents[1:, :, 4] == 0), "neighbor identity must not enter model features")
    pose = np.asarray(row["ego_global_pose"], dtype=np.float64)
    require(pose.shape == (3,) and np.isfinite(pose).all(), "invalid anchor pose")
    return dict(row, agents=agents, matrix=matrix, ego_global_pose=pose, **masks)


def decode_inputs(data, *, role, allowed_parents, freeze_sha256):
    require(role in {"D0", "V0", "A"}, "B input loading is unavailable")
    bundle = json.loads(data)
    require(set(bundle) == {"schema", "role", "freeze_sha256", "control_sha256", "sampling_rule", "future_validity", "records"},
            "input artifact contains unapproved channels")
    require(bundle.get("schema") == "skillformer_formal_inputs_v3" and bundle.get("role") == role,
            "input artifact role/schema differs")
    require(bundle.get("freeze_sha256") == freeze_sha256, "input artifact freeze differs")
    require(bundle.get("sampling_rule") == "nearest_grid_v3", "input sampling rule differs")
    expected_validity = "UNCHECKED_A_INPUT_ONLY" if role == "A" else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED"
    require(bundle.get("future_validity") == expected_validity, "input validity provenance differs")
    rows = [validate_input_record(row, allowed_parents) for row in bundle["records"]]
    keys = [row["record_id"] for row in rows]
    require(len(keys) == len(set(keys)), "duplicate input record ID")
    require(keys == sorted(keys), "input records must use canonical ID order")
    return rows


def authenticated_artifact(control_data, control_hashes, *, role, authorization_key, kind):
    """Bind the exact numeric file to an approved request before opening it."""
    require(role in {"D0", "V0", "A"}, "B file loading is unavailable")
    require(kind in {"inputs", "targets"} and (kind == "inputs" or role in {"D0", "V0"}),
            "A/B target loading is unavailable")
    require(authorization_key in AUTHORIZATION_KEYS, "engineering permission cannot authorize formal loading")
    require(not (authorization_key == "input_only_K" and kind == "targets"), "K has no target-file capability")
    roles = validate_frozen_roles(control_data, control_hashes)
    require(digest(control_data["request"]) == control_hashes["request"], "request bytes changed")
    policy, request = (json.loads(control_data[name]) for name in ("policy", "request"))
    auth = policy.get(authorization_key, {})
    require(auth.get("authorized") is True and auth.get("request_sha256") == control_hashes["request"],
            "exact file-loading request is not authorized")
    require(auth.get("control_sha256") == {key: control_hashes[key] for key in ("freeze", "parents", "contract")},
            "file-loading authorization has different role controls")
    expiry = datetime.fromisoformat(auth.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry, "file-loading authorization expired")
    require(role in auth.get("roles", []), "role is not authorized for file loading")
    validate_tools(request, auth)
    artifact = request["data_artifacts"][role][kind]
    parents = artifact.get("parent_logs", [])
    require(parents and len(set(parents)) == len(parents) and parents == sorted(parents), "artifact parents missing/duplicated")
    require(all(roles.get(parent) == role for parent in parents), "artifact claims B/unlisted/out-of-role parent")
    path = Path(artifact["path"])
    require(path.is_absolute(), "artifact path must be explicitly bound as an absolute path")
    return path, artifact["sha256"], set(parents)


def load_inputs(control_data, control_hashes, *, role, authorization_key):
    """Public file API; role membership and exact path/hash are derived from controls."""
    path, expected, parents = authenticated_artifact(control_data, control_hashes, role=role,
                                                    authorization_key=authorization_key, kind="inputs")
    return decode_inputs(read_verified(path, expected), role=role, allowed_parents=parents,
                         freeze_sha256=control_hashes["freeze"])


def load_targets(control_data, control_hashes, *, role, authorization_key, input_records):
    # R03 permits targets only for fitting/selection roles. A and B fail before open.
    require(role in {"D0", "V0"}, "targets are available only to D0/V0")
    path, expected, parents = authenticated_artifact(control_data, control_hashes, role=role,
                                                    authorization_key=authorization_key, kind="targets")
    for row in input_records:
        validate_input_record(row, parents)
    bundle = json.loads(read_verified(path, expected))
    require(bundle.get("schema") == "skillformer_formal_targets_v3" and bundle.get("role") == role,
            "target artifact role/schema differs")
    require(bundle.get("freeze_sha256") == control_hashes["freeze"], "target artifact freeze differs")
    require(bundle.get("sampling_rule") == "nearest_grid_v3", "target sampling rule differs")
    anchors = {row["record_id"]: row for row in input_records}
    require(len(anchors) == len(input_records), "duplicate input identities")
    targets = {}
    timing_records = {}
    for row in bundle["records"]:
        require(set(row) == {"record_id", "xy", "pose_timestamps_us", "lidar_timestamps_us"}, "invalid target schema")
        key = row["record_id"]
        require(key not in targets and key in anchors, "target identity is duplicated or unrequested")
        xy = np.asarray(row["xy"], dtype=np.float32)
        require(xy.shape == (30, 2) and np.isfinite(xy).all(), "target must be finite 30x2 meters")
        timing_records[key] = row
        targets[key] = xy
    require(set(targets) == set(anchors), "target/input valid-record sets differ")
    previous_end = {}
    for source_row in sorted(input_records, key=lambda item: (item["parent_log"], item["anchor_timestamp_us"])):
        anchor, history, future = record_timing(source_row, timing_records[source_row["record_id"]])
        parent = source_row["parent_log"]
        reason = validate_times(anchor, history, future, previous_end.get(parent))
        require(reason is None, reason)
        previous_end[parent] = future[-1]["pose_timestamp_us"]
    return targets


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=("D0", "V0", "A"), required=True)
    parser.add_argument("--authorization-key", choices=AUTHORIZATION_KEYS, required=True)
    add_control_arguments(parser)
    args = parser.parse_args(argv)
    try:
        data, hashes = load_controls(argument_entries(args))
        rows = load_inputs(data, hashes, role=args.role, authorization_key=args.authorization_key)
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical({"role": args.role, "records": len(rows), "targets_read": False}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
