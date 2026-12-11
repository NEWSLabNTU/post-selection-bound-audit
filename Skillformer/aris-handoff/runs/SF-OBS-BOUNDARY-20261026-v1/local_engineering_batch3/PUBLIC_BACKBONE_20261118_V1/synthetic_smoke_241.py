"""Bounded synthetic AutoBot smoke callable for a separately approved launcher."""
import time

import numpy as np
import torch

from autobot_model import AutoBotTrajectory
from scene_converter import pack_inputs
from test_autobot import FixtureCodec, synthetic_pair


def require_finite(tensors, label, step):
    checks = [torch.isfinite(value).all() for value in tensors if value is not None]
    if checks and not torch.stack(checks).all().item():
        raise FloatingPointError(f"nonfinite {label} at update {step}")


def measure_synthetic_cell(q, head, device, *, seed, batch_size, warmup, timed_steps):
    """Measure one q/head cell. The launcher owns admission and the hard timeout."""
    if not (1 <= batch_size <= 16 and 0 <= warmup <= 5 and 1 <= timed_steps <= 20):
        raise ValueError("synthetic smoke exceeds its per-cell record or update limits")
    if not isinstance(device, torch.device) or device.type not in {"cpu", "cuda"}:
        raise ValueError("expected an explicitly assigned CPU or CUDA device")
    torch.random.default_generator.manual_seed(seed)
    if device.type == "cuda":
        if device.index is None:
            raise ValueError("CUDA needs a fixed visible device index")
        with torch.cuda.device(device):
            torch.cuda.manual_seed(seed)

    pairs = [synthetic_pair(10_000_000 + 10_000_000 * index, seed + index, empty_map=(index % 2 == 1))
             for index in range(batch_size)]
    packed = tuple(torch.from_numpy(array).to(device) for array in pack_inputs([pair[0] for pair in pairs], q))
    target = torch.from_numpy(np.stack([pair[1]["xy"] for pair in pairs])).to(device)
    codec = None if head == "raw_waypoint" else FixtureCodec()
    model = AutoBotTrajectory(head, codec).to(device).train()
    params = [parameter for parameter in model.parameters() if parameter.requires_grad]
    optimizer = torch.optim.AdamW(params, lr=3e-4)
    initial_codec = [parameter.detach().clone() for parameter in codec.parameters()] if codec is not None else []
    if device.type == "cuda":
        torch.cuda.synchronize(device)
        torch.cuda.reset_peak_memory_stats(device)

    durations = []
    for step in range(1, warmup + timed_steps + 1):
        started = time.perf_counter()
        optimizer.zero_grad(set_to_none=True)
        prediction, latent, loss = model(packed, target)
        require_finite((prediction, latent, loss), "prediction, latent or loss", step)
        loss.backward()
        require_finite((parameter.grad for parameter in params), "gradient", step)
        grad = model.backbone.agents_dynamic_encoder[0].weight.grad
        if grad is None or not torch.any(grad != 0).item():
            raise ValueError(f"missing dynamic encoder gradient at update {step}")
        optimizer.step()
        require_finite(params, "parameter", step)
        # AdamW's step counter can live on CPU with CUDA weights. Check it with the other states on device.
        require_finite(
            (value.to(device) for state in optimizer.state.values() for value in state.values()
             if torch.is_tensor(value)), "optimizer state", step,
        )
        if device.type == "cuda":
            torch.cuda.synchronize(device)
        if step > warmup:
            durations.append(time.perf_counter() - started)

    if codec is not None and (codec.training or any(
            parameter.requires_grad or parameter.grad is not None or not torch.equal(parameter, original)
            for parameter, original in zip(codec.parameters(), initial_codec))):
        raise ValueError("frozen fixture codec changed")
    return {
        "scope": "SYNTHETIC_ENGINEERING_ONLY", "q": q, "head": head, "device": str(device),
        "dtype": str(target.dtype), "seed": seed, "batch_size": batch_size, "warmup_updates": warmup,
        "timed_updates": len(durations), "elapsed_seconds": sum(durations),
        "seconds_p50": float(np.quantile(durations, 0.50)), "seconds_p90": float(np.quantile(durations, 0.90)),
        "records_per_second": batch_size * len(durations) / sum(durations),
        "peak_allocated_bytes": torch.cuda.max_memory_allocated(device) if device.type == "cuda" else None,
        "nonfinite_count": 0, "fixture_codec_frozen": codec is not None,
    }
