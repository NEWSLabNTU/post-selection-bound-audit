"""R03 nearest_grid_v3 selection and the single actual-time validity rule.

User decision 2026-10-29: the selected anchor lidar time is the comparison
origin. History/future grids are relative to it; the ideal five-second grid
only selects anchors. No independent start/end tolerances are introduced.
"""
import bisect

STEP_US = 100000
TOLERANCE_US = 150000


def sample_grid(frames, desired):
    """Nearest lidar frame per grid point; exact ties choose the earlier frame."""
    if not frames:
        return None
    timestamps = [row["timestamp_us"] for row in frames]
    selected = []
    for grid in desired:
        right = bisect.bisect_left(timestamps, grid)
        candidates = [i for i in (right - 1, right) if 0 <= i < len(frames)]
        index = min(candidates, key=lambda i: (abs(timestamps[i] - grid), timestamps[i]))
        if abs(timestamps[index] - grid) >= TOLERANCE_US:
            return None
        selected.append(frames[index])
    if len({row["timestamp_us"] for row in selected}) != len(selected):
        return None
    return selected


def validate_times(anchor, history=None, future=None, previous_future_end=None):
    """Return a stable exclusion reason or None, before any numeric value read.

    Callers pass only the sides they are authorized to inspect. The input-only
    path never needs future metadata. Both extraction and loading call here.
    """
    lidar = anchor.get("timestamp_us")
    pose = anchor.get("pose_timestamp_us")
    if type(lidar) is not int or type(pose) is not int or lidar <= 0:
        return "invalid_anchor_times"
    if abs(pose - lidar) >= TOLERANCE_US:
        return "anchor_grid_offset"
    for side, frames, offsets in (
        ("history", history, range(-20, 0)),
        ("future", future, range(1, 31)),
    ):
        if frames is None:
            continue
        if len(frames) != len(offsets):
            return "missing_" + side + "_grid"
        for row, offset in zip(frames, offsets):
            actual_lidar, actual_pose = row.get("timestamp_us"), row.get("pose_timestamp_us")
            if type(actual_lidar) is not int or type(actual_pose) is not int:
                return side + "_invalid_times"
            grid = lidar + offset * STEP_US
            if abs(actual_lidar - grid) >= TOLERANCE_US or abs(actual_pose - grid) >= TOLERANCE_US:
                return side + "_grid_offset"
        poses = [row["pose_timestamp_us"] for row in frames]
        chain = poses + [pose] if side == "history" else [pose] + poses
        if any(not 0 < right - left <= TOLERANCE_US for left, right in zip(chain, chain[1:])):
            return side + "_pose_order_or_gap"
        if side == "history" and poses[-1] > lidar:
            return "history_after_anchor_lidar"
        if side == "future" and poses[0] <= lidar:
            return "future_not_after_anchor_lidar"
        if side == "history" and any(row["timestamp_us"] >= lidar for row in frames):
            return "history_lidar_not_before_anchor"
        if side == "future" and any(row["timestamp_us"] <= lidar for row in frames):
            return "future_lidar_not_after_anchor"
    if history is not None and previous_future_end is not None:
        if history[0]["pose_timestamp_us"] < previous_future_end:
            return "actual_pose_window_overlap"
    return None


def record_timing(row, target=None):
    """Reconstruct metadata only; all temporal predicates stay in validate_times."""
    anchor = {"timestamp_us": row["anchor_timestamp_us"],
              "pose_timestamp_us": row["anchor_pose_timestamp_us"]}
    history = [{"timestamp_us": lidar, "pose_timestamp_us": pose}
               for lidar, pose in zip(row["history_lidar_timestamps_us"], row["history_pose_timestamps_us"])]
    # Preserve malformed-length evidence rather than allowing zip to hide it.
    if len(row["history_lidar_timestamps_us"]) != len(row["history_pose_timestamps_us"]):
        history = []
    future = None
    if target is not None:
        future = [{"timestamp_us": lidar, "pose_timestamp_us": pose}
                  for lidar, pose in zip(target["lidar_timestamps_us"], target["pose_timestamps_us"])]
        if len(target["lidar_timestamps_us"]) != len(target["pose_timestamps_us"]):
            future = []
    return anchor, history, future
