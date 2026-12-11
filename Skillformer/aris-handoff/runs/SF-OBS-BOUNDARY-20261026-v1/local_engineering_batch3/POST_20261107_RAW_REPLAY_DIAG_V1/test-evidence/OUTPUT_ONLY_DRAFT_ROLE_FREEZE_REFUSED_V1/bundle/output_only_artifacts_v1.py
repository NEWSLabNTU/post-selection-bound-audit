"""Checks for trainer v4's optional zeroed-gradient log and output_only result."""
from __future__ import annotations

import json
import math

from a4_action_wire_v3 import canonical, digest, require

LOG = "gradient_norm_zeroed.jsonl"
LOG_PATH = "training/" + LOG
PRODUCTS = ("checkpoint.pt", "provenance.json", "completion.json")
FAILURE_LOG_CAP = 44 << 20
LOG_SCOPE = ("read training/gradient_norm_zeroed.jsonl as optional raw evidence within the "
             "approved output and readback caps")


def validate_events(raw, updates):
    require(raw and raw.endswith(b"\n"), "zeroed-gradient log is incomplete")
    events = []
    last = 0
    for line in raw.splitlines(keepends=True):
        event = json.loads(line)
        require(set(event) == {"update", "total_gradient_norm", "top_parameter_norms"}
                and line == canonical(event) and type(event["update"]) is int
                and last < event["update"] <= updates and event["total_gradient_norm"] == "+inf",
                "zeroed-gradient event differs")
        norms = event["top_parameter_norms"]
        require(isinstance(norms, list) and 1 <= len(norms) <= 10, "zeroed-gradient top-ten evidence differs")
        require(all(set(item) == {"parameter", "norm"} and isinstance(item["parameter"], str)
                    and item["parameter"] and type(item["norm"]) in (float, int)
                    and math.isfinite(item["norm"]) and item["norm"] >= 0 for item in norms)
                and len({item["parameter"] for item in norms}) == len(norms)
                and norms == sorted(norms, key=lambda item: (-item["norm"], item["parameter"])),
                "zeroed-gradient parameter evidence differs")
        last = event["update"]
        events.append(event)
    return events


def validate_log(provenance, raw):
    result = provenance["result"]
    count = result["gradient_norm_zeroed_count"]
    events, pin = result["gradient_norm_zeroed_steps"], result["gradient_norm_zeroed_log"]
    require(type(count) is int and count >= 0 and isinstance(events, list) and len(events) == count,
            "zeroed-gradient count differs")
    if count == 0:
        require(raw is None and pin is None, "unexpected zeroed-gradient log")
        return
    require(raw is not None and pin == {"name": LOG, "bytes": len(raw), "sha256": digest(raw)}
            and validate_events(raw, result["actual_updates"]) == events,
            "zeroed-gradient log/provenance differs")


def validate_curve(result, spec):
    updates = spec["updates"]
    validations = result["validations"]
    require(result["actual_updates"] == updates and result["head"] == spec["head"] == "output_only_frozen_D"
            and all(result[key] == spec[key] for key in ("q", "seed", "learning_rate"))
            and result["batch_size"] == 32 and result["precision"] == "fp32"
            and [item["update"] for item in validations] == list(range(updates // 20, updates + 1, updates // 20))
            and all(type(item["V0_ADE"]) in (int, float) and math.isfinite(item["V0_ADE"])
                    and item["V0_ADE"] >= 0 for item in validations), "output_only V0 curve or training identity differs")
    best = min(validations, key=lambda item: item["V0_ADE"])
    require(best["update"] == result["best_update"] and best["V0_ADE"] == result["best_V0_ADE"],
            "output_only checkpoint does not match the registered V0 selection")
