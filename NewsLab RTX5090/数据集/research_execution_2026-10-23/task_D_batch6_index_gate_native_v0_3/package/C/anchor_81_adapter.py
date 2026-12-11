#!/usr/bin/env python3
"""Thin production binding around the accepted 81-frame and V3 velocity code."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable, Mapping


REQUIRED_FIELDS = {
    "recording_id", "actual_anchor_timestamp_us", "actual_anchor_token",
    "start_token", "start_timestamp_us", "end_timestamp_us", "member_path", "map_version",
    "expected_timestamps_sha256", "expected_tokens_sha256",
}


def _digest(value: object) -> str:
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def load_anchor_rows(path: Path, expected_sha256: str) -> list[dict[str, Any]]:
    data = Path(path).read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != expected_sha256:
        raise ValueError(f"list SHA-256 mismatch: {actual}")
    parsed = json.loads(data)
    if isinstance(parsed, list):
        rows = parsed
    elif isinstance(parsed, dict):
        keys = [k for k in ("rows", "anchors", "entries", "candidates") if k in parsed]
        if len(keys) != 1:
            raise ValueError("list object must expose exactly one rows/anchors/entries/candidates array")
        rows = parsed[keys[0]]
    else:
        raise ValueError("anchor list must be a JSON array or object")
    result: list[dict[str, Any]] = []
    seen: set[tuple[str, int]] = set()
    for index, raw in enumerate(rows):
        if not isinstance(raw, dict):
            raise ValueError(f"row {index} is not an object")
        missing = REQUIRED_FIELDS - set(raw)
        if missing:
            raise ValueError(f"row {index} missing fields: {sorted(missing)}")
        row = dict(raw)
        identity = (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]))
        if identity in seen:
            raise ValueError(f"duplicate registered identity: {identity}")
        seen.add(identity)
        result.append(row)
    if not result:
        raise ValueError("empty anchor list")
    return result


def build_converted_anchor(row: Mapping[str, Any], dbroot: Path, map_root: Path):
    """Build exactly 81 frames, apply V3 velocity, then update ScenarioNet summaries.

    There is intentionally no target/agent filter in this function.
    """
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
    from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
    from metadrive.scenario import ScenarioDescription as SD
    from anchor_backward_velocity_adapter import convert_nuplan_scenario

    dbroot = dbroot.resolve()
    database = (dbroot / str(row["member_path"])).resolve()
    if dbroot not in database.parents or not database.is_file():
        raise ValueError(f"DB member escapes root or is missing: {database}")
    duration = (int(row["end_timestamp_us"]) - int(row["start_timestamp_us"]) + 1) / 1e6
    info = ScenarioExtractionInfo(
        scenario_name="registered_anchor_81", scenario_duration=duration,
        extraction_offset=0.0, subsample_ratio=0.5,
    )
    scenario = NuPlanScenario(
        str(dbroot), str(database), str(row["start_token"]), int(row["start_timestamp_us"]),
        "registered_anchor_81", str(map_root.resolve()), "nuplan-maps-v1.0", str(row["map_version"]),
        info, get_pacifica_parameters(),
    )
    count = scenario.get_number_of_iterations()
    timestamps = [int(scenario.get_time_point(i).time_us) for i in range(count)]
    tokens = list(scenario._lidarpc_tokens)
    if count != 81:
        raise ValueError(f"expected 81 iterations, got {count}")
    if _digest(timestamps) != row["expected_timestamps_sha256"]:
        raise ValueError("timestamp sequence differs from registered list")
    if _digest(tokens) != row["expected_tokens_sha256"]:
        raise ValueError("token sequence differs from registered list")
    if timestamps[20] != int(row["actual_anchor_timestamp_us"]):
        raise ValueError("frame 20 is not the registered actual anchor timestamp")
    if tokens[20].lower() != str(row["actual_anchor_token"]).lower():
        raise ValueError("frame 20 is not the registered actual anchor token")
    if any(2 * abs((b - a) - 100_000) > 100_000 for a, b in zip(timestamps, timestamps[1:])):
        raise ValueError("81-frame output gap exceeds accepted native tolerance")
    converted = convert_nuplan_scenario(scenario, "v1.1")
    if int(converted["length"]) != 81:
        raise ValueError("converted scenario length is not 81")
    SD.update_summaries(converted)
    materialized = converted.to_dict()
    SD.sanity_check(materialized, check_self_type=True)
    export_name = SD.get_export_file_name("nuplan", "v1.1", converted[SD.ID])
    return export_name, materialized
