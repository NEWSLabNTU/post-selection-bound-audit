#!/usr/bin/env python3
"""Versioned, production-bound target eligibility for protocol V1.2.

The training entry invokes the *installed UniTraj production implementation*
(`BaseDataset.trajectory_filter`) and MetaDrive's production summary builder.
The small reason audit below is diagnostic only; it never decides eligibility.
"""
from __future__ import annotations

import copy
import hashlib
import inspect
import json
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Mapping, MutableMapping, Sequence

import numpy as np

VERSION = "training-ego-eligibility-v1.0.1"
WINDOW_CONFIG = {
    "native_observation_interval_us": 50_000,
    "model_observation_interval_us": 100_000,
    "mapping_half_interval_us": 25_000,
    "training_past_frames_including_anchor": 21,
    "training_future_frames": 60,
    "training_total_frames": 81,
    "training_anchor_index": 20,
    "ego_eval_past_frames_including_anchor": 21,
    "ego_eval_future_frames": 30,
    "ego_eval_total_frames": 51,
    "ego_eval_anchor_index": 20,
}


@dataclass(frozen=True)
class ProductionBindings:
    unitraj_git_commit: str
    unitraj_base_dataset_sha256: str
    metadrive_git_commit: str
    metadrive_scenario_description_sha256: str


EXPECTED_BINDINGS = ProductionBindings(
    unitraj_git_commit="dea7c7447bb5ea68d907ef7e6f50cbcad80e7476",
    unitraj_base_dataset_sha256="dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907",
    metadrive_git_commit="fe54b03327b14bcfc17a9a04b60c8abbee4d7ab1",
    metadrive_scenario_description_sha256="f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf",
)


def canonical_json_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def code_version_sha256() -> str:
    """Hash the loaded module source, not a mutable package label."""
    return sha256_bytes(inspect.getsource(inspect.getmodule(code_version_sha256)).encode("utf-8"))


def cache_namespace(source_version: Mapping[str, Any], model_config: Mapping[str, Any]) -> Dict[str, Any]:
    relevant = {
        "past_len": int(model_config["past_len"]),
        "future_len": int(model_config["future_len"]),
        "trajectory_sample_interval": int(model_config["trajectory_sample_interval"]),
        "object_type": list(model_config["object_type"]),
        "only_train_on_ego": bool(model_config["only_train_on_ego"]),
        "remove_outliers": bool(model_config["remove_outliers"]),
    }
    payload = {
        "eligibility_module_version": VERSION,
        "eligibility_module_sha256": code_version_sha256(),
        "production_bindings": EXPECTED_BINDINGS.__dict__,
        "source_version": dict(source_version),
        "window_config": WINDOW_CONFIG,
        "model_eligibility_config": relevant,
    }
    return {"payload": payload, "sha256": sha256_bytes(canonical_json_bytes(payload))}


def anchor_cache_key(namespace_sha256: str, recording_id: str, actual_anchor_timestamp_us: int) -> str:
    return sha256_bytes(canonical_json_bytes([
        namespace_sha256,
        str(recording_id),
        int(actual_anchor_timestamp_us),
    ]))


def _production_symbols():
    from metadrive.scenario import ScenarioDescription as SD
    from unitraj.datasets.base_dataset import BaseDataset
    return SD, BaseDataset


def _assert_training_window(timestamps_us: Sequence[int]) -> None:
    if len(timestamps_us) != WINDOW_CONFIG["training_total_frames"]:
        raise ValueError(f"training window must contain 81 frames, got {len(timestamps_us)}")
    ts = np.asarray(timestamps_us, dtype=np.int64)
    if np.any(np.diff(ts) <= 0):
        raise ValueError("training timestamps are not strictly increasing")
    tol = WINDOW_CONFIG["mapping_half_interval_us"]
    target = WINDOW_CONFIG["model_observation_interval_us"]
    if np.any(2 * np.abs(np.diff(ts) - target) > 2 * tol):
        raise ValueError("training timestamp gap exceeds the registered half-interval tolerance")


def _minimal_filter_data(scenario: MutableMapping[str, Any]) -> Dict[str, Any]:
    SD, _ = _production_symbols()
    object_ids = list(scenario["tracks"].keys())
    object_summary = {
        object_id: SD.get_object_summary(scenario["tracks"][object_id], object_id)
        for object_id in object_ids
    }
    scenario.setdefault("metadata", {})["object_summary"] = object_summary
    trajs = []
    object_types = []
    for object_id in object_ids:
        track = scenario["tracks"][object_id]
        state = track["state"]
        pos = np.asarray(state["position"], dtype=np.float64)
        valid = np.asarray(state["valid"], dtype=np.float64).reshape(-1, 1)
        if len(pos) != WINDOW_CONFIG["training_total_frames"] or len(valid) != len(pos):
            raise ValueError(f"track {object_id!r} does not span the exact 81-frame window")
        trajs.append(np.concatenate([pos[:, :2], valid], axis=1))
        object_types.append(track["type"])
    return {
        "track_infos": {
            "object_id": object_ids,
            "object_type": object_types,
            "trajs": np.stack(trajs, axis=0),
        },
        "object_summary": object_summary,
        "current_time_index": WINDOW_CONFIG["training_anchor_index"],
    }


