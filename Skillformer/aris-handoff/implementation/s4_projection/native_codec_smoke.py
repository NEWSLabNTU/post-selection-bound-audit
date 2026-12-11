"""Bounded CPU smoke using the repository's existing frozen trajectory VAE."""

from __future__ import annotations

import json
import numpy as np
import torch

from Wayformer.utils import _TrajectoryVAE
from s4_projection.decoder_projection import build_native_start_pool, project_trajectory


class FrozenDecode(torch.nn.Module):
    def __init__(self, weight_path: str):
        super().__init__()
        self.vae = _TrajectoryVAE(latent_dim=8, traj_len=30, feature_dim=2)
        self.vae.load_state_dict(torch.load(weight_path, map_location="cpu"))
        self.vae.eval()
        for parameter in self.vae.parameters():
            parameter.requires_grad_(False)

    def forward(self, z):
        if z.ndim != 1 or z.shape[0] != 8:
            raise ValueError("smoke decoder expects one 8D latent")
        return self.vae.decode(z.unsqueeze(0)).squeeze(0)


def run() -> dict:
    torch.manual_seed(23)
    np.random.seed(23)
    decoder = FrozenDecode("pth/trajectory_vae_8d_best.pth")
    raw = decoder(torch.zeros(8)).detach().numpy()
    pool = build_native_start_pool(
        raw_prediction=raw,
        encode_raw_prediction=lambda trajectory: np.zeros(8, dtype=np.float32),
        global_posterior_mean=np.ones(8, dtype=np.float32) * 0.1,
        gaussian_count=1,
        gaussian_seed=23,
    )
    result = project_trajectory(
        decoder,
        target=raw,
        start_pool=pool,
        objective="squared_frobenius_over_h",
        method="adam",
        learning_rate=0.01,
        max_iter=3,
        objective_tolerance=0.0,
        gradient_tolerance=0.0,
        role="engineering",
        target_kind="raw_prediction",
    )
    checks = {
        "decoder_parameters_unchanged": result["decoder_parameters_unchanged"],
        "all_requested_starts_accounted": result["requested_start_count"] == 3,
        "finite_best_objective": bool(np.isfinite(result["best_objective"])),
        "no_latent_box": not result["latent_box_used"],
        "trajectory_shape": list(result["best_trajectory"].shape) == [30, 2],
    }
    if not all(checks.values()):
        raise RuntimeError(json.dumps(checks, sort_keys=True))
    return {
        "schema": "skillformer_s4_native_codec_cpu_smoke_v1",
        "device": "cpu",
        "checks": checks,
        "status": result["status"],
        "requested_start_count": result["requested_start_count"],
        "unique_start_count": result["unique_start_count"],
        "best_objective": result["best_objective"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True))
