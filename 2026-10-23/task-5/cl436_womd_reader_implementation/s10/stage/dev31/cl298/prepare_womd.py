"""Run the specified fold and synthetic feature checks, then WOMD part A."""

import json
from pathlib import Path
import shutil

import numpy as np

from adapters import WOMD_INDEX, WOMD_ROOT, womd_features
from features import ALL_NAMES, REP_NAMES, S0_NAMES, assemble, history_columns, scenario_fold
from cl162.features_v1 import CTX_NAMES, ctx_vec
from cl244_core import s0_summary


def check_folds():
    # 16 ≡ 1 (mod 5). The SHA-256 hex digit sums are 478, 498 and 478.
    for scenario_id, expected in (("0", 3), ("Scene-A", 3), ("場景", 3)):
        if scenario_fold(scenario_id) != expected:
            raise ValueError(f"Hand-calculated fold mismatch for {scenario_id!r}")


def check_feature_layout():
    common, context, summaries = [], [], []
    expected_all, expected_rep = [], []
    for i, (n_w, l_w) in enumerate(((2, 0), (15, 1), (16, 2))):
        p = np.zeros((15, 21, 39), dtype=np.float32)
        mask = np.zeros((15, 21), dtype=bool)
        mask[:, 19:] = True
        p[:, 19, 0] = -float(i + 1)
        p[0, 20, 35] = i + 0.5
        traj = np.arange(360, dtype=float).reshape(6, 30, 2) + i
        probs = np.array([0, 1, 2, 3, 4, 5], dtype=float) / 15
        s0 = s0_summary(traj, probs)
        expected_s0 = [
            *probs, probs[5] - probs[4], *traj[5, 9], *traj[5, 19], *traj[5, 29],
            *np.std(traj[:, 29, :], axis=0),
        ]
        a, r = history_columns({"s0_obj_trajs": p, "s0_obj_trajs_mask": mask}, n_w, l_w)
        counts = [n_w / 100, l_w / 100, i + 0.5]
        expected_all.append([10.0 * (i + 1), i + 1, *counts, *expected_s0])
        common.append(a)
        summaries.append(s0)
        if l_w:
            context.append(r)
            expected_rep.append([*ctx_vec(p, mask), *counts, *expected_s0])
        elif r is not None:
            raise ValueError("Synthetic non-replaceable window unexpectedly has ctx")
    a, r = assemble(np.array(common), np.array(context), np.array(summaries), np.array([False, True, True]))
    np.testing.assert_array_equal(a, expected_all)
    np.testing.assert_array_equal(r, expected_rep)
    common_names = ("N_w_div_100", "L_w_div_100", "v0", *S0_NAMES)
    if ALL_NAMES != ("ego_speed_last2", "ego_path_len", *common_names) or REP_NAMES != (*CTX_NAMES, *common_names):
        raise ValueError("Synthetic feature headers differ")


def require_space():
    if shutil.disk_usage("/mnt/evo").free < 70_000_000_000:
        raise RuntimeError("/mnt/evo free bytes below 70 GB")


def main():
    check_folds()
    check_feature_layout()
    require_space()
    report = womd_features(WOMD_ROOT / "cl279_port", list(WOMD_INDEX), lambda msg: print(msg, flush=True))
    with (Path(__file__).resolve().parent / "A_WOMD.json").open("x", encoding="utf-8") as f:
        json.dump(report, f, sort_keys=True, indent=2, allow_nan=False)
        f.write("\n")


if __name__ == "__main__":
    main()