def training_target_eligibility(
    scenario: MutableMapping[str, Any],
    timestamps_us: Sequence[int],
    selected_object_types: Sequence[str] = ("VEHICLE",),
) -> Dict[str, Any]:
    """Return production-qualified training targets without reading map data.

    `scenario` is not reduced: callers may continue to use every non-target track
    as context in the production conversion path.
    """
    _assert_training_window(timestamps_us)
    _, BaseDataset = _production_symbols()
    work = copy.deepcopy(scenario)
    data = _minimal_filter_data(work)
    proxy = object.__new__(BaseDataset)
    filtered = BaseDataset.trajectory_filter(proxy, data)
    selected = []
    for track_id, record in filtered.items():
        if record["object_type"] in selected_object_types:
            selected.append(str(track_id))
    selected.sort(key=lambda x: x.encode("utf-8"))
    reasons = audit_training_exclusions(data, filtered, selected_object_types)
    return {
        "entry": "training",
        "module_version": VERSION,
        "target_track_ids": selected,
        "target_count": len(selected),
        "context_track_count": len(data["track_infos"]["object_id"]),
        "require_at_least_one_target": len(selected) > 0,
        "diagnostic_exclusions": reasons,
        "future_mask_behavior": "read_by_production_filter_but_not_an_active_exclusion_in_bound_source",
        "map_dependency": False,
    }


def audit_training_exclusions(
    data: Mapping[str, Any],
    production_filtered: Mapping[str, Any],
    selected_object_types: Sequence[str],
) -> List[Dict[str, Any]]:
    """Explain exclusions while keeping production output authoritative."""
    trajs = np.asarray(data["track_infos"]["trajs"])
    ids = list(data["track_infos"]["object_id"])
    summaries = data["object_summary"]
    current_idx = int(data["current_time_index"])
    rows: List[Dict[str, Any]] = []
    for idx, track_id in enumerate(ids):
        summary = summaries[track_id]
        typ = summary["type"]
        validity = trajs[idx, :, -1]
        all_reasons: List[str] = []
        if typ not in ("VEHICLE", "PEDESTRIAN", "CYCLIST"):
            all_reasons.append("trajectory_filter_type_not_supported")
        if summary["valid_length"] / summary["track_length"] < 0.5:
            all_reasons.append("trajectory_filter_valid_ratio_lt_0_5")
        if typ == "VEHICLE" and summary["moving_distance"] < 2.0:
            all_reasons.append("trajectory_filter_vehicle_moving_distance_lt_2m")
        if not (validity[current_idx] > 0):
            all_reasons.append("trajectory_filter_anchor_invalid")
        if str(track_id) in production_filtered and typ not in selected_object_types:
            all_reasons.append("model_object_type_not_selected")
        included = str(track_id) in production_filtered and typ in selected_object_types
        if included:
            continue
        rows.append({
            "track_id": str(track_id),
            "object_type": str(typ),
            "all_reasons": all_reasons or ["production_filter_excluded_unclassified"],
            "valid_length": int(summary["valid_length"]),
            "track_length": int(summary["track_length"]),
            "moving_distance_m": float(summary["moving_distance"]),
            "anchor_valid": bool(validity[current_idx] > 0),
            "future_valid_frames": int(np.sum(validity[current_idx + 1:] > 0)),
        })
    return rows


def ego_evaluation_eligibility(
    scenario: Mapping[str, Any],
    timestamps_us: Sequence[int],
) -> Dict[str, Any]:
    """Ego-only [-2,+3] supervision/scoring entry.

    No movement-distance or full-window valid-ratio criterion is consulted.
    The returned mask is the scoring authority for +0.1..+3.0 seconds.
    """
    if len(timestamps_us) != WINDOW_CONFIG["ego_eval_total_frames"]:
        raise ValueError(f"ego evaluation window must contain 51 frames, got {len(timestamps_us)}")
    ego_id = str(scenario["metadata"]["sdc_id"])
    track = scenario["tracks"][ego_id]
    valid = np.asarray(track["state"]["valid"]).astype(bool)
    if len(valid) != WINDOW_CONFIG["ego_eval_total_frames"]:
        raise ValueError("ego track does not span exactly [-2,+3] at 10 Hz")
    anchor_idx = WINDOW_CONFIG["ego_eval_anchor_index"]
    future_mask = valid[anchor_idx + 1:]
    reasons = []
    if track["type"] != "VEHICLE":
        reasons.append("ego_type_not_vehicle")
    if not valid[anchor_idx]:
        reasons.append("ego_anchor_invalid")
    if not np.any(future_mask):
        reasons.append("ego_no_valid_scoring_frame_in_plus_0_1_to_plus_3")
    return {
        "entry": "ego_evaluation",
        "module_version": VERSION,
        "ego_track_id": ego_id,
        "eligible": not reasons,
        "reasons": reasons,
        "history_valid_mask": valid[:anchor_idx + 1].astype(int).tolist(),
        "future_scoring_mask": future_mask.astype(int).tolist(),
        "movement_distance_filter_applied": False,
        "full_window_valid_ratio_filter_applied": False,
        "map_dependency": False,
    }

