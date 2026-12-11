#!/usr/bin/env python3
"""Run one isolated real BaseDataset.load_data read-path acceptance case."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import types
from pathlib import Path


THREAD_ENV = {
    "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
    "NUMEXPR_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "1", "CUDA_VISIBLE_DEVICES": "",
}


def sha256_file(path: Path):
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def is_within(child: Path, parent: Path):
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def import_unitraj(root: Path):
    sys.path.insert(0, str(root))
    for name, path in (("unitraj", root / "unitraj"), ("unitraj.datasets", root / "unitraj" / "datasets")):
        module = types.ModuleType(name)
        module.__path__ = [str(path)]
        module.__package__ = name
        sys.modules[name] = module
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    from unitraj.datasets.wayformer_dataset import WayformerDataset
    return AutoBotDataset, WayformerDataset


def scalar(value):
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if getattr(value, "shape", None) == (1,):
        value = value[0]
        if isinstance(value, bytes):
            return value.decode("utf-8")
    return str(value)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", required=True)
    parser.add_argument("--batch-id", required=True)
    parser.add_argument("--model", choices=("autobot", "wayformer"), required=True)
    parser.add_argument("--output-json", required=True)
    args = parser.parse_args()
    plan_path = Path(args.plan).resolve()
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    if plan.get("replace_before_run"):
        raise SystemExit("template must be concretized before run")
    root = Path(plan["isolation_root"]).resolve()
    if not root.exists() or not root.is_dir():
        raise SystemExit("isolation_root must already exist")
    output = Path(args.output_json).resolve()
    if not is_within(output, root):
        raise SystemExit("output must be within isolation_root")
    if output.exists():
        raise SystemExit("refuse existing output")
    batches = {item["batch_id"]: item for item in plan["batches"]}
    if args.batch_id not in batches:
        raise SystemExit("unknown batch")
    batch_plan = batches[args.batch_id]
    case = batch_plan["models"][args.model]
    fixed_path = Path(plan["fixed_tiny_batches"]["path"]).resolve()
    if sha256_file(fixed_path) != plan["fixed_tiny_batches"]["sha256"]:
        raise SystemExit("fixed D tiny-batch source hash mismatch")
    fixed_payload = json.loads(fixed_path.read_text(encoding="utf-8"))
    fixed_matches = [item for item in fixed_payload if item.get("test_batch_id") == args.batch_id]
    if len(fixed_matches) != 1:
        raise SystemExit("fixed D tiny-batch source does not contain exactly one requested batch")
    fixed_batch = fixed_matches[0]
    fixed_per_path = [int(row["expected_target_count"]) for row in fixed_batch["anchors"]]
    if sum(fixed_per_path) != int(fixed_batch["expected_targets_per_model"]):
        raise SystemExit("fixed D target lists/counts do not close")
    if int(batch_plan["expected_targets_per_model"]) != int(fixed_batch["expected_targets_per_model"]):
        raise SystemExit("plan total differs from fixed D batch")
    config = dict(case["dataset_config"])
    data_paths = [Path(x).resolve() for x in config["train_data_path"]]
    starts = list(config["starting_frame"])
    maxima = list(config["max_data_num"])
    expected_per_path = list(case["expected_target_records_per_data_path"])
    if not (len(data_paths) == len(starts) == len(maxima) == len(expected_per_path)):
        raise SystemExit("train_data_path/starting_frame/max_data_num/expected list length mismatch")
    if not data_paths:
        raise SystemExit("at least one data path is required")
    if any(not path.is_dir() for path in data_paths):
        raise SystemExit("all data paths must already exist")
    if any(int(x) != 0 for x in starts):
        raise SystemExit("81-frame anchor scenes require starting_frame=0 per directory")
    if [int(x) for x in maxima] != [int(x) for x in expected_per_path]:
        raise SystemExit("max_data_num must equal declared expected target records per directory")
    if [int(x) for x in expected_per_path] != fixed_per_path:
        raise SystemExit("per-directory target limits differ from fixed D batch file")
    expected_dir_names = ["scene_{}".format(row["actual_anchor_token"]) for row in fixed_batch["anchors"]]
    if [path.name for path in data_paths] != expected_dir_names:
        raise SystemExit("data-path order/identity differs from fixed D batch file")
    if int(config.get("load_data_workers", 0)) != 1:
        raise SystemExit("load_data_workers must be explicitly 1")
    if config.get("use_cache") is not False or config.get("overwrite_cache") is not False:
        raise SystemExit("tests require use_cache=false and overwrite_cache=false")
    names = [path.name for path in data_paths]
    if len(names) != len(set(names)):
        raise SystemExit("input directory basenames must be unique; native group keys would collide")
    cache_root = Path(config["cache_path"]).resolve()
    if not is_within(cache_root, root):
        raise SystemExit("cache root must be within isolation_root")
    if cache_root.exists():
        raise SystemExit("refuse existing cache root; no reuse or deletion")
    derived = [cache_root / path.name / path.parent.name for path in data_paths]
    if len({str(x) for x in derived}) != len(derived):
        raise SystemExit("derived native cache paths collide")
    unitraj_root = Path(plan["unitraj"]["root"]).resolve()
    commit = subprocess.run(
        ["git", "-C", str(unitraj_root), "rev-parse", "HEAD"], check=True,
        capture_output=True, text=True,
    ).stdout.strip()
    if commit != plan["unitraj"]["commit"]:
        raise SystemExit("UniTraj commit mismatch")
    base_source = unitraj_root / "unitraj" / "datasets" / "base_dataset.py"
    base_hash = sha256_file(base_source)
    if base_hash not in plan["unitraj"]["allowed_patched_base_dataset_sha256"]:
        raise SystemExit("patched base_dataset.py hash mismatch")
    os.environ.update(THREAD_ENV)
    from omegaconf import OmegaConf
    AutoBotDataset, WayformerDataset = import_unitraj(unitraj_root)
    cls = AutoBotDataset if args.model == "autobot" else WayformerDataset
    dataset = cls(config=OmegaConf.create(config), is_validation=False)
    identities = []
    try:
        for index in range(len(dataset)):
            record = dataset[index]
            identities.append({
                "scenario_id": scalar(record["scenario_id"]),
                "target_id": scalar(record["center_objects_id"]),
            })
    finally:
        dataset.close_files()
    result = {
        "schema": "task-e-real-load-data-read-result-v0.1", "status": "COMPLETE_PENDING_IDENTITY_INSPECTION",
        "batch_id": args.batch_id, "model": args.model, "load_data_workers": 1,
        "input_directories": [str(x) for x in data_paths],
        "starting_frame": [int(x) for x in starts], "max_data_num": [int(x) for x in maxima],
        "derived_cache_paths": [str(x) for x in derived], "cache_root": str(cache_root),
        "loaded_records": len(identities), "read_identities": identities,
        "unitraj_commit": commit, "base_dataset_sha256": base_hash,
        "plan_sha256": sha256_file(plan_path),
        "fixed_tiny_batches_sha256": sha256_file(fixed_path),
        "fixed_request_identity_sha256": fixed_batch["request_identity_sha256"],
        "warning_skip_check": "inspect stdout/stderr and exact identity report; totals alone do not pass",
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")
    print(json.dumps({"status": result["status"], "loaded_records": len(identities), "output": str(output)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

