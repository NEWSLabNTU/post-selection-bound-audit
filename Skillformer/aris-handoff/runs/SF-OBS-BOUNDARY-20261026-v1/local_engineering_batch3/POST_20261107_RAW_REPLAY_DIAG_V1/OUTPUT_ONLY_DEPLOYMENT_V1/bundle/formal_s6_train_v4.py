"""R06 S6 update-count training and fixed-shape forward/backward FLOPs proxy.

Contract section 9 and preregistration D1-D7. Only already authenticated D0/V0
records enter here. All checkpoints use record-weighted V0 ADE, with the frozen
decoder kept in eval mode while gradients may flow through its input.
"""
import math
import time

import torch

from formal_data_boundary_v3 import require
from formal_native_model_v2 import SceneModel, pack_inputs
from formal_s6_train_v2 import batches, evaluate, measure_flops, paired_seed


def clip_s6_gradients(model, step):
    """Apply the registered candidate rule before optimizer or scheduler updates."""
    parameters = [(name, parameter) for name, parameter in model.named_parameters() if parameter.grad is not None]
    if parameters:
        finite = torch.stack([torch.isfinite(parameter.grad).all() for _, parameter in parameters])
        require(bool(finite.all()), f"nonfinite S6 gradient element at update {step}")
    # Measure before clipping, since overflow destroys the gradients needed for the log.
    before = torch.nn.utils.get_total_norm([parameter.grad for _, parameter in parameters]).item()
    top_norms = None
    if before == math.inf:
        norms = [(name, torch.linalg.vector_norm(parameter.grad.detach(), dtype=torch.float64).item())
                 for name, parameter in parameters]
        top_norms = [{"parameter": name, "norm": norm}
                     for name, norm in sorted(norms, key=lambda pair: (-pair[1], pair[0]))[:10]]
    total = torch.nn.utils.clip_grad_norm_([parameter for _, parameter in parameters], 5.0,
                                           error_if_nonfinite=False)
    norm = total.item()
    if math.isfinite(norm):
        return None
    require(norm == math.inf and top_norms is not None, f"invalid S6 total gradient norm at update {step}")
    return {"update": step, "total_gradient_norm": "+inf", "top_parameter_norms": top_norms}


def train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check, *, record_zeroed=None):
    seed, head, learning_rate, updates = (spec[key] for key in ("seed", "head", "learning_rate", "updates"))
    require(type(updates) is int and updates >= 20 and updates % 20 == 0,
            "U/20 must be an exact positive integer update interval")
    require(learning_rate in ([3e-4] if head == "joint_original" else [1e-4, 3e-4, 1e-3]),
            "learning rate outside registered head grid")
    check()
    paired_seed(seed, device)
    model = SceneModel(ns, config, spec["q"], head, codec).to(device)
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                  lr=learning_rate, weight_decay=1e-4, eps=1e-4)
    scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=learning_rate, total_steps=updates)
    # Counting uses a deterministic batch and restores RNG before shuffled training.
    indices = [i % len(d0) for i in range(32)]
    accounting = measure_flops(model, pack_inputs([d0[i] for i in indices], device),
                               d0_targets[indices].to(device), check)
    sequence = batches(len(d0), 32)
    best, best_step, best_state = float("inf"), None, None
    validations, losses = [], []
    zeroed_steps = []
    started = time.monotonic()
    for step in range(1, updates + 1):
        check()
        model.train()
        indices = next(sequence)
        packed = pack_inputs([d0[i] for i in indices], device)
        truth = d0_targets[indices].to(device)
        optimizer.zero_grad(set_to_none=True)
        rate_used = optimizer.param_groups[0]["lr"]
        loss = model.loss(packed, truth)
        require(bool(torch.isfinite(loss)), "nonfinite S6 loss")
        loss.backward()
        event = clip_s6_gradients(model, step)
        if event is not None:
            zeroed_steps.append(event)
            if record_zeroed is not None:
                record_zeroed(event)
        optimizer.step()
        scheduler.step()
        losses.append({"update": step, "loss": loss.item(), "learning_rate_used": rate_used})
        if step % (updates // 20) == 0:
            value = evaluate(model, v0, v0_targets, device, check)
            validations.append({"update": step, "V0_ADE": value})
            if value < best:
                best, best_step = value, step
                best_state = {key: value.detach().cpu().clone() for key, value in model.state_dict().items()}
    check()
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    accounting.update(actual_updates=updates, training_flops_proxy=accounting["fixed_batch_forward_backward_flops"] * updates)
    return best_state, {"seed": seed, "q": spec["q"], "head": head, "learning_rate": learning_rate,
                        "actual_updates": updates, "batch_size": 32, "precision": "fp32",
                        "optimizer": "AdamW(weight_decay=1e-4,eps=1e-4)", "gradient_clip": 5.0,
                        "gradient_norm_zeroed_count": len(zeroed_steps),
                        "gradient_norm_zeroed_steps": zeroed_steps,
                        "scheduler": "OneCycleLR(max_lr=learning_rate,total_steps=U)",
                        "best_update": best_step, "best_V0_ADE": best, "validations": validations,
                        "losses": losses, "accounting": accounting,
                        "training_seconds": time.monotonic() - started,
                        "shared_resource_timing": spec["shared_resource_timing"]}
