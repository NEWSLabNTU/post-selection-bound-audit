"""S6 training v5: v4 loop with the native v3 model, stable FP64 total-norm fallback,
optimizer-parameter clipping set, and a per-validation prefix callback (Option A).

Unchanged from v4: seed handling, AdamW/OneCycle, loss, V0 evaluation, FLOPs proxy,
non-finite loss and non-finite gradient element fail-stop. On ordinary steps the clip is the
same `clip_grad_norm_(..., 5.0, error_if_nonfinite=False)` call on the same tensors, so with
the same model the loop is bitwise identical to v4. With the native v3 model the batch order
is NOT identical to v4: v3 takes one extra CPU RNG draw (its initialization seed) during
construction, which advances the stream `batches()` later uses. Only when every element is finite and the FP32 total
norm overflows to +inf does v5 compute the norm in FP64 and rescale the gradients to norm
5 (direction kept), instead of the v4/Lightning outcome of zeroing them.
"""
import math
import sys
import time

import torch

from formal_data_boundary_v3 import require
from formal_native_model_v3 import SceneModel, pack_inputs
from formal_s6_train_v2 import batches, evaluate, measure_flops, paired_seed

MAX_NORM = 5.0
EPS = 1e-6


def clipped_parameters(model, optimizer):
    """Exactly the optimizer's trainable parameters that hold a gradient, with names."""
    names = {id(parameter): name for name, parameter in model.named_parameters()}
    codec = getattr(model, "codec", None)
    if codec is not None:
        require(all(parameter.grad is None for parameter in codec.parameters()),
                "frozen codec parameters hold gradients")
    chosen = []
    for group in optimizer.param_groups:
        for parameter in group["params"]:
            require(parameter.requires_grad and id(parameter) in names, "optimizer parameter differs from model")
            if parameter.grad is not None:
                chosen.append((names[id(parameter)], parameter))
    return chosen


def clip_s6_gradients(model, optimizer, step, counts=None):
    """Return None for an ordinary step, or a stable-rescale event; fail on non-finite elements.

    `counts`, when given, receives `ordinary_clipped` (finite norm above the threshold).
    """
    parameters = clipped_parameters(model, optimizer)
    if parameters:
        finite = torch.stack([torch.isfinite(parameter.grad).all() for _, parameter in parameters])
        require(bool(finite.all()), f"nonfinite S6 gradient element at update {step}")
    grads = [parameter.grad for _, parameter in parameters]
    before = torch.nn.utils.get_total_norm(grads).item()
    if math.isfinite(before):
        torch.nn.utils.clip_grad_norm_([parameter for _, parameter in parameters], MAX_NORM,
                                       error_if_nonfinite=False)
        if counts is not None and before > MAX_NORM:
            counts["ordinary_clipped"] = counts.get("ordinary_clipped", 0) + 1
        return None
    require(before == math.inf, f"invalid S6 total gradient norm at update {step}")
    # Every element is finite but the FP32 reduction overflowed. Reduce in FP64.
    norms = [torch.linalg.vector_norm(grad.detach(), dtype=torch.float64) for grad in grads]
    total = torch.linalg.vector_norm(torch.stack(norms)).item()
    require(math.isfinite(total) and total > 0, f"nonfinite FP64 S6 gradient norm at update {step}")
    coefficient = min(1.0, MAX_NORM / (total + EPS))
    with torch.no_grad():
        for grad in grads:
            # Scale in FP64, then store FP32, so tiny coefficients do not underflow.
            grad.copy_((grad.to(torch.float64) * coefficient).to(grad.dtype))
    top = sorted(((name, norm.item()) for (name, _), norm in zip(parameters, norms)),
                 key=lambda pair: (-pair[1], pair[0]))[:10]
    return {"update": step, "total_gradient_norm_fp32": "+inf", "total_gradient_norm_fp64": total,
            "clip_coefficient": coefficient,
            "top_parameter_norms": [{"parameter": name, "norm": norm} for name, norm in top]}


