#!/usr/bin/env python3
"""Run Task A's independent ego evaluation entry on Task D smoke payloads.

This is supporting evidence only and deliberately does not decide Task D's
scene-conversion release gate.
"""
from __future__ import annotations

import argparse
import copy
import json
import pickle
import sys
from pathlib import Path

import numpy as np


def slice_51(value):
    if isinstance(value, np.ndarray) and value.ndim and value.shape[0] == 81:
        return value[:51].copy()
    if isinstance(value, list) and len(value) == 81:
        return copy.deepcopy(value[:51])
    return copy.deepcopy(value)


def scenario_51(scenario: dict) -> dict:
    result = copy.deepcopy(scenario)
    result["length"] = 51
    for track in result["tracks"].values():
        for key, value in list(track["state"].items()):
            track["state"][key] = slice_51(value)
    metadata = result.get("metadata", {})
    for key, value in list(metadata.items()):
        metadata[key] = slice_51(value)
    return result


def timestamps_us(scenario: dict) -> list[int]:
    metadata = scenario.get("metadata", {})
    for key in ("timestamps_us", "timestamp_us", "ts", "timestep"):
        if key not in metadata:
            continue
        values = np.asarray(metadata[key]).reshape(-1)
        if len(values) < 51:
            continue
        first = values[:51]
        if key in ("ts", "timestep"):
            first = np.rint(first.astype(float) * 1_000_000.0)
        return [int(value) for value in first]
    raise ValueError(f"no 51-frame timestamp/timestep metadata; keys={sorted(metadata)}")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--task-a-code", type=Path, required=True)
    args = p.parse_args()
    sys.path.insert(0, str(args.task_a_code))
    from eligibility_v1_0_1 import VERSION, ego_evaluation_eligibility

    rows = []
    for path in sorted((args.output / "scenarios").glob("*.pkl")):
        original = pickle.loads(path.read_bytes())
        timestamps = timestamps_us(original)
        result = ego_evaluation_eligibility(scenario_51(original), timestamps)
        rows.append({
            "scenario_file": path.name,
            "eligible": bool(result["eligible"]),
            "reasons": result["reasons"],
            "history_valid_frames": int(sum(result["history_valid_mask"])),
            "future_scoring_valid_frames": int(sum(result["future_scoring_mask"])),
            "future_scoring_frames": len(result["future_scoring_mask"]),
        })
    report = {
        "schema": "task-d-task-a-ego-smoke-evidence-v0.1",
        "release_gate": False,
        "task_a_module_version": VERSION,
        "payloads": len(rows),
        "eligible": sum(row["eligible"] for row in rows),
        "ineligible": sum(not row["eligible"] for row in rows),
        "rows": rows,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if rows else 2


if __name__ == "__main__":
    raise SystemExit(main())
