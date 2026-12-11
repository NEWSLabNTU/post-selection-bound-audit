import csv
import gzip
import json
import os
import pickle
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

PROJECT = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
CODE = PROJECT / "code/gate_s_pilot_v0_1"
WRITER = PROJECT / "data/cache/gate_s_pilot_v0_1"
RUNTIME = PROJECT / "runtime/gate_s_pilot"


def tree_usage(root: Path):
    logical = allocated = files = dirs = 0
    for base, dirnames, filenames in os.walk(root):
        dirs += len(dirnames)
        for name in filenames:
            st = os.lstat(Path(base) / name)
            if not os.path.isfile(Path(base) / name) or os.path.islink(Path(base) / name):
                raise RuntimeError(f"unexpected non-regular file: {Path(base) / name}")
            files += 1
            logical += st.st_size
            allocated += st.st_blocks * 512
    return {"files": files, "directories": dirs, "logical_bytes": logical, "allocated_file_bytes": allocated}


pilot_rows = list(csv.DictReader((CODE / "cache_conversion_pilot_manifest.csv").open(encoding="utf-8-sig", newline="")))
expected_ids = [row["recording_id"] for row in pilot_rows]
allow_rows = list(csv.DictReader(gzip.open(CODE / "pilot_allowlist_134.csv.gz", "rt", encoding="utf-8", newline="")))
allow = defaultdict(list)
for row in allow_rows:
    allow[row["recording_id"]].append(row)

events = []
for line in (RUNTIME / "pilot.stdout.log").read_text(encoding="utf-8").splitlines():
    try:
        row = json.loads(line)
    except json.JSONDecodeError:
        continue
    if row.get("event") in {"recording_start", "recording_complete"}:
        events.append(row)
starts = [x for x in events if x["event"] == "recording_start"]
completes = [x for x in events if x["event"] == "recording_complete"]

state = json.loads((WRITER / "budget_state.json").read_text(encoding="utf-8"))
published = WRITER / "published"
published_ids = sorted(x.name for x in published.iterdir() if x.is_dir() and not x.is_symlink())

recordings = []
for ordinal, recording_id in enumerate(expected_ids, 1):
    root = published / recording_id
    manifest = json.loads((root / "recording_manifest.json").read_text(encoding="utf-8"))
    summary = pickle.load((root / "dataset_summary.pkl").open("rb"))
    mapping = pickle.load((root / "dataset_mapping.pkl").open("rb"))
    scenario_files = sorted((root / "scenarios").glob("*.pkl"))
    if not isinstance(summary, dict) or not isinstance(mapping, dict):
        raise RuntimeError(f"summary/mapping type mismatch for {recording_id}")
    if len(summary) != len(mapping) or len(summary) != len(scenario_files):
        raise RuntimeError(f"summary/mapping/scenario count mismatch for {recording_id}")
    sample = pickle.load(scenario_files[0].open("rb")) if scenario_files else None
    artifacts = manifest.get("artifacts", [])
    missing = []
    size_mismatch = []
    for artifact in artifacts:
        path = root / artifact["relative_path"]
        if not path.is_file() or path.is_symlink():
            missing.append(artifact["relative_path"])
        elif path.stat().st_size != int(artifact["actual_file_bytes"]):
            size_mismatch.append(artifact["relative_path"])
    done = completes[ordinal - 1]
    shards = allow[recording_id]
    recordings.append({
        "ordinal": ordinal,
        "recording_id": recording_id,
        "scenario_count": len(summary),
        "mapping_count": len(mapping),
        "scenario_file_count": len(scenario_files),
        "sample_type": type(sample).__name__,
        "manifest_artifact_count": len(artifacts),
        "manifest_missing_count": len(missing),
        "manifest_size_mismatch_count": len(size_mismatch),
        "input_shards": len(shards),
        "input_bytes": sum(int(x["uncompressed_db_bytes"]) for x in shards),
        "logged_input_bytes": int(done["input_bytes"]),
        "logged_output_bytes": int(done["output_bytes"]),
        "elapsed_seconds": float(done["elapsed_seconds"]),
    })

started_line = next(line for line in (RUNTIME / "start_snapshot.log").read_text(encoding="utf-8").splitlines() if line.startswith("started_utc="))
started = datetime.strptime(started_line.split("=", 1)[1], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()
finished = (RUNTIME / "pilot.stdout.log").stat().st_mtime

checks = {
    "expected_recordings_15": len(expected_ids) == 15,
    "allowlist_rows_134": len(allow_rows) == 134,
    "allowlist_recordings_exact": set(allow) == set(expected_ids),
    "starts_exact_order": [x["recording_id"] for x in starts] == expected_ids,
    "completes_exact_order": [x["recording_id"] for x in completes] == expected_ids,
    "published_exact": published_ids == sorted(expected_ids),
    "state_published_exact": sorted(state.get("published", {})) == sorted(expected_ids),
    "reservations_empty": state.get("reservations") == {},
    "staging_empty": not any((WRITER / ".staging").iterdir()),
    "all_manifest_metadata_valid": all(x["manifest_missing_count"] == 0 and x["manifest_size_mismatch_count"] == 0 for x in recordings),
    "all_counts_match": all(x["scenario_count"] == x["mapping_count"] == x["scenario_file_count"] for x in recordings),
    "all_inputs_match_log": all(x["input_bytes"] == x["logged_input_bytes"] for x in recordings),
}

report = {
    "schema": "gate-s-pilot-final-validation-v0.1",
    "status": "PASS" if all(checks.values()) else "FAIL",
    "checks": checks,
    "totals": {
        "recordings": len(recordings),
        "input_shards": len(allow_rows),
        "input_bytes": sum(x["input_bytes"] for x in recordings),
        "scenarios": sum(x["scenario_count"] for x in recordings),
        "logged_output_bytes": sum(x["logged_output_bytes"] for x in recordings),
        "recording_elapsed_seconds": sum(x["elapsed_seconds"] for x in recordings),
        "wall_seconds_approx_from_start_to_final_log_mtime": round(finished - started, 3),
        "writer_tree": tree_usage(WRITER),
        "runtime_tree": tree_usage(RUNTIME),
    },
    "recordings": recordings,
}
target = RUNTIME / "FINAL_VALIDATION_REPORT_V0_1.json"
target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(json.dumps(report, sort_keys=True))
