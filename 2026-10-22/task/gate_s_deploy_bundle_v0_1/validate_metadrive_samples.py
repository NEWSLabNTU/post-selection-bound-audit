import json
import math
from pathlib import Path

import numpy as np
from metadrive.scenario import ScenarioDescription as SD
from metadrive.scenario.utils import read_dataset_summary, read_scenario_data

PROJECT = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
WRITER = PROJECT / "data/cache/gate_s_pilot_v0_1"
RUNTIME = PROJECT / "runtime/gate_s_pilot"

rows = []
for root in sorted((WRITER / "published").iterdir(), key=lambda p: p.name):
    summary, scenario_ids, mapping = read_dataset_summary(root, check_file_existence=True)
    scenario_id = sorted(scenario_ids)[0]
    relative_dir = mapping[scenario_id]
    scenario_path = root / relative_dir / scenario_id
    scenario = read_scenario_data(scenario_path, centralize=True)
    SD.sanity_check(scenario, check_self_type=False, valid_check=True)
    timestep = np.asarray(scenario[SD.METADATA][SD.TIMESTEP], dtype=float)
    dt = np.diff(timestep)
    tracks = scenario[SD.TRACKS]
    valid_shapes = []
    for track in tracks.values():
        valid = np.asarray(track[SD.STATE]["valid"])
        valid_shapes.append(list(valid.shape))
    rows.append({
        "recording_id": root.name,
        "summary_count": len(summary),
        "mapping_count": len(mapping),
        "sample_scenario_id": scenario_id,
        "sample_relative_dir": relative_dir,
        "sample_path_resolves_inside_recording": scenario_path.resolve().is_relative_to(root.resolve()),
        "sample_loader_type": type(scenario).__name__,
        "sanity_check_valid_true": True,
        "scenario_length": int(scenario[SD.LENGTH]),
        "timestep_count": int(timestep.size),
        "timestep_min": float(timestep.min()),
        "timestep_max": float(timestep.max()),
        "dt_min": float(dt.min()) if dt.size else None,
        "dt_median": float(np.median(dt)) if dt.size else None,
        "dt_max": float(dt.max()) if dt.size else None,
        "tracks": len(tracks),
        "all_track_valid_shapes_match_length": all(shape == [int(scenario[SD.LENGTH])] for shape in valid_shapes),
        "dataset": scenario[SD.METADATA].get(SD.DATASET),
        "coordinate": scenario[SD.METADATA].get(SD.COORDINATE),
        "metadrive_processed": bool(scenario[SD.METADATA].get(SD.METADRIVE_PROCESSED)),
    })

checks = {
    "recordings_15": len(rows) == 15,
    "all_summary_mapping_equal": all(x["summary_count"] == x["mapping_count"] for x in rows),
    "all_paths_inside_recording": all(x["sample_path_resolves_inside_recording"] for x in rows),
    "all_metadrive_loader_types": all(x["sample_loader_type"] == "ScenarioDescription" for x in rows),
    "all_sanity_valid_true_pass": all(x["sanity_check_valid_true"] for x in rows),
    "all_timestep_shapes_match": all(x["scenario_length"] == x["timestep_count"] for x in rows),
    "all_valid_shapes_match": all(x["all_track_valid_shapes_match_length"] for x in rows),
    "all_dt_positive": all(x["dt_min"] is None or x["dt_min"] > 0 for x in rows),
}
report = {
    "schema": "gate-s-metadrive-sample-validation-v0.1",
    "status": "PASS" if all(checks.values()) else "FAIL",
    "scope": "one deterministic scenario per each of 15 recordings; not exhaustive scientific validation",
    "checks": checks,
    "samples": rows,
}
target = RUNTIME / "METADRIVE_SAMPLE_VALIDATION_V0_1.json"
target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(json.dumps(report, sort_keys=True))
