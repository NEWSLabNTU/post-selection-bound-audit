"""Build local-only V0B01 review artifacts from already generated controls.

This helper performs no network access and grants no execution authority.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
ENGINEERING = HERE.parent
BATCH_ROOT = ENGINEERING / "SCALEOUT_BATCHES_20261031" / "v0b01"
BUNDLE = BATCH_ROOT / "bundle"
REQUEST_SPEC = HERE / "V0B01_BATCH_REQUEST_SPEC_V1.json"
LEDGER = (ENGINEERING / "SCALEOUT_BATCHES_20261031" / "ledgers" / "V0"
          / "ledger_revision_000006.json")
PARENTS_CSV = ENGINEERING.parent / "roles" / "role_allocation_run03" / "parents.csv"
BATCH_SOURCES = ENGINEERING / "SCALEOUT_BATCHES_20261031" / "batch_sources_v3.json"
CLOCK = (ENGINEERING / "CLOCK_GENERIC_V1" / "scaleout_clock_remeasure_t8c1102b"
         / "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json")
RATIO = 1.35558785353449


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical(value: object) -> bytes:
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def pretty(value: object) -> bytes:
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def write_new(path: Path, raw: bytes) -> None:
    with path.open("xb") as handle:
        handle.write(raw)


def main() -> int:
    request = json.loads(REQUEST_SPEC.read_bytes())
    plan_path = BUNDLE / "plan.json"
    plan = json.loads(plan_path.read_bytes())
    ledger = json.loads(LEDGER.read_bytes())
    parents = request["parents"]
    assert request["batch_id"] == "v0b01"
    assert request["role"] == plan["role"] == ledger["role"] == "V0"
    assert parents == sorted(parents) == [j["parent_log"] for j in plan["jobs"]]
    assert len(parents) == len(set(parents)) == 40
    ledger_state = {row["parent_log"]: row["state"] for row in ledger["entries"]}
    assert all(ledger_state[p] == "NOT_STARTED" for p in parents)

    canonical_spec = {
        "schema": "skillformer_scaleout_batch_spec_v1",
        "batch_id": "v0b01",
        "role": "V0",
        "parents": parents,
        "clock_offset_measurement": {
            "path": str(CLOCK), "sha256": digest(CLOCK)},
        "true_start_deadline_utc": request["true_start_deadline_utc"],
        "true_next_mainline_action_utc": request["true_next_mainline_action_utc"],
        "mainline_time_clock_basis": request["mainline_time_clock_basis"],
        "server_clock_offset_seconds": plan["server_clock_offset_seconds"],
        "policy_expires_at": request["policy_expires_at"],
        "role_ledger": {"path": str(LEDGER), "sha256": digest(LEDGER)},
        "created_at_utc": plan["created_at_utc"],
    }
    canonical_path = HERE / "V0B01_CANONICAL_BATCH_SPEC_V1.json"
    write_new(canonical_path, canonical(canonical_spec))

    upload_list = BUNDLE / "upload_list.json"
    upload_script = BATCH_ROOT / "control_upload.sh"
    upload_manifest = BATCH_ROOT / "control_upload_manifest.json"
    validation_spec = {
        "schema": "skillformer_scaleout_bundle_validation_spec_v2",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "batch_sources": {"path": str(BATCH_SOURCES), "sha256": digest(BATCH_SOURCES)},
        "batch_spec": {"path": str(canonical_path), "sha256": digest(canonical_path)},
        "plan": {"path": str(plan_path), "sha256": digest(plan_path)},
        "bundle_root": str(BUNDLE),
        "upload_list": {"path": str(upload_list), "sha256": digest(upload_list)},
        "control_upload_script": {
            "path": str(upload_script), "sha256": digest(upload_script)},
        "control_upload_manifest": {
            "path": str(upload_manifest), "sha256": digest(upload_manifest)},
        "record_root": str(BATCH_ROOT / "BATCH_EXTRACT_ATTEMPT1"),
        "max_local_evidence_path_length": 240,
        "created_at_utc": plan["created_at_utc"],
    }
    validation_spec_path = HERE / "V0B01_BUNDLE_VALIDATION_SPEC_V1.json"
    write_new(validation_spec_path, canonical(validation_spec))

    with PARENTS_CSV.open("r", encoding="utf-8", newline="") as handle:
        parent_rows = {row["recording_id"]: row for row in csv.DictReader(handle)}
    city_alias = {
        "boston": "boston", "pittsburgh": "pittsburgh",
        "singapore": "singapore", "las_vegas": "las_vegas",
    }
    city_totals: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    totals: dict[str, int] = defaultdict(int)
    for parent in parents:
        row = parent_rows[parent]
        assert row["role"] == "V0"
        city = city_alias[row["city"]]
        worker = json.loads((BUNDLE / parent / "worker_request.json").read_bytes())
        limits = worker["expected_limits"]
        values = {
            "parent_count": 1,
            "grid_points": int(row["grid_points"]),
            "valid_anchors_provisional": int(row["valid_anchors_provisional"]),
            "db_shards": int(row["db_shards"]),
            "shard_bytes": int(limits["shard_bytes"]),
            "shard_plus_map_bytes": int(limits["shard_bytes"]) + int(limits["map_bytes"]),
            "read_bytes_limit": int(limits["read_bytes_limit"]),
            "rchar_limit": int(limits["rchar_limit"]),
            "output_cap_bytes": int(limits["output_cap_bytes"]),
            "active_extraction_planning_seconds": max(
                20, math.ceil(10 + 0.25 * int(row["valid_anchors_provisional"]))),
        }
        for key, value in values.items():
            city_totals[city][key] += value
            totals[key] += value

    count = len(parents)
    totals["estimated_physical_read_bytes"] = round(
        totals["shard_plus_map_bytes"] * RATIO)
    totals["physical_read_estimate_ratio"] = RATIO
    totals["no_extra_gate_wait_seconds"] = (
        totals["active_extraction_planning_seconds"] + count * 30 + count * 60)
    totals["timeout_plus_cooldown_upper_seconds"] = count * (1080 + 60)
    totals["full_gate_wait_timeout_cooldown_upper_seconds"] = count * (1800 + 1080 + 60)
    metrics = {
        "schema": "skillformer_local_batch_planning_metrics_v1",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "batch_id": "v0b01", "role": "V0",
        "ledger_revision": ledger["revision"], "ledger_sha256": digest(LEDGER),
        "parent_selection": {
            "state": "NOT_STARTED", "sort": "lexicographic_ascending",
            "requested_count": 40, "selected_count": count,
            "excluded_parent": None,
            "control_upload_limit_bytes": 1048576,
            "control_upload_script_bytes": upload_script.stat().st_size,
            "all_requested_parents_fit": upload_script.stat().st_size <= 1048576,
        },
        "city_totals": [dict(city=city, **city_totals[city])
                        for city in sorted(city_totals)],
        "totals": dict(totals),
        "active_time_formula": "max(20, ceil(10 + 0.25 * valid_anchors_provisional))",
        "no_extra_gate_wait_formula": "sum(active_seconds) + 40 * 30 + 40 * 60",
        "limitations": [
            "grid_points and valid_anchors_provisional are frozen planning fields, not extractor-grid results",
            "the physical-read estimate uses a historical six-point D0/V0 median and is not a threshold or guarantee",
            "the cutoff can leave parents NOT_STARTED, so neither 40 completions nor any smaller completion count is guaranteed",
            "shared-load and cache-state effects are not represented by the estimate",
        ],
        "server_connected": False, "execution_authorized": False,
        "scientific_conclusion": False,
    }
    write_new(HERE / "V0B01_PLANNING_METRICS_V1.json", pretty(metrics))
    print(json.dumps({
        "status": "LOCAL_ARTIFACTS_WRITTEN_NOT_AUTHORIZED",
        "parents": count, "cities": {k: v["parent_count"] for k, v in city_totals.items()},
        "script_bytes": upload_script.stat().st_size,
        "canonical_sha256": digest(canonical_path),
        "validation_spec_sha256": digest(validation_spec_path),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
