# -*- coding: utf-8 -*-
"""S6 training v7 for the step-2 formal chain: trainer v6 plus explicit attention, gate-supplied learning rates,
typed failure classes and wall-clock training timestamps (FORMAL_GRID_CHAIN_DESIGN_V5, C2, the trainer part of C3,
and the E-det timing fields).

The training definition is v6's and is not copied: the sampler, clipping set, recorder statistics, snapshots and
replay are imported from v6. The functions below that v6 also has (build, preclip, apply_clip, check_after_update,
the training loop, finalization) perform the same numeric operations in the same order, so a v7 run is bitwise equal
to the v6 run with the same model configuration. Only the checks around those operations and the reports change.

1. Request resolution (`resolve_request`).
   - A diagnostic request (`diagnostic_variant` set) resolves exactly as in v6: the B/L/Q table, with
     `diagnostic_observation=True` and the two main arms required. If it also names `attention`, that must equal the
     variant's attention. It may not carry `registered_learning_rates`.
   - Every other request must:
     - name `attention` ("standard" or "qk_rms") explicitly;
     - not set `diagnostic_observation=True`;
     - carry `registered_learning_rates`, the non-empty list of learning rates the gate admitted for this run (the
       frozen grid, or the approved batch-E plan).
     `learning_rate` must be in that list, and every listed value must be in LEARNING_RATE_UNIVERSE, the union of all
     step-2 branch grids. v6 fell back to standard attention without a variant and fixed the grid in code; v7 does
     neither.
2. Failure classes. Every failure report has v6's keys plus `failure_class`, `failure_kind` and `failure_evidence`.
   - NUMERIC: raised only by the five registered numerical fail-stops, as `NumericFailure`. This is a BoundaryError,
     so callers' exit codes do not change. Kinds:
     - nonfinite_loss;
     - nonfinite_gradient_element;
     - nonfinite_total_norm_fp64;
     - nonfinite_parameter_or_optimizer_state;
     - nonfinite_v0_prediction: a non-finite prediction or ADE in the step-0 or a scheduled V0 evaluation.
   - OTHER: every other exception. Kinds, checked in this order:
     - time_or_authorization_limit: the caller's `check` raised, or a callback raised one of the two budget
       messages of `formal_training_boundary_v15.check_budget`;
     - interrupted;
     - gpu_out_of_memory;
     - host_out_of_memory;
     - io_error;
     - invalid_total_norm: an FP32 total norm that is NaN or -inf, or an FP64 norm that is not positive, while every
       gradient element is finite. This cannot happen with correct arithmetic, so it is not a registered numerical
       outcome;
     - configuration_or_contract: any other BoundaryError;
     - other_exception.
   - Evidence. Always has `update`, `phase`, `check` and `tensors`.
     - `tensors` lists per-tensor non-finite counts for the gradient and post-update kinds, and the non-finite
       per-parameter FP64 norms for the FP64 kind.
     - The V0 kind adds `nonfinite_records`, `records` and `ade_finite`.
     - The loss kind adds `loss`; the FP64 kind adds `total_norm_fp64`.
3. V0 evaluation (`evaluate`) is formal_s6_train_v2's evaluation with the same arithmetic. It also counts the records
   whose prediction holds a non-finite coordinate, and raises the NUMERIC kind instead of v2's generic error.
4. Timing. A successful result adds `training_started_at_utc` and `training_finished_at_utc`. These are UTC wall-clock
   times taken where the training loop starts (after the step-0 evaluation) and where it ends (before
   finalization). Batch E-det computes throughput from them. `training_seconds` stays as in v6.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
import time
from datetime import datetime, timezone

import torch

from formal_data_boundary_v3 import BoundaryError, require
from formal_native_model_v4 import SceneModel, pack_inputs
from formal_s6_train_v2 import measure_flops, paired_seed
from formal_s6_train_v6 import (MAX_NORM, EPS, VARIANTS, ResumableBatches, _position, attention_stats,  # noqa: F401
                                backend_settings, clipped_parameters, gradient_stats, model_variant,
                                nonfinite_report, parameter_update_stats, restore_snapshot, rng_state, snapshot,
                                tracked)

ATTENTIONS = ("standard", "qk_rms")
HEADS = ("raw_waypoint", "output_only_frozen_D", "joint_original")
LEARNING_RATE_UNIVERSE = (1e-5, 3e-5, 1e-4, 3e-4, 1e-3)
NUMERIC_KINDS = ("nonfinite_loss", "nonfinite_gradient_element", "nonfinite_total_norm_fp64",
                 "nonfinite_parameter_or_optimizer_state", "nonfinite_v0_prediction")
OTHER_KINDS = ("time_or_authorization_limit", "interrupted", "gpu_out_of_memory", "host_out_of_memory", "io_error",
               "invalid_total_norm", "configuration_or_contract", "other_exception")
BUDGET_MESSAGES = ("training time budget exceeded", "training authorization expired")
FAILURE_KEYS_V7 = ("failure_class", "failure_kind", "failure_evidence")


class NumericFailure(BoundaryError):
    """One of the five registered numerical fail-stops; `kind` and `evidence` go into the failure report."""

    def __init__(self, message, kind, evidence):
        super().__init__(message)
        if kind not in NUMERIC_KINDS or not {"update", "phase", "check", "tensors"} <= set(evidence):
            raise BoundaryError("malformed numeric failure: " + str(kind))
        self.kind, self.evidence = kind, evidence


class InvalidNorm(BoundaryError):
    """A total norm that finite gradient elements cannot produce (FP32 NaN or -inf; FP64 not positive)."""


def resolve_request(spec):
    """Return (learning_rate, attention, variant or None). Diagnostic requests resolve as in v6."""
    variant = spec.get("diagnostic_variant")
    if variant is not None:
        require(spec.get("diagnostic_observation") is True, "diagnostic variants require diagnostic_observation=True")
        require(variant in VARIANTS, "unregistered diagnostic variant")
        learning_rate, attention = VARIANTS[variant]
        require(spec["learning_rate"] == learning_rate, "diagnostic variant and learning rate disagree")
        require(spec["head"] in ("raw_waypoint", "output_only_frozen_D"), "diagnostic variants cover the two main arms")
        require(spec.get("attention", attention) == attention, "diagnostic variant and attention disagree")
        require("registered_learning_rates" not in spec, "a diagnostic request takes its learning rate from the variant")
        return learning_rate, attention, variant
    require(spec.get("diagnostic_observation") is not True, "diagnostic observation needs a diagnostic variant")
    attention = spec.get("attention")
    require(attention in ATTENTIONS, "a non-diagnostic request must name its attention explicitly")
    require(spec["head"] in HEADS, "unregistered head")
    rates = spec.get("registered_learning_rates")
    require(isinstance(rates, list) and len(rates) > 0 and len(set(rates)) == len(rates)
            and all(type(rate) is float and rate in LEARNING_RATE_UNIVERSE for rate in rates),
            "registered learning rates are missing or outside the step-2 grids")
    learning_rate = spec["learning_rate"]
    require(type(learning_rate) is float and learning_rate in rates, "learning rate is not registered for this run")
    return learning_rate, attention, None


def build(ns, config, spec, codec, device):
    """Model, optimizer and scheduler exactly as v6 builds them (seeded first), from the resolved request."""
    learning_rate, attention, _ = resolve_request(spec)
    paired_seed(spec["seed"], device)
    model = SceneModel(ns, config, spec["q"], spec["head"], codec, attention=attention).to(device)
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                  lr=learning_rate, weight_decay=1e-4, eps=1e-4)
    scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=learning_rate, total_steps=spec["updates"])
    return model, optimizer, scheduler


def evaluate(model, inputs, targets, device, check, update, phase):
    """formal_s6_train_v2.evaluate, same arithmetic, plus the count of records with a non-finite prediction."""
    model.eval()
    total, bad = 0.0, 0
    with torch.no_grad():
        for start in range(0, len(inputs), 32):
            check()
            prediction, _ = model.predict(pack_inputs(inputs[start:start + 32], device))
            truth = targets[start:start + 32].to(device)
            total += (prediction - truth).norm(dim=-1).mean(dim=-1).sum().item()
            bad += int((~torch.isfinite(prediction)).reshape(len(prediction), -1).any(dim=1).sum().item())
    require(len(inputs) > 0, "invalid V0 ADE")
    if bad or not math.isfinite(total):
        raise NumericFailure("nonfinite V0 prediction or ADE at update %d (%d of %d records)"
                             % (update, bad, len(inputs)), "nonfinite_v0_prediction",
                             {"update": update, "phase": phase, "check": "v0_prediction_and_ade_finite",
                              "tensors": [], "nonfinite_records": bad, "records": len(inputs),
                              "ade_finite": math.isfinite(total)})
    return total / len(inputs)


def preclip(model, optimizer, step, detail):
    """v6 preclip: the element check and the FP32 total norm, before any clipping."""
    parameters = clipped_parameters(model, optimizer)
    if parameters:
        finite = torch.stack([torch.isfinite(parameter.grad).all() for _, parameter in parameters])
        if not bool(finite.all()):
            rows = nonfinite_report([(name, parameter.grad) for name, parameter in parameters])
            detail["nonfinite_gradient_parameters"] = rows
            raise NumericFailure(f"nonfinite S6 gradient element at update {step}", "nonfinite_gradient_element",
                                 {"update": step, "phase": "clipping", "check": "gradient_elements_finite",
                                  "tensors": rows})
    grads = [parameter.grad for _, parameter in parameters]
    before = torch.nn.utils.get_total_norm(grads).item()
    return parameters, grads, before


def fp64_norms(grads):
    """Per-tensor FP64 gradient norms, as v6 computes them on the fallback path (separate so tests can inject)."""
    return [torch.linalg.vector_norm(grad.detach(), dtype=torch.float64) for grad in grads]


def apply_clip(parameters, grads, before, step, counts):
    """v6 clipping given the pre-clip FP32 norm; returns (step record, fallback event or None)."""
    if math.isfinite(before):
        torch.nn.utils.clip_grad_norm_([parameter for _, parameter in parameters], MAX_NORM,
                                       error_if_nonfinite=False)
        if before > MAX_NORM:
            counts["ordinary_clipped"] = counts.get("ordinary_clipped", 0) + 1
        return {"grad_norm_fp32": before, "clip_coefficient": min(1.0, MAX_NORM / (before + EPS)),
                "rescaled": False}, None
    if before != math.inf:
        raise InvalidNorm(f"invalid S6 total gradient norm at update {step}")
    norms = fp64_norms(grads)
    total = torch.linalg.vector_norm(torch.stack(norms)).item()
    if not math.isfinite(total):
        raise NumericFailure(
            f"nonfinite FP64 S6 gradient norm at update {step}", "nonfinite_total_norm_fp64",
            {"update": step, "phase": "clipping", "check": "total_norm_fp64_finite", "total_norm_fp64": repr(total),
             "tensors": [{"name": name, "norm_fp64": repr(norm.item())}
                         for (name, _), norm in zip(parameters, norms) if not math.isfinite(norm.item())]})
    if not total > 0:
        raise InvalidNorm(f"invalid FP64 S6 gradient norm at update {step}")
    coefficient = min(1.0, MAX_NORM / (total + EPS))
    with torch.no_grad():
        for grad in grads:
            grad.copy_((grad.to(torch.float64) * coefficient).to(grad.dtype))
    top = sorted(((name, norm.item()) for (name, _), norm in zip(parameters, norms)),
                 key=lambda pair: (-pair[1], pair[0]))[:10]
    event = {"update": step, "total_gradient_norm_fp32": "+inf", "total_gradient_norm_fp64": total,
             "clip_coefficient": coefficient,
             "top_parameter_norms": [{"parameter": name, "norm": norm} for name, norm in top]}
    return {"grad_norm_fp32": "+inf", "grad_norm_fp64": total, "clip_coefficient": coefficient,
            "rescaled": True}, event


def clip_s6_gradients(model, optimizer, step, counts, detail):
    """preclip + apply_clip as one call (replay and tests)."""
    parameters, grads, before = preclip(model, optimizer, step, detail)
    return apply_clip(parameters, grads, before, step, counts)


def check_after_update(model, optimizer, step, detail):
    """v6 rule: every trainable parameter and every floating AdamW state tensor (including `step`) must be finite.
    Reduced per device, because default AdamW keeps `step` on the CPU while moments live on the model device."""
    named = [(name, p.detach()) for name, p in model.named_parameters() if p.requires_grad]
    states = []
    for name, p in model.named_parameters():
        for key, value in optimizer.state.get(p, {}).items():
            if isinstance(value, torch.Tensor) and value.is_floating_point():
                states.append((name + ":" + key, value.detach()))
    by_device = {}
    for _, tensor in named + states:
        by_device.setdefault(tensor.device, []).append(torch.isfinite(tensor).all())
    if not all(bool(torch.stack(flags).all()) for flags in by_device.values()):
        bad = nonfinite_report(named + states)
        detail["nonfinite_after_update"] = bad
        raise NumericFailure("nonfinite parameter or AdamW state after update %d: %s"
                             % (step, [row["name"] for row in bad][:20]), "nonfinite_parameter_or_optimizer_state",
                             {"update": step, "phase": "after_update", "check": "parameters_and_adamw_state_finite",
                              "tensors": bad})


def classify(exc, progress):
    """(failure_class, failure_kind, failure_evidence) for the exception that ended the run."""
    if isinstance(exc, NumericFailure):
        return "NUMERIC", exc.kind, dict(exc.evidence)
    detail, phase = progress["detail"], progress["phase"]
    if phase == "training":  # the update being attempted; after the loop, the last one completed
        update = detail.get("update", progress["completed_updates"])
    elif phase == "finalization":
        update = progress["completed_updates"]
    else:
        update = 0 if phase == "step0_evaluation" else None
    evidence = {"update": update, "phase": detail.get("phase") or phase, "check": type(exc).__name__, "tensors": []}
    oom = getattr(torch.cuda, "OutOfMemoryError", ())
    message = str(exc)
    if exc is progress["check_exception"] or (type(exc) is BoundaryError and message in BUDGET_MESSAGES):
        kind = "time_or_authorization_limit"
    elif isinstance(exc, (KeyboardInterrupt, SystemExit)):
        kind = "interrupted"
    elif (oom and isinstance(exc, oom)) or (isinstance(exc, RuntimeError) and "CUDA out of memory" in message):
        kind = "gpu_out_of_memory"
    elif isinstance(exc, MemoryError) or (isinstance(exc, RuntimeError) and "DefaultCPUAllocator" in message):
        kind = "host_out_of_memory"
    elif isinstance(exc, OSError):
        kind = "io_error"
    elif isinstance(exc, InvalidNorm):
        kind = "invalid_total_norm"
    elif isinstance(exc, BoundaryError):
        kind = "configuration_or_contract"
    else:
        kind = "other_exception"
    return "OTHER", kind, evidence


def train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check, *,
             record_rescaled=None, on_validation=None, on_failure=None, recorder=None,
             diag_every=100, anomaly_norm=100.0, anomaly_gap=10, snapshot_every=960):
    seed, head, updates = (spec[key] for key in ("seed", "head", "updates"))
    require(type(updates) is int and updates >= 20 and updates % 20 == 0,
            "U/20 must be an exact positive integer update interval")
    learning_rate, attention, variant = resolve_request(spec)
    require(recorder is not None or spec.get("diagnostic_observation") is not True,
            "a diagnostic run needs a recorder")
    record_ids = None
    if recorder is not None:
        record_ids = getattr(d0, "record_ids", None)
        require(record_ids is not None and len(record_ids) == len(d0), "diagnostics need D0 record IDs")
        require(type(diag_every) is int and diag_every > 0 and type(snapshot_every) is int and snapshot_every > 0,
                "diagnostic cadences must be positive integers")
    job_started = time.monotonic()
    validations, losses, rescaled_steps = [], [], []
    counts = {"ordinary_clipped": 0, "diagnostics": 0}
    progress = {"phase": "setup", "completed_updates": 0, "detail": {}, "pre_step": None, "check_exception": None}
    state = {"accounting": None, "training_started": None, "step0_V0_ADE": None, "objects": None,
             "training_started_at_utc": None, "training_finished_at_utc": None}
    cuda_devices = [device.index or 0] if device.type == "cuda" else []

    def guarded():
        try:
            check()
        except BaseException as exc:
            progress["check_exception"] = exc
            raise

    try:
        guarded()
        model, optimizer, scheduler = build(ns, config, spec, codec, device)
        progress["phase"] = "flops_measurement"
        indices = [i % len(d0) for i in range(32)]
        state["accounting"] = measure_flops(model, pack_inputs([d0[i] for i in indices], device),
                                            d0_targets[indices].to(device), guarded)
        if recorder is not None:
            progress["phase"] = "step0_evaluation"
            with torch.random.fork_rng(devices=cuda_devices):
                state["step0_V0_ADE"] = evaluate(model, v0, v0_targets, device, guarded, 0, "step0_evaluation")
            model.train()
            ids_raw = json.dumps(list(record_ids), separators=(",", ":")).encode("utf-8")
            recorder.diagnostic({"kind": "step0_V0", "update": 0, "V0_ADE": state["step0_V0_ADE"],
                                 "variant": variant, "attention": attention,
                                 "d0_record_ids": {"count": len(record_ids),
                                                   "sha256": hashlib.sha256(ids_raw).hexdigest()}})
        sampler = ResumableBatches(len(d0), 32)
        state["objects"] = (model, optimizer, scheduler, sampler)
        best_box = {"best": float("inf"), "best_step": None, "best_state": None}
        progress["phase"] = "training"
        state["training_started"] = time.monotonic()
        state["training_started_at_utc"] = datetime.now(timezone.utc).isoformat()
        _loop(model, optimizer, scheduler, sampler, d0, d0_targets, v0, v0_targets, updates, device, guarded,
              losses, validations, rescaled_steps, counts, progress, record_rescaled, on_validation, best_box,
              recorder, record_ids, cuda_devices, diag_every, anomaly_norm, anomaly_gap, snapshot_every)
        state["training_finished_at_utc"] = datetime.now(timezone.utc).isoformat()
        progress["phase"] = "finalization"
        return _finish(model, device, guarded, state, updates, spec, seed, head, learning_rate, attention, variant,
                       rescaled_steps, counts, best_box, validations, losses)
    except BaseException as exc:
        now = time.monotonic()
        detail = dict(progress["detail"])
        try:
            failure_class, failure_kind, evidence = classify(exc, progress)
        except Exception as classify_error:  # never mask the original failure; OTHER is reported, not retried
            failure_class, failure_kind = "OTHER", "other_exception"
            evidence = {"update": None, "phase": progress["phase"], "tensors": [],
                        "check": "classification_failed: " + str(classify_error)[:200]}
        report = {"error": str(exc)[:2000], "phase": progress["phase"],
                  "last_completed_update": progress["completed_updates"], "scheduler_horizon": updates,
                  "losses": losses, "validations": validations,
                  "rescaled_steps": rescaled_steps, "rescaled_count": len(rescaled_steps),
                  "ordinary_clip_count": counts["ordinary_clipped"], "accounting": state["accounting"],
                  "step0_V0_ADE": state["step0_V0_ADE"], "diagnostic_variant": variant, "attention": attention,
                  "failure_detail": detail,
                  "training_seconds": None if state["training_started"] is None else now - state["training_started"],
                  "job_seconds": now - job_started,
                  "failure_class": failure_class, "failure_kind": failure_kind, "failure_evidence": evidence}
        errors = []
        if recorder is not None:
            def failure_row():
                recorder.diagnostic({"kind": "failure", **{k: v for k, v in report.items()
                                                           if k not in ("losses", "validations", "rescaled_steps")}})

            def failure_snapshot():
                pre = progress["pre_step"]
                if state["objects"] is None or pre is None or "update" not in detail:
                    return
                model, optimizer, scheduler, _ = state["objects"]
                payload = snapshot(model, optimizer, scheduler, pre["sampler"], pre["rng"],
                                   progress["completed_updates"], "failure", _position(detail.get("phase")))
                payload.update(failing_update=detail["update"], failing_batch=detail.get("batch"),
                               failing_phase=detail.get("phase"))
                recorder.snapshot("failure", payload)

            for label, action in (("failure_row", failure_row), ("failure_snapshot", failure_snapshot),
                                  ("flush", recorder.flush)):
                try:
                    action()
                except Exception as record_error:  # never mask the original training failure
                    errors.append({"step": label, "error": str(record_error)[:500]})
                    print("diagnostic %s could not be written: %s" % (label, str(record_error)[:500]),
                          file=sys.stderr)
        report["recording_errors"] = errors
        if on_failure is not None:
            try:
                on_failure(report)
            except Exception as record_error:
                print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)
        raise


def _loop(model, optimizer, scheduler, sampler, d0, d0_targets, v0, v0_targets, updates, device, check,
          losses, validations, rescaled_steps, counts, progress, record_rescaled, on_validation, box,
          recorder, record_ids, cuda_devices, diag_every, anomaly_norm, anomaly_gap, snapshot_every):
    last_anomaly = -anomaly_gap
    for step in range(1, updates + 1):
        progress["pre_step"] = None
        detail = progress["detail"]
        detail.clear()
        detail.update(update=step, phase="pre_step_check")
        check()
        model.train()
        if recorder is not None:
            # Same instant for RNG and sampler: before this update draws its batch or any dropout mask.
            progress["pre_step"] = {"rng": rng_state(cuda_devices), "sampler": sampler.state()}
        detail.update(update=step, phase="drawing")
        batch = next(sampler)
        rate_used = optimizer.param_groups[0]["lr"]
        beta1_used = optimizer.param_groups[0]["betas"][0]
        detail.update(phase="forward", batch=list(batch), learning_rate_used=rate_used, beta1_used=beta1_used)
        if record_ids is not None:
            detail["record_ids"] = [record_ids[i] for i in batch]
        packed = pack_inputs([d0[i] for i in batch], device)
        truth = d0_targets[batch].to(device)
        optimizer.zero_grad(set_to_none=True)
        loss = model.loss(packed, truth)
        loss_value = loss.item()
        detail["loss"] = loss_value if math.isfinite(loss_value) else repr(loss_value)
        if not math.isfinite(loss_value):
            raise NumericFailure("nonfinite S6 loss", "nonfinite_loss",
                                 {"update": step, "phase": "forward", "check": "loss_finite", "tensors": [],
                                  "loss": repr(loss_value)})
        detail["phase"] = "backward"
        loss.backward()
        detail["phase"] = "clipping"
        parameters, grads, before = preclip(model, optimizer, step, detail)
        scheduled = recorder is not None and step % diag_every == 0
        anomaly = (recorder is not None and not scheduled and step - last_anomaly >= anomaly_gap
                   and (not math.isfinite(before) or before > anomaly_norm))
        diagnose = scheduled or anomaly
        grad_stats = gradient_stats(model, optimizer) if diagnose else None  # before any clipping or rescaling
        row, event = apply_clip(parameters, grads, before, step, counts)
        if event is not None:
            rescaled_steps.append(event)
            if record_rescaled is not None:
                record_rescaled(event)
        weights_before = {name: p.detach().clone() for name, p in tracked(model)} if diagnose else None
        detail["phase"] = "optimizer_step"
        optimizer.step()
        detail["phase"] = "optimizer_stepped"
        scheduler.step()
        detail["phase"] = "scheduler_stepped"
        check_after_update(model, optimizer, step, detail)
        detail["phase"] = "checked"
        losses.append({"update": step, "loss": loss_value, "learning_rate_used": rate_used,
                       "beta1_used": beta1_used})
        progress["completed_updates"] = step
        if recorder is not None:
            recorder.step({"update": step, "loss": loss_value, "learning_rate_used": rate_used,
                           "beta1_used": beta1_used, **row, "batch": list(batch)})
        if diagnose:
            if anomaly:
                last_anomaly = step
            counts["diagnostics"] += 1
            recorder.diagnostic({"kind": "scheduled" if scheduled else "anomaly", "update": step,
                                 "grad_norm_fp32": row["grad_norm_fp32"], "rescaled": row["rescaled"],
                                 "gradients": grad_stats,
                                 "parameters": parameter_update_stats(weights_before, model, optimizer),
                                 "attention": attention_stats(model, packed)})
        if step % (updates // 20) == 0:
            detail["phase"] = "validation"
            value = evaluate(model, v0, v0_targets, device, check, step, "validation")
            validations.append({"update": step, "V0_ADE": value})
            improved = value < box["best"]
            if improved:
                box["best"], box["best_step"] = value, step
                box["best_state"] = {key: value.detach().cpu().clone() for key, value in model.state_dict().items()}
            if on_validation is not None:
                on_validation({"validations": [dict(item) for item in validations], "best_update": box["best_step"],
                               "best_V0_ADE": box["best"], "rescaled_count": len(rescaled_steps),
                               "ordinary_clip_count": counts["ordinary_clipped"]},
                              box["best_state"] if improved else None)
            if recorder is not None:
                recorder.diagnostic({"kind": "validation", "update": step, "V0_ADE": value})
        if recorder is not None and step % snapshot_every == 0:
            recorder.snapshot("rolling", snapshot(model, optimizer, scheduler, sampler.state(),
                                                  rng_state(cuda_devices), step, "rolling", "boundary"))
    progress["detail"].clear()
    progress["pre_step"] = None


def _finish(model, device, check, state, updates, spec, seed, head, learning_rate, attention, variant,
            rescaled_steps, counts, box, validations, losses):
    check()
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    accounting = state["accounting"]
    accounting.update(actual_updates=updates, training_flops_proxy=accounting["fixed_batch_forward_backward_flops"] * updates)
    return box["best_state"], {
        "seed": seed, "q": spec["q"], "head": head, "learning_rate": learning_rate,
        "actual_updates": updates, "batch_size": 32, "precision": "fp32",
        "optimizer": "AdamW(weight_decay=1e-4,eps=1e-4)", "gradient_clip": MAX_NORM,
        "initialization": "captured original init_weights (native v3 rule, native v4 model), frozen codec untouched",
        "attention": attention, "diagnostic_variant": variant,
        "diagnostic_observation": spec.get("diagnostic_observation", False),
        "step0_V0_ADE": state["step0_V0_ADE"], "diagnostic_records": counts["diagnostics"],
        "scheduler_horizon": updates, "ordinary_clip_count": counts["ordinary_clipped"],
        "gradient_norm_rescaled_count": len(rescaled_steps), "gradient_norm_rescaled_steps": rescaled_steps,
        "scheduler": "OneCycleLR(max_lr=learning_rate,total_steps=U)",
        "best_update": box["best_step"], "best_V0_ADE": box["best"], "validations": validations,
        "losses": losses, "accounting": accounting,
        "training_seconds": time.monotonic() - state["training_started"],
        "training_started_at_utc": state["training_started_at_utc"],
        "training_finished_at_utc": state["training_finished_at_utc"],
        "shared_resource_timing": spec["shared_resource_timing"]}
