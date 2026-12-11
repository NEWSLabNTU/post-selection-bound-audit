# Completed-seed self diagnosis: skillformer_seed_20261003
100 scenes / 100 parents; 96 eligible r2; 4 structural exclusions.
Full exact r2 actions: 4,620,141. No inference or training performed.
Primary population: identical 96 eligible scenes; scene-equal means.

| Metric | Mean [descriptive 95% interval] |
|---|---|
| baseline_ADE_m | 0.461228056 [0.374125812, 0.559657486] |
| J_le1_m | 0.357531079 [0.288526731, 0.438983642] |
| J_le2_m | 0.316299994 [0.251121381, 0.396593480] |
| G_le1_m | 0.103696977 [0.073819561, 0.140301547] |
| G_le2_m | 0.144928062 [0.107924733, 0.189346671] |
| additional_r2_m | 0.041231085 [0.031082050, 0.054524950] |
| additional_r2_over_J0 | 0.105909092 [0.089119454, 0.124871342] |
| r2_uniform_gain_m | -0.000411151 [-0.012344718, 0.012860531] |
| r2_self_top5_gain_m | 0.098231992 [0.071266487, 0.132610754] |

Additional gain >1e-5 m: 94/96.
Median additional gain: 0.023370478 m.

## Interpretation limits
- No cross-seed r2 transfer has been computed here.
- Cumulative r<=2 includes baseline and r1; nonnegative extra gain is constructed.
- Self Top-5% and best actions use future ground truth; these are oracle descriptions.
- r1/r2 self Top-5% contrasts use different action domains; not a matched search-budget experiment.
- Means are scene-equal; intervals reuse original parent bootstrap and are descriptive, unadjusted.
- Action counts are not independent sample counts; no causal-interaction conclusion.
- A single trained instance cannot establish across-seed stability.
- Original contract/reference manifests retain full experiment provenance; this archive contains only the selected completed seed, not the whole workspace.
