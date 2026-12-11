"""Measure a frozen, untrained codec on synthetic CPU trajectories only."""

import io
import json
import os
import statistics
import sys
import time
from pathlib import Path

os.environ["CUDA_VISIBLE_DEVICES"] = ""
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from prepare_a4_readiness_v1 import HANDOFF, canonical, sha

import torch
from formal_codec_train_v2 import codec_ade, codec_loss, physical_stats
from formal_native_model_v2 import native_types


def measure(call, repetitions):
    for _ in range(8):
        call()
    samples = []
    for _ in range(repetitions):
        started = time.perf_counter()
        call()
        samples.append(time.perf_counter() - started)
    return {"batches": repetitions, "median_seconds": statistics.median(samples),
            "p95_seconds": sorted(samples)[int(0.95 * repetitions) - 1]}


def main():
    draft = HERE / "DRAFT_V1"
    sources = json.loads((draft / "A4_CODEC1_SOURCE_PINS_V1.json").read_bytes())["model_sources"]
    sources = {name: dict(item, path=str(HANDOFF.parent / item["path"])) for name, item in sources.items()}
    scope = json.loads((draft / "D0_V0_MANIFEST_SOURCE_PINS_V1.json").read_bytes())["roles"]
    torch.set_num_threads(1)
    generator = torch.Generator(device="cpu").manual_seed(1)
    torch.random.default_generator.manual_seed(1)
    cpu = torch.device("cpu")
    ns, _ = native_types(sources, codec_only=True)
    model = ns["TrajectoryVAE"](latent_dim=8, traj_len=30, feature_dim=2).to(cpu).eval()
    model.requires_grad_(False)
    initial = {name: value.detach().clone() for name, value in model.state_dict().items()}
    synthetic = torch.randn((2, 128, 30, 2), generator=generator, device=cpu).cumsum(dim=2) * 0.1
    stats = physical_stats(synthetic[0])
    # The loss evaluates latent Jacobians; no gradients for weights and no optimizer.
    loss = measure(lambda: codec_loss(model, synthetic[0], stats, ns).item(), 100)
    ade = measure(lambda: codec_ade(model, synthetic[1], cpu, lambda: None), 200)
    assert all(torch.equal(value, initial[name]) for name, value in model.state_dict().items())
    checkpoint = io.BytesIO()
    torch.save(model.state_dict(), checkpoint)
    synthetic_ledger = {"record_ids": {
        role: [sha(f"synthetic:{role}:{i}".encode()) for i in range(info["records"])]
        for role, info in scope.items()}, "result": {"history": [
            {"epoch": i, "updates": i * 476, "D0_loss": 0.12345678901234567,
             "V0_ADE": 0.34567890123456789} for i in range(1, 401)]}}
    print(json.dumps({
        "scope": "synthetic_cpu_loss_and_ade_evaluation_only",
        "python": sys.version.split()[0], "torch": torch.__version__, "torch_threads": 1,
        "synthetic_batch_shape": [128, 30, 2], "weights_changed": False,
        "optimizer_constructed": False, "parameter_backward_performed": False,
        "cuda_query_performed": False, "loss_evaluation_including_latent_jacobians": loss,
        "V0_posterior_mean_ADE_evaluation": ade,
        "untrained_state_dict_serialized_bytes": len(checkpoint.getvalue()),
        "synthetic_full_scale_id_ledger_and_400_curve_points_bytes": len(canonical(synthetic_ledger)),
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
