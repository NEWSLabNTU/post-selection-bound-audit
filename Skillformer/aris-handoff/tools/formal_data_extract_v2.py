"""R03 role-restricted extraction; no engineering-mode or B path exists.

The request must separately authorize first_at_or_after_grid_v2: the first
anchor with complete history starts a five-second grid; each timestamp maps
to the first available frame at/after it, with offset <0.15 seconds. Repeated
samples, sampled pose gaps >0.15 seconds and overlapping windows are excluded.
This explicit sampling interpretation is NOT approved by implementation alone.
"""
from __future__ import annotations

import argparse
import bisect
import json
import sys
import time
from pathlib import Path

import numpy as np

from formal_data_boundary_v2 import (BoundaryError, add_control_arguments, argument_entries,
                                     canonical, digest, load_scope, require)
from formal_data_load_v2 import validate_input_record
from formal_nuplan_source_v2 import NuPlanInputs, NuPlanTargets, make_processor, input_metadata_valid
from formal_data_supervisor_v2 import bounded_call


def sample_grid(frames, desired):
    timestamps = [row["timestamp_us"] for row in frames]
    result = []
    for timestamp in desired:
        index = bisect.bisect_left(timestamps, timestamp)
        if index == len(frames) or timestamps[index] - timestamp >= 150000:
            return None
        result.append(frames[index])
    if len({row["timestamp_us"] for row in result}) != len(result):
        return None
    return result


def valid_pose_gaps(frames):
    timestamps = [row["pose_timestamp_us"] for row in frames]
    return all(0 < right - left <= 150000 for left, right in zip(timestamps, timestamps[1:]))


def history_window(frames, anchor):
    timestamp = anchor["timestamp_us"]
    history = sample_grid(frames, range(timestamp - 2000000, timestamp, 100000))
    if history is None or not input_metadata_valid(anchor, history):
        return None
    if history[-1]["timestamp_us"] >= timestamp:
        return None
    return history


def anchors(frames):
    if not frames:
        return
    origin = None
    for frame in frames:
        if frame["timestamp_us"] >= frames[0]["timestamp_us"] + 2000000 and history_window(frames, frame):
            origin = frame["timestamp_us"]
            break
    if origin is None:
        yield frames[0]["timestamp_us"] + 2000000, None
        return
    for desired in range(origin, frames[-1]["timestamp_us"] + 1, 5000000):
        selected = sample_grid(frames, [desired])
        yield desired, None if selected is None else selected[0]


def input_row(parent, anchor, history, extracted):
    agents, matrix, agent_mask, map_mask, pose = extracted
    identity = {"parent_log": parent, "anchor_timestamp_us": anchor["timestamp_us"]}
    row = dict(identity, record_id=digest(canonical(identity)), agents=np.asarray(agents).tolist(),
               matrix=np.asarray(matrix).tolist(), agent_valid_mask=np.asarray(agent_mask).tolist(),
               map_valid_mask=np.asarray(map_mask).tolist(), ego_global_pose=list(pose),
               history_pose_timestamps_us=[frame["pose_timestamp_us"] for frame in history])
    validate_input_record(row, {parent})
    return row


