# Title

**When Frozen Trajectory Priors Lose Their Advantage Under Reduced Observation**

SkillFormer · Idea Spark standard card · 24 October 2026

**Status:** untested proposal after one bounded revision, not a validated finding or an official ResearchStudio pass. No model training or data experiment was run; independent post-revision review is still missing.

## Motivation

A codec that reconstructs individual futures well may still be an unhelpful restriction on a scene-conditioned point prediction. SkillFormer predicts one eight-dimensional code and decodes one 30-point trajectory; its existing loss already combines latent and trajectory supervision. The proposal therefore does not add a “new” trajectory loss or decoder. [Pinned implementation](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L36-L92)

The question is whether the same frozen decoder helps with full observations but hurts average displacement error (ADE) when information is removed. Frozen output-only training, raw-waypoint comparisons and the broader tension between averaging and valid outputs already have precedents. The possible contribution is a specific, refutable empirical boundary—not new averaging, inverse fitting or decision theory. [LaPla](https://arxiv.org/html/2609.04070v1), [WALT](https://arxiv.org/html/2609.30436v1), [Perception–Distortion](https://arxiv.org/pdf/1711.06077v4)

## Method

Keep the codec, three-second single-output task and eligible future records fixed. Use full input, no non-ego agents, and ego-history/current-anchor-only input, consistently in training and testing.

### Background

- **S1:** Separate design/training, validation/solver tuning, action calibration and test logs. Bind every checkpoint and normalization source; unverifiable test exclusion makes a run ineligible.
- **S2:** Construct nested groups from permitted past/current inputs only: ego, then map, then neighbors. Choose grouping and occupancy rules before testing; verify that removed channels cannot leak through attention masks.

### Conditional-action diagnostic

- **S3:** On calibration logs, fit raw mean `a_c`, mean of decoded futures `b_c`, latent-mean-then-decode sham `s_c`, and the explicitly added unrestricted ADE action `u_c`. Cache dispersion `V_c`, reconstruction error `R_c` and mean reconstruction bias.
- **S4:** Fit decoded action `p_c` to the raw mean; `G_c` records its attained squared mismatch, not a proven representation floor. Also fit restricted action `v_c` to the same calibration ADE objective as `u_c`. Use multiple starts, two optimizer families and predeclared stability checks. `R` is Gaussian-start count: cell pools have `n_c+R+2` starts and native pools `R+2`, before deduplication. Native starts use the predicted path and frozen calibration statistics, never the scored future.

### Validation

- **S5:** Score all fixed actions on independent outcomes. Report raw-to-projected, raw-to-decoded-average and projected-to-decoded-average contrasts separately, plus `v_c` versus `u_c`. Compare high/low `G` within `V/R` strata and report occupancy/exclusions. The `p_c→b_c` contrast is compound; `b_c` need not be outside the decoder range.
- **S6:** Train original joint-loss, output-only frozen-D and raw-waypoint heads with paired seeds and matched budgets. The principal output-only/raw comparison uses identical mean SmoothL1 settings and common validation-ADE selection; the original joint arm is replication.
- **S7:** Project native raw predictions through the same decoder and score the actual changed trajectories without retraining their scene encoder.
- **S8:** Report record-weighted risks with whole-log uncertainty, exclusions and solver-indeterminate mass. Unchanged reconstruction on common records is a sanity check, not a discovery.
- **S9:** Require the conditional-cell and native findings to agree across held-out logs, paired seeds and codec replications. Preserve negative or indeterminate results rather than add a rescue module.

**Falsification.** Predict lower frozen-D than raw ADE with full input, higher ADE after information reduction, and selective independent-test `p_c→b_c` recovery in high-`G` cells beyond `V/R` that the sham does not reproduce. Native raw projection and output-only/raw comparisons must corroborate the observation-dependent harm. Reject the positive claim if reversal or selective recovery is absent, output-only tuning or stronger inverse fitting removes it, it depends on unconverged fits or one tuned configuration, or it occurs only in artificial cells. The audit-added ADE-matched controls must also support an explanation beyond squared-centroid action choice; otherwise withhold the ADE-action-exclusion interpretation. No numeric success bar is invented.

**Resources.** Data entitlement, weights, hardware and user ceiling are unknown. Original unbenchmarked placeholders were 0.25–2 GPU-days for a pilot and 12–40 for a small full campaign on an 80GB-class reference device. The revised controls have not been costed into those ranges. Count actual runs, sample-dependent ADE fitting, restarts, solver trials, preprocessing and storage before authorized execution. No external model/API service is required. A pilot is not a complete falsification.

**Open limits.** One logged future does not identify all possible futures or intent; finite cells and solvers do not prove global decoder exclusion. Coordinate/mask/runtime correctness, source provenance and novelty coverage remain unresolved. Single-output open-loop fidelity does not establish physical feasibility or driving safety.
