"""Local-only seven-point rchar risk re-estimation.

This version reuses the six-point calculation mechanically and adds the
accepted calib07 receipt.  It reads only local receipt metadata, frozen
parents.csv, and the already saved timeline captures.  It does not connect to
a server or open DB, map, exclusion, or numeric-array content.  The fixed
rchar formula is reported, never changed or selected by this script.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
SIX_POINT_PATH = HERE.parent / "calib06" / "rchar_six_point_reestimate_v1.py"
NEW_RECEIPT = (
    HERE
    / "BATCH_EXTRACT_ATTEMPT1"
    / "001_2021.06.12.11.48.53_veh-35_calib07-2021.06.12.11.48.53_veh-35"
    / "parent_receipt.json",
    "8f1dc78abe74746aa87a1e0a3af4e85ee247b2f892a99d02aaf1a396d6809568",
)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_seven_points(base, receipts):
    points = []
    for path, expected in receipts:
        actual = base.sha256(path)
        if actual != expected:
            raise RuntimeError(f"receipt SHA mismatch: {path}: {actual}")
        receipt = json.loads(path.read_bytes())
        if receipt["status"] != "ENGINEERING_ACCEPTED":
            raise RuntimeError(f"receipt is not accepted: {path}")
        if receipt["arrays_checked"] or receipt["numeric_arrays_read_by_receipt"]:
            raise RuntimeError(f"receipt says numeric arrays were read: {path}")
        points.append(
            {
                "parent_log": receipt["parent_log"],
                "role": receipt["role"],
                "records": int(receipt["records"]),
                "exclusion_count": int(receipt["exclusion_count"]),
                "shard_bytes": int(receipt["limits"]["shard_bytes"]),
                "map_bytes": int(receipt["limits"]["map_bytes"]),
                "rchar": int(receipt["resource"]["rchar"]),
                "rchar_limit": int(receipt["limits"]["rchar"]),
                "rchar_limit_ratio": float(receipt["resource"]["rchar_limit_ratio"]),
                "rchar_per_record": float(receipt["resource"]["rchar"] / receipt["records"]),
                "receipt_path": str(path),
                "receipt_sha256": actual,
            }
        )
    if len(points) != 7 or len({point["parent_log"] for point in points}) != 7:
        raise RuntimeError("the fixed input is not exactly seven distinct receipts")
    return points


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--output-csv", required=True)
    args = parser.parse_args()
    json_path = Path(args.output_json).resolve()
    csv_path = Path(args.output_csv).resolve()
    if json_path.exists() or csv_path.exists():
        raise RuntimeError("output already exists")

    six = load_module(SIX_POINT_PATH, "rchar_six_point_base")
    base = six.load_base_module()
    original_receipts = list(base.RECEIPTS)
    if len(original_receipts) != 5:
        raise RuntimeError("five-point base input is not exactly five receipts")
    six_receipts = original_receipts + [six.NEW_RECEIPT]
    if len(six_receipts) != 6:
        raise RuntimeError("six-point input is not exactly six receipts")
    points = load_seven_points(base, six_receipts + [NEW_RECEIPT])

    population, sources = base.load_population()
    six_fits = base.fit_models(points[:6])
    seven_fits = base.fit_models(points)
    per_record = sorted(point["rchar_per_record"] for point in points)
    result = {
        "schema": "skillformer_rchar_seven_point_reestimate_v1",
        "status": "LOCAL_PLANNING_RISK_ESTIMATE_NOT_A_FORMULA_CHANGE",
        "interpreter": {"numpy": np.__version__},
        "fixed_rchar_formula": "4 * (shard_bytes + map_bytes) + 512 MiB",
        "formula_modified": False,
        "model_selected": False,
        "points": points,
        "new_point": points[-1],
        "per_record_summary": {
            "minimum": min(per_record),
            "median": float(np.median(np.asarray(per_record))),
            "maximum": max(per_record),
            "aggregate_sum_rchar_over_sum_records": (
                sum(point["rchar"] for point in points)
                / sum(point["records"] for point in points)
            ),
            "includes_per_parent_fixed_startup_and_read_costs": True,
        },
        "six_point_models": six_fits,
        "seven_point_models": seven_fits,
        "six_point_population_projection": base.project_population(population, six_fits),
        "seven_point_population_projection": base.project_population(population, seven_fits),
        "population": {
            "parents": len(population),
            "roles": {
                role: sum(row["role"] == role for row in population)
                for role in ("D0", "V0", "A")
            },
            "A_proxies_are_planning_scenarios_not_actual_record_counts": True,
        },
        "sources": {
            **sources,
            "six_point_script": {
                "path": str(SIX_POINT_PATH),
                "sha256": base.sha256(SIX_POINT_PATH),
            },
        },
        "scope": {
            "server_connection": False,
            "db_or_map_content_read": False,
            "exclusion_content_read": False,
            "numeric_array_content_read": False,
            "scientific_conclusion": False,
        },
    }

    with json_path.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(result, handle, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        handle.write("\n")
    fieldnames = [
        "parent_log",
        "role",
        "records",
        "exclusion_count",
        "shard_bytes",
        "map_bytes",
        "rchar",
        "rchar_limit",
        "rchar_limit_ratio",
        "rchar_per_record",
        "receipt_sha256",
    ]
    with csv_path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for point in points:
            writer.writerow({name: point[name] for name in fieldnames})

    compact = {
        "status": result["status"],
        "points": len(points),
        "new_point": {
            "parent_log": points[-1]["parent_log"],
            "records": points[-1]["records"],
            "rchar": points[-1]["rchar"],
            "rchar_limit_ratio": points[-1]["rchar_limit_ratio"],
            "rchar_per_record": points[-1]["rchar_per_record"],
        },
        "per_record_summary": result["per_record_summary"],
        "seven_point_loo_max_absolute_relative_error": {
            name: fit["loo_max_absolute_relative_error"]
            for name, fit in seven_fits.items()
        },
        "seven_point_valid_proxy_counts": {
            name: projection["all_roles"]
            for name, projection in result["seven_point_population_projection"]
            ["valid_anchors_provisional_for_all_roles"].items()
        },
        "seven_point_A_grid_proxy_counts": {
            name: projection["all_roles"]
            for name, projection in result["seven_point_population_projection"]
            ["A_grid_points_D0V0_valid_anchors_provisional"].items()
        },
    }
    print(json.dumps(compact, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
