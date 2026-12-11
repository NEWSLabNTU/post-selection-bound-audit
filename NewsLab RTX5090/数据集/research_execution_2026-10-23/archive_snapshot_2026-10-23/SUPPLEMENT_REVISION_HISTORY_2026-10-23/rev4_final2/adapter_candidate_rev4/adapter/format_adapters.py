"""ScenarioNet pickle and UniTraj HDF5 adapters for bounded_writer."""

from __future__ import annotations

import pickle
from pathlib import Path
from typing import Iterable, Mapping, Sequence, Tuple

from .bounded_writer import HardLimitStop, RecordingTransaction


def _logical_metrics(value: object) -> Mapping[str, int]:
    metrics = {"logical_payload_bytes": 0, "logical_string_bytes": 0, "logical_nodes": 0}
    seen = set()

    def visit(item: object) -> None:
        identity = id(item)
        if identity in seen:
            return
        seen.add(identity)
        metrics["logical_nodes"] += 1
        if isinstance(item, str):
            metrics["logical_string_bytes"] += len(item.encode("utf-8"))
        elif isinstance(item, (bytes, bytearray, memoryview)):
            metrics["logical_payload_bytes"] += len(item)
        elif hasattr(item, "nbytes"):
            metrics["logical_payload_bytes"] += int(item.nbytes)
        elif isinstance(item, Mapping):
            for key, val in item.items():
                visit(key)
                visit(val)
        elif isinstance(item, (list, tuple, set)):
            for val in item:
                visit(val)

    visit(value)
    return metrics


def write_scenarionet_recording(
    tx: RecordingTransaction,
    scenarios: Iterable[Tuple[str, object]],
    *,
    scenario_hard_limit_bytes: int,
    summary_hard_limit_bytes: int,
    mapping_hard_limit_bytes: int,
    preserve_scenario_filenames: bool = False,
) -> None:
    summary = {}
    mapping = {}
    count = 0
    for scenario_id, scenario in scenarios:
        count += 1
        if not isinstance(scenario_id, str) or not scenario_id:
            raise ValueError("scenario id must be a non-empty string")
        if scenario_id in summary:
            raise ValueError(f"duplicate scenario id: {scenario_id}")
        data = pickle.dumps(scenario, protocol=pickle.HIGHEST_PROTOCOL)
        units = dict(_logical_metrics(scenario))
        units.update({"artifact_count": 1, "scenario_count": 1})
        if preserve_scenario_filenames:
            if (
                Path(scenario_id).name != scenario_id
                or not scenario_id.endswith(".pkl")
                or len(scenario_id.encode("utf-8")) > 255
            ):
                raise ValueError(f"invalid ScenarioNet export filename: {scenario_id!r}")
            relative = f"scenarios/{scenario_id}"
            mapping_value = "scenarios"
        else:
            relative = f"scenarios/{count:08d}.pkl"
            mapping_value = relative
        tx.write_bytes(
            relative,
            data,
            component="scenario_pickle",
            hard_limit_bytes=scenario_hard_limit_bytes,
            billing_units=units,
            attributed_bytes={
                "scenario_artifact_base": min(len(pickle.dumps({}, protocol=pickle.HIGHEST_PROTOCOL)), len(data)),
                "scenario_payload_and_metadata": max(0, len(data) - len(pickle.dumps({}, protocol=pickle.HIGHEST_PROTOCOL))),
            },
        )
        metadata = scenario.get("metadata", {}) if isinstance(scenario, Mapping) else {}
        summary[scenario_id] = metadata
        mapping[scenario_id] = mapping_value
    summary_bytes = pickle.dumps(summary, protocol=pickle.HIGHEST_PROTOCOL)
    mapping_bytes = pickle.dumps(mapping, protocol=pickle.HIGHEST_PROTOCOL)
    tx.write_bytes(
        "dataset_summary.pkl",
        summary_bytes,
        component="summary_pickle",
        hard_limit_bytes=summary_hard_limit_bytes,
        billing_units={"artifact_count": 1, "summary_entry_count": count, **_logical_metrics(summary)},
        attributed_bytes={
            "summary_artifact_base": min(len(pickle.dumps({}, protocol=pickle.HIGHEST_PROTOCOL)), len(summary_bytes)),
            "summary_entries": max(0, len(summary_bytes) - len(pickle.dumps({}, protocol=pickle.HIGHEST_PROTOCOL))),
        },
    )
    tx.write_bytes(
        "dataset_mapping.pkl",
        mapping_bytes,
        component="mapping_pickle",
        hard_limit_bytes=mapping_hard_limit_bytes,
        billing_units={"artifact_count": 1, "mapping_entry_count": count, **_logical_metrics(mapping)},
        attributed_bytes={
            "mapping_artifact_base": min(len(pickle.dumps({}, protocol=pickle.HIGHEST_PROTOCOL)), len(mapping_bytes)),
            "mapping_entries": max(0, len(mapping_bytes) - len(pickle.dumps({}, protocol=pickle.HIGHEST_PROTOCOL))),
        },
    )


