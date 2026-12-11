"""Local-only planning estimate for calib07.

Reads six already accepted engineering receipts, the saved six-point rchar model
report, and calib07's locally generated control JSON.  It never connects to a
server and never opens DB, map, exclusion, or numeric-array content.  The output
is a risk-planning record, not a scientific result or a change to any hard limit.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SCALE = HERE.parent
SIX_POINT = SCALE / "calib06/RCHAR_SIX_POINT_REESTIMATE_V1.json"
SIX_POINT_SHA256 = "cb89fc876c3d54297345189d5e16e143a18cbe49d8a7590784bdc5c27e597984"
WORKER = HERE / "bundle/2021.06.12.11.48.53_veh-35/worker_request.json"
WORKER_SHA256 = "1218acc2b23a0ebc1382c5641ba3aa4289beb7e84444fe6dc1b35f0dcdef769d"
TARGET_PARENT = "2021.06.12.11.48.53_veh-35"
TARGET_RECORDS_PROXY = 1013
GIB = 1 << 30


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def wall_seconds(text: str) -> float:
    fields = text.split(":")
    require(len(fields) == 2, "unexpected GNU wall-clock text")
    return 60.0 * float(fields[0]) + float(fields[1])


def linear_fit_one_x(xs: list[float], ys: list[float]) -> tuple[float, float]:
    require(len(xs) == len(ys) and len(xs) >= 2, "linear input differs")
    x_mean = sum(xs) / len(xs)
    y_mean = sum(ys) / len(ys)
    denominator = sum((x - x_mean) ** 2 for x in xs)
    require(denominator > 0, "linear x has no variation")
    slope = sum((x - x_mean) * (y - y_mean) for x, y in zip(xs, ys)) / denominator
    return y_mean - slope * x_mean, slope


def percentile_median(values: list[float]) -> float:
    ordered = sorted(values)
    require(len(ordered) % 2 == 0, "this estimate expects six points")
    middle = len(ordered) // 2
    return (ordered[middle - 1] + ordered[middle]) / 2.0


def model_prediction(fit: dict, records: int, shard_bytes: int) -> float:
    values = {"const": 1.0, "records": float(records), "shard_bytes": float(shard_bytes)}
    return sum(float(coefficient) * values[name]
               for name, coefficient in zip(fit["features"], fit["coefficients"]))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--output-csv", required=True)
    args = parser.parse_args()
    output_json = Path(args.output_json).resolve()
    output_csv = Path(args.output_csv).resolve()
    require(not output_json.exists() and not output_csv.exists(), "output already exists")

    require(sha256(SIX_POINT) == SIX_POINT_SHA256, "six-point report SHA differs")
    require(sha256(WORKER) == WORKER_SHA256, "worker request SHA differs")
    six = json.loads(SIX_POINT.read_bytes())
    worker = json.loads(WORKER.read_bytes())
    limits = worker["expected_limits"]
    require(worker["parent_log"] == TARGET_PARENT and worker["role"] == "V0",
            "target identity differs")
    require(limits == {
        "fsize_bytes": 185597952,
        "grid_points": 1140,
        "map_bytes": 523767808,
        "max_records": 1197,
        "output_cap_bytes": 258998272,
        "per_record_bytes": 171208,
        "rchar_limit": 15305998336,
        "read_bytes_limit": 5839765504,
        "shard_bytes": 3168514048,
    }, "target limits differ")

    observed = []
    for point in six["points"]:
        receipt_path = Path(point["receipt_path"])
        require(sha256(receipt_path) == point["receipt_sha256"], "receipt SHA differs")
        receipt = json.loads(receipt_path.read_bytes())
        require(receipt["status"] == "ENGINEERING_ACCEPTED", "receipt is not accepted")
        require(not receipt["arrays_checked"] and not receipt["numeric_arrays_read_by_receipt"],
                "receipt says arrays were read")
        observed.append({
            "parent_log": receipt["parent_log"],
            "role": receipt["role"],
            "records": int(receipt["records"]),
            "shard_bytes": int(receipt["limits"]["shard_bytes"]),
            "map_bytes": int(receipt["limits"]["map_bytes"]),
            "rchar": int(receipt["resource"]["rchar"]),
            "read_bytes": int(receipt["resource"]["read_bytes"]),
            "output_bytes": int(receipt["resource"]["output_bytes"]),
            "max_rss_kib": int(receipt["resource"]["max_rss_kib"]),
            "wall_seconds": wall_seconds(receipt["resource"]["gnu_time"]["wall_clock_text"]),
            "receipt_sha256": point["receipt_sha256"],
        })
    require(len(observed) == 6, "expected exactly six receipts")

    shard_bytes = int(limits["shard_bytes"])
    map_bytes = int(limits["map_bytes"])
    read_limit = int(limits["read_bytes_limit"])
    rchar_limit = int(limits["rchar_limit"])
    output_cap = int(limits["output_cap_bytes"])
    cold_one_pass = shard_bytes + map_bytes
    read_multipliers = [row["read_bytes"] / (row["shard_bytes"] + row["map_bytes"])
                        for row in observed]
    median_multiplier = percentile_median(read_multipliers)

    rchar_predictions = {}
    for name, fit in six["six_point_models"].items():
        predicted = model_prediction(fit, TARGET_RECORDS_PROXY, shard_bytes)
        rchar_predictions[name] = {
            "predicted_bytes": predicted,
            "ratio_to_current_limit": predicted / rchar_limit,
            "six_point_loo_max_absolute_relative_error": fit["loo_max_absolute_relative_error"],
        }

    v0_rows = [row for row in observed if row["role"] == "V0"]
    require(len(v0_rows) == 2, "expected exactly two prior V0 points")
    output_intercept, output_slope = linear_fit_one_x(
        [float(row["records"]) for row in v0_rows],
        [float(row["output_bytes"]) for row in v0_rows],
    )
    output_projection = output_intercept + output_slope * TARGET_RECORDS_PROXY

    records = [float(row["records"]) for row in observed]
    time_intercept, time_slope = linear_fit_one_x(records, [row["wall_seconds"] for row in observed])
    rss_intercept, rss_slope = linear_fit_one_x(records, [float(row["max_rss_kib"]) for row in observed])
    record_only_time = time_intercept + time_slope * TARGET_RECORDS_PROXY
    record_only_rss = rss_intercept + rss_slope * TARGET_RECORDS_PROXY
    largest = max(observed, key=lambda row: row["records"])
    proportional_time = largest["wall_seconds"] * TARGET_RECORDS_PROXY / largest["records"]
    proportional_rss = largest["max_rss_kib"] * TARGET_RECORDS_PROXY / largest["records"]

    result = {
        "schema": "skillformer_calib07_v0_resource_estimate_v1",
        "status": "LOCAL_PLANNING_ESTIMATE_NOT_AN_EXECUTION_AUTHORIZATION",
        "target": {
            "parent_log": TARGET_PARENT,
            "role": "V0",
            "city": "las_vegas",
            "archive": "train_vegas_3",
            "db_shards": 24,
            "grid_points": 1140,
            "records_proxy": TARGET_RECORDS_PROXY,
            "records_proxy_kind": "frozen_valid_anchors_provisional_not_actual_extraction_count",
        },
        "hard_limits_unchanged": limits,
        "physical_read_planning": {
            "cold_one_pass_shard_plus_map_bytes": cold_one_pass,
            "cold_one_pass_ratio_to_limit": cold_one_pass / read_limit,
            "six_point_read_over_shard_plus_map_min": min(read_multipliers),
            "six_point_read_over_shard_plus_map_median": median_multiplier,
            "six_point_read_over_shard_plus_map_max": max(read_multipliers),
            "empirical_median_projection_bytes": median_multiplier * cold_one_pass,
            "empirical_median_projection_ratio_to_limit": median_multiplier * cold_one_pass / read_limit,
            "conservative_planning_interval_bytes": [
                cold_one_pass,
                min(median_multiplier * cold_one_pass, float(read_limit)),
            ],
            "hard_stop_bytes": read_limit,
            "note": "Physical reads are cache- and workload-dependent; prior multipliers span both below and above the target hard-stop multiplier.",
        },
        "rchar_planning": {
            "six_point_models": rchar_predictions,
            "model_selected": False,
            "current_formula_modified": False,
        },
        "output_planning": {
            "prior_V0_linear_projection_bytes": output_projection,
            "prior_V0_linear_projection_ratio_to_cap": output_projection / output_cap,
            "prior_V0_intercept_bytes": output_intercept,
            "prior_V0_bytes_per_record_slope": output_slope,
            "max_records_payload_projection_bytes": output_intercept + output_slope * limits["max_records"],
            "max_records_payload_projection_ratio_to_cap": (
                output_intercept + output_slope * limits["max_records"]
            ) / output_cap,
        },
        "time_planning": {
            "all_six_record_only_OLS_seconds": record_only_time,
            "calib06_record_proportional_seconds": proportional_time,
            "recommended_active_extraction_planning_seconds": [60.0, 180.0],
            "inner_timeout_seconds": 900,
            "parent_timeout_seconds": 1080,
            "gate_wait_seconds": 1800,
            "total_gate_plus_parent_worst_case_seconds": 2880,
        },
        "memory_planning": {
            "all_six_record_only_OLS_max_rss_kib": record_only_rss,
            "calib06_record_proportional_max_rss_kib": proportional_rss,
            "recommended_max_rss_planning_kib": [
                min(record_only_rss, proportional_rss),
                max(record_only_rss, proportional_rss),
            ],
            "address_space_limit_bytes": 8 * GIB,
        },
        "limitations": [
            "Only six accepted parents are available; the target exceeds the observed maxima in records and shard bytes.",
            "The six rchar model leave-one-out maxima are large and no model is selected.",
            "Physical read depends on page cache and access pattern; shard plus map size is a cold one-pass planning baseline, not a measurement.",
            "The 1-3 minute active-time band is an engineering allowance around two weak scaling anchors, not a statistical confidence interval.",
            "The records proxy may differ from the actual extracted V0 count; hard limits remain fail-closed.",
        ],
        "sources": {
            "six_point_report": {"path": str(SIX_POINT), "sha256": SIX_POINT_SHA256},
            "worker_request": {"path": str(WORKER), "sha256": WORKER_SHA256},
            "receipt_count": len(observed),
        },
        "scope": {
            "server_connection": False,
            "db_or_map_content_read": False,
            "exclusion_content_read": False,
            "numeric_array_content_read": False,
            "policy_modified": False,
            "scientific_conclusion": False,
        },
    }

    with output_json.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(result, handle, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        handle.write("\n")
    fieldnames = list(observed[0])
    with output_csv.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(observed)
    print(json.dumps({
        "status": result["status"],
        "physical_read": result["physical_read_planning"],
        "rchar": result["rchar_planning"],
        "output": result["output_planning"],
        "time": result["time_planning"],
        "memory": result["memory_planning"],
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
