"""R03-authenticated materialization of only the requested D0 replay rows."""
from collections import defaultdict

import numpy as np

from formal_data_boundary_v5 import read_verified, require
from formal_data_load_v5 import authenticated_manifest, validate_input_record
from formal_data_store_v5 import SPECS, _identity, _plain_directory, _stream_digest, unpack_input, unpack_target
from formal_time_grid_v3 import validate_times

D0_RECORDS = 60830


def mapped(directory, entry, kind, names, check):
    directory = _plain_directory(directory)
    require(set(entry["files"]) == set(SPECS[kind]), "manifest file list differs from the store spec")
    arrays, identities = {}, {}
    for name in names:
        check()
        path = directory / (name + ".npy")
        require(path.is_file() and not path.is_symlink(), "replay source is not a plain array")
        identity = _identity(path)
        require(_stream_digest(path) == entry["files"][name], "replay array SHA differs: " + name)
        array = np.load(path, mmap_mode="r", allow_pickle=False)
        dtype, tail = SPECS[kind][name]
        require(_identity(path) == identity and array.dtype == np.dtype(dtype)
                and array.shape == (entry["records"], *tail), "replay array changed or shape differs")
        arrays[name], identities[path] = array, identity
    return arrays, identities


def timing(input_row, target, previous):
    anchor = {"timestamp_us": input_row["anchor_timestamp_us"],
              "pose_timestamp_us": input_row["anchor_pose_timestamp_us"]}
    history = [{"timestamp_us": lidar, "pose_timestamp_us": pose} for lidar, pose in
               zip(input_row["history_lidar_timestamps_us"], input_row["history_pose_timestamps_us"])]
    future = [{"timestamp_us": lidar, "pose_timestamp_us": pose} for lidar, pose in
              zip(target["lidar_timestamps_us"], target["pose_timestamps_us"])]
    require(validate_times(anchor, history, future, previous) is None and np.isfinite(target["xy"]).all(),
            "selected replay timing or target differs")


def load_replay(scope, batches, check):
    kwargs = {"role": "D0", "authorization_key": scope["authorization_key"]}
    input_root, inputs = authenticated_manifest(scope["data"], scope["hashes"], kind="inputs", **kwargs)
    target_root, targets = authenticated_manifest(scope["data"], scope["hashes"], kind="targets", **kwargs)
    by_parent = {entry["parent_log"]: entry for entry in targets["parents"]}
    require(list(by_parent) == [e["parent_log"] for e in inputs["parents"]], "replay D0 role parents differ")
    ordered, selected, result = [], defaultdict(set), {}
    for entry in inputs["parents"]:
        arrays, _ = mapped(input_root / entry["directory"], entry, "inputs", ("record_id",), check)
        ids = [str(key) for key in arrays["record_id"]]
        require(ids == sorted(ids), "replay record IDs differ from canonical order")
        ordered.extend((key, entry["parent_log"], index) for index, key in enumerate(ids))
    ordered.sort()
    require(len(ordered) == D0_RECORDS and len({item[0] for item in ordered}) == len(ordered),
            "replay D0 record set differs")
    for batch in batches:
        for index, expected in zip(batch["d0_indices"], batch["record_ids"]):
            key, parent, position = ordered[index]
            require(key == expected, "replay D0 index/record ID differs")
            selected[parent].add(position)
    for entry in inputs["parents"]:
        parent = entry["parent_log"]
        if parent not in selected:
            continue
        target_entry = by_parent[parent]
        source, source_ids = mapped(input_root / entry["directory"], entry, "inputs", SPECS["inputs"], check)
        dest, dest_ids = mapped(target_root / target_entry["directory"], target_entry, "targets", SPECS["targets"], check)
        target_index = {str(key): index for index, key in enumerate(dest["record_id"])}
        require(len(target_index) == target_entry["records"] and set(target_index) == set(source["record_id"]),
                "D0 target/input identity set differs")
        exclusions = entry["exclusions"]
        require(set(exclusions) == {"path", "sha256"} and exclusions["path"] == "exclusions/" + parent + ".json",
                "D0 exclusion entry differs")
        read_verified(input_root / exclusions["path"], exclusions["sha256"])
        order = np.argsort(source["anchor_timestamp_us"], kind="stable")
        require(len(np.unique(source["anchor_timestamp_us"])) == len(order), "D0 anchor timestamps are duplicated")
        previous = {int(item): int(dest["pose_timestamps_us"][target_index[str(source["record_id"][prior])], -1])
                    for prior, item in zip(order, order[1:]) if item in selected[parent]}
        for index in sorted(selected[parent]):
            check()
            row = validate_input_record(unpack_input(source, index, parent), {parent})
            target = unpack_target(dest, target_index[row["record_id"]])
            timing(row, target, previous.get(index))
            result[row["record_id"]] = row, target["xy"]
        require(all(_identity(path) == state for path, state in {**source_ids, **dest_ids}.items()),
                "replay source changed during row materialization")
    require(len(result) == len({key for batch in batches for key in batch["record_ids"]}), "replay coverage differs")
    return result
