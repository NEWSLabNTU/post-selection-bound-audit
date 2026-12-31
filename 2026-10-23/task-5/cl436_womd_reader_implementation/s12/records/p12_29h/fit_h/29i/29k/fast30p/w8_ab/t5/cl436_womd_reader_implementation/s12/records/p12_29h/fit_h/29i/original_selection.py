"""Bind only the original pure selection, gate and menu definitions."""

import math
from pathlib import Path
from types import SimpleNamespace

from original_math import KERNEL, _bind, load_original_math


def bind_selection(workspace):
    root = Path(workspace)
    fit = load_original_math(root)

    def bind(name, sha, definitions, **env):
        return _bind(root, f'{KERNEL}/{name}.py', sha, definitions, **env)

    c = bind('cl240_core', '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
             'SCORE_FRAMES N_NEAREST ade_mm gains donor_pools')
    p = bind('cl243_core', '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
             'dhat best_first', C=c)
    w = bind('cl248_core', '2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de',
             'gate_score gated')
    q = bind('cl244_core', '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
             'corr_gain select_lam_alpha')
    b = bind('cl253_core', 'e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2',
             'ALPHAS_B LAM_GATED_B LAM_C_B select_joint3')
    k = bind('cl259_core', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68',
             'KAPPAS n6_fit n6_lookup n6_inner n6_corr gate_nan pick_dhat window_realized '
             'first_donor _kept select_step select_s', C=c, P=p, W=w, K5=b)
    policy = _bind(root, 'cl162_policy_pipeline_code/code/cl162/core.py',
                   '44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca',
                   'RHOS N_GRID SEL_TOL_MM quantile7 grid_thresholds', math=math)
    agg = bind('stand_in', '98a2b487b196ed68afbcd8db83f0528867b8ee505f4232a2c5e5e48aaa03f814',
               'scenario_agg').scenario_agg
    grid = bind('cl245_core', 'd41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb',
                'grid_candidates').grid_candidates
    grid_api = SimpleNamespace(grid_thresholds=policy.grid_thresholds, agg3=agg)
    return SimpleNamespace(fit=fit, w=w, q=q, b=b, k=k, tol=policy.SEL_TOL_MM,
                           grid=grid, grid_api=grid_api, agg=agg)
