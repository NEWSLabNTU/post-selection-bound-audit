from pathlib import Path
from skill_future_selector_v1_1.core import (
    MODEL, SEED, require, read, write, digest, sha, save_npz, load_npz,
    folds, valid_rows, rotate, action, selection_features, shared_features,
    cv_predictions, skill_to_world, interval, action_axes,
)

ARM = 'context_skill'
PROTOCOL = dict(
    version=2, implementation='shared_history_one_interaction_v2', model=MODEL,
    seed=SEED, neighbors=18, outer_folds=5, inner_motion_folds=4,
    motion_hidden=64, motion_heads=4, context_neighbors=8,
    dynamic_transform='Fixed asinh(acceleration_estimate/5) and asinh(yaw_rate_estimate/2); no future-based clipping or tuning',
    motion_max_updates=600, motion_min_updates=100, motion_eval_interval=25,
    motion_patience=6, motion_validation_fraction=0.2, motion_batch_scenes=4,
    motion_lr=0.001, weight_decay=0.0001, trajectory_weight=2.0,
    latent_weight=1.0, selector_updates=100, selector_lr=0.001,
    selector_widths=[184, 32, 16, 1], ranking_weight=0.1,
    gain_scale_m=0.02, threshold_m=0.0, future_seconds=3.0,
    forecast_times_s=[0.5, 1., 1.5, 2., 2.5, 3.],
    bootstrap_draws=2000, latency_warmup=10, latency_repetitions=50,
    interpretation='Exploratory development on already observed Val100; one frontend seed; no fresh confirmation',
    controls='Verified corrected v1.1 out-of-fold history/CV/old-skill actions; same frozen downstream and scene folds',
    fallback='Nonvehicle or unavailable present: unchanged CV; no future visibility in online branch',
)

def code_hashes():
    return {p.name: sha(p) for p in sorted(Path(__file__).parent.glob('*.py'))}
