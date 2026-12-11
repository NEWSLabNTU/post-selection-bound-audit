"""R06 S6 update-count training and fixed-shape forward/backward FLOPs proxy.

Contract section 9 and preregistration D1-D7. Only already authenticated D0/V0
records enter here. All checkpoints use record-weighted V0 ADE, with the frozen
decoder kept in eval mode while gradients may flow through its input.
"""
import math
import time

import numpy as np
import torch
from torch.utils.flop_counter import FlopCounterMode

from formal_data_boundary_v3 import require
from formal_native_model_v1 import SceneModel, pack_inputs


def paired_seed(seed, device):
    require(seed in {1001, 1002, 1003}, "unregistered S6 seed")
    np.random.seed(seed)
    torch.manual_seed(seed)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(seed)


def batches(count, size):
    """Continuous shuffled epochs; every optimizer batch has the same size."""
    require(count > 0, "empty D0 dataset")
    pending = []
    while True:
        pending.extend(torch.randperm(count).tolist())
        while len(pending) >= size:
            yield pending[:size]
            del pending[:size]


def evaluate(model, inputs, targets, device, check):
    model.eval()
    total = 0.0
    with torch.no_grad():
        for start in range(0, len(inputs), 32):
            check()
            prediction, _ = model.predict(pack_inputs(inputs[start:start + 32], device))
            truth = targets[start:start + 32].to(device)
            total += (prediction - truth).norm(dim=-1).mean(dim=-1).sum().item()
    require(len(inputs) > 0 and math.isfinite(total), "invalid V0 ADE")
    return total / len(inputs)


def measure_flops(model, packed, target, check):
    """No optimizer update; restore RNG/mode and clear measurement gradients."""
    check()
    training = model.training
    device = target.device
    devices = [device.index if device.index is not None else torch.cuda.current_device()] if device.type == "cuda" else []
    with torch.random.fork_rng(devices=devices):
        try:
            model.train()
            model.zero_grad(set_to_none=True)
            with FlopCounterMode(display=False) as counter:
                model.loss(packed, target).backward()
            count = int(counter.get_total_flops())
            require(count > 0, "FLOPs counter reported no work")
        finally:
            model.zero_grad(set_to_none=True)
            model.train(training)
    check()
    return {"fixed_batch_forward_backward_flops": count, "fixed_batch_size": len(target),
            "total_parameters": sum(p.numel() for p in model.parameters()),
            "trainable_parameters": sum(p.numel() for p in model.parameters() if p.requires_grad),
            "method": "torch.utils.flop_counter.FlopCounterMode; supported operations only; optimizer excluded",
            "inference_flops": "not measured here; report separately at prediction"}


def train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check):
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
        torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0, error_if_nonfinite=True)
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
                        "scheduler": "OneCycleLR(max_lr=learning_rate,total_steps=U)",
                        "best_update": best_step, "best_V0_ADE": best, "validations": validations,
                        "losses": losses, "accounting": accounting,
                        "training_seconds": time.monotonic() - started,
                        "shared_resource_timing": spec["shared_resource_timing"]}
