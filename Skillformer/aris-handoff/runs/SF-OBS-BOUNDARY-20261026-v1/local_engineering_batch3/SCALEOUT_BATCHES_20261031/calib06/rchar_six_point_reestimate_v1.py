"""Local-only six-point rchar risk re-estimation.

This version reuses the reviewed five-point calculation mechanically and adds the
accepted calib06 receipt.  It reads only local receipt metadata, frozen
parents.csv, and the already saved timeline captures.  It does not connect to a
server or open DB, map, exclusion, or numeric-array content.  The fixed rchar
formula is reported, never changed or selected by this script.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
BASE_PATH = HERE.parent / "calib05" / "rchar_five_point_reestimate_v1.py"
NEW_RECEIPT = (
    HERE
    / "BATCH_EXTRACT_ATTEMPT1"
    / "001_2021.09.28.08.05.03_veh-53_calib06-2021.09.28.08.05.03_veh-53"
    / "parent_receipt.json",
    "65160344b4f74e250751bf01d71865520395f01bd5c5e4f6ccb4b4684c3eba2a",
)


def load_base_module():
    spec = importlib.util.spec_from_file_location("rchar_five_point_base", BASE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load base module: {BASE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_six_points(base, receipts):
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
    if len(points) != 6 or len({point["parent_log"] for point in points}) != 6:
        raise RuntimeError("the fixed input is not exactly six distinct receipts")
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

    base = load_base_module()
    original_receipts = list(base.RECEIPTS)
    if len(original_receipts) != 5:
        raise RuntimeError("base input is not exactly five receipts")
    fixed_receipts = original_receipts + [NEW_RECEIPT]
    points = load_six_points(base, fixed_receipts)

    population, sources = base.load_population()
    five_fits = base.fit_models(points[:5])
    six_fits = base.fit_models(points)
    per_record = sorted(point["rchar_per_record"] for point in points)
    result = {
        "schema": "skillformer_rchar_six_point_reestimate_v1",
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
        "five_point_models": five_fits,
        "six_point_models": six_fits,
        "five_point_population_projection": base.project_population(population, five_fits),
        "six_point_population_projection": base.project_population(population, six_fits),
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
            "base_script": {
                "path": str(BASE_PATH),
                "sha256": base.sha256(BASE_PATH),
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
        "six_point_loo_max_absolute_relative_error": {
            name: fit["loo_max_absolute_relative_error"]
            for name, fit in six_fits.items()
        },
        "six_point_valid_proxy_counts": {
            name: projection["all_roles"]
            for name, projection in result["six_point_population_projection"]
            ["valid_anchors_provisional_for_all_roles"].items()
        },
        "six_point_A_grid_proxy_counts": {
            name: projection["all_roles"]
            for name, projection in result["six_point_population_projection"]
            ["A_grid_points_D0V0_valid_anchors_provisional"].items()
        },
    }
    print(json.dumps(compact, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
