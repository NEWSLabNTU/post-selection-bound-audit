"""Prepare and validate the first non-executable D0 full-batch ledger plan.

Only frozen CSV/stat/map-report/ledger and saved engineering estimate metadata
are read.  No DB, map content, array, policy, server or GPU is touched.  The
first batch is fixed at eight small D0 parents (two per city); every other
non-accepted ledger parent is explicitly deferred.  The legacy first D0 and
calib04 have distinct decision-bound reasons.
"""
from __future__ import annotations

import csv
import hashlib
import importlib
import json
import math
import os
import statistics
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
HANDOFF = next(parent for parent in HERE.parents if (parent / "tools").is_dir())
TOOLS = HANDOFF / "tools"
PLAN_DIR = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
            "local_engineering_batch3" / "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1")
for path in (str(TOOLS), str(PLAN_DIR)):
    if path not in sys.path:
        sys.path.insert(0, path)

import formal_extraction_ledger_v2 as ledger_tool
import formal_full_batch_ledger_plan_v3 as plan_tool
import formal_rchar_formula_v4 as formula


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
FIRST_D0 = "2021.05.14.00.01.18_veh-30"
CALIB04 = "2021.09.13.13.20.43_veh-45"
FIRST_BATCH = sorted([
    "2021.05.14.16.27.17_veh-35",
    "2021.05.17.16.59.41_veh-30",
    "2021.08.18.18.46.28_veh-40",
    "2021.08.18.19.08.11_veh-40",
    "2021.08.23.14.02.02_veh-42",
    "2021.09.13.21.07.09_veh-45",
    "2021.09.24.06.28.45_veh-51",
    "2021.09.28.08.23.59_veh-50",
])
EXPECTED_CITY_COUNTS = {"boston": 2, "las_vegas": 2, "pittsburgh": 2, "singapore": 2}
READ_MULTIPLIER_SOURCE_COUNT = 6
ACTIVE_SECONDS_FORMULA = "max(20, ceil(10 + 0.25 * valid_anchors_provisional))"
FIXED_PER_PARENT_OVERHEAD_SECONDS = 90
PEAK_RSS_PLANNING_KIB = 1_400_000


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def read_pin(pin, what):
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"}, what + " pin differs")
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(), what + " path differs")
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == pin["sha256"], what + " SHA differs")
    return raw


def write_new(path, value):
    path = Path(path)
    require(path.is_absolute() and path.parent.is_dir() and not os.path.lexists(path),
            "output must be a new absolute path")
    with open(path, "xb") as handle:
        handle.write(canonical(value))
    return {"path": str(path), "sha256": sha256(path)}


def model_prediction(model, records, shard_bytes):
    features = model["features"]
    coefficients = model["coefficients"]
    values = {"const": 1.0, "records": float(records), "shard_bytes": float(shard_bytes)}
    require(len(features) == len(coefficients)
            and all(name in values for name in features), "rchar model fields differ")
    return sum(float(coef) * values[name] for coef, name in zip(coefficients, features))


