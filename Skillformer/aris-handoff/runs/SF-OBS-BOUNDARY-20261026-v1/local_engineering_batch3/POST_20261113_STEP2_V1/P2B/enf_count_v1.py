# -*- coding: utf-8 -*-
"""C10 counting core: non-finite V0 predictions per checkpoint (package 2b; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 8,
design PASS CODEX_REVIEW_ATTEMPT20, review round 1 B1).

trainer v8's `evaluate` is NOT used: it raises at the first batch with a non-finite prediction or a non-finite running
ADE. This loop visits every V0 record, computes no ADE, and counts records with any non-finite predicted coordinate.
The frozen trainer is unchanged. Model construction, checkpoint loading, pack_inputs, EVAL_BATCH and the V0 record
order are the caller's (the server worker reuses trainer v8 / native v4 / formal_data_load_v5 unchanged); this module
is pure apart from torch, which it receives through the predict callable's tensors.

- count_target(predict, inputs, n_records, batch_size): for start in range(0, N, batch_size), including the final
  partial batch: prediction = predict(batch); bad_r = any(~isfinite(prediction_r)); add; continue whatever the count.
  Returns {numerator, denominator N, records_examined, proportion {exact "a/b", float}}; records_examined must equal N,
  otherwise UNEVALUABLE_INCOMPLETE_PASS.
- aggregate(targets): per category (PRODUCT, CALIBRATION_PREFIX_ONLY): evaluated count, numerator sum, denominator sum,
  pooled proportion (null when nothing was evaluated), the run ids with a non-zero numerator; unevaluable targets
  listed separately and never in a denominator.
The server gate and worker (stage purpose enf_readonly_eval, V0-only authorization) are a separate later piece; they
call these two functions.
"""
from __future__ import annotations

from fractions import Fraction

CATEGORIES = ("PRODUCT", "CALIBRATION_PREFIX_ONLY")
UNEVALUABLE = ("UNEVALUABLE_PIN_MISMATCH", "UNEVALUABLE_INCOMPLETE_PASS", "UNEVALUABLE_ERROR",
               "UNEVALUABLE_NO_CHECKPOINT", "UNEVALUABLE_NOT_STARTED")
SCHEMA_REPORT = "skillformer_nonfinite_v0_report_v1"


class CountError(ValueError):
    pass


def _require(ok, message):
    if not ok:
        raise CountError(message)


def _proportion(numerator, denominator):
    if denominator == 0:
        return None
    exact = Fraction(numerator, denominator)
    return {"exact": "%d/%d" % (exact.numerator, exact.denominator), "float": numerator / denominator}


def count_target(predict, inputs, n_records, batch_size):
    """Count records with any non-finite predicted coordinate over all N records. `predict(batch)` returns a tensor
    whose first dimension is the batch's record count; `inputs` supports slicing and len() == N."""
    import torch
    _require(type(n_records) is int and n_records > 0 and len(inputs) == n_records, "the V0 record count differs")
    _require(type(batch_size) is int and batch_size > 0, "batch size must be a positive int")
    bad = examined = 0
    with torch.no_grad():
        for start in range(0, n_records, batch_size):
            batch = inputs[start:start + batch_size]
            prediction = predict(batch)
            _require(prediction.shape[0] == len(batch), "prediction rows differ from the batch")
            flags = (~torch.isfinite(prediction)).reshape(len(batch), -1).any(dim=1)
            bad += int(flags.sum().item())
            examined += len(batch)
    if examined != n_records:
        return {"status": "UNEVALUABLE_INCOMPLETE_PASS", "records_examined": examined, "denominator": n_records}
    return {"status": "EVALUATED", "numerator": bad, "denominator": n_records, "records_examined": examined,
            "proportion": _proportion(bad, n_records)}


def aggregate(targets):
    """`targets` = {run_id: {category, status, numerator?, denominator?, reason?}}. Returns the report body."""
    _require(isinstance(targets, dict), "targets are not an object")
    out = {category: {"evaluated": 0, "numerator": 0, "denominator": 0, "pooled_proportion": None,
                      "nonzero_runs": []} for category in CATEGORIES}
    unevaluable = {}
    for run_id in sorted(targets):
        item = targets[run_id]
        _require(isinstance(item, dict), "a target is not an object")
        if item.get("status") == "EVALUATED":
            category = item.get("category")
            _require(category in CATEGORIES, "an evaluated target has no category")
            _require(type(item.get("numerator")) is int and type(item.get("denominator")) is int
                     and 0 <= item["numerator"] <= item["denominator"] and item["denominator"] > 0,
                     "an evaluated target's counts are malformed")
            bucket = out[category]
            bucket["evaluated"] += 1
            bucket["numerator"] += item["numerator"]
            bucket["denominator"] += item["denominator"]
            if item["numerator"]:
                bucket["nonzero_runs"].append(run_id)
        else:
            _require(item.get("status") in UNEVALUABLE, "unknown target status")
            unevaluable[run_id] = {"status": item["status"], "category": item.get("category"),
                                   "reason": item.get("reason")}
    for bucket in out.values():
        bucket["pooled_proportion"] = _proportion(bucket["numerator"], bucket["denominator"])
    return {"schema": SCHEMA_REPORT, "categories": out, "unevaluable": unevaluable,
            "report_to_user": any(bucket["numerator"] > 0 for bucket in out.values())}
