"""S6 v2 arithmetic with diagnostic-only progress and failure observations."""
import math
import os
import time
from pathlib import Path

import torch

from formal_data_boundary_v3 import canonical, require
from formal_native_model_v2 import SceneModel, pack_inputs
from formal_s6_train_v2 import batches, measure_flops, paired_seed

CLIP_ERROR = (
    "The total norm of order 2.0 for gradients from `parameters` is non-finite, so it cannot be clipped. "
    "To disable this error and scale the gradients by the non-finite norm anyway, set `error_if_nonfinite=False`"
)


def scalar(value):
    value = float(value)
    return value if math.isfinite(value) else str(value)


class Progress:
    def __init__(self, path):
        self.path = Path(path)
        self.path.mkdir(exist_ok=False)
        self.failure_written = False

    def append(self, step, loss, norm, rate, *, event, ade=None):
        row = {"step": step, "event": event, "loss": scalar(loss),
               "gradient_norm_before_clip": None if norm is None else scalar(norm),
               "learning_rate": rate}
        if ade is not None:
            row["V0_ADE"] = scalar(ade)
        with (self.path / "progress.jsonl").open("ab") as stream:
            stream.write(canonical(row))
            stream.flush()

    def nonfinite(self, *, phase, step, rows, loss, norm, parameters, ade=None):
        if self.failure_written:
            return
        row = {"phase": phase, "step": step, "record_ids": [row["record_id"] for row in rows],
               "loss": scalar(loss), "gradient_norm_before_clip": None if norm is None else scalar(norm),
               "nonfinite_gradient_parameters": parameters}
        if ade is not None:
            row["nonfinite_batch_ADE_sum"] = scalar(ade)
        with (self.path / "nonfinite.json").open("xb") as stream:
            stream.write(canonical(row))
            stream.flush()
            os.fsync(stream.fileno())
        self.failure_written = True

    def validation_state(self, step, model, optimizer):
        pending = self.path / ".last_validation_state.pending"
        with pending.open("xb") as stream:
            torch.save({"step": step, "model": model.state_dict(), "optimizer": optimizer.state_dict()}, stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(pending, self.path / "last_validation_state.pt")


def diagnose_before_clip(model):
    # Probe the same reduction without modifying the gradients. A failed
    # in-place clip can make every gradient nonfinite, hiding the first fault.
    gradients = [p.grad for p in model.parameters() if p.grad is not None]
    norm = torch.nn.utils.get_total_norm(gradients, norm_type=2.0, error_if_nonfinite=False)
    if bool(torch.isfinite(norm)):
        return None
    return [{"name": name, "weight_abs_max": scalar(p.detach().abs().amax().item())}
            for name, p in model.named_parameters()
            if p.grad is not None and not bool(torch.isfinite(p.grad).all())]


def evaluate(model, inputs, targets, device, check, record_bad_batch):
    model.eval()
    total = 0.0
    with torch.no_grad():
        for start in range(0, len(inputs), 32):
            check()
            rows = inputs[start:start + 32]
            prediction, _ = model.predict(pack_inputs(rows, device))
            truth = targets[start:start + 32].to(device)
            value = (prediction - truth).norm(dim=-1).mean(dim=-1).sum().item()
            total += value
            if not math.isfinite(value):
                record_bad_batch(rows, value)
    require(len(inputs) > 0 and math.isfinite(total), "invalid V0 ADE")
    return total / len(inputs)


def train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check, *, progress_dir):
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
    progress = Progress(progress_dir)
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
        rows = [d0[i] for i in indices]
        packed = pack_inputs(rows, device)
        truth = d0_targets[indices].to(device)
        optimizer.zero_grad(set_to_none=True)
        rate_used = optimizer.param_groups[0]["lr"]
        loss = model.loss(packed, truth)
        loss_finite = bool(torch.isfinite(loss))
        if not loss_finite:
            progress.nonfinite(phase="loss", step=step, rows=rows, loss=loss.item(), norm=None, parameters=[])
            progress.append(step, loss.item(), None, rate_used, event="nonfinite_loss")
        require(loss_finite, "nonfinite S6 loss")
        loss.backward()
        bad_parameters = diagnose_before_clip(model)
        norm = torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0, error_if_nonfinite=False)
        if not bool(torch.isfinite(norm)):
            progress.nonfinite(phase="gradient_norm", step=step, rows=rows, loss=loss.item(), norm=norm.item(),
                               parameters=bad_parameters if bad_parameters is not None else None)
            progress.append(step, loss.item(), norm.item(), rate_used, event="nonfinite_gradient_norm")
            raise RuntimeError(CLIP_ERROR)
        optimizer.step()
        scheduler.step()
        value = loss.item()
        losses.append({"update": step, "loss": value, "learning_rate_used": rate_used})
        if step % 100 == 0:
            progress.append(step, value, norm.item(), rate_used, event="update")
        if step % (updates // 20) == 0:
            def record_bad_batch(batch, ade):
                progress.nonfinite(phase="validation", step=step, rows=batch, loss=value, norm=norm.item(),
                                   parameters=[], ade=ade)
                progress.append(step, value, norm.item(), rate_used, event="nonfinite_validation", ade=ade)

            ade = evaluate(model, v0, v0_targets, device, check, record_bad_batch)
            validations.append({"update": step, "V0_ADE": ade})
            progress.append(step, value, norm.item(), rate_used, event="validation", ade=ade)
            progress.validation_state(step, model, optimizer)
            if ade < best:
                best, best_step = ade, step
                best_state = {key: tensor.detach().cpu().clone() for key, tensor in model.state_dict().items()}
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
