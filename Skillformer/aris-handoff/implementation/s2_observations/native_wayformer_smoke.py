"""Bounded CPU smoke against the project's actual EarlyFusion encoder."""

from __future__ import annotations

import json
import numpy as np
import torch

from Wayformer.utils import EarlyFusion
from Wayformer.wayformer_config import config
from s2_observations.wayformer_adapter import encode_with_observation_level


def run() -> dict:
    np.random.seed(17)
    torch.manual_seed(17)
    cfg = config(
        exp_name="s2_native_cpu_smoke",
        output_dir="/tmp/skillformer_s2_native",
        temp_file_dir="/tmp/skillformer_s2_native/cache",
    )
    encoder = EarlyFusion(cfg).cpu().eval()
    agents = np.random.default_rng(17).normal(size=(3, cfg.DIM_T, cfg.dim_D_i)).astype(np.float32)
    matrix = np.random.default_rng(18).normal(size=(4, 20, cfg.GRAPH_HIDDEN_SIZE)).astype(np.float32)
    agent_mask = np.ones(agents.shape[:2], dtype=bool)
    map_mask = np.ones(matrix.shape[:2], dtype=bool)

    def encode(a, m, q):
        with torch.no_grad():
            return encode_with_observation_level(
                encoder, [a], [m], "cpu", q=q,
                agent_valid_masks=[agent_mask], map_valid_masks=[map_mask],
            )[0]

    baseline = {q: encode(agents, matrix, q) for q in ("full", "ego_map", "ego_only")}
    changed_neighbors = agents.copy(); changed_neighbors[1:, :, :] += 100.0
    changed_map = matrix + 100.0
    changed_identity = agents.copy(); changed_identity[1:, :, 4] += 1000.0
    checks = {
        "ego_only_neighbor_invariant": torch.equal(baseline["ego_only"], encode(changed_neighbors, matrix, "ego_only")),
        "ego_only_map_invariant": torch.equal(baseline["ego_only"], encode(agents, changed_map, "ego_only")),
        "ego_map_neighbor_invariant": torch.equal(baseline["ego_map"], encode(changed_neighbors, matrix, "ego_map")),
        "ego_map_map_sensitive": not torch.equal(baseline["ego_map"], encode(agents, changed_map, "ego_map")),
        "full_neighbor_sensitive": not torch.equal(baseline["full"], encode(changed_neighbors, matrix, "full")),
        "full_identity_invariant": torch.equal(baseline["full"], encode(changed_identity, matrix, "full")),
        "finite_outputs": all(torch.isfinite(value).all().item() for value in baseline.values()),
    }
    if not all(checks.values()):
        raise RuntimeError("native Wayformer S2 smoke failed: " + json.dumps(checks, sort_keys=True))
    return {
        "schema": "skillformer_s2_native_cpu_smoke_v1",
        "device": "cpu",
        "checks": checks,
        "memory_shapes": {q: list(value.shape) for q, value in baseline.items()},
    }


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True))
