"""Local-only five-point rchar risk re-estimation.

Reads five accepted engineering receipts, frozen parents.csv, and the already saved
timeline captures.  It does not connect to a server or open DB, map, exclusion, or
numeric-array content.  The three linear models are descriptive risk projections;
the script deliberately does not choose a model or alter the fixed rchar formula.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
SCALE = HERE.parent
RUN = HERE.parents[2]
MIB = 1 << 20
PARENTS = RUN / "roles/role_allocation_run03/parents.csv"
PARENTS_SHA256 = "ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca"
MAP_BYTES = {
    "boston": 254087168,
    "las_vegas": 523767808,
    "pittsburgh": 186761216,
    "singapore": 317575168,
}
RECEIPTS = [
    (
        SCALE / "calib01/BATCH_EXTRACT_ATTEMPT1/001_2021.08.25.18.10.09_veh-28_calib01-2021.08.25.18.10.09_veh-28/parent_receipt.json",
        "4130bc250cd20167abc9c3a997fecc41347fd1ea32afbb36fdd5f2fc41f601d8",
    ),
    (
        SCALE / "calib02/BATCH_EXTRACT_ATTEMPT1/001_2021.06.14.13.29.49_veh-16_calib02-2021.06.14.13.29.49_veh-16/parent_receipt.json",
        "63045e71469a5fce9d02a4749511f62cda55f3989ac8bc0bf6c9e447e95549df",
    ),
    (
        SCALE / "calib02/BATCH_EXTRACT_ATTEMPT1/002_2021.09.30.07.54.03_veh-50_calib02-2021.09.30.07.54.03_veh-50/parent_receipt.json",
        "9e40986ed0cbff263b657f8ff9b70527d061f644a89c93438635991ffd046ad0",
    ),
    (
        SCALE / "calib03/BATCH_EXTRACT_ATTEMPT1/001_2021.09.30.20.55.20_veh-44_calib03-2021.09.30.20.55.20_veh-44/parent_receipt.json",
        "edd9ab227d3439604af9bba3a252ac9a46775d3b77e6d0efd709c91638bd05cd",
    ),
    (
        HERE / "BATCH_EXTRACT_ATTEMPT1/001_2021.09.10.15.00.33_veh-45_calib05-2021.09.10.15.00.33_veh-45/parent_receipt.json",
        "73e0a439bfdd6c762a90a765ff0ad8a3e9e60bf75e71ac33a371b9375c29ff71",
    ),
]
MODEL_FEATURES = {
    "records+shard": ("records", "shard_bytes"),
    "const+records": ("const", "records"),
    "const+records+shard": ("const", "records", "shard_bytes"),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def features(row: dict, names: tuple[str, ...]) -> list[float]:
    return [1.0 if name == "const" else float(row[name]) for name in names]


def matrix(rows: list[dict], names: tuple[str, ...]) -> np.ndarray:
    return np.asarray([features(row, names) for row in rows], dtype=np.float64)


def condition_numbers(x: np.ndarray) -> dict:
    norms = np.linalg.norm(x, axis=0)
    if np.any(norms == 0):
        scaled = float("inf")
    else:
        scaled = float(np.linalg.cond(x / norms))
    return {"raw": float(np.linalg.cond(x)), "column_l2_scaled": scaled}


def fit_models(points: list[dict]) -> dict:
    y = np.asarray([point["rchar"] for point in points], dtype=np.float64)
    out = {}
    for model, names in MODEL_FEATURES.items():
        x = matrix(points, names)
        coeff, _, rank, singular = np.linalg.lstsq(x, y, rcond=None)
        pred = x @ coeff
        signed = (pred - y) / y
        loo = []
        for index, point in enumerate(points):
            train = [row for j, row in enumerate(points) if j != index]
            xt = matrix(train, names)
            yt = np.asarray([row["rchar"] for row in train], dtype=np.float64)
            c, _, loo_rank, _ = np.linalg.lstsq(xt, yt, rcond=None)
            prediction = float(np.dot(np.asarray(features(point, names)), c))
            error = (prediction - point["rchar"]) / point["rchar"]
            loo.append({
                "left_out_parent": point["parent_log"],
                "prediction": prediction,
                "actual": point["rchar"],
                "signed_relative_error": float(error),
                "absolute_relative_error": float(abs(error)),
                "training_rank": int(loo_rank),
            })
        out[model] = {
            "features": list(names),
            "coefficients": [float(value) for value in coeff],
            "rank": int(rank),
            "singular_values": [float(value) for value in singular],
            "condition_number": condition_numbers(x),
            "training": [{
                "parent_log": point["parent_log"],
                "prediction": float(prediction),
                "actual": point["rchar"],
                "signed_relative_error": float(error),
                "absolute_relative_error": float(abs(error)),
            } for point, prediction, error in zip(points, pred, signed)],
            "training_rmse_bytes": float(np.sqrt(np.mean((pred - y) ** 2))),
            "training_max_absolute_relative_error": float(np.max(np.abs(signed))),
            "leave_one_out": loo,
            "loo_max_absolute_relative_error": max(item["absolute_relative_error"] for item in loo),
            "loo_signed_relative_error_range": [
                min(item["signed_relative_error"] for item in loo),
                max(item["signed_relative_error"] for item in loo),
            ],
        }
    return out


def load_points() -> list[dict]:
    points = []
    for path, expected in RECEIPTS:
        actual = sha256(path)
        if actual != expected:
            raise RuntimeError(f"receipt SHA mismatch: {path}: {actual}")
        receipt = json.loads(path.read_bytes())
        if receipt["status"] != "ENGINEERING_ACCEPTED":
            raise RuntimeError(f"receipt is not accepted: {path}")
        if receipt["arrays_checked"] or receipt["numeric_arrays_read_by_receipt"]:
            raise RuntimeError(f"receipt says numeric arrays were read: {path}")
        points.append({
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
        })
    if len(points) != 5 or len({point["parent_log"] for point in points}) != 5:
        raise RuntimeError("the fixed input is not exactly five distinct receipts")
    return points


def load_population() -> tuple[list[dict], dict]:
    if sha256(PARENTS) != PARENTS_SHA256:
        raise RuntimeError("parents.csv SHA mismatch")
    timelines = {}
    captures = []
    for path in sorted((RUN / "preflight").glob("timeline_full_run01_b*of4/stdout.json")):
        raw = path.read_bytes()
        captures.append({"path": str(path), "sha256": hashlib.sha256(raw).hexdigest()})
        for item in json.loads(raw)["recordings"]:
            timelines[item["recording_id"]] = item
    rows = []
    with PARENTS.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["role"] not in {"D0", "V0", "A"}:
                continue
            parent = row["recording_id"]
            item = timelines[parent]
            shard_bytes = sum(int(shard["size_bytes"]) for shard in item["shards"])
            map_bytes = MAP_BYTES[row["city"]]
            rows.append({
                "parent_log": parent,
                "role": row["role"],
                "city": row["city"],
                "records_valid_proxy": int(row["valid_anchors_provisional"]),
                "records_grid_proxy": int(row["grid_points"]),
                "shard_bytes": shard_bytes,
                "map_bytes": map_bytes,
                "rchar_limit": 4 * (shard_bytes + map_bytes) + 512 * MIB,
            })
    counts = {role: sum(row["role"] == role for row in rows) for role in ("D0", "V0", "A")}
    if len(rows) != 352 or counts != {"D0": 174, "V0": 133, "A": 45}:
        raise RuntimeError(f"population identity differs: {len(rows)} {counts}")
    return rows, {"parents_csv": {"path": str(PARENTS), "sha256": PARENTS_SHA256}, "captures": captures}


def project_population(population: list[dict], fits: dict) -> dict:
    scenarios = {
        "valid_anchors_provisional_for_all_roles": lambda row: row["records_valid_proxy"],
        "A_grid_points_D0V0_valid_anchors_provisional": lambda row: (
            row["records_grid_proxy"] if row["role"] == "A" else row["records_valid_proxy"]
        ),
    }
    output = {}
    for scenario, choose_records in scenarios.items():
        scenario_models = {}
        for model, names in MODEL_FEATURES.items():
            coeff = np.asarray(fits[model]["coefficients"], dtype=np.float64)
            projected = []
            for source in population:
                row = dict(source, records=choose_records(source))
                estimate = float(np.dot(np.asarray(features(row, names)), coeff))
                projected.append(dict(row, estimate_rchar=estimate, ratio=estimate / row["rchar_limit"]))
            by_role = {}
            for role in ("D0", "V0", "A"):
                selected = [row for row in projected if row["role"] == role]
                by_role[role] = {
                    "parents": len(selected),
                    "ratio_gt_0_8": sum(row["ratio"] > 0.8 for row in selected),
                    "ratio_gt_1_0": sum(row["ratio"] > 1.0 for row in selected),
                    "max_ratio": max(row["ratio"] for row in selected),
                }
            projected.sort(key=lambda row: row["ratio"], reverse=True)
            scenario_models[model] = {
                "all_roles": {
                    "parents": len(projected),
                    "ratio_gt_0_8": sum(row["ratio"] > 0.8 for row in projected),
                    "ratio_gt_1_0": sum(row["ratio"] > 1.0 for row in projected),
                    "max_ratio": max(row["ratio"] for row in projected),
                },
                "by_role": by_role,
                "highest_risk": projected[:10],
            }
        output[scenario] = scenario_models
    return output


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--output-csv", required=True)
    args = parser.parse_args()
    json_path = Path(args.output_json).resolve()
    csv_path = Path(args.output_csv).resolve()
    if json_path.exists() or csv_path.exists():
        raise RuntimeError("output already exists")
    points = load_points()
    population, sources = load_population()
    four_fits = fit_models(points[:4])
    five_fits = fit_models(points)
    per_record = sorted(point["rchar_per_record"] for point in points)
    result = {
        "schema": "skillformer_rchar_five_point_reestimate_v1",
        "status": "LOCAL_PLANNING_RISK_ESTIMATE_NOT_A_FORMULA_CHANGE",
        "interpreter": {"numpy": np.__version__},
        "fixed_rchar_formula": "4 * (shard_bytes + map_bytes) + 512 MiB",
        "formula_modified": False,
        "model_selected": False,
        "points": points,
        "per_record_summary": {
            "minimum": min(per_record),
            "median": float(np.median(np.asarray(per_record))),
            "maximum": max(per_record),
            "aggregate_sum_rchar_over_sum_records": sum(p["rchar"] for p in points) / sum(p["records"] for p in points),
            "includes_per_parent_fixed_startup_and_read_costs": True,
        },
        "four_point_models": four_fits,
        "five_point_models": five_fits,
        "four_point_population_projection": project_population(population, four_fits),
        "five_point_population_projection": project_population(population, five_fits),
        "population": {
            "parents": len(population),
            "roles": {role: sum(row["role"] == role for row in population) for role in ("D0", "V0", "A")},
            "A_proxies_are_planning_scenarios_not_actual_record_counts": True,
        },
        "sources": sources,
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
    with csv_path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "parent_log", "role", "records", "exclusion_count", "shard_bytes", "map_bytes",
            "rchar", "rchar_limit", "rchar_limit_ratio", "rchar_per_record", "receipt_sha256",
        ])
        writer.writeheader()
        for point in points:
            writer.writerow({name: point[name] for name in writer.fieldnames})
    compact = {
        "status": result["status"],
        "points": len(points),
        "per_record_summary": result["per_record_summary"],
        "five_point_loo_max_absolute_relative_error": {
            name: fit["loo_max_absolute_relative_error"] for name, fit in five_fits.items()
        },
        "five_point_valid_proxy_counts": {
            name: projection["all_roles"]
            for name, projection in result["five_point_population_projection"]["valid_anchors_provisional_for_all_roles"].items()
        },
        "five_point_A_grid_proxy_counts": {
            name: projection["all_roles"]
            for name, projection in result["five_point_population_projection"]["A_grid_points_D0V0_valid_anchors_provisional"].items()
        },
    }
    print(json.dumps(compact, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