def extract(scope, inputs, targets=None, *, deadline):
    require(scope.role in {"D0", "V0", "A"}, "B extraction is unavailable")
    require((targets is None) == (scope.role == "A"), "target capability must exactly match D0/V0")
    request = scope.request
    require(type(request.get("max_records")) is int and request["max_records"] > 0,
            "explicit positive record budget required")
    require(type(request.get("max_seconds")) in (int, float) and request["max_seconds"] > 0,
            "explicit positive time budget required")
    records, target_rows, exclusions = [], [], []

    def check_limits():
        scope.check_live()
        require(time.monotonic() < deadline, "extraction time budget exceeded")
        require(len(records) <= request["max_records"], "extraction record budget exceeded")

    for parent in scope.parents:
        check_limits()
        frames = inputs.timeline(parent)
        previous_anchor = None
        previous_future_end = None
        for desired, anchor in anchors(frames):
            check_limits()
            reason = None
            history = None if anchor is None else history_window(frames, anchor)
            if anchor is None or history is None:
                reason = "missing_or_gapped_history"
            elif previous_anchor is not None and anchor["timestamp_us"] - previous_anchor < 5000000:
                reason = "overlapping_window"
            future = None
            if reason is None and targets is not None:
                future = sample_grid(frames, range(anchor["timestamp_us"] + 100000,
                                                  anchor["timestamp_us"] + 3000001, 100000))
                if future is None or not valid_pose_gaps([anchor] + future):
                    reason = "missing_or_gapped_future"
                elif previous_future_end is not None and history[0]["pose_timestamp_us"] < previous_future_end:
                    reason = "actual_pose_window_overlap"
            if reason is not None:
                exclusions.append({"parent_log": parent, "grid_timestamp_us": desired, "reason": reason})
                continue
            row = input_row(parent, anchor, history, inputs.read_inputs(anchor, history))
            check_limits()
            records.append(row)
            require(len(records) <= request["max_records"], "extraction record budget exceeded")
            previous_anchor = anchor["timestamp_us"]
            if targets is not None:
                check_limits()
                xy = np.asarray(targets.read_targets(anchor, future, row["ego_global_pose"]), dtype=np.float32)
                check_limits()
                require(xy.shape == (30, 2) and np.isfinite(xy).all(), "target shape/finiteness differs")
                target_rows.append({"record_id": row["record_id"], "xy": xy.tolist(),
                                    "pose_timestamps_us": [frame["pose_timestamp_us"] for frame in future]})
                previous_future_end = future[-1]["pose_timestamp_us"]
    require(time.monotonic() < deadline, "extraction time budget exceeded")
    scope.check_live()
    records.sort(key=lambda row: row["record_id"])
    target_rows.sort(key=lambda row: row["record_id"])
    common = {"role": scope.role, "freeze_sha256": scope.input_hashes["freeze"],
              "control_sha256": scope.input_hashes, "sampling_rule": request["sampling_rule"]}
    products = {"inputs.json": canonical(dict(common, schema="skillformer_formal_inputs_v2",
                                               future_validity="UNCHECKED_A_INPUT_ONLY" if scope.role == "A"
                                               else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED", records=records)),
                "exclusions.json": canonical(dict(common, exclusions=exclusions,
                                                    A_future_validity="UNCHECKED" if scope.role == "A" else "NOT_APPLICABLE"))}
    if targets is not None:
        products["targets.json"] = canonical(dict(common, schema="skillformer_formal_targets_v2", records=target_rows))
    return products, len(records), len(exclusions)


def _run_worker(scope, output, deadline, *, input_factory=None, target_factory=None):
    # All controls and role gates are checked before importing source/model dependencies or opening DBs.
    if input_factory is None:
        inputs = NuPlanInputs(scope, make_processor(scope.request))
    else:
        inputs = input_factory(scope)
    targets = None
    if scope.role in {"D0", "V0"}:
        targets = NuPlanTargets(scope) if target_factory is None else target_factory(scope)
    products, record_count, exclusion_count = extract(scope, inputs, targets, deadline=deadline)
    for item in scope.db_files:
        scope.check_db(item)
    summary = {"schema": "skillformer_formal_extract_summary_v2", "role": scope.role,
               "records": record_count, "exclusions": exclusion_count, "input_sha256": scope.input_hashes,
               "output_sha256": {name: digest(data) for name, data in sorted(products.items())},
               "script_sha256": scope.request["code_sha256"][Path(__file__).name],
               "A_future_read": False, "B_access": False,
               "target_validity_source": "UNCHECKED_A_INPUT_ONLY" if scope.role == "A"
                                         else "actual future pose gaps and finite 30x2 target values; no prediction errors",
               "actual_pose_nonoverlap": "D0/V0 checked; touching half-open boundaries permitted" if scope.role != "A"
                                        else "UNCHECKED_FUTURE; only registered anchor spacing and history checked",
               "sampling_rule": scope.request["sampling_rule"],
               "processor_mapping": "19 neighbors plus ego; presence-aware selection before truncation",
               "map_scope": "at most 60 lane/lane_connector records; no separate route/crosswalk groups; config reference 75 is not implemented",
               "validation_scope": "extraction only; no training or final G1 authorization"}
    products["summary.json"] = canonical(summary)
    # No output is created until every calculation and final metadata check succeeds.
    scope.check_live()
    require(time.monotonic() < deadline, "extraction time budget exceeded before output")
    output.mkdir()
    for name in sorted(key for key in products if key != "summary.json") + ["summary.json"]:
        scope.check_live()
        require(time.monotonic() < deadline, "extraction time budget exceeded during output")
        data = products[name]
        (output / name).write_bytes(data)
    return summary


def run(entries, output):
    started = time.monotonic()
    scope = load_scope(entries)
    budget = scope.request.get("max_seconds")
    require(type(budget) in (int, float) and np.isfinite(budget) and budget > 0,
            "explicit finite positive time budget required")
    deadline = started + budget
    output = Path(output)
    require(not output.exists() and output.parent.is_dir(), "output must be new under an existing directory")
    return bounded_call(_run_worker, (scope, output, deadline), deadline)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    add_control_arguments(parser)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        report = run(argument_entries(args), args.output)
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
