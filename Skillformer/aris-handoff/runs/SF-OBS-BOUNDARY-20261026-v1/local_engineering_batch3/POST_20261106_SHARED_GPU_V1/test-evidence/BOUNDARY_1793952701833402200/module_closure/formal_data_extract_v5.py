"""R03 v5 role extraction into the per-parent .npy store; no engineering-mode or B path.

Same per-anchor rules as v3 (nearest_grid_v3 anchors, history/future windows,
the shared validate_times rule, non-overlapping D0/V0 futures, A input-only).
v5 changes only execution and storage: each parent runs in its own bounded
child process with a per-parent time limit; the role stops at the first failure,
without retry; numeric values stay in numpy; each parent writes one input group,
one target group (D0/V0 only) and one exclusion file. The per-parent record cap
is implicit in the anchor grid (at most one record per 5-second grid point) and
the role record budget is enforced explicitly. Manifests are committed by rename
(targets first, inputs last) and summary.json is written last; together with a
successful exit they are the only completion evidence.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

import numpy as np

from formal_data_boundary_v5 import (STORE, BoundaryError, add_control_arguments, argument_entries, canonical,
                                     digest, load_scope, read_verified, require)
from formal_data_extract_v3 import anchors
from formal_data_load_v3 import validate_input_record
from formal_data_store_v5 import load_group, manifest_bytes, pack_inputs, pack_targets, write_group
from formal_data_supervisor_v3 import bounded_call
from formal_nuplan_source_v3 import NuPlanInputs, NuPlanTargets, make_processor
from formal_time_grid_v3 import sample_grid, validate_times

PROVENANCE = {"processor_mapping": "19 neighbors plus ego; presence-aware selection before truncation",
              "map_scope": "at most 60 lane/lane_connector records; no separate route/crosswalk groups; "
                           "config reference 75 is not implemented"}


def role_provenance(role):
    return dict(PROVENANCE,
                target_validity_source="UNCHECKED_A_INPUT_ONLY" if role == "A"
                else "actual future pose gaps and finite 30x2 target values; no prediction errors",
                actual_pose_nonoverlap="UNCHECKED_FUTURE; only registered anchor spacing and history checked"
                if role == "A" else "D0/V0 checked; touching half-open boundaries permitted")


def input_record(parent, anchor, history, extracted):
    """v3 input_row without the list conversion; validated by the same v3 rule."""
    agents, matrix, agent_mask, map_mask, pose = extracted
    identity = {"parent_log": parent, "anchor_timestamp_us": anchor["timestamp_us"]}
    row = dict(identity, record_id=digest(canonical(identity)), agents=np.asarray(agents),
               matrix=np.asarray(matrix), agent_valid_mask=np.asarray(agent_mask),
               map_valid_mask=np.asarray(map_mask), ego_global_pose=list(pose),
               anchor_pose_timestamp_us=anchor["pose_timestamp_us"],
               history_lidar_timestamps_us=[frame["timestamp_us"] for frame in history],
               history_pose_timestamps_us=[frame["pose_timestamp_us"] for frame in history])
    return validate_input_record(row, {parent})


def extract_parent(scope, parent, inputs, targets, *, deadline, record_budget):
    """The v3 per-parent loop body, unchanged in its rules."""
    require(scope.role in {"D0", "V0", "A"}, "B extraction is unavailable")
    require((targets is None) == (scope.role == "A"), "target capability must exactly match D0/V0")
    records, target_rows, exclusions = [], [], []

    def check_limits():
        scope.check_live()
        require(time.monotonic() < deadline, "per-parent time budget exceeded")
        require(len(records) <= record_budget, "role record budget exceeded")

    check_limits()
    frames = inputs.timeline(parent)
    previous_future_end = None
    for desired, anchor in anchors(frames):
        check_limits()
        history = None if anchor is None else sample_grid(frames, range(
            anchor["timestamp_us"] - 2000000, anchor["timestamp_us"], 100000))
        reason = "missing_anchor_grid" if anchor is None else validate_times(anchor, history=history or [])
        future = None
        if reason is None and targets is not None:
            future = sample_grid(frames, range(anchor["timestamp_us"] + 100000, anchor["timestamp_us"] + 3000001, 100000))
            reason = validate_times(anchor, history=history, future=future or [], previous_future_end=previous_future_end)
        if reason is not None:
            exclusions.append({"parent_log": parent, "grid_timestamp_us": desired, "reason": reason})
            continue
        row = input_record(parent, anchor, history, inputs.read_inputs(anchor, history))
        records.append(row)
        check_limits()
        if targets is not None:
            xy = np.asarray(targets.read_targets(anchor, future, row["ego_global_pose"]), dtype=np.float32)
            check_limits()
            require(xy.shape == (30, 2) and np.isfinite(xy).all(), "target shape/finiteness differs")
            target_rows.append({"record_id": row["record_id"], "xy": xy,
                                "lidar_timestamps_us": [frame["timestamp_us"] for frame in future],
                                "pose_timestamps_us": [frame["pose_timestamp_us"] for frame in future]})
            previous_future_end = future[-1]["pose_timestamp_us"]
    records.sort(key=lambda row: row["record_id"])
    target_rows.sort(key=lambda row: row["record_id"])
    return records, target_rows, exclusions


def _parent_worker(scope, parent, role_dir, deadline, record_budget, input_factory=None, target_factory=None):
    inputs = NuPlanInputs(scope, make_processor(scope.request)) if input_factory is None else input_factory(scope)
    targets = None
    if scope.role in {"D0", "V0"}:
        targets = NuPlanTargets(scope) if target_factory is None else target_factory(scope)
    records, target_rows, exclusions = extract_parent(scope, parent, inputs, targets, deadline=deadline,
                                                      record_budget=record_budget)
    for item in scope.db_files:
        if item["parent_log"] == parent:
            scope.check_db(item)
    scope.check_live()
    require(time.monotonic() < deadline, "per-parent time budget exceeded before output")
    role_dir = Path(role_dir)
    summary = {"parent_log": parent, "records": len(records),
               "input_files": write_group(role_dir / "inputs" / parent, pack_inputs(records), "inputs")}
    if targets is not None:
        summary["target_files"] = write_group(role_dir / "targets" / parent, pack_targets(target_rows), "targets")
    data = canonical({"parent_log": parent, "exclusions": exclusions,
                      "A_future_validity": "UNCHECKED" if scope.role == "A" else "NOT_APPLICABLE"})
    with open(role_dir / "exclusions" / (parent + ".json"), "xb") as handle:
        handle.write(data)
    summary["exclusions_sha256"], summary["exclusions"] = digest(data), len(exclusions)
    return summary


def _commit(path, data):
    """Write to a pending name, then rename; a reader never sees a partial file under the final name."""
    pending = path.with_name(path.name + ".pending")
    with open(pending, "xb") as handle:
        handle.write(data)
    os.replace(pending, path)


def run(entries, output):
    started = time.monotonic()
    scope = load_scope(entries)
    request = scope.request
    deadline = started + request["max_seconds"]
    output = Path(output)
    require(output.is_absolute() and not output.exists() and output.parent.is_dir(),
            "output must be a new absolute directory under an existing directory")
    output.mkdir()
    role_dir = output / scope.role
    for name in ("", "inputs", "exclusions") + (("targets",) if scope.role in {"D0", "V0"} else ()):
        (role_dir / name).mkdir()
    parents, total = [], 0
    for parent in scope.parents:
        scope.check_live()
        require(time.monotonic() < deadline, "role time budget exceeded")
        parent_deadline = min(deadline, time.monotonic() + request["per_parent_max_seconds"])
        summary = bounded_call(_parent_worker, (scope, parent, role_dir, parent_deadline,
                                                request["max_records"] - total), parent_deadline)
        require(summary.get("parent_log") == parent, "child reported a different parent")
        # Re-verify what the child wrote before it can enter a manifest.
        arrays, _ = load_group(role_dir / "inputs" / parent, summary["input_files"], "inputs")
        require(len(arrays["record_id"]) == summary["records"], "stored record count differs from the child")
        if scope.role in {"D0", "V0"}:
            targets, _ = load_group(role_dir / "targets" / parent, summary["target_files"], "targets")
            require(list(targets["record_id"]) == list(arrays["record_id"]), "input/target records differ")
        read_verified(role_dir / "exclusions" / (parent + ".json"), summary["exclusions_sha256"])
        total += summary["records"]
        require(total <= request["max_records"], "role record budget exceeded")
        parents.append(summary)
    common = dict(role_provenance(scope.role), freeze_sha256=scope.input_hashes["freeze"],
                  control_sha256=scope.input_hashes, sampling_rule=request["sampling_rule"],
                  code_sha256=request["code_sha256"], store=STORE, numpy_version=np.__version__,
                  future_validity="UNCHECKED_A_INPUT_ONLY" if scope.role == "A"
                  else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED")
    written = {}
    for kind in (("targets", "inputs") if scope.role in {"D0", "V0"} else ("inputs",)):  # Inputs manifest last.
        scope.check_live()
        require(time.monotonic() < deadline, "role time budget exceeded before manifests")
        rows = [dict(item, files=item["target_files" if kind == "targets" else "input_files"]) for item in parents]
        data = manifest_bytes(kind, scope.role, common, rows)
        _commit(role_dir / (kind + "_manifest.json"), data)
        written[kind + "_manifest_sha256"] = digest(data)
    summary = dict(role_provenance(scope.role), schema="skillformer_formal_extract_summary_v5", role=scope.role,
                   parents=len(parents), records=total, exclusions=sum(item["exclusions"] for item in parents),
                   input_sha256=scope.input_hashes, code_sha256=request["code_sha256"],
                   sampling_rule=request["sampling_rule"], store=STORE, numpy_version=np.__version__,
                   A_future_read=False, B_access=False,
                   validation_scope="extraction only; no training or final G1 authorization", **written)
    scope.check_live()
    _commit(role_dir / "summary.json", canonical(summary))
    return summary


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
