# Research packet (round 15): repaired tuning, three uses of the swap forward passes, and an unfitted gated correction

This packet is self-contained and reports definitions and results only. It contains no interpretation by the authors and no description of planned work. Units are millimetres (mm) unless stated. Everything is on one development set; nothing has been confirmed on held-out data. Numbers are three-seed averages unless a seed is named; brackets are nominal 98.75% day-level studentized bootstrap bands, descriptive only. The experiment in sections 3–6 was designed after the results in section 2 had been seen; its specification, with fixed endpoints and readings, was written and timestamped before it was run.

## 1. Setting

- **Predictor.** AutoBot (UniTraj), trained from scratch on the nuPlan training split; three training seeds, identical code and data; frozen. One forward pass outputs 6 trajectory modes with probabilities. The evaluated prediction is the Top-1 mode. Loss: ego Top-1 ADE over +0.1 to +3.0 s (30 frames at 10 Hz), in an ego-centred frame at the anchor time (x along the ego's heading).
- **Input budget.** At most K = 14 surrounding agents, filled with the 14 nearest. A window has L_w excluded candidates (median 31). An *action* swaps one included agent for one excluded candidate (14·L_w swaps; one extra forward pass each; median 435 forward passes per window for the full set). All swap outputs are stored. "S0" is the native input.
- **Development set.** 2,915 windows from 40 vehicle-days; 2,455 windows have L_w ≥ 1 ("replaceable"). Aggregation: window → recording → vehicle-day, equally weighted; windows where a method does not act count as 0 gain. Every tuned quantity is chosen by nested five-fold cross-validation over vehicle-days: for outer fold a, models are fitted on the other four folds, and tuning uses inner hold-out predictions inside those four folds.
- **Notation.** ŷ_0: native Top-1 trajectory. δ_a = ŷ_a − ŷ_0: shift caused by swap a (mean |δ_a| ≈ 19). e = ŷ_0 − y: native error (30 × 2). Gain of an output z: J(S0) − mean_t |z_t − y_t|, with J(S0) = mean_t |e_t| ≈ 318.
- **Δ = 3.185**: the pre-registered smallest gain treated as material (1% of mean native error).

## 2. Earlier results the reader needs

1. Hindsight best swap per window: H̄ = 63.9. Within a window, the rank correlation between a swap's gain and the projection of δ_a on the unit error direction has median 0.9999.
2. Placebo truth for the swap set: replacing e by another window's error (same speed stratum, other day, matched size) yields 77.6% of H̄; sign-flipped e 71.0%; e rotated by 90° 17.3%.
3. **C-med** (one forward, no selection): subtract the speed-decile element-wise median of e, fitted on other development days, from ŷ_0. Gain 13.66 [7.29, 20.02]. All arms below are increments over this corrected baseline ŷ_c = ŷ_0 − ẽ, with residual r = e − ẽ.
4. **Ridge predictions of r** (60 outputs; features standardised on the training windows; intercept unpenalised; fitted on replaceable windows). Feature sets, all computable at decision time:
   - F0 (36 columns, one forward): 18 summaries of agent histories, two counts, ego speed, 15 summaries of the native output (mode probabilities, Top-1 positions at 1/2/3 s, spread of mode endpoints).
   - F1 = F0 + 122 columns from the 6 native modes (probability-weighted mean of the modes minus Top-1, 60; weighted dispersion, 60; Top-1 probability; entropy). One forward.
   - F3 = F1 + 120 columns: per-time mean and standard deviation of δ_a over all swaps. Needs the full swap set.
5. **Three uses of a prediction r̂** (p = λ r̂):
   - C: always-on correction ŷ_c − p.
   - CG: gated correction, ŷ_c − p only where mean_t|p_t| > τ.
   - S: selection. Score every swap by mean_t|p_t| − mean_t|p_t + δ_a,t|, take the best, act where the score > τ. The output is the stored model output under that swap, shifted by −ẽ.
6. **Two earlier tuning protocols and what they gave** (increment over C-med):
   - "Coupled": the ridge strength α ∈ {0.1, …, 1000} and λ ∈ {0, 0.1, …, 1.0} are chosen jointly by the inner-holdout gain of C; CG and S borrow them and tune only τ. Typical choice α = 0.1, λ = 0.1. F0: C +0.33 [−0.29, 0.96], CG +0.72 [0.17, 1.26], S +1.04 [0.57, 1.51].
   - "By error": α ∈ {0.01, …, 10000} is chosen by inner-holdout prediction error and shared; each use then tunes its own λ (C: 0–1; CG, S: 0.1–2.0) and τ. All folds chose α = 10000. F0: C 0.00, CG 0.00, S +0.05 [−0.77, 0.86]. F1: C +0.03, CG +3.10 [−0.92, 7.11] (acts in 4.7% of windows), S +1.48 [−0.76, 3.72]. F3: C +0.29, CG +2.35 [−1.20, 5.89], S +2.48 [0.47, 4.49].

## 3. Repaired tuning: every use chooses its own (α, λ, τ) by its own inner-holdout gain

Grids: α ∈ {0.1, 10, 1e3, 1e5, 1e7} (the two ends are close to no shrinkage and to intercept-only); λ ∈ {0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0} for CG and S, the same plus 0 for C; τ on a 12-point grid of the inner-holdout scores including "act everywhere". Ties within a small tolerance go to the smaller λ, then the larger α. Nothing is shared between uses. The code first reproduced the earlier protocols' per-window results bit for bit.

| Arm | Increment over C-med | Action rate | Mean realised gain on acted windows | Forward passes per window (median) |
|---|---|---|---|---|
| C(F0) | +0.33 [−0.29, 0.96] | 84% | +0.4 | 1 |
| CG(F0) | +1.70 [−0.45, 3.86] | 15% | +14.4 | 1 |
| S(F0) | +7.62 [4.74, 10.50] | 53% | +14.5 | 435 |
| C(F1) | +1.19 [0.12, 2.26] | 84% | +1.3 | 1 |
| CG(F1) | +2.52 [−0.58, 5.61] | 12% | +30.3 | 1 |
| S(F1) | +5.24 [1.95, 8.54] | 40% | +13.5 | 435 |
| C(F3) | +0.99 [−0.10, 2.08] | 84% | +1.0 | 435 |
| CG(F3) | +2.40 [−0.49, 5.29] | 8% | +48.3 | 435 |
| S(F3) | +3.12 [0.80, 5.45] | 49% | +7.9 | 435 |

Paired contrasts:

| Contrast | Value | Per seed |
|---|---|---|
| S(F0) − C-med | +7.62 [4.74, 10.50] | +8.03 [5.15, 10.90], +8.72 [5.78, 11.66], +6.12 [1.71, 10.52] |
| S(F0) − CG(F0) | +5.92 [3.45, 8.38] | +5.69 [3.12, 8.26], +6.46 [3.17, 9.74], +5.61 [1.58, 9.64] |
| S(F1) − CG(F1) | +2.72 [0.28, 5.17] | +3.36, +2.70, +2.10 |
| S(F3) − CG(F3) | +0.72 [−1.82, 3.26] | +0.44, +0.70, +1.02 |
| S(F1) − S(F0) | −2.38 [−4.94, 0.18] | −3.34, −3.58, −0.21 |
| S(F3) − S(F1) (pre-specified endpoint) | −2.12 [−4.26, 0.02] | −2.84, −2.05, −1.48 |
| CG(F3) − CG(F1) (pre-specified endpoint) | −0.12 [−1.95, 1.72] | +0.09, −0.05, −0.40 |
| C(F3) − C(F1) | −0.20 [−0.74, 0.34] | |
| C(F1) − C(F0) | +0.86 [0.05, 1.67] | |
| CG(F0) − C(F0) | +1.37 [−0.25, 2.99] | |
| CG(F1) − CG(F0) | +0.82 [−2.12, 3.75] | −1.02, +0.17, +3.30 |
| S(F0) − S(F0 "by error") | +7.57 [4.69, 10.46] | |

Chosen parameters over the 15 fold × seed cells:

| Arm | α = 0.1 | Other α | λ | τ |
|---|---|---|---|---|
| C(F0) | 12 | 3 at 1e7 (with λ = 0) | 0.1 in 12 cells | — |
| CG(F0) | 14 | 1 at 1e3 | 0.2–0.5 in 14 cells | 31–116 mm on mean\|p\| in 14 cells |
| S(F0) | 15 | 0 | 2.0 in 8 cells, 1.5 in 6, 0.7 in 1 | ≈ 2 mm of predicted gain in 7 cells, 13–34 in 7, "act everywhere" in 1 |
| S(F1) | 15 | 0 | 0.5–1.0 in 12 cells, 1.5–2.0 in 3 | 1.6–51 in 14 cells, 153 in 1 |
| CG(F1) | 5 | 10–1e5 in 10 | 0.2–0.7 in 12 cells, 1.0–2.0 in 3 | 40–495 mm |
| S(F3) | 7 | 10–1e3 in 8 | 0.2–1.0 in 14 cells, 2.0 in 1 | 1.6–50 in 14 cells, "act everywhere" in 1 |

On windows where S(F0) acts, the predicted gain of the chosen swap averages 64.0 and the realised gain 14.5; 44% of acted windows have negative realised gain, 40% below −Δ, 52% above +Δ.

For reference (section 2 of an earlier round, uncorrected baseline): with a deliberately wrong prior (speed deciles reversed, or sign flipped), a selection rule of the same form gained +0.56 and −0.07, while the direct correction with the same wrong prior gained −58.6 and −42.6.

## 4. Two other pre-specified uses of the swap forward passes

For each swap, m(a) is the native mode nearest to the swap's Top-1 output. f = share of swaps with m(a) ≠ native Top-1 mode; m_vote = the most frequent such mode; g_sw = mean over swaps of mean_t|δ_a,t|; g_nat = mean_t|ŷ_mix − ŷ_0| (ŷ_mix: probability-weighted mean of the 6 native modes; one forward).

**4.1 Voting versus a one-forward rule.** V: in the Q replaceable windows with the largest f, replace Top-1 by native mode m_vote. G: in the Q windows with the smallest gap between the two largest mode probabilities, replace Top-1 by the second most probable mode. Q = q × 2,455.

| q | V increment | G increment | V − G |
|---|---|---|---|
| 0.02 | +0.15 [−0.46, 0.75] | −0.68 [−1.57, 0.21] | +0.83 [−0.09, 1.75] |
| 0.05 (pre-specified) | −0.52 [−1.93, 0.90] | −0.63 [−1.97, 0.70] | +0.12 [−1.70, 1.93] |
| 0.10 | −3.04 [−6.05, −0.04] | −2.20 [−4.37, −0.03] | −0.85 [−4.80, 3.11] |
| 0.20 | −7.58 [−12.19, −2.98] | −4.29 [−8.11, −0.48] | −3.29 [−10.12, 3.54] |

**4.2 Swap signals as a gate.** Action fixed: ŷ_c + 0.5 (ŷ_mix − ŷ_0). Act in the Q replaceable windows with the largest score.

| Score | q = 0.05 increment | Difference from score 1 at q = 0.05 | q = 0.20 increment |
|---|---|---|---|
| 1. g_nat (one forward) | +2.84 [−0.41, 6.09] | — | −2.19 [−5.32, 0.93] |
| 2. g_sw | +0.25 [−0.47, 0.97] | −2.59 [−5.79, 0.61] | +1.51 [−0.31, 3.33] |
| 3. f | +0.18 [−0.28, 0.64] | −2.66 [−5.85, 0.53] | +0.48 [−0.71, 1.66] |
| 4. rank(g_nat) + rank(g_sw) (pre-specified contrast) | +1.36 [−0.71, 3.42] | −1.48 [−3.33, 0.36] | +2.33 [−1.03, 5.68] |
| 5. rank(g_nat) + rank(f) (pre-specified contrast) | +0.60 [−1.21, 2.41] | −2.24 [−4.41, −0.07] | +1.78 [−0.67, 4.23] |

## 5. The gated one-forward correction, examined without tuning

**5.1 Threshold sweep.** p = the F1 ridge prediction of the "by error" protocol (α = 10000), λ fixed at 1, act where s = mean_t|p_t| > τ.

| τ (mm) | Acted windows | Increment over C-med | Mean gain per acted window | Win rate | Increment without the largest 3 days |
|---|---|---|---|---|---|
| 100 | 589 | −2.38 [−6.86, 2.10] | −17.0 | 40.9% | −4.49 |
| 150 | 314 | +1.01 [−4.45, 6.46] | −2.0 | 44.9% | −1.31 |
| 200 | 184 | +2.81 [−2.46, 8.08] | +27.6 | 50.3% | +0.57 |
| 250 | 122 | +3.69 [−1.85, 9.22] | +66.3 | 55.8% | +1.42 |
| 300 | 92 | +4.00 [−1.07, 9.07] | +99.2 | 59.3% | +1.90 |
| 350 | 66 | +3.38 [−1.06, 7.83] | +127.0 | 61.1% | +1.46 |
| 400 | 48 | +3.11 [−0.96, 7.17] | +153.0 | 62.8% | +1.22 |
| 450 | 38 | +2.86 [−0.98, 6.70] | +177.3 | 64.8% | +1.10 |

Mean gain per window by score bin [100,150), [150,200), …, [400,450), [450,∞): −33.3, −45.1, −47.3, −29.4, +37.7, +52.5, +66.3, +177.3. Mean pairwise Jaccard overlap of the three seeds' acted sets at τ = 200: 0.467.

**5.2 Donor placebo with the gate and the correction held fixed.** For each acted window, its residual r is replaced by the residuals of 20 donor windows (same speed stratum, other day, nearest in residual size, rescaled to the window's residual size); the correction p is unchanged.

| Object | Real increment | Placebo increment | Real − placebo |
|---|---|---|---|
| CG(F1) as run under "by error" tuning | +3.10 [−0.92, 7.11] | −2.25 [−4.46, −0.04] | +5.35 [2.49, 8.21] |
| τ = 200, λ = 1 | +2.81 [−2.46, 8.08] | −3.79 [−6.62, −0.96] | +6.60 [3.19, 10.01] |
| τ = 300, λ = 1 | +4.00 [−1.07, 9.07] | −1.70 [−4.40, 1.00] | +5.70 [2.38, 9.02] |

**5.3 An unfitted variant.** Output ŷ_c + β (ŷ_mix − ŷ_0) in the fraction q of all 2,915 windows with the largest g_nat; nothing is fitted. Each cell: increment over C-med; win rate.

| q | β = 0.25 | β = 0.5 | β = 1.0 |
|---|---|---|---|
| 0.01 | +0.98 [−0.25, 2.21]; 73% | +1.75 [−0.65, 4.16]; 70% | +2.66 [−2.06, 7.38]; 62% |
| 0.02 | +1.12 [−0.15, 2.38]; 64% | +1.74 [−0.80, 4.28]; 60% | +1.92 [−3.26, 7.10]; 53% |
| 0.05 | +1.72 [0.05, 3.38]; 59% | **+2.68 [−0.61, 5.97]; 56%** (pre-specified cell) | +2.58 [−3.50, 8.66]; 50% |
| 0.10 | +0.44 [−1.49, 2.37]; 44% | −0.15 [−3.93, 3.63]; 41% | −3.96 [−10.97, 3.06]; 37% |
| 0.20 | −1.04 [−2.91, 0.84]; 40% | −3.39 [−7.03, 0.26]; 37% | −11.36 [−18.33, −4.39]; 33% |
| 1.00 | −3.34 [−5.50, −1.18]; 41% | −9.04 [−13.25, −4.83]; 39% | −25.83 [−34.07, −17.58]; 36% |

Per seed, the pre-specified cell: +2.13, +4.00, +1.90.

## 6. Placebo truth for the native-mode hindsight bound

H̄_nat (hindsight best of the 6 native modes, uncorrected baseline) = 194.4. With the same donors as item 2 of section 2: donor placebo 160.5 (ratio 0.826; per seed 0.831, 0.834, 0.812); sign-flipped 149.1 (0.767); rotated by 90° 14.3 (0.073). For the swap set the three ratios are 0.776, 0.710, 0.173.

## 7. Questions

Answer in order. Commit to positions and numbers.

1. **What is and is not established** by sections 3–6 about (i) information carried by the swap forward passes and (ii) the value of selection as a way of acting on a prediction r̂? Name the most tempting overclaim in each direction.
2. **Mechanism for S(F0).** Given the chosen parameters (α = 0.1 everywhere; λ = 1.5–2.0, at the top of its grid in 8 of 15 cells; small τ), derive what the selection rule computes in that regime, and give the one mechanism you consider most likely for S(F0) − CG(F0) = +5.92 [3.45, 8.38] and for C(F0) and CG(F0) gaining so little from the same r̂. Say what that mechanism predicts that alternatives do not.
3. **Artefact.** Name the single most likely way the +7.62 of S(F0) is not what it appears to be (for example a property of the nested tuning, of the grids, or of the selection among many swaps), say which fact in section 3 points to it, and give a probability that S(F0) adds ≥ Δ over C-med on held-out days with everything fixed in advance.
4. **The fairest one-forward comparator.** Specify the single one-forward correction, using the same r̂ and no swap forward passes, that you expect to come closest to S(F0). Predict its increment over C-med, and state which result would show that the swap forward passes are needed and which would show they are not.
5. **Features.** Why does adding features lower S (F0 > F1 > F3) while it raises C and leaves CG about level? One mechanism and the one measurement that would confirm it.
6. **Next steps and the paper.** (a) Up to four next experiments, ranked by information per cost, each with the outcome that would change your view. (b) The strongest contribution that is defensible from sections 2–6 as they stand, and the single result that would most change its strength. (c) Probabilities, on held-out data with everything fixed in advance: a selection method of the S(F0) kind adds ≥ Δ over C-med; it adds ≥ Δ over the best one-forward correction; a version restricted to about 59 forward passes per window keeps at least 80% of its increment; the unfitted variant of 5.3 adds ≥ Δ over C-med.
