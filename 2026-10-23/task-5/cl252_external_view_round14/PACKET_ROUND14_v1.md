# Research packet (round 14): selection after correction, a bias audit, and a test of whether extra forward passes carry information

This packet is self-contained and reports definitions and results only. It contains no interpretation by the authors and no description of planned work. Units are millimetres (mm) unless stated. Everything is on one development set; nothing has been confirmed on held-out data. Numbers are three-seed averages unless a seed is named; brackets are nominal 98.75% day-level studentized bootstrap bands, descriptive only.

## 1. Setting

- **Predictor.** AutoBot (UniTraj), trained from scratch on the nuPlan training split; three training seeds, identical code and data; frozen. One forward pass outputs 6 trajectory modes with probabilities. The evaluated prediction is the Top-1 mode. Loss: ego Top-1 ADE over +0.1 to +3.0 s (30 frames at 10 Hz), in an ego-centred frame at the anchor time (x along the ego's heading).
- **Input budget.** At most K = 14 surrounding agents, filled with the 14 nearest. A window has L_w excluded candidates (median 31). An *action* swaps one included agent for one excluded candidate (14·L_w swaps; one extra forward pass each). All swap outputs are stored. "S0" is the native input.
- **Development set.** 2,915 windows from 40 vehicle-days; 2,455 windows have L_w ≥ 1 ("replaceable"). Aggregation: window → recording → vehicle-day, equally weighted; windows where a method does not act count as 0 gain. Every tuned quantity is chosen by nested five-fold cross-validation over vehicle-days.
- **Notation.** ŷ_0: native Top-1 trajectory. δ_a = ŷ_a − ŷ_0: shift caused by swap a. e = ŷ_0 − y: native error (30 × 2). Gain of an output z: J(S0) − mean_t |z_t − y_t|, with J(S0) = mean_t |e_t| ≈ 318.
- **Δ = 3.185**: the pre-registered smallest gain treated as material (1% of mean native error).

## 2. Results from earlier rounds that the reader needs

1. Hindsight best swap per window: H̄ = 63.9 (about 20% of the error). Worst swap: W̄ = 86.8. Mean |δ_a| ≈ 19.
2. Within a window, the rank correlation between a swap's gain and the projection of δ_a on the unit error direction has median 0.9999, mean 0.94–0.96.
3. Placebo truth: replacing e by another window's error (same speed stratum, other day, matched size) yields 78% of H̄; sign-flipped e 71%; e rotated by 90° 17%.
4. A pre-registered family of history-only selectors (no predictor outputs) realised at most 0.53.
5. **S-PI** (plug-in selection): with a prior p for the error (speed-decile mean of e from training folds), score each swap by mean|p| − mean|p + δ_a|, take the best, act above a nested threshold. Gain 9.75 [6.16, 13.34]; about 435 forwards per window.
6. **C-med** (direct correction, one forward, no selection): subtract the speed-decile element-wise median of e (training folds) from ŷ_0. Gain 13.66 [7.29, 20.02].
7. Average of the three seeds' native Top-1 trajectories: gain 9.01 [7.62, 10.39].

## 3. Selection on top of the correction

Baseline: the C-med-corrected prediction ŷ_0 − ẽ, with residual r = e − ẽ. Every arm's gain is reported as an increment over C-med (13.66).

- **Residual priors** (training folds only): R-mean (speed-decile mean of r); R-learn (ridge regression predicting the 60 components of r from decision-time features of the native forward pass: 18 summaries of agent histories, counts, ego speed, 15 summaries of the native output; "rep" trains on replaceable windows, "all" on all windows with a reduced feature set).
- **S-PI-c**: S-PI on the corrected baseline with prior r̂. **C-c**: a second, always-on correction ŷ_0 − ẽ − λ r̂, λ chosen in inner folds. In this experiment S-PI-c used the prior λ*·r̂ with λ* and the ridge strength chosen for C-c.

| Increment over C-med | R-mean | R-learn-rep | R-learn-all |
|---|---|---|---|
| S-PI-c | −0.31 [−1.58, 0.97] | +1.04 [0.57, 1.51] | +1.30 [0.77, 1.82] |
| C-c | 0 (λ* = 0 in every fold) | +0.33 [−0.29, 0.96] | +0.43 [−0.35, 1.22] |
| S-PI-c − C-c | −0.31 | +0.71 [0.44, 0.98] | +0.86 [0.43, 1.30] |

- S-PI-c acts in 46–52% of windows with the learned priors. An additive approximation needing about 59 forwards gives the same increments (+1.12, +1.30).
- Hindsight headroom on the corrected baseline: 64.1 (ratio to the uncorrected 1.004). Donor-placebo ratio 0.751 (uncorrected 0.776). Rank correlation of gain with the projection on the residual direction: median 0.9999.
- Per seed, S-PI-c (R-learn-all) increment: 0.94, 2.04, 0.90.

## 4. Bias audit and native modes

**4.1 Same-statistic comparison and controls** (uncorrected baseline; speed-decile priors).

| Quantity | Value |
|---|---|
| S-PI with the median prior | 8.90 [6.13, 11.67] |
| S-PI (median prior) − C-med | −4.76 [−9.45, −0.07] |
| S-PI median prior − S-PI mean prior | −0.85 [−2.81, 1.11] |
| Unstratified (global) median prior: S-PI / correction | 0.12 / 0.27 |
| Wrong-decile prior (decile d → 9 − d): S-PI / correction | 0.56 [−0.09, 1.22] / −58.6 |
| Sign-flipped prior: S-PI / correction | −0.07 / −42.6 |

**4.2 Along-track (x) bias profile**, weighted mean of e_x in metres at +3.0 s, three speed strata (< 0.5, 0.5–5, ≥ 5 m/s):

| Stratum (windows) | Top-1 | Probability-weighted mean of the 6 modes | Constant-velocity extrapolation |
|---|---|---|---|
| < 0.5 m/s (966) | −0.240 | +0.263 | −0.266 |
| 0.5–5 m/s (698) | +0.067 | +0.156 | +0.101 |
| ≥ 5 m/s (1,251) | +0.429 | +0.201 | +0.433 |

- Shape of the Top-1 mean curve over 0.1–3.0 s: ≥ 5 m/s stratum, linear fit R² 0.96 (slope 0.127 m/s; stratum mean speed 9.0 m/s), quadratic 0.92, constant 0 (centred); < 0.5 m/s stratum, quadratic R² 0.996, and the *median* of e_x there is ≈ 0 at every horizon.
- Split by initial acceleration a0 estimated from the last 1 s of history (≥ 5 m/s stratum, +3.0 s): Top-1 +0.515 / +0.399 / +0.421 for a0 < −0.5 / |a0| ≤ 0.5 / a0 > 0.5 m/s²; constant velocity +4.29 / +0.52 / −2.04.
- The +3.0 s bias has the same sign on 90% (< 0.5 m/s) and 92.5% (≥ 5 m/s) of the 40 days and in all five city groups. Input history is confirmed at exactly 0.1 s spacing in the output frame; x is the ego heading at the anchor.
- Replacing Top-1 by the probability-weighted mean of the modes: gain −14.1 [−22.8, −5.5].

**4.3 Native modes.**
- Hindsight best of the 6 native modes (one forward): 194.4 over all windows; 165.9 on replaceable windows, where the swap headroom is 63.9. The best native mode is not Top-1 in 64% of windows.
- **R-native**: same prior and scoring rule as S-PI, choosing among the 5 non-Top-1 native modes, replaceable windows only: gain 4.18 [−3.22, 11.59] (median prior), 3.69 [−1.88, 9.26] (mean prior); per seed (median) 7.9, 8.2, −3.5. R-native − S-PI: −4.72 [−10.06, 0.63] (median), −6.06 [−9.98, −2.15] (mean). R-native − C-med: −9.47 [−12.87, −6.08].
- For each window where S-PI (median prior) acts, the chosen swap's Top-1 trajectory was matched to its nearest native S0 mode. In 12.8% of acted windows that mode is not the S0 Top-1 mode; those windows contribute 4.60 [2.33, 6.88] of S-PI's 8.90 (per seed 6.31, 6.07, 1.43), the rest 4.30 [2.49, 6.10].

## 5. Do extra forward passes carry information about the error?

**5.1 Design.** Target: the residual r after C-med. Predictor: ridge regression r̂ from one of four nested-in-cost feature sets (replaceable windows; fixed before the run):

| Set | Features | Forwards needed |
|---|---|---|
| F0 | the 36 decision-time features of section 3 (R-learn-rep) | 1 |
| F1 | F0 + from the 6 native modes: (probability-weighted mean − Top-1) trajectory (60), probability-weighted per-frame spread of the modes (60), Top-1 probability, probability entropy | 1 |
| F2 | F1 + mean and standard deviation over a cheap subset of swaps (L_w + 13 of them) of δ_a per frame and component (120) | L_w + 14 |
| F3 | F1 + the same statistics over all swaps (120) | 1 + 14·L_w |

Three uses of p = λ·r̂ on the corrected baseline: **C** always-on correction (subtract p); **CG** gated correction (subtract p only where mean_t|p_t| exceeds a nested threshold); **S** selection (S-PI-c with prior p; always searches all swaps).

**5.2 Tuning.** "Decoupled" (the registered version of this experiment): the ridge strength α is chosen per fold by inner-holdout prediction error mean_t|r_t − r̂_t| from {0.01, …, 10000} and shared by the three uses; each use then chooses its own λ (C: 0–1; CG and S: 0.1–2.0 jointly with the threshold) by its own inner-holdout gain. "Coupled" (the section-3 procedure, reported for F0 only): α from {0.1, …, 1000} and λ chosen jointly by the gain of the always-on correction; CG and S borrow them and tune only the threshold.

**5.3 Facts about the tuning.** Under decoupled tuning all 60 fold choices (4 sets × 3 seeds × 5 folds) picked α = 10000, the top of the grid. With F0, C chose λ = 0 in every fold (so C(F0) equals C-med), and CG(F0) acts in 0.07% of windows. Under coupled tuning the F0 choice is mostly α = 0.1, λ = 0.1.

**5.4 Results** (increment over C-med; action rate in parentheses where relevant).

| Use | F0 decoupled | F1 | F2 | F3 | F0 coupled |
|---|---|---|---|---|---|
| C | 0.00 | +0.03 | +0.05 | +0.29 [−0.17, 0.74] | +0.33 [−0.29, 0.96] |
| CG | 0.00 (0.07%) | +3.10 [−0.92, 7.11] (4.7%) | +2.91 [−1.20, 7.03] (5.5%) | +2.35 [−1.20, 5.89] (4.0%) | +0.72 [0.17, 1.26] |
| S | +0.05 [−0.77, 0.86] (38%) | +1.48 [−0.76, 3.72] (22%) | +1.31 [−1.36, 3.99] (34%) | +2.48 [0.47, 4.49] (37%) | +1.04 [0.57, 1.51] |

Registered primary contrasts: S(F3) − S(F0) = +2.43 [0.11, 4.75] (per seed −0.09, +3.32, +4.06); CG(F3) − CG(F0) = +2.34 [−1.20, 5.88] (per seed +0.90, +2.05, +4.07).

Further paired contrasts. Those marked † were computed after the results above had been seen.

| Contrast | Value |
|---|---|
| CG(F1) − C(F1) | +3.07 [−0.91, 7.05] |
| S(F1) − CG(F1) | −1.62 [−4.38, 1.15] |
| S(F3) − CG(F3) | +0.13 [−2.54, 2.80] |
| † CG(F3) − CG(F1) | −0.75 [−2.24, 0.73] |
| † CG(F2) − CG(F1) | −0.18 [−0.94, 0.58] |
| † S(F3) − S(F1) | +1.00 [−0.71, 2.70] |
| † S(F2) − S(F1) | −0.17 [−1.10, 0.77] |
| † C(F3) − C(F1) | +0.26 [−0.04, 0.56] |
| † CG(F1) − CG(F0 coupled) | +2.38 [−1.63, 6.39] |
| † S(F3) − S(F0 coupled) | +1.43 [−0.60, 3.47] |
| † CG(F0 coupled) − C(F0 coupled) | +0.38 [0.16, 0.60] |
| † S(F0 coupled) − CG(F0 coupled) | +0.33 [0.12, 0.53] |
| † CG(F1) − S(F3) | +0.62 [−2.49, 3.73] |
| S(F0 decoupled) − S(F0 coupled) | −1.00 [−1.84, −0.15] |

**5.5 The gated correction with F1** (one forward pass). Chosen per fold: λ between 0.7 and 1.0, gate threshold on mean_t|p_t| between 136 and 420 mm (13 of 15 folds between 170 and 275). Per seed: increment +1.58, +4.04, +3.67; windows where it changes the output: 106, 129, 176 of 2,915, on 31, 35, 36 of the 40 days. † Share of the positive contribution carried by the five largest days: 0.55, 0.52, 0.50. † Increment after removing the single largest day: 1.05, 2.64, 3.08; after removing the three largest: 0.22, 1.60, 2.15.

## 6. Questions

Answer in order. Commit to positions and numbers.

1. **What is and is not established** by sections 3–5, and what is the most tempting overclaim in each direction?
2. **Extra forward passes.** Do the swap forward passes carry realisable information about the error beyond what the native forward pass already provides? Give your reading of section 5, say exactly how the facts in 5.3 change what the registered primary contrasts can be taken to show, and give a probability.
3. **Selection versus correction.** Once gating is separated from the actuator (section 5, and the coupled F0 contrasts), what remains that is specific to choosing agents? Give the most likely mechanism for S − CG = +0.33 [0.12, 0.53] under coupled tuning and for S − CG ≤ 0 with F1 and F2.
4. **The gated one-forward correction (5.5).** How much of +3.10 do you expect to be real? Name the most likely artefact, the mechanism that would make it real, and the single measurement on stored outputs that best separates the two.
5. **The speed-stratum bias (4.2).** Which is it: a property of this model's Top-1 output, a train-to-development shift, or a property of the driving data that any predictor of this kind would share? Give probabilities and the one measurement that decides.
6. **Next steps and the paper.** (a) Up to four next experiments, ranked by information per cost, each with the outcome that would change your view. (b) The strongest contribution that is defensible from sections 2–5 as they stand, and the single result that would most change its strength. (c) Probabilities, on held-out data with everything fixed in advance: a one-forward method using only the native modes adds ≥ Δ over C-med; any agent-selection method adds ≥ Δ over the best one-forward correction; the speed-stratum bias of section 4.2 appears on training-split windows at half or more of its development size.
