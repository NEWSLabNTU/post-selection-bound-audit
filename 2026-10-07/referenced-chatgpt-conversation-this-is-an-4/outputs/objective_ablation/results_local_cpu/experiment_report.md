# Fixed-architecture cross-backbone objective ablation

Completed100 scenes, native SF K18/WF K19, five folds, three seeds. Same frozen184D, SiLU MLP, AdamW,100 updates,512 pairs,LayerNorm and zero-score selection rule. Only the predeclared gain-based loss weights change. No GPU or native predictor forward was used.

Baseline OOF decisions and utilities reproduced the original30 models; initialization matched across losses. Windows CPU parameter arithmetic differs slightly from Linux. All four groups in the local comparison use the same CPU runtime. The separate fold0/single-seed1000-step train-only probe is not part of the100-step main comparison.

| Model | Loss | Mean U (mm) | Relative ADE improvement (%) | Worst5% U (mm) | Worst10% U (mm) | Catastrophic D<−0.1 (%) | Catastrophic D<−0.5 (%) | Beneficial (%) | Oracle percentile (lower better) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SF | baseline | +5.791 | +1.256 | -105.669 | -73.191 | 2.00 | 0.00 | 59.00 | 41.59 |
| SF | magnitude_BCE | +2.488 | +0.539 | -113.610 | -80.630 | 3.00 | 0.00 | 55.67 | 41.54 |
| SF | magnitude_RankNet | +5.113 | +1.109 | -105.524 | -77.349 | 2.00 | 0.00 | 58.33 | 41.97 |
| SF | tail_combined | +3.608 | +0.782 | -99.988 | -64.775 | 2.00 | 0.00 | 57.00 | 44.71 |
| WF | baseline | -17.656 | -2.056 | -739.083 | -391.295 | 3.67 | 1.00 | 58.00 | 48.10 |
| WF | magnitude_BCE | -16.283 | -1.896 | -730.657 | -392.731 | 3.67 | 1.00 | 54.00 | 48.98 |
| WF | magnitude_RankNet | -17.043 | -1.984 | -717.973 | -382.556 | 3.33 | 1.00 | 57.00 | 49.07 |
| WF | tail_combined | -16.855 | -1.962 | -687.045 | -358.742 | 2.00 | 1.00 | 53.00 | 55.41 |

Worst tails rank100 scene utilities after seed averaging. All no-op/zero-swap scenes remain in the denominator. Beneficial/selection proportions count300 scene×seed decisions descriptively, not300 independent scenes. Oracle rank excludes scenes without positive oracle gains.

| Model | Loss | Mean U95% CI (mm) | Delta vs baseline (mm) | Paired delta95% CI (mm) | Positive seeds/folds |
|---|---|---|---:|---|---|
| SF | baseline | [-1.964, 13.731] | +0.000 | [0.000, 0.000] | 3/3; 5/5 |
| SF | magnitude_BCE | [-5.745, 10.624] | -3.303 | [-7.139, -0.438] | 3/3; 3/5 |
| SF | magnitude_RankNet | [-3.059, 13.705] | -0.678 | [-2.325, 1.312] | 3/3; 4/5 |
| SF | tail_combined | [-3.307, 10.174] | -2.183 | [-6.891, 2.054] | 3/3; 4/5 |
| WF | baseline | [-94.972, 34.242] | +0.000 | [0.000, 0.000] | 0/3; 1/5 |
| WF | magnitude_BCE | [-93.744, 35.147] | +1.372 | [-5.908, 10.843] | 0/3; 2/5 |
| WF | magnitude_RankNet | [-94.357, 34.276] | +0.613 | [-2.655, 5.046] | 0/3; 2/5 |
| WF | tail_combined | [-92.261, 34.109] | +0.801 | [-7.612, 8.825] | 0/3; 2/5 |

Bootstrap:5000 scene draws after seed averaging, paired deltas on matching scenes, conditional on the fitted OOF models. Multiple predeclared losses and previously developedVal100 make this exploratory rather than independent external validation.

## Cross-backbone screen

magnitude_BCE: WF delta=+1.372mm; SF delta=-3.303mm; descriptive dual-backbone screen=False; conditional paired-CI screen=False.

magnitude_RankNet: WF delta=+0.613mm; SF delta=-0.678mm; descriptive dual-backbone screen=False; conditional paired-CI screen=False.

tail_combined: WF delta=+0.801mm; SF delta=-2.183mm; descriptive dual-backbone screen=False; conditional paired-CI screen=False.

The predeclared SF−1mm noninferiority margin is an exploratory practical tolerance, not a proven scientific standard. A favorable result supports the importance of objective matching in this fixed representation/architecture/training setup; it does not uniquely identify representation sufficiency or universal relevance.

## Separate train-only optimization probe

| SF update | Train mean selected U (mm) | Recall D<−0.1 | Recall D<−0.5 |
|---|---:|---:|---:|
| 100 | +23.778 | 0.8951 | 1.0000 |
| 250 | +34.674 | 0.8426 | 1.0000 |
| 500 | +35.925 | 0.8358 | 0.9931 |
| 1000 | +38.478 | 0.9225 | 1.0000 |

| WF update | Train mean selected U (mm) | Recall D<−0.1 | Recall D<−0.5 |
|---|---:|---:|---:|
| 100 | -19.612 | 0.7075 | 0.7041 |
| 250 | +66.271 | 0.7568 | 0.8980 |
| 500 | +60.155 | 0.8518 | 0.9490 |
| 1000 | +76.460 | 0.9055 | 0.9354 |

Train catastrophic-action recall means the fraction of D<−t actions with score<=0, distinct from the catastrophic selected-scene rate. BCE already includes all train actions; probe pair sampling remains512 and is not exhaustive over all action pairs. Longer training with the original objective is an optimization probe, not a mathematical capacity upper bound.

All fold/seed/scene metrics, train/OOF oracle/ranking diagnostics, catastrophic-action recall and single-scene influence checks are preserved in tables/. All120 main rankers,2 probe weights and action scores remain in the experiment directory.
