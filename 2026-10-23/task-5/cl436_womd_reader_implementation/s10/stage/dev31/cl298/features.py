"""Shared CL245 F0 feature construction for the two adapters."""

import hashlib

import numpy as np

from cl131 import cache_build
from cl162 import features_v1
from cl244_core import s0_summary


COUNTS = ("N_w_div_100", "L_w_div_100", "v0")
S0_NAMES = (
    *(f"s0_prob_{i}" for i in range(6)),
    "s0_prob_gap",
    *(f"s0_top1_{axis}_{t}s" for t in (1, 2, 3) for axis in ("x", "y")),
    "s0_endpoint_sd_x", "s0_endpoint_sd_y",
)
ALL_NAMES = ("ego_speed_last2", "ego_path_len", *COUNTS, *S0_NAMES)
REP_NAMES = (*features_v1.CTX_NAMES, *COUNTS, *S0_NAMES)


def scenario_fold(scenario_id):
    digest = hashlib.sha256(("womd-fold-v1|" + scenario_id).encode("utf-8")).hexdigest()
    return int(digest, 16) % 5


def history_columns(arrays, n_w, l_w):
    trajectories = arrays["s0_obj_trajs"]
    masks = arrays["s0_obj_trajs_mask"].astype(bool)
    p = trajectories[0, :, :2].astype(np.float64)
    valid = features_v1.valid_frames(masks[0])
    speed = float(np.hypot(*features_v1.last2_velocity(p, valid))) if len(valid) >= 2 else 0.0
    ego = (speed, features_v1.path_length(p, valid))
    v0 = cache_build.ego_features({"obj_trajs": trajectories, "obj_trajs_mask": masks})["ego_speed_t0_mps"]
    counts = np.array([n_w / 100.0, l_w / 100.0, v0])
    ctx = features_v1.ctx_vec(trajectories, masks) if l_w >= 1 else None
    return np.concatenate((ego, counts)), ctx


def assemble(common, ctx, summary, replaceable):
    """Keep global row alignment, with no rep feature row outside the replaceable set."""
    all_features = np.column_stack((common, summary))
    rep_features = np.column_stack((ctx, common[replaceable, 2:], summary[replaceable]))
    if not (np.isfinite(all_features).all() and np.isfinite(rep_features).all()):
        raise ValueError("Non-finite F0 feature")
    return all_features, rep_features


def ledger_summary(arrays, s0):
    return s0_summary(arrays["traj"][s0], arrays["probs"][s0])