def prepare(sources_path, ledger_path, ledger_sha, output_dir, created_at):
    output_dir = Path(output_dir).resolve()
    require(output_dir.is_dir(), "output directory must already exist")
    sources = json.loads(Path(sources_path).read_bytes())
    parents_raw = read_pin(sources["parents_csv"], "parents.csv")
    stat = json.loads(read_pin(sources["stat_report"], "stat report"))
    maps = {city: json.loads(read_pin(pin, "map report " + city))["map"]
            for city, pin in sources["map_reports"].items()}
    parent_rows = list(csv.DictReader(parents_raw.decode("utf-8").splitlines()))
    frozen = {row["recording_id"]: row for row in parent_rows}
    stats = {row["parent_log"]: row for row in stat["parents"]}

    ledger = ledger_tool.validate_ledger_chain(str(Path(ledger_path).resolve()), ledger_sha)
    require(ledger["role"] == "D0", "authoritative ledger is not D0")
    states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
    require(all(states.get(parent) == "NOT_STARTED" for parent in FIRST_BATCH),
            "a first-batch parent is not NOT_STARTED")
    require(states.get(FIRST_D0) == states.get(CALIB04) == "NOT_STARTED",
            "legacy first D0 or calib04 state differs")

    estimates_root = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                      "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031" / "calib07")
    read_points_path = estimates_root / "V0_RESOURCE_ESTIMATE_POINTS_V1.csv"
    rchar_models_path = estimates_root / "RCHAR_SEVEN_POINT_REESTIMATE_V1.json"
    read_points = list(csv.DictReader(read_points_path.read_text(encoding="utf-8").splitlines()))
    require(len(read_points) == READ_MULTIPLIER_SOURCE_COUNT,
            "physical-read source point count differs")
    read_multipliers = [int(row["read_bytes"]) /
                        (int(row["shard_bytes"]) + int(row["map_bytes"]))
                        for row in read_points]
    read_multiplier = statistics.median(read_multipliers)
    models_doc = json.loads(rchar_models_path.read_bytes())
    models = models_doc["seven_point_models"]
    require(models_doc["model_selected"] is False and len(models) == 3,
            "seven-point rchar models differ")

    details = []
    for parent in FIRST_BATCH:
        frozen_row = frozen[parent]
        stat_row = stats[parent]
        require(frozen_row["role"] == stat_row["role"] == "D0"
                and frozen_row["city"] == stat_row["city"],
                "frozen/stat identity differs: " + parent)
        city = frozen_row["city"]
        shard_bytes = int(stat_row["total_size_bytes"])
        map_bytes = int(maps[city]["size_bytes"])
        grid_points = int(frozen_row["grid_points"])
        records_proxy = int(frozen_row["valid_anchors_provisional"])
        margin = max(8, (5 * grid_points + 99) // 100)
        max_records = grid_points + margin
        rchar_predictions = {name: max(1, math.ceil(model_prediction(model, records_proxy, shard_bytes)))
                             for name, model in models.items()}
        active_seconds = max(20, math.ceil(10 + 0.25 * records_proxy))
        details.append({
            "parent_log": parent,
            "city": city,
            "grid_points": grid_points,
            "records_proxy": records_proxy,
            "records_proxy_kind": "frozen_valid_anchors_provisional_D0_planning_only",
            "shard_bytes": shard_bytes,
            "map_bytes": map_bytes,
            "max_records": max_records,
            "physical_read_central_bytes": math.ceil(read_multiplier * (shard_bytes + map_bytes)),
            "physical_read_hard_limit_bytes": formula.physical_read_limit_bytes(shard_bytes, map_bytes),
            "rchar_model_predictions_bytes": rchar_predictions,
            "rchar_planning_bytes": max(rchar_predictions.values()),
            "rchar_hard_limit_bytes": formula.rchar_limit_bytes(shard_bytes, map_bytes, max_records),
            "output_planning_bytes": 16384 + 171208 * records_proxy,
            "output_max_records_projection_bytes": 16384 + 171208 * max_records,
            "active_extraction_planning_seconds": active_seconds,
            "fixed_gate_and_cooldown_planning_seconds": FIXED_PER_PARENT_OVERHEAD_SECONDS,
        })
    city_counts = {city: sum(row["city"] == city for row in details) for city in EXPECTED_CITY_COUNTS}
    require(city_counts == EXPECTED_CITY_COUNTS, "first-batch four-city coverage differs")

    remaining = sorted(parent for parent, state in states.items() if state != "ENGINEERING_ACCEPTED")
    deferred = []
    for parent in remaining:
        if parent in FIRST_BATCH:
            continue
        if parent == FIRST_D0:
            reason = plan_tool.DEFER_REASON
            decision = "user requires legacy first-D0 receipt import before scheduling"
        elif parent == CALIB04:
            reason = "calib04_locked_pending_review_and_upload_of_new_rchar_tool_set"
            decision = "user decision 2026-11-01: calib04 remains locked until reviewed tools are uploaded"
        else:
            reason = "future_batch_not_in_first_reviewed_full_batch"
            decision = "local first-batch planning boundary; future batch needs its own approval"
        deferred.append({"parent_log": parent, "state": states[parent],
                         "reason": reason, "decision_reference": decision})

    totals = {
        "estimated_physical_read_bytes": sum(row["physical_read_central_bytes"] for row in details),
        "estimated_rchar_bytes": sum(row["rchar_planning_bytes"] for row in details),
        "estimated_output_bytes": sum(row["output_planning_bytes"] for row in details),
        "estimated_peak_rss_kib": PEAK_RSS_PLANNING_KIB,
        "estimated_wall_seconds": sum(row["active_extraction_planning_seconds"]
                                      + row["fixed_gate_and_cooldown_planning_seconds"]
                                      for row in details),
    }
    estimate_basis = (
        "local planning only: physical read uses median of six saved read/(shard+map) ratios; "
        "rchar uses the maximum of three unselected seven-point models at D0 valid-anchor proxy; "
        "wall adds 90 s gate/cooldown plus max(20,ceil(10+0.25*proxy)) per parent; "
        "all are uncertain, hard limits remain fail-closed"
    )
    spec = {
        "schema": "skillformer_full_batch_ledger_plan_spec_v1",
        "contract_id": CONTRACT,
        "role": "D0",
        "ledger_tool": {"path": str(Path(ledger_tool.__file__).resolve()),
                        "sha256": sha256(ledger_tool.__file__)},
        "authoritative_ledger": {"path": str(Path(ledger_path).resolve()), "sha256": ledger_sha},
        "batches": [{"batch_id": "full_d0_batch01_proposed", "parents": FIRST_BATCH,
                     **totals, "estimate_basis": estimate_basis}],
        "deferred": deferred,
        "invariants": plan_tool.INVARIANTS,
        "created_at_utc": created_at,
    }
    spec_pin = write_new(output_dir / "FIRST_FULL_D0_BATCH_LEDGER_PLAN_SPEC_V1.json", spec)
    validation_path = output_dir / "FIRST_FULL_D0_BATCH_LEDGER_PLAN_VALIDATION_V1.json"
    result = plan_tool.run("plan", spec_pin["path"], spec_pin["sha256"], str(validation_path))
    report = {
        "schema": "skillformer_first_full_d0_batch_estimate_v1",
        "status": "LOCAL_REVIEW_CANDIDATE_NOT_EXECUTABLE",
        "formula": formula.descriptor(),
        "first_batch_parent_count": len(FIRST_BATCH),
        "city_counts": city_counts,
        "parents": details,
        "totals": totals,
        "worst_case_gate_plus_parent_seconds": len(FIRST_BATCH) * (1800 + 1080),
        "read_multiplier": {
            "central_median": read_multiplier,
            "observed_min": min(read_multipliers),
            "observed_max": max(read_multipliers),
            "source_points": len(read_multipliers),
            "source_path": str(read_points_path),
            "source_sha256": sha256(read_points_path),
        },
        "rchar_models": {
            "model_selected": False,
            "planning_rule": "per-parent maximum of three seven-point model predictions",
            "source_path": str(rchar_models_path),
            "source_sha256": sha256(rchar_models_path),
        },
        "limitations": [
            "physical read is cache- and concurrent-workload dependent; the six-point range is not a confidence interval",
            "no rchar prediction model was selected; taking their maximum is a planning convention, not a guarantee",
            "wall time is a planning rule plus fixed overhead, not a measured batch duration",
            "each parent still stops on unchanged physical-read, I/O, memory, output, rchar or time gates",
            "this is not a runtime bundle; a fresh clock, reviewed upload and per-batch user approval remain required",
        ],
        "legacy_first_d0": {"parent_log": FIRST_D0, "status": "DEFERRED_PENDING_IMPORT"},
        "calib04": {"parent_log": CALIB04, "status": "DEFERRED_LOCKED"},
        "plan_spec": spec_pin,
        "plan_validation": {"path": str(validation_path), "sha256": sha256(validation_path)},
        "plan_validation_status": result["status"],
        "server_connected": False,
        "db_or_map_content_read": False,
        "numeric_arrays_opened": False,
        "created_at_utc": created_at,
    }
    report_pin = write_new(output_dir / "FIRST_FULL_D0_BATCH_ESTIMATE_V1.json", report)
    return {"plan": spec_pin,
            "validation": {"path": str(validation_path), "sha256": sha256(validation_path)},
            "estimate": report_pin, "parents": len(FIRST_BATCH), **totals}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 5,
                "usage: prepare_first_full_batch_plan_v1.py SOURCES LEDGER LEDGER_SHA OUTPUT_DIR CREATED_AT")
        result = prepare(argv[0], argv[1], argv[2], argv[3], argv[4])
    except (Refused, plan_tool.Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
