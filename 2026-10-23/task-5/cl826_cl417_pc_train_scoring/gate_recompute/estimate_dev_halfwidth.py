"""Inference only: chance that the dev first-pair e(J) half-width exceeds Delta.

Uses the CL826 training-window J day tables as the variance source, the bound d5.band,
and the dev block day counts of the frozen design (X 16, Y 10). Normal day values,
day-to-day variances drawn from their posterior given the training tables
(scaled inverse chi-square), then scaled by an assumed dev/train variance ratio.
No dev data are read.
"""
import json
import sys
from pathlib import Path

import numpy as np

T5 = Path(sys.argv[1])
sys.path.insert(0, str(T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval"))
import d5  # noqa: E402

tables = json.load(open(T5 / "cl826_cl417_pc_train_scoring/run_02/terminal_products/241/score/J_daily_tables.json",
                        encoding="utf-8"))
x = np.array(list(tables["X"].values()))
y = np.array(list(tables["Y"].values()))
sx2, sy2 = np.var(x, ddof=1), np.var(y, ddof=1)
se_train = np.sqrt(sx2 / len(x) + sy2 / len(y)) / 2
train = d5.band((tables["X"], tables["Y"], {}), d5.CONTRASTS["e"])
w_train = (train["upper"] - train["lower"]) / 2
print("TRAIN", json.dumps(dict(n=[len(x), len(y)], sd=[float(np.sqrt(sx2)), float(np.sqrt(sy2))],
                               se=float(se_train), w=w_train, w_over_se=w_train / float(se_train))))
NX, NY = 16, 10
se_dev_plugin = np.sqrt(sx2 / NX + sy2 / NY) / 2
print("PLUGIN", json.dumps(dict(se_dev=float(se_dev_plugin), w_dev_at_train_ratio=float(se_dev_plugin) * w_train / float(se_train),
                                delta=d5.DELTA_MM)))
rng = np.random.default_rng(20261201)
SIMS = 300
for ratio in (0.6, 0.8, 1.0, 1.2):
    over = 0
    widths = []
    for _ in range(SIMS):
        vx = sx2 * (len(x) - 1) / rng.chisquare(len(x) - 1) * ratio
        vy = sy2 * (len(y) - 1) / rng.chisquare(len(y) - 1) * ratio
        tx = {f"x{i:02d}": float(v) for i, v in enumerate(rng.normal(0, np.sqrt(vx), NX))}
        ty = {f"y{i:02d}": float(v) for i, v in enumerate(rng.normal(0, np.sqrt(vy), NY))}
        b = d5.band((tx, ty, {}), d5.CONTRASTS["e"])
        if not b["usable"]:
            continue
        w = (b["upper"] - b["lower"]) / 2
        widths.append(w)
        over += w > d5.DELTA_MM
    print("SIM", json.dumps(dict(variance_ratio_dev_over_train=ratio, sims=len(widths),
                                 p_w_over_delta=over / len(widths), median_w=float(np.median(widths)))))
