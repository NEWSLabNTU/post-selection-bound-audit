import numpy as np

def ranker():
    import torch.nn as nn
    class Ranker(nn.Module):
        def __init__(self):
            super().__init__()
            self.net = nn.Sequential(nn.LayerNorm(184), nn.Linear(184, 64), nn.SiLU(),
                                     nn.Linear(64, 32), nn.SiLU(), nn.Linear(32, 1))

        def forward(self, x):
            return self.net(x).squeeze(-1)
    return Ranker()

def scene_loss(model, x, gain, rng, pairs=512, eps=1e-5):
    import torch
    import torch.nn.functional as F
    score = model(x)
    valid = gain.abs() > eps
    bce = F.binary_cross_entropy_with_logits(score[valid], (gain[valid] > 0).float()) if valid.any() else score.sum() * 0
    n = len(gain)
    if n:
        ia = torch.from_numpy(rng.integers(0, n, size=pairs)).long().to(gain.device)
        ib = torch.from_numpy(rng.integers(0, n, size=pairs)).long().to(gain.device)
        delta = gain[ia] - gain[ib]
        keep = delta.abs() > eps
        rank = F.softplus(-torch.sign(delta[keep]) * (score[ia[keep]] - score[ib[keep]])).mean() if keep.any() else score.sum() * 0
    else:
        rank = score.sum() * 0
    return 2 * bce + rank
