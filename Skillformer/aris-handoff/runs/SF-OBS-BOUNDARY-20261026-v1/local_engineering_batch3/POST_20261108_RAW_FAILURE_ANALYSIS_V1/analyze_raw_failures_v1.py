# -*- coding: utf-8 -*-
"""Local, read-only comparison of the three failed A4 raw runs (no server, no training).

Inputs are the returned evidence files already on disk; each is pinned by SHA-256 in the output. Prints one JSON
report. Nothing here changes the contract, the preregistration or any run record.
"""
from __future__ import annotations

import collections
import hashlib
import json
import math
import statistics
import sys
from pathlib import Path

BATCH3 = Path(__file__).resolve().parents[1]
R1 = BATCH3 / "POST_20261106_DETACHED_LAUNCH_V1/A4_ACTIONS/a4_raw_diag_readback_20261107_v1/ATTEMPT1/RETURNED"
R2 = BATCH3 / "POST_20261107_RAW_REPLAY_DIAG_V1/A4_ACTIONS/a4_raw_readback_20261107_v1/ATTEMPT2/RETURNED"
R3 = BATCH3 / "POST_20261108_STABILIZED_DEPLOY_V1/A4_ACTIONS/a4_raw_readback_20261108_v1/ATTEMPT1/RETURNED"
FILES = {
    "R1_progress": R1 / "progress/progress.jsonl", "R1_nonfinite": R1 / "progress/nonfinite.json",
    "R1_request": R1 / "training_request.json", "R2_zeroed": R2 / "training/gradient_norm_zeroed.jsonl",
    "R2_request": R2 / "training_request.json", "R2_stderr": R2 / "stderr.bin",
    "R3_failure": R3 / "training/prefix/failure_record.json", "R3_prefix": R3 / "training/prefix/prefix_curve.json",
    "R3_rescaled": R3 / "training/gradient_norm_rescaled.jsonl", "R3_request": R3 / "training_request.json",
}
H, PEAK = 19200, 3e-4


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def onecycle_lr(step):
    """torch OneCycleLR defaults (pct_start 0.3, cos, div 25, final_div 1e4) with total_steps H; lr used at `step`."""
    initial, minimum = PEAK / 25, PEAK / 25 / 1e4
    up_end = 0.3 * H - 1
    i = step - 1
    if i <= up_end:
        pct = i / up_end
        return initial + (PEAK - initial) * (1 - math.cos(math.pi * pct)) / 2
    pct = (i - up_end) / (H - 1 - up_end)
    return PEAK + (minimum - PEAK) * (1 - math.cos(math.pi * pct)) / 2


def top_counter(events, k=1):
    count = collections.Counter()
    for e in events:
        for row in e["top_parameter_norms"][:k]:
            count[row["parameter"]] += 1
    return count.most_common(8)


def main():
    report = {"inputs": {name: {"path": str(p.relative_to(BATCH3)), "sha256": sha(p)} for name, p in FILES.items()}}

    # identical registered hyperparameters?
    req = {k: json.loads(FILES[k + "_request"].read_bytes())["training"] for k in ("R1", "R2", "R3")}
    report["training_fields_identical"] = len({json.dumps(v, sort_keys=True) for v in req.values()}) == 1
    report["training_fields"] = req["R3"]

    # R1: every 100 updates plus validations
    rows = jsonl(FILES["R1_progress"])
    ups = [r for r in rows if r["event"] == "update"]
    vals = [r for r in rows if r["event"] == "validation"]
    big = [r["step"] for r in ups + vals if isinstance(r["gradient_norm_before_clip"], float)
           and r["gradient_norm_before_clip"] > 100]
    report["R1"] = {
        "init": "PyTorch defaults (formal_native_model_v2)", "failure": rows[-1],
        "validations": [(r["step"], round(r["V0_ADE"], 4)) for r in vals],
        "sampled_norm_over_100_steps": big,
        "sampled_norm_median_by_phase": {
            "1-2000": statistics.median(r["gradient_norm_before_clip"] for r in ups if r["step"] <= 2000),
            "2001-5760": statistics.median(r["gradient_norm_before_clip"] for r in ups if 2000 < r["step"] <= 5760),
            "5761-12000": statistics.median(r["gradient_norm_before_clip"] for r in ups if 5760 < r["step"] <= 12000)},
        "sampled_loss": {s: round(next(r["loss"] for r in ups if r["step"] == s), 4)
                         for s in (100, 500, 1000, 2000, 4000, 5700, 5800, 8000, 12000, 14000)},
        "lr_at_failure": onecycle_lr(14676),
    }

    # R2: zeroed (FP32 total-norm overflow) steps
    zeroed = jsonl(FILES["R2_zeroed"])
    steps = [z["update"] for z in zeroed]
    report["R2"] = {
        "init": "PyTorch defaults (formal_native_model_v2)",
        "stderr_last_line": FILES["R2_stderr"].read_text(encoding="utf-8").strip().splitlines()[-1],
        "zeroed_events": len(steps), "first_zeroed": steps[0], "last_zeroed": steps[-1],
        "share_of_steps_zeroed_from_first": round(len(steps) / (steps[-1] - steps[0] + 1), 4),
        "lr_at_first_zeroed": onecycle_lr(steps[0]),
        "top1_parameter_counts": top_counter(zeroed), "top3_parameter_counts": top_counter(zeroed, 3),
        "validation_curve": "not retained (trainer v4 kept it in memory only)",
    }

    # R3
    fail = json.loads(FILES["R3_failure"].read_bytes())
    losses = [x["loss"] for x in fail["losses"]]
    lrs = [x["learning_rate_used"] for x in fail["losses"]]
    med = lambda a, b: statistics.median(losses[a - 1:b])  # noqa: E731
    onset = next(s for s in range(1001, len(losses) - 20)
                 if statistics.median(losses[s - 1:s + 19]) > 3 * statistics.median(losses[s - 201:s - 1]))
    resc = jsonl(FILES["R3_rescaled"])
    report["R3"] = {
        "init": "original WayformerPL init_weights (formal_native_model_v3)",
        "error": fail["error"], "last_completed_update": fail["last_completed_update"],
        "validations": [(v["update"], round(v["V0_ADE"], 4)) for v in fail["validations"]],
        "ordinary_clip_count": fail["ordinary_clip_count"],
        "loss_median_windows": {"1-100": med(1, 100), "401-500": med(401, 500), "901-1000": med(901, 1000),
                                "1901-2000": med(1901, 2000), "3901-4000": med(3901, 4000),
                                "5601-5700": med(5601, 5700), "5801-5900": med(5801, 5900)},
        "divergence_onset_update": onset, "lr_at_onset": lrs[onset - 1],
        "peak_lr_update": 1 + max(range(len(lrs)), key=lambda i: lrs[i]), "lr_check_vs_formula":
            max(abs(lrs[i] - onecycle_lr(i + 1)) for i in range(len(lrs))),
        "rescaled_first": resc[0]["update"], "rescaled_last": resc[-1]["update"],
        "top1_parameter_counts": top_counter(resc), "top3_parameter_counts": top_counter(resc, 3),
    }
    # R1 versus R3 at matching sampled steps (R1 losses are single-batch samples)
    report["R1_vs_R3_loss"] = {s: [round(report["R1"]["sampled_loss"][s], 4), round(losses[s - 1], 4),
                                   round(med(max(1, s - 49), s + 50), 4)]
                               for s in (100, 500, 1000, 2000, 4000, 5700)}
    print(json.dumps(report, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