def _h5_file_image(targets: Sequence[tuple]) -> bytes:
    try:
        import h5py
    except ImportError as exc:
        raise RuntimeError("h5py is required only for the HDF5 adapter") from exc
    # The core driver keeps all extent growth in memory. flush() finalizes metadata;
    # get_file_image() returns the exact bytes checked before bounded disk writing.
    h5 = h5py.File("bounded-writer-core", "w", driver="core", backing_store=False)
    try:
        for item in targets:
            group_name, datasets = item[0], item[1]
            group = h5.create_group(group_name)
            for key, value in datasets.items():
                if isinstance(value, str):
                    import numpy as np

                    value = np.bytes_(value)
                group.create_dataset(key, data=value)
        h5.flush()
        image = bytes(h5.id.get_file_image())
    finally:
        h5.close()
    return image


def write_unitraj_recording(
    tx: RecordingTransaction,
    targets: Iterable[tuple],
    *,
    max_targets_per_shard: int,
    shard_hard_limit_bytes: int,
    index_hard_limit_bytes: int,
) -> None:
    if max_targets_per_shard <= 0:
        raise ValueError("max_targets_per_shard must be positive")
    shard = []
    index = {}
    seen_groups = set()
    shard_no = 0

    def flush() -> None:
        nonlocal shard_no, shard
        if not shard:
            return
        image = _h5_file_image(shard)
        if len(image) > shard_hard_limit_bytes:
            raise HardLimitStop("in-memory HDF5 image exceeds frozen shard hard limit")
        relative = f"h5/shard-{shard_no:06d}.h5"
        logical_payload = 0
        logical_strings = 0
        for group_name, datasets, file_info in shard:
            logical_strings += len(group_name.encode("utf-8"))
            for key, value in datasets.items():
                logical_strings += len(str(key).encode("utf-8"))
                logical_payload += int(getattr(value, "nbytes", 0))
            entry = dict(file_info)
            entry.update({
                "h5_path": str(tx.coordinator.published_root / tx.recording_id / relative),
                "group": group_name,
            })
            index[group_name] = entry
        empty_h5_bytes = len(_h5_file_image([]))
        tx.write_bytes(
            relative,
            image,
            component="hdf5_shard",
            hard_limit_bytes=shard_hard_limit_bytes,
            billing_units={
                "artifact_count": 1,
                "target_count": len(shard),
                "logical_payload_bytes": logical_payload,
                "logical_string_bytes": logical_strings,
            },
            attributed_bytes={
                "hdf5_container_base": min(empty_h5_bytes, len(image)),
                "hdf5_targets_and_metadata": max(0, len(image) - empty_h5_bytes),
            },
        )
        shard_no += 1
        shard = []

    for item in targets:
        if len(item) == 2:
            group_name, datasets = item
            file_info = {}
        elif len(item) == 3:
            group_name, datasets, file_info = item
        else:
            raise ValueError("target item must be (group_name, datasets[, file_info])")
        if not isinstance(group_name, str) or not group_name or "/" in group_name or group_name in seen_groups:
            raise ValueError(f"invalid or duplicate HDF5 group name: {group_name!r}")
        seen_groups.add(group_name)
        shard.append((group_name, datasets, file_info))
        if len(shard) == max_targets_per_shard:
            flush()
    flush()
    index_bytes = pickle.dumps(index, protocol=pickle.HIGHEST_PROTOCOL)
    tx.write_bytes(
        "file_list.pkl",
        index_bytes,
        component="recording_index",
        hard_limit_bytes=index_hard_limit_bytes,
        billing_units={
            "artifact_count": 1,
            "target_count": len(index),
            "logical_string_bytes": sum(len(k.encode("utf-8")) for k in index),
        },
        attributed_bytes={
            "index_artifact_base": min(len(pickle.dumps({}, protocol=pickle.HIGHEST_PROTOCOL)), len(index_bytes)),
            "index_entries": max(0, len(index_bytes) - len(pickle.dumps({}, protocol=pickle.HIGHEST_PROTOCOL))),
        },
    )

