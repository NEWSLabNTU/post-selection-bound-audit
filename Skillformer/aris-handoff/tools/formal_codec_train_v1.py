"""R06 codec-1 retraining on D0, posterior-mean ADE selection on V0.

Contract section 5 / preregistration C1-C3. Captured native VAE and Jacobian
definitions are reused; only normalization provenance and checkpoint selection
replace the historical whole-dataset / training-loss behavior.
"""
import math
import time

import torch
from torch.nn import functional as F

from formal_data_boundary_v3 import require


def check_budget(deadline, expires_at):
    from datetime import datetime, timezone
    require(time.monotonic() < deadline, "training time budget exceeded")
    require(datetime.now(timezone.utc) < datetime.fromisoformat(expires_at), "training authorization expired")


def physical_stats(d0_targets):
    require(len(d0_targets) >= 2, "D0 physical sample standard deviation requires two records")
    speeds = torch.diff(d0_targets, dim=1).norm(dim=-1).mean(dim=1)
    lateral = d0_targets[:, -1, 1] - d0_targets[:, 0, 1]
    return {"v_mean": speeds.mean().item(), "v_std": speeds.std().item(),
            "lat_mean": lateral.mean().item(), "lat_std": lateral.std().item()}


def codec_loss(model, target, stats, ns):
    prediction, mean, logvar, latent = model(target)
    anchor = ns["extract_physical_features"](target, stats)
    reconstruction = F.mse_loss(prediction, target)
    kl = -0.5 * (1 + logvar - mean.square() - logvar.exp()).sum() / len(target)
    jacobian = ns["compute_jacobian_loss"](model, latent, num_samples=10)
    return 10.0 * reconstruction + 3.0 * F.mse_loss(mean[:, :2], anchor) + 0.2 * jacobian + 0.01 * kl


def codec_ade(model, target, device, check):
    model.eval()
    total = 0.0
    with torch.no_grad():
        for batch in target.split(128):
            check()
            batch = batch.to(device)
            mean, _ = model.encode(batch)
            total += (model.decode(mean) - batch).norm(dim=-1).mean(dim=-1).sum().item()
    require(len(target) > 0 and math.isfinite(total), "invalid V0 reconstruction ADE")
    return total / len(target)


def train_codec(ns, d0_targets, v0_targets, epochs, device, check):
    require(type(epochs) is int and 1 <= epochs <= 400, "codec epochs outside preregistration")
    check()
    torch.manual_seed(1)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(1)
    model = ns["TrajectoryVAE"](latent_dim=8, traj_len=30, feature_dim=2).to(device)
    stats = physical_stats(d0_targets)  # V0 never enters normalization.
    require(all(math.isfinite(x) for x in stats.values()), "invalid D0 normalization")
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    best, best_epoch, best_state = float("inf"), None, None
    history, updates = [], 0
    for epoch in range(1, epochs + 1):
        model.train()
        order = torch.randperm(len(d0_targets))
        loss_sum, count = 0.0, 0
        for indexes in order.split(128):
            check()
            target = d0_targets[indexes].to(device)
            optimizer.zero_grad(set_to_none=True)
            loss = codec_loss(model, target, stats, ns)
            require(bool(torch.isfinite(loss)), "nonfinite codec loss")
            loss.backward()
            require(all(p.grad is None or bool(torch.isfinite(p.grad).all()) for p in model.parameters()),
                    "nonfinite codec gradients")
            optimizer.step()
            updates += 1
            count += len(target)
            loss_sum += loss.item() * len(target)
        check()
        validation = codec_ade(model, v0_targets, device, check)
        history.append({"epoch": epoch, "updates": updates, "D0_loss": loss_sum / count, "V0_ADE": validation})
        if validation < best:
            best, best_epoch = validation, epoch
            best_state = {key: value.detach().cpu().clone() for key, value in model.state_dict().items()}
    check()
    return best_state, {"codec_id": "codec-1", "seed": 1, "training_role": "D0", "selection_role": "V0",
                        "normalization_role": "D0", "physical_stats": stats, "epochs": epochs,
                        "updates": updates, "best_epoch": best_epoch, "best_V0_ADE": best,
                        "selection": "posterior_mean_reconstruction_record_weighted_ADE_meters",
                        "history": history}
