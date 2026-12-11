"""Map reviewed R03 records into AutoBot-Ego tensors without resampling.

The caller supplies records from its already-authorized loaders. This module
opens no files, has no role or database reader, and never sends labels or record
identity into the predictor.
"""
from dataclasses import dataclass

import numpy as np

from formal_data_load_v3 import validate_input_record
from formal_time_grid_v3 import record_timing, validate_times

OBSERVATIONS = ("full", "ego_map", "ego_only")


@dataclass(frozen=True)
class Scene:
    input_row: dict
    target_row: dict


def convert_scene(input_row, target_row, *, allowed_parents):
    """Preserve already paired coordinates and timing in R03 storage dtypes."""
    row = validate_input_record(input_row, allowed_parents)
    if set(target_row) != {"record_id", "xy", "lidar_timestamps_us", "pose_timestamps_us"}:
        raise ValueError("unexpected target fields")
    if row["record_id"] != target_row["record_id"]:
        raise ValueError("input/target record ID mismatch")
    reason = validate_times(*record_timing(row, target_row))
    if reason is not None:
        raise ValueError(reason)
    xy = np.asarray(target_row["xy"], dtype=np.float32)
    if xy.shape != (30, 2) or not np.isfinite(xy).all():
        raise ValueError("expected finite float32 target with shape (30, 2)")
    for name in ("history_lidar_timestamps_us", "history_pose_timestamps_us"):
        row[name] = tuple(row[name])
    row["ego_global_pose"] = row["ego_global_pose"].copy()
    return Scene(row, dict(
        record_id=row["record_id"], xy=xy.copy(),
        lidar_timestamps_us=tuple(target_row["lidar_timestamps_us"]),
        pose_timestamps_us=tuple(target_row["pose_timestamps_us"]),
    ))


def verify_alignment(scenes, reference_pairs):
    """Check roster, order and exact record fields against independent reference rows."""
    if not scenes or len(scenes) != len(reference_pairs):
        raise ValueError("nonempty rosters must have identical lengths")
    seen = set()
    for scene, (reference_input, reference_target) in zip(scenes, reference_pairs):
        ref_id = reference_input["record_id"]
        if ref_id in seen:
            raise ValueError("duplicate reference record ID")
        seen.add(ref_id)
        if scene.input_row["record_id"] != ref_id:
            raise ValueError(f"{ref_id}: record_id differs")
        for actual, reference in ((scene.input_row, reference_input), (scene.target_row, reference_target)):
            if set(actual) != set(reference):
                raise ValueError(f"{ref_id}: record fields differ")
            for name, value in actual.items():
                expected = reference[name]
                if isinstance(value, np.ndarray):
                    if (not isinstance(expected, np.ndarray) or value.dtype != expected.dtype
                            or value.shape != expected.shape or value.tobytes() != expected.tobytes()):
                        raise ValueError(f"{ref_id}: {name} bytes, dtype or shape differ")
                elif isinstance(value, tuple):
                    if tuple(expected) != value:
                        raise ValueError(f"{ref_id}: {name} differs")
                elif value != expected:
                    raise ValueError(f"{ref_id}: {name} differs")
    return len(seen)


def pack_inputs(rows, q):
    """Return ego [B,20,3], neighbors [B,20,N,3], lanes [B,L,20,3].

    The last channel is validity. Agent positions are the R03 first two
    channels. Lane points are the start XY of each R03 centerline segment;
    the final endpoint remains in the canonical matrix for auditing.
    """
    if q not in OBSERVATIONS or not rows:
        raise ValueError("expected a registered observation and nonempty input batch")
    batch = len(rows)
    ego = np.zeros((batch, 20, 3), dtype=np.float32)
    agents = np.zeros((batch, 20, 19 if q == "full" else 0, 3), dtype=np.float32)
    roads = np.zeros((batch, 60 if q != "ego_only" else 0, 20, 3), dtype=np.float32)
    for index, row in enumerate(rows):
        ego[index, :, :2] = row["agents"][0, :, :2]
        ego[index, :, 2] = row["agent_valid_mask"][0]
        if q == "full":
            count = len(row["agents"]) - 1
            agents[index, :, :count, :2] = row["agents"][1:, :, :2].transpose(1, 0, 2)
            agents[index, :, :count, 2] = row["agent_valid_mask"][1:].T
        if q != "ego_only":
            count = len(row["matrix"])
            roads[index, :count, :, :2] = row["matrix"][..., [-1, -2]]
            roads[index, :count, :, 2] = row["map_valid_mask"]
    for values in (ego, agents, roads):
        np.copyto(values[..., :2], 0, where=~values[..., 2:].astype(bool))
    return ego, agents, roads
