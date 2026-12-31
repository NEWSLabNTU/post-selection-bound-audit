"""CL449 blind final fit, spec v0.2 section 5: the single P_diff fit of one system.

Reuses from the deployed CL224 v1.2 CL162 core (PC) only: Standardizer, setup_torch, make_net, derived_seed, stream_seeds,
weighted_draw, Config, BATCH.  No call to train / fit_and_score / nested / final_policy / predict and no fit log.
The loop below is the MSE branch of PC.train (core.py 500-517) with TrainTable replaced by the window-only table, a
single budget of 3000 updates, no snapshot dictionary, no loss record and no evaluation call.
"""
import math

import numpy as np

N_UPDATES = 3000
A_FINAL, B_FINAL = 5, 5          # derived_seed(s, 5, 5) = 100 s + 55
N_COLS = 20
TARGET_SCALE = 100.0
LR, BETAS, EPS, WD = 1e-3, (0.9, 0.999), 1e-8, 1e-4
STATE_KEYS = ('net.0.bias', 'net.0.weight', 'net.1.bias', 'net.1.weight', 'net.3.bias', 'net.3.weight',
              'net.5.bias', 'net.5.weight')
STATE_SHAPES = {'net.0.weight': (20,), 'net.0.bias': (20,), 'net.1.weight': (64, 20), 'net.1.bias': (64,),
                'net.3.weight': (32, 64), 'net.3.bias': (32,), 'net.5.weight': (1, 32), 'net.5.bias': (1,)}


class NonFiniteStop(Exception):
    pass


class FitStop(Exception):
    pass


def shares(dev, r_idx):
    """Unnormalized window shares 1 / (evaluation recordings of the day x evaluation windows of the recording), the
    denominators taken on the full evaluated population (PC.Dev.win_share), then normalized once by their fsum."""
    s = np.asarray(dev.win_share[r_idx], dtype=np.float64)
    tot = math.fsum(s.tolist()) if len(s) else 0.0
    if not tot > 0.0:
        raise FitStop('zero weight total')
    return s / tot


def fit(PC, X20, J_mm, p, system, device, threads, hooks=None):
    """X20 (n_rows, 20) float64 in UTF-8 window-ID order; J_mm (n_rows,) native S0 Top-1 J (mm); p normalized shares.
    Returns the private record of the single fit (standardizer, seeds, final FP32 state after update 3000)."""
    X20 = np.asarray(X20, dtype=np.float64)
    if X20.ndim != 2 or X20.shape[1] != N_COLS or len(J_mm) != len(X20) or len(p) != len(X20):
        raise FitStop('table shape')
    for a in (X20, J_mm, p):
        if not np.all(np.isfinite(a)):
            raise NonFiniteStop()
    std = PC.Standardizer.fit(X20, p)
    if not (np.all(np.isfinite(std.mean)) and np.all(np.isfinite(std.sd))):
        raise NonFiniteStop()
    Zs = std.transform(X20)
    cfg = PC.Config(device=device, threads=threads)
    torch = PC.setup_torch(cfg)
    dev_t = torch.device(device)
    Zt = torch.from_numpy(Zs).to(dev_t)
    seed = PC.derived_seed(system, A_FINAL, B_FINAL)
    init_seed, samp_ss = PC.stream_seeds(seed)
    rng = np.random.Generator(np.random.PCG64(samp_ss))
    net = PC.make_net(Zs.shape[1], init_seed).to(dev_t)
    if hooks and hooks.get('pdiff_input'):                  # test observation: the exact input tensor and initial state
        hooks['pdiff_input'](Zs.copy(), {k: v.detach().cpu().clone().numpy() for k, v in net.state_dict().items()})
    opt = torch.optim.AdamW(net.parameters(), lr=LR, betas=BETAS, eps=EPS, weight_decay=WD)
    yt = torch.from_numpy((np.asarray(J_mm, dtype=np.float64) / TARGET_SCALE).astype(np.float32)).to(dev_t)
    cdf = np.cumsum(p)
    n_steps = 0
    for step in range(1, N_UPDATES + 1):
        draw = PC.weighted_draw(rng, cdf, cfg.batch)
        if hooks and hooks.get('pdiff_draw'):
            hooks['pdiff_draw'](step, draw)
        idx = torch.from_numpy(draw).to(dev_t)
        pred = net(Zt[idx])
        loss = torch.mean((pred - yt[idx]) ** 2)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        n_steps += 1
        if not math.isfinite(float(loss.detach())):
            raise NonFiniteStop()
        if hooks and hooks.get('pdiff_step'):
            hooks['pdiff_step'](step)
    if n_steps != N_UPDATES:
        raise FitStop('update count')
    state = {k: v.detach().cpu().clone().numpy() for k, v in net.state_dict().items()}
    if tuple(sorted(state)) != STATE_KEYS:
        raise FitStop('state keys')
    for k, v in state.items():
        if v.dtype != np.float32 or tuple(v.shape) != STATE_SHAPES[k]:
            raise FitStop('state shape')
        if not np.all(np.isfinite(v)):
            raise NonFiniteStop()
    return {'seed': int(seed), 'init_seed': int(init_seed), 'sampling_seedsequence': (int(seed), 2),
            'std_mean': np.asarray(std.mean, dtype=np.float64), 'std_sd': np.asarray(std.sd, dtype=np.float64),
            'std_mask': np.asarray(std.mask, dtype=bool), 'state': state, 'n_updates': n_steps,
            'batch': int(cfg.batch), 'device': str(device), 'threads': int(threads)}
