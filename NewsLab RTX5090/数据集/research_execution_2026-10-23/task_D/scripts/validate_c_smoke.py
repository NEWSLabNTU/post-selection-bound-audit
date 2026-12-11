#!/usr/bin/env python3
"""Validate a committed Task C smoke conversion and its ledger reconciliation."""
from __future__ import annotations

import argparse
import copy
import json
import pickle
import sys
import types
from pathlib import Path

import numpy as np


def load_autobot(root: Path):
    sys.path.insert(0, str(root))
    for name, path in (("unitraj", root / "unitraj"), ("unitraj.datasets", root / "unitraj" / "datasets")):
        if name not in sys.modules:
            module = types.ModuleType(name)
            module.__path__ = [str(path)]
            module.__package__ = name
            sys.modules[name] = module
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    return AutoBotDataset


def tree_allocated_bytes(root: Path) -> int:
    total = 0
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            raise RuntimeError(f"symlink in smoke artifact: {path}")
        stat = path.stat()
        total += int(getattr(stat, "st_blocks", 0) * 512 or stat.st_size)
    return total


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--selection", type=Path, required=True)
    p.add_argument("--selection-sha256", required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--ledger-before", type=Path, required=True)
    p.add_argument("--ledger-after", type=Path, required=True)
    p.add_argument("--task-id", required=True)
    p.add_argument("--reserved-bytes", type=int, required=True)
    p.add_argument("--unitraj-root", type=Path, required=True)
    p.add_argument("--unitraj-config", type=Path, required=True)
    args = p.parse_args()

    import hashlib
    from omegaconf import OmegaConf
    from metadrive.scenario import ScenarioDescription as SD

    observed_selection_hash = hashlib.sha256(args.selection.read_bytes()).hexdigest()
    if observed_selection_hash != args.selection_sha256.lower():
        raise RuntimeError("smoke selection hash mismatch")
    selection = json.loads(args.selection.read_text(encoding="utf-8"))
    if selection.get("kind") != "smoke" or len(selection.get("rows", [])) != 16:
        raise RuntimeError("expected frozen 16-row smoke selection")
    production = json.loads((args.output / "production_manifest.json").read_text(encoding="utf-8"))
    summary = pickle.loads((args.output / "dataset_summary.pkl").read_bytes())
    mapping = pickle.loads((args.output / "dataset_mapping.pkl").read_bytes())
    scenario_files = sorted((args.output / "scenarios").glob("*.pkl"))
    if set(summary) != set(mapping) or set(summary) != {path.name for path in scenario_files}:
        raise RuntimeError("summary/mapping/scenario file identities differ")

    AutoBotDataset = load_autobot(args.unitraj_root)
    cfg = OmegaConf.create(json.loads(args.unitraj_config.read_text(encoding="utf-8")))
    cfg.only_train_on_ego = True
    rows = []
    for path in scenario_files:
        scenario = pickle.loads(path.read_bytes())
        ego_id = scenario["metadata"]["sdc_id"]
        valid = np.asarray(scenario["tracks"][ego_id]["state"]["valid"], dtype=bool)
        ds = object.__new__(AutoBotDataset)
        ds.config = cfg
        ds.starting_frame = 0
        ds.is_validation = False
        prepared = copy.deepcopy(scenario)
        SD.update_summaries(prepared)
        internal = ds.preprocess(prepared)
        processed = ds.process(internal)
        unitraj_rows = ds.postprocess(processed) if processed is not None else []
        rows.append({
            "scenario_file": path.name,
            "ego_id": str(ego_id),
            "ego_valid_frames_0_50": bool(valid.shape[0] >= 51 and valid[:51].all()),
            "real_unitraj_autobot_outputs": len(unitraj_rows),
            "real_unitraj_read_pass": bool(unitraj_rows),
        })

    before = json.loads(args.ledger_before.read_text(encoding="utf-8"))
    after = json.loads(args.ledger_after.read_text(encoding="utf-8"))
    matches = [row for row in after["reservations"] if row["task_id"] == args.task_id]
    if len(matches) != 1:
        raise RuntimeError(f"expected one reservation for {args.task_id}, found {len(matches)}")
    reservation = matches[0]
    current_actual = tree_allocated_bytes(args.output)
    scene_before = before["stages"]["scenes"]
    scene_after = after["stages"]["scenes"]
    checks = {
        "frozen_smoke_list_bound": production["list_inputs"] == [{
            "path": str(args.selection.resolve()), "sha256": observed_selection_hash, "rows": 16,
        }],
        "exactly_16_no_replacement": production["identity_count"] == 16 and len(scenario_files) == 16,
        "all_real_unitraj_reads_pass": all(row["real_unitraj_read_pass"] for row in rows),
        "all_ego_valid_minus2_plus3": all(row["ego_valid_frames_0_50"] for row in rows),
        "reservation_committed": reservation["state"] == "COMMITTED",
        "reservation_matches_request": int(reservation["reserved_bytes"]) == args.reserved_bytes,
        "ledger_commit_delta_matches_recorded_actual": (
            int(scene_after["committed_bytes"]) - int(scene_before["committed_bytes"])
            == int(reservation["actual_written_bytes"])
        ),
        "post_exit_tree_not_above_committed_actual": current_actual <= int(reservation["actual_written_bytes"]),
        "active_reservation_released": int(scene_after["reserved_bytes"]) == int(scene_before["reserved_bytes"]),
        "released_remainder_nonnegative": (
            args.reserved_bytes - int(reservation["actual_written_bytes"]) >= 0
        ),
    }
    report = {
        "schema": "task-d-smoke-release-validation-v0.1",
        "status": "PASS" if all(checks.values()) else "FAIL",
        "meaning_if_pass": "SCENE_CONVERSION_USABLE",
        "explicit_nonclaim": "EGO_EVALUATION_CHAIN_NOT_ACCEPTED",
        "selection_sha256": observed_selection_hash,
        "task_id": args.task_id,
        "accounting": {
            "reserved_bytes": args.reserved_bytes,
            "committed_actual_allocated_bytes": int(reservation["actual_written_bytes"]),
            "post_exit_current_allocated_bytes": current_actual,
            "post_exit_cleanup_bytes": int(reservation["actual_written_bytes"]) - current_actual,
            "committed_delta_bytes": int(scene_after["committed_bytes"]) - int(scene_before["committed_bytes"]),
            "released_remainder_bytes": args.reserved_bytes - int(reservation["actual_written_bytes"]),
            "reservation_state": reservation["state"],
        },
        "checks": checks,
        "samples": rows,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if report["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
