# -*- coding: utf-8 -*-
"""S6 training v8 for the step-2 formal chain: trainer v7 with the NUMERIC-FIRST rule and the shared failure kinds
(package 1 round 2, 2026-11-13; Codex P1 round 1 findings 6 and 7; design P1_FIX_DESIGN_WORKFLOW_V1.json results[3]
and results[5], integration conflicts C6 and C17; ENGINEERING_DECISIONS_V1 decision 11).

The training arithmetic is v7's, and therefore v6's. v8 does not import formal_s6_train_v7: the functions that v7
defined (resolve_request, build, evaluate, preclip, fp64_norms, apply_clip, clip_s6_gradients, check_after_update,
_loop, _finish) are carried over here with the same numeric operations in the same order. Only Python control flow
around the checks, the failure evidence and the classification change, so a successful v8 run is bitwise equal to
the v7 (and v6) run with the same configuration. Because nothing is imported from v7, the training closure and the
stage pins can name formal_s6_train_v8.py instead of v7.

Changes against v7, and what each closes:

1. Shared failure kinds (finding 7, conflict C17).
   - NumericFailure, InvalidNorm, NUMERIC_KINDS, OTHER_KINDS and BUDGET_MESSAGES come from failure_kind_v1 (the same
     objects; no copies). NumericFailure keeps v7's constructor verbatim.
   - OTHER classification is failure_kind_v1.classify_exception (called through the module, so it is the single
     source the validators recompute with verify_kind). Its two memory rules are narrower than v7's: GPU OOM needs
     torch.OutOfMemoryError in the type chain with the anchored "CUDA out of memory" prefix; host OOM needs
     MemoryError. A RuntimeError("... CUDA out of memory ...") or a DefaultCPUAllocator RuntimeError is now
     other_exception (stop and report), not OOM evidence.
   - Import-time check: qualified(torch.cuda.OutOfMemoryError) must equal failure_kind_v1.GPU_OOM_TYPE
     ("torch.OutOfMemoryError"), and the class must be a RuntimeError subclass. A mismatch raises BoundaryError when
     this module is imported, which run v16/v17 does before any data load, so the run fails closed.

2. NUMERIC-FIRST (finding 6). Once a registered numerical fail-stop condition has been observed in a run, the run's
   failure record is class NUMERIC with that observation's kind and evidence, whatever exception later ends the run.
   - P0, immediate fail-stop. `evaluate` checks every 32-record V0 batch and raises at the first batch with a
     non-finite prediction coordinate or a non-finite running ADE sum. No budget check, callback, recorder write or
     further batch runs between the observation and the raise. The in-loop checks (loss, gradient elements, FP64
     total norm, parameters and AdamW state) already stopped at the first update; that is unchanged.
   - P1, latch first. `NumericLatch.observe` stores (kind, evidence) in one attribute assignment before any further
     fallible work, including the per-tensor evidence rows. The first observation wins. The evidence dict is the
     same object, so rows filled in afterwards appear in the latch; if building them fails, the latch still holds
     the observation with `tensors: []`. Every NumericFailure in v8 is created by `latch.fail` after observe.
   - P2, unobserved is not failure. A limit or any other exception that fires before an observation is OTHER. The
     trainer never does extra work past a limit to look for a numerical failure; an observation made on a unit of
     work that began within the limit is NUMERIC.
   - P3, positive evidence for OTHER. While a V0 scan (step-0 or scheduled validation) is in progress,
     progress['v0_scan'] = {update, phase, records, records_examined} counts the records examined so far, all
     finite. An OTHER failure inside the scan carries it as evidence key `v0_scan`. A NUMERIC V0 failure records
     records, records_examined (= failing_batch_start + that batch's size), nonfinite_records (within the failing
     batch only), ade_finite and failing_batch_start. This narrows v7's count: the full non-finite count of the
     failing state is no longer computed (disclosed design-text deviation, PACKAGE1_SPEC_V2).
   - P4 (the worker reserve before the hard kill) lives in run v17 (WORKER_RESERVE_SECONDS, decision 2), not here.

3. Classification precedence (classify), a total order:
     1. latched NUMERIC (evidence = latched evidence + ended_by = type(exc).__name__)
     2. a NumericFailure without a latch (defensive; v8 never raises one): NUMERIC with ended_by
     3-10. failure_kind_v1 OTHER rules: time_or_authorization_limit, interrupted, gpu_out_of_memory,
        host_out_of_memory, io_error, invalid_total_norm, configuration_or_contract, other_exception
   OTHER evidence is exactly {update, phase, check, tensors, exception_types, raised_by_check}, plus v0_scan while a
   V0 scan is in progress. `update` and `phase` are derived as in v7.
   raised_by_check is `exc is progress['check_exception']` (v7's identity-first rule, kept for parity: anything the
   caller's check raises is time_or_authorization_limit, which can only pre-empt OOM; conservative).

4. Fallback when classify itself raises (v7:335-338 analogue; reverses the reviewed test test_trainer7_v1.py:418-425,
   which the design flags for explicit reviewer acceptance):
   - latch set: NUMERIC from the latch + ended_by + classification_error (non-empty, at most 200 characters);
   - no latch: failure_kind_v1.fallback_evidence form {update, phase, check: "classification_failed", tensors: [],
     classification_error} (+ v0_scan), kind other_exception;
   - an error inside that fallback: the same fallback form with update None and the phase of progress. (v7 wrote
     check "classification_failed: <msg>", which failure_kind_v1.verify_kind refuses; v8 never writes that form.)
   The original exception is always re-raised.

5. Evidence completeness is NOT judged here. A latched gradient or post-update observation whose tensor rows could
   not be built is recorded as NUMERIC with tensors [] and ended_by naming the later exception; stabilization
   artifacts v8 refuses it ("numeric observation latched; tensor evidence incomplete"; decision 11), so the run is
   stop-and-report, never an infrastructure retry and never a Q-b trigger.

Public signature changes are keyword-only and come last, so v7 positional callers and spies keep working:
  evaluate(model, inputs, targets, device, check, update, phase, *, scan=None, latch=None)
  preclip(model, optimizer, step, detail, *, latch=None)
  apply_clip(parameters, grads, before, step, counts, *, latch=None)
  clip_s6_gradients(model, optimizer, step, counts, detail, *, latch=None)
  check_after_update(model, optimizer, step, detail, *, latch=None)
A missing latch (standalone, replay or test use) is replaced by a fresh local one. New helper fp64_rows (the FP64
per-tensor rows, separate so tests can inject a failure while building them) and check_oom_type (the import guard).
train_s6 keeps v7's signature, report keys and result keys.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
import time
from datetime import datetime, timezone

import torch

import failure_kind_v1 as failure_kind
from failure_kind_v1 import (BUDGET_MESSAGES, GPU_OOM_TYPE, NUMERIC_KINDS, OTHER_KINDS,  # noqa: F401
                             InvalidNorm, NumericFailure, fallback_evidence, qualified)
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
FAILURE_KEYS_V8 = ("failure_class", "failure_kind", "failure_evidence")
EVAL_BATCH = 32
CLASSIFICATION_ERROR_LIMIT = failure_kind.CLASSIFICATION_ERROR_LIMIT


def check_oom_type(cls):
    """Refuse a torch whose CUDA OOM class is not the one failure_kind_v1 names (finding 7)."""
    if not (isinstance(cls, type) and issubclass(cls, BaseException) and issubclass(cls, RuntimeError)
            and qualified(cls) == GPU_OOM_TYPE):
        raise BoundaryError("torch.cuda.OutOfMemoryError is not %s (got %r); the failure kinds would not match"
                            % (GPU_OOM_TYPE, None if not isinstance(cls, type) else qualified(cls)))
    return True


check_oom_type(getattr(torch.cuda, "OutOfMemoryError", None))  # import time, before any data load


class NumericLatch:
    """First registered numerical observation of a run, stored in one assignment (NUMERIC-FIRST, P1)."""

    __slots__ = ("value",)

    def __init__(self):
        self.value = None

    def observe(self, kind, evidence):
        """Latch (kind, evidence) unless an observation is already latched; return `evidence` (the same object)."""
        if self.value is None:
            self.value = (kind, evidence)
        return evidence

    def fail(self, message):
        """The NumericFailure for the latched observation (constructor as reviewed in v7)."""
        kind, evidence = self.value
        return NumericFailure(message, kind, evidence)


def resolve_request(spec):
    """Return (learning_rate, attention, variant or None). Same as v7 (diagnostic requests resolve as in v6)."""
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
    """Model, optimizer and scheduler exactly as v6/v7 build them (seeded first), from the resolved request."""
    learning_rate, attention, _ = resolve_request(spec)
    paired_seed(spec["seed"], device)
    model = SceneModel(ns, config, spec["q"], spec["head"], codec, attention=attention).to(device)
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                  lr=learning_rate, weight_decay=1e-4, eps=1e-4)
    scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=learning_rate, total_steps=spec["updates"])
    return model, optimizer, scheduler


def evaluate(model, inputs, targets, device, check, update, phase, *, scan=None, latch=None):
    """formal_s6_train_v2.evaluate, same arithmetic, with a per-batch numerical fail-stop (NUMERIC-FIRST P0/P1/P3).

    Per batch: check(), predict, add the batch ADE sum to the running total (v2's operation order), count the records
    with a non-finite prediction coordinate. If that count is positive or the running total is not finite, latch the
    observation and raise; nothing else runs in between. Otherwise scan['records_examined'] advances."""
    latch = NumericLatch() if latch is None else latch
    model.eval()
    require(len(inputs) > 0, "invalid V0 ADE")
    total = 0.0
    with torch.no_grad():
        for start in range(0, len(inputs), EVAL_BATCH):
            check()
            batch = inputs[start:start + EVAL_BATCH]
            prediction, _ = model.predict(pack_inputs(batch, device))
            truth = targets[start:start + EVAL_BATCH].to(device)
            total += (prediction - truth).norm(dim=-1).mean(dim=-1).sum().item()
            bad = int((~torch.isfinite(prediction)).reshape(len(prediction), -1).any(dim=1).sum().item())
            examined = start + len(batch)
            if bad or not math.isfinite(total):
                latch.observe("nonfinite_v0_prediction",
                              {"update": update, "phase": phase, "check": "v0_prediction_and_ade_finite",
                               "tensors": [], "records": len(inputs), "records_examined": examined,
                               "nonfinite_records": bad, "ade_finite": math.isfinite(total),
                               "failing_batch_start": start})
                raise latch.fail("nonfinite V0 prediction or ADE at update %d (%d non-finite records in the batch "
                                 "at %d; %d of %d records examined)" % (update, bad, start, examined, len(inputs)))
            if scan is not None:
                scan["records_examined"] = examined
    return total / len(inputs)


def preclip(model, optimizer, step, detail, *, latch=None):
    """v6/v7 preclip: the element check and the FP32 total norm, before any clipping. Latches before the rows."""
    latch = NumericLatch() if latch is None else latch
    parameters = clipped_parameters(model, optimizer)
    if parameters:
        finite = torch.stack([torch.isfinite(parameter.grad).all() for _, parameter in parameters])
        if not bool(finite.all()):
            evidence = latch.observe("nonfinite_gradient_element",
                                     {"update": step, "phase": "clipping", "check": "gradient_elements_finite",
                                      "tensors": []})
            rows = nonfinite_report([(name, parameter.grad) for name, parameter in parameters])
            detail["nonfinite_gradient_parameters"] = rows
            evidence["tensors"] = rows
            raise latch.fail(f"nonfinite S6 gradient element at update {step}")
    grads = [parameter.grad for _, parameter in parameters]
    before = torch.nn.utils.get_total_norm(grads).item()
    return parameters, grads, before


def fp64_norms(grads):
    """Per-tensor FP64 gradient norms, as v6 computes them on the fallback path (separate so tests can inject)."""
    return [torch.linalg.vector_norm(grad.detach(), dtype=torch.float64) for grad in grads]


def fp64_rows(parameters, norms):
    """Evidence rows for the non-finite per-tensor FP64 norms (v7's comprehension; separate so tests can inject)."""
    return [{"name": name, "norm_fp64": repr(norm.item())}
            for (name, _), norm in zip(parameters, norms) if not math.isfinite(norm.item())]


def apply_clip(parameters, grads, before, step, counts, *, latch=None):
    """v6/v7 clipping given the pre-clip FP32 norm; returns (step record, fallback event or None)."""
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
        latch = NumericLatch() if latch is None else latch
        evidence = latch.observe("nonfinite_total_norm_fp64",
                                 {"update": step, "phase": "clipping", "check": "total_norm_fp64_finite",
                                  "total_norm_fp64": repr(total), "tensors": []})
        evidence["tensors"] = fp64_rows(parameters, norms)
        raise latch.fail(f"nonfinite FP64 S6 gradient norm at update {step}")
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


def clip_s6_gradients(model, optimizer, step, counts, detail, *, latch=None):
    """preclip + apply_clip as one call (replay and tests), sharing one latch."""
    latch = NumericLatch() if latch is None else latch
    parameters, grads, before = preclip(model, optimizer, step, detail, latch=latch)
    return apply_clip(parameters, grads, before, step, counts, latch=latch)


def check_after_update(model, optimizer, step, detail, *, latch=None):
    """v6/v7 rule: every trainable parameter and every floating AdamW state tensor (including `step`) must be finite.
    Reduced per device, because default AdamW keeps `step` on the CPU while moments live on the model device.
    Latches before the per-tensor report is built."""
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
        latch = NumericLatch() if latch is None else latch
        evidence = latch.observe("nonfinite_parameter_or_optimizer_state",
                                 {"update": step, "phase": "after_update",
                                  "check": "parameters_and_adamw_state_finite", "tensors": []})
        bad = nonfinite_report(named + states)
        detail["nonfinite_after_update"] = bad
        evidence["tensors"] = bad
        raise latch.fail("nonfinite parameter or AdamW state after update %d: %s"
                         % (step, [row["name"] for row in bad][:20]))


def _where(progress):
    """(update, phase) of the failure, derived as in v7:241-248."""
    detail, phase = progress["detail"], progress["phase"]
    if phase == "training":  # the update being attempted; after the loop, the last one completed
        update = detail.get("update", progress["completed_updates"])
    elif phase == "finalization":
        update = progress["completed_updates"]
    else:
        update = 0 if phase == "step0_evaluation" else None
    return update, detail.get("phase") or phase


def _classification_error(error):
    return str(error)[:CLASSIFICATION_ERROR_LIMIT] or type(error).__name__


def classify(exc, progress):
    """(failure_class, failure_kind, failure_evidence) for the exception that ended the run. Latch first."""
    latched = progress["latch"].value
    if latched is not None:
        kind, evidence = latched
        return "NUMERIC", kind, dict(evidence, ended_by=type(exc).__name__)
    failure_class, kind, core, _ = failure_kind.classify_exception(
        exc, raised_by_check=exc is progress["check_exception"])
    if failure_class == "NUMERIC":  # defensive: a NumericFailure that did not pass through the latch
        return "NUMERIC", kind, dict(core, ended_by=type(exc).__name__)
    update, phase = _where(progress)
    evidence = {"update": update, "phase": phase}
    evidence.update(core)
    if progress["v0_scan"] is not None:
        evidence["v0_scan"] = dict(progress["v0_scan"])
    return "OTHER", kind, evidence


def _fallback(exc, progress, classify_error):
    """Failure fields when classify raised: NUMERIC from the latch if set, else the failure_kind_v1 fallback form."""
    try:
        latched = progress["latch"].value
        if latched is not None:
            kind, evidence = latched
            return "NUMERIC", kind, dict(evidence, ended_by=type(exc).__name__,
                                         classification_error=_classification_error(classify_error))
        update, phase = _where(progress)
        return "OTHER", "other_exception", fallback_evidence(update, phase, classify_error, progress["v0_scan"])
    except Exception as fallback_error:  # last resort; never masks the original failure
        return "OTHER", "other_exception", {"update": None, "phase": progress.get("phase"),
                                            "check": failure_kind.FALLBACK_CHECK, "tensors": [],
                                            "classification_error": _classification_error(fallback_error)}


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
    progress = {"phase": "setup", "completed_updates": 0, "detail": {}, "pre_step": None, "check_exception": None,
                "latch": NumericLatch(), "v0_scan": None}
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
            progress["v0_scan"] = {"update": 0, "phase": "step0_evaluation", "records": len(v0),
                                   "records_examined": 0}
            progress["phase"] = "step0_evaluation"
            with torch.random.fork_rng(devices=cuda_devices):
                state["step0_V0_ADE"] = evaluate(model, v0, v0_targets, device, guarded, 0, "step0_evaluation",
                                                 scan=progress["v0_scan"], latch=progress["latch"])
                progress["v0_scan"] = None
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
            failure_class, failure_kind_, evidence = classify(exc, progress)
        except Exception as classify_error:  # never mask the original failure; the latch still wins
            failure_class, failure_kind_, evidence = _fallback(exc, progress, classify_error)
        report = {"error": str(exc)[:failure_kind.MESSAGE_LIMIT], "phase": progress["phase"],
                  "last_completed_update": progress["completed_updates"], "scheduler_horizon": updates,
                  "losses": losses, "validations": validations,
                  "rescaled_steps": rescaled_steps, "rescaled_count": len(rescaled_steps),
                  "ordinary_clip_count": counts["ordinary_clipped"], "accounting": state["accounting"],
                  "step0_V0_ADE": state["step0_V0_ADE"], "diagnostic_variant": variant, "attention": attention,
                  "failure_detail": detail,
                  "training_seconds": None if state["training_started"] is None else now - state["training_started"],
                  "job_seconds": now - job_started,
                  "failure_class": failure_class, "failure_kind": failure_kind_, "failure_evidence": evidence}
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
    latch = progress["latch"]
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
            latch.observe("nonfinite_loss", {"update": step, "phase": "forward", "check": "loss_finite",
                                             "tensors": [], "loss": repr(loss_value)})
            raise latch.fail("nonfinite S6 loss")
        detail["phase"] = "backward"
        loss.backward()
        detail["phase"] = "clipping"
        parameters, grads, before = preclip(model, optimizer, step, detail, latch=latch)
        scheduled = recorder is not None and step % diag_every == 0
        anomaly = (recorder is not None and not scheduled and step - last_anomaly >= anomaly_gap
                   and (not math.isfinite(before) or before > anomaly_norm))
        diagnose = scheduled or anomaly
        grad_stats = gradient_stats(model, optimizer) if diagnose else None  # before any clipping or rescaling
        row, event = apply_clip(parameters, grads, before, step, counts, latch=latch)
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
        check_after_update(model, optimizer, step, detail, latch=latch)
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
            # The scan record is set before the phase names the validation, and cleared once the point is appended.
            progress["v0_scan"] = {"update": step, "phase": "validation", "records": len(v0), "records_examined": 0}
            detail["phase"] = "validation"
            value = evaluate(model, v0, v0_targets, device, check, step, "validation",
                             scan=progress["v0_scan"], latch=latch)
            validations.append({"update": step, "V0_ADE": value})
            progress["v0_scan"] = None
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
