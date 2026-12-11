"""Paired eval diagnostics on cloned weights with isolated RNG state."""
import copy
import math

import torch
from torch import nn
from torch.nn import functional as F

from raw_replay_observation_v1 import mask_handles

TOLERANCE = 1e-5


def rng_devices(device):
    return [device.index or 0] if device.type == "cuda" else []


def relative(a, b):
    if a is None or b is None:
        return math.inf
    a, b = float(a), float(b)
    return abs(a - b) / max(abs(b), 1e-30) if math.isfinite(a) and math.isfinite(b) else math.inf


def measure(model, packed, target, step, check, *, observe):
    model.zero_grad(set_to_none=True)
    model.eval()
    handles = mask_handles(model)
    try:
        with torch.enable_grad():
            return step(model, packed, target, [], check, observe=observe, samples=False)[0]
    finally:
        for handle in handles:
            handle.remove()


def paired(model, packed, target, step, check, device):
    """The model's weights and gradients are never written by the copies."""
    result = {}
    with torch.random.fork_rng(devices=rng_devices(device)):
        for name, dtype in (("fp32", torch.float32), ("fp64", torch.float64)):
            check()
            duplicate = copy.deepcopy(model).to(dtype=dtype)
            values = (packed.to(dtype) if torch.is_tensor(packed) else
                      tuple(value.to(dtype) if value.is_floating_point() else value for value in packed))
            result[name] = measure(duplicate, values, target.to(dtype), step, check, observe=True)
            del duplicate
    return result


def health(model_factory, packed, target, step, check, device):
    """Validate both MHA and native healthy-weight paths before interpreting c."""
    try:
        return _health(model_factory, packed, target, step, check, device)
    except RuntimeError as exc:
        return {"status": "PRECISION_PATH_INVALID", "relative_error_threshold": TOLERANCE,
                "reason": str(exc)[:512], "relative_errors": {}}


def _health(model_factory, packed, target, step, check, device):
    rows = {}
    with torch.random.fork_rng(devices=rng_devices(device)):
        torch.manual_seed(1001)
        healthy = model_factory(torch.float32)
        synthetic = (torch.randn_like(packed[:1]) if torch.is_tensor(packed) else
                     tuple(torch.randn_like(value[:1]) if value.is_floating_point() else value[:1].clone()
                           for value in packed))
        truth = torch.zeros_like(target[:1])
        measurements = paired(healthy, synthetic, truth, step, check, device)
        for key in ("loss", "gradient_norm_before_clip"):
            rows["native_" + key] = relative(measurements["fp32"][key], measurements["fp64"][key])
        attention = nn.MultiheadAttention(32, 2, dropout=0.1, batch_first=True, device=device).eval()
        x = torch.randn(3, 5, 32, device=device)
        mask = torch.zeros(6, 5, 5, device=device)
        mask[..., -1] = -1e5
        scores = {}
        for name, dtype in (("fp32", torch.float32), ("fp64", torch.float64)):
            check()
            duplicate = copy.deepcopy(attention).to(dtype=dtype)
            handles = mask_handles(duplicate)
            try:
                with torch.enable_grad():
                    value = x.to(dtype)
                    prediction = duplicate(value, value, value, attn_mask=mask, need_weights=False)[0]
                    loss = F.smooth_l1_loss(prediction, torch.ones_like(prediction))
                    loss.backward()
                    norm = torch.nn.utils.get_total_norm([p.grad for p in duplicate.parameters()])
                scores[name] = float(loss.detach()), float(norm)
            finally:
                for handle in handles:
                    handle.remove()
        rows["mha_loss"] = relative(scores["fp32"][0], scores["fp64"][0])
        rows["mha_gradient_norm"] = relative(scores["fp32"][1], scores["fp64"][1])
    valid = all(math.isfinite(value) and value <= TOLERANCE for value in rows.values())
    return {"status": "VALID" if valid else "PRECISION_PATH_INVALID", "relative_error_threshold": TOLERANCE,
            "relative_errors": {key: value if math.isfinite(value) else str(value) for key, value in rows.items()}}