def train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check, *,
             record_rescaled=None, on_validation=None, on_failure=None):
    seed, head, learning_rate, updates = (spec[key] for key in ("seed", "head", "learning_rate", "updates"))
    require(type(updates) is int and updates >= 20 and updates % 20 == 0,
            "U/20 must be an exact positive integer update interval")
    require(learning_rate in ([3e-4] if head == "joint_original" else [1e-4, 3e-4, 1e-3]),
            "learning rate outside registered head grid")
    # Everything after argument validation, from setup through finalization, is inside one
    # accounting boundary, so any failure reports the progress actually reached (review 2).
    job_started = time.monotonic()
    validations, losses, rescaled_steps = [], [], []
    counts = {"ordinary_clipped": 0}
    progress = {"phase": "setup", "completed_updates": 0}
    state = {"accounting": None, "training_started": None}
    try:
        check()
        paired_seed(seed, device)
        model = SceneModel(ns, config, spec["q"], head, codec).to(device)
        optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                      lr=learning_rate, weight_decay=1e-4, eps=1e-4)
        scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=learning_rate, total_steps=updates)
        progress["phase"] = "flops_measurement"
        indices = [i % len(d0) for i in range(32)]
        state["accounting"] = measure_flops(model, pack_inputs([d0[i] for i in indices], device),
                                            d0_targets[indices].to(device), check)
        sequence = batches(len(d0), 32)
        best_box = {"best": float("inf"), "best_step": None, "best_state": None}
        progress["phase"] = "training"
        state["training_started"] = time.monotonic()
        _loop(model, optimizer, scheduler, sequence, d0, d0_targets, v0, v0_targets, updates, device, check,
              losses, validations, rescaled_steps, counts, progress, record_rescaled, on_validation, best_box)
        progress["phase"] = "finalization"
        return _finish(model, device, check, state["accounting"], updates, spec, seed, head, learning_rate,
                       rescaled_steps, counts, best_box["best"], best_box["best_step"], best_box["best_state"],
                       validations, losses, state["training_started"])
    except BaseException as exc:
        if on_failure is not None:
            now = time.monotonic()
            report = {"error": str(exc)[:2000], "phase": progress["phase"],
                      "last_completed_update": progress["completed_updates"], "scheduler_horizon": updates,
                      "losses": losses, "validations": validations,
                      "rescaled_steps": rescaled_steps, "rescaled_count": len(rescaled_steps),
                      "ordinary_clip_count": counts["ordinary_clipped"],
                      "accounting": state["accounting"],
                      "training_seconds": None if state["training_started"] is None
                      else now - state["training_started"],
                      "job_seconds": now - job_started}
            try:
                on_failure(report)
            except Exception as record_error:  # never mask the original training failure
                print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)
        raise


def _loop(model, optimizer, scheduler, sequence, d0, d0_targets, v0, v0_targets, updates, device, check,
          losses, validations, rescaled_steps, counts, progress, record_rescaled, on_validation, box):
    for step in range(1, updates + 1):
        check()
        model.train()
        batch = next(sequence)
        packed = pack_inputs([d0[i] for i in batch], device)
        truth = d0_targets[batch].to(device)
        optimizer.zero_grad(set_to_none=True)
        rate_used = optimizer.param_groups[0]["lr"]
        beta1_used = optimizer.param_groups[0]["betas"][0]
        loss = model.loss(packed, truth)
        require(bool(torch.isfinite(loss)), "nonfinite S6 loss")
        loss.backward()
        event = clip_s6_gradients(model, optimizer, step, counts)
        if event is not None:
            rescaled_steps.append(event)
            if record_rescaled is not None:
                record_rescaled(event)
        optimizer.step()
        scheduler.step()
        losses.append({"update": step, "loss": loss.item(), "learning_rate_used": rate_used,
                       "beta1_used": beta1_used})
        progress["completed_updates"] = step
        if step % (updates // 20) == 0:
            value = evaluate(model, v0, v0_targets, device, check)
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


def _finish(model, device, check, accounting, updates, spec, seed, head, learning_rate, rescaled_steps,
            counts, best, best_step, best_state, validations, losses, started):
    check()
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    accounting.update(actual_updates=updates, training_flops_proxy=accounting["fixed_batch_forward_backward_flops"] * updates)
    return best_state, {"seed": seed, "q": spec["q"], "head": head, "learning_rate": learning_rate,
                        "actual_updates": updates, "batch_size": 32, "precision": "fp32",
                        "optimizer": "AdamW(weight_decay=1e-4,eps=1e-4)", "gradient_clip": MAX_NORM,
                        "initialization": "captured original init_weights (native v3), frozen codec untouched",
                        "scheduler_horizon": updates,
                        "ordinary_clip_count": counts["ordinary_clipped"],
                        "gradient_norm_rescaled_count": len(rescaled_steps),
                        "gradient_norm_rescaled_steps": rescaled_steps,
                        "scheduler": "OneCycleLR(max_lr=learning_rate,total_steps=U)",
                        "best_update": best_step, "best_V0_ADE": best, "validations": validations,
                        "losses": losses, "accounting": accounting,
                        "training_seconds": time.monotonic() - started,
                        "shared_resource_timing": spec["shared_resource_timing"]}
