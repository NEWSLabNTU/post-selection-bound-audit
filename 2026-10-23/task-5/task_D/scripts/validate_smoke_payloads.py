#!/usr/bin/env python3
"""Validate Task D smoke payloads with the real UniTraj AutoBot dataset path."""
from __future__ import annotations

import argparse
import copy
import hashlib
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


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selection", type=Path, required=True)
    parser.add_argument("--payload-root", type=Path, required=True)
    parser.add_argument("--result-manifest", type=Path, required=True)
    parser.add_argument("--unitraj-root", type=Path, required=True)
    parser.add_argument("--unitraj-config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    selection = json.loads(args.selection.read_text(encoding="utf-8"))
    run = json.loads(args.result_manifest.read_text(encoding="utf-8"))
    expected = {
        (row["identity"]["recording_id"], int(row["identity"]["actual_anchor_timestamp_us"]))
        for row in selection["selected"]
    }
    results = run.get("results", [])
    observed = {(str(row["recording_id"]), int(row["actual_anchor_timestamp_us"])) for row in results}
    if observed != expected:
        raise RuntimeError("smoke result identities differ from frozen selection; no replacement is allowed")
    if any(row.get("status") not in ("PUBLISHED", "COMMITTED", "SUCCESS") for row in results):
        raise RuntimeError("at least one fixed smoke item failed; dev release refused")

    from omegaconf import OmegaConf
    AutoBotDataset = load_autobot(args.unitraj_root)
    from metadrive.scenario import ScenarioDescription as SD

    cfg = OmegaConf.create(json.loads(args.unitraj_config.read_text(encoding="utf-8")))
    cfg.only_train_on_ego = True
    rows = []
    for item in results:
        payload = Path(item["output"])
        if not payload.is_absolute():
            payload = args.payload_root / payload
        resolved = payload.resolve()
        if args.payload_root.resolve() not in resolved.parents:
            raise RuntimeError(f"payload escapes root: {resolved}")
        scenario = pickle.loads(resolved.read_bytes())
        ego_id = scenario["metadata"]["sdc_id"]
        valid = np.asarray(scenario["tracks"][ego_id]["state"]["valid"], dtype=bool)
        ego_valid = valid.shape[0] >= 51 and bool(valid[:51].all())
        dataset = object.__new__(AutoBotDataset)
        dataset.config = cfg
        dataset.starting_frame = 0
        dataset.is_validation = False
        prepared = copy.deepcopy(scenario)
        SD.update_summaries(prepared)
        internal = dataset.preprocess(prepared)
        processed = dataset.process(internal)
        outputs = dataset.postprocess(processed) if processed is not None else []
        rows.append({
            "recording_id": str(item["recording_id"]),
            "actual_anchor_timestamp_us": int(item["actual_anchor_timestamp_us"]),
            "output": str(resolved),
            "output_sha256": digest(resolved),
            "ego_id": str(ego_id),
            "ego_valid_frames_0_50": ego_valid,
            "real_unitraj_autobot_outputs": len(outputs),
            "real_unitraj_read_pass": bool(outputs),
        })

    checks = {
        "fixed_selection_exact_no_replacement": observed == expected,
        "all_real_unitraj_reads_pass": all(row["real_unitraj_read_pass"] for row in rows),
        "all_ego_valid_minus2_plus3": all(row["ego_valid_frames_0_50"] for row in rows),
    }
    report = {
        "schema": "task-d-smoke-payload-validation-v0.1",
        "status": "PASS" if all(checks.values()) else "FAIL",
        "meaning_if_pass": "SCENE_CONVERSION_USABLE",
        "explicit_nonclaim": "EGO_EVALUATION_CHAIN_NOT_ACCEPTED",
        "checks": checks,
        "rows": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "checks": checks, "rows": len(rows)}, sort_keys=True))
    return 0 if report["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())

