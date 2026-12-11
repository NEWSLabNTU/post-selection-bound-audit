# Research packet (round 19): one-forward comparators and menu controls for a selection rule

This packet is self-contained and reports definitions and results only. It contains no interpretation by the authors and none of their predictions. Units are millimetres (mm) unless stated. Everything is on one development set; nothing has been confirmed on held-out data. Numbers are three-seed averages unless a seed is named; brackets are nominal 98.75% day-level studentized bootstrap bands, descriptive only. The experiment in sections 3–5 was designed after the results in section 2 had been seen; its specification, with seven fixed endpoints and a reading rule, was written and timestamped before it was run. It was run once.

## 1. Setting

- **Predictor.** AutoBot (UniTraj), trained from scratch on the nuPlan training split; three training seeds, identical code and data; frozen. One forward pass outputs 6 trajectory modes with probabilities. The evaluated prediction is the Top-1 mode. Loss: ego Top-1 ADE over +0.1 to +3.0 s (30 frames at 10 Hz), in an ego-centred frame at the anchor time (x along the ego's heading).
- **Input budget.** At most K = 14 surrounding agents, filled with the 14 nearest. A window has L_w excluded candidates (median 31). An *action* swaps one included agent for one excluded candidate (14·L_w swaps; one extra forward pass each; median 435 forward passes per window for the full set). All swap outputs are stored. "S0" is the native input.
- **Development set.** 2,915 windows from 40 vehicle-days; 2,455 windows have L_w ≥ 1 ("replaceable"). Aggregation: window → recording → vehicle-day, equally weighted; windows where a method does not act count as 0 gain. Every tuned quantity is chosen by nested five-fold cross-validation over vehicle-days: for outer fold a, models are fitted on the other four folds, and tuning uses inner hold-out predictions inside those four folds.
- **Notation.** ŷ_0: native Top-1 trajectory. δ_a = ŷ_a − ŷ_0: shift caused by swap a (mean |δ_a| ≈ 19). e = ŷ_0 − y: native error (30 × 2). Gain of an output z: J(S0) − mean_t |z_t − y_t|, with J(S0) = mean_t |e_t| ≈ 318.
- **Δ = 3.185**: the pre-registered smallest gain treated as material (1% of mean native error).
- **States of a contrast** (band [l, u], point p): A: l > 0 and p ≥ Δ. B: l > 0, p < Δ, u ≥ Δ. C: l > 0, u < Δ. D: l ≤ 0, u < Δ. E: l ≤ 0, u ≥ Δ.

## 2. Earlier results the reader needs

1. **C-med** (one forward, no selection): subtract the speed-decile element-wise median of e, fitted on other development days, from ŷ_0. Gain 13.66 [7.29, 20.02]. All arms below are increments over this corrected baseline ŷ_c = ŷ_0 − ẽ, with residual r = e − ẽ.
2. **Ridge prediction r̂ of r** (60 outputs; features standardised on the training windows; intercept unpenalised; fitted on replaceable windows). Feature set F0, 36 columns, all from one forward pass: 18 summaries of agent histories, two counts, ego speed v0, 15 summaries of the native output (mode probabilities, Top-1 positions at 1/2/3 s, spread of mode endpoints).
3. **Three uses of r̂** (p = λ r̂), each choosing its own ridge strength α ∈ {0.1, 10, 1e3, 1e5, 1e7}, λ and threshold τ by its own inner-holdout gain:
   - C: always-on correction ŷ_c − p.
   - CG: gated correction, ŷ_c − p only where mean_t|p_t| > τ.
   - S: selection. Score every swap by mean_t|p_t| − mean_t|p_t + δ_a,t|, take the best, act where the score > τ. The output is the stored model output under that swap, shifted by −ẽ. λ ∈ {0.1, …, 2.0}.
4. Increments over C-med in the earlier run: C(F0) +0.33 [−0.29, 0.96]; CG(F0) +1.70 [−0.45, 3.86]; S(F0) +7.62 [4.74, 10.50]; S(F0) − CG(F0) = +5.92 [3.45, 8.38]. S(F0) chose α = 0.1 in all 15 fold × seed cells and λ = 2.0 (grid end) in 8.
5. In the same earlier run, richer feature sets lowered S: adding 122 columns from the 6 native modes gave S +5.24; adding per-time statistics of δ_a over all swaps gave S +3.12. Five pre-specified endpoints on whether the swap forward passes carry information beyond one forward pass all ended in state D.
6. Hindsight best swap per window gains 63.9 on the uncorrected baseline; replacing the true error by another window's error (same speed stratum, other day) still yields 77.6% of it.

## 3. Arms of the new experiment

All arms use the same r̂ (F0) and the same nested tuning scheme as S(F0); the code first reproduced the earlier per-window results of C, CG and S bit for bit. g(·) denotes mean_t|·_t| in mm.

**Six one-forward corrections** (output ŷ_c − c; one forward pass per window). N5 and N6 were each proposed by an outside reviewer in an earlier round as "the fairest one-forward comparator to S(F0)"; the proposers predicted about +5 for N5 and about +4.5 (80% interval 2 to 7) for N6.

| Arm | Correction c | Gate | Tuned |
|---|---|---|---|
| N1 fixed step | r̂ rescaled so that g(c) = s | g(r̂) > τ | α, s ∈ {5, 10, 20, 30, 50, 75, 100, 150}, τ |
| N2 clipped | r̂ · min(1, s ÷ g(r̂)) | g(r̂) > τ | α, s, τ |
| N3 smooth basis | x and y of r̂ each projected on {t, t²}, rescaled so that g(c) = s | g(r̂) > τ | α, s, τ |
| N4 native modes | r̂ projected on the span of the 5 differences (native mode k − Top-1), rescaled so that g(c) = s | g(r̂) > τ | α, s, τ |
| N5 longitudinal clip | d = x component of r̂ (y set to 0); c = d · min(λ, b ÷ g(d)) | g(d) > τ | α, λ ∈ {0.1, …, 2.0}, b from the step grid, τ |
| N6 principal-axis sign step | per speed decile k, from the training windows' residuals r: v_k = first right singular vector of the (n_k × 60) residual matrix (not centred), scaled to g(v_k) = 1; m_k = median of g(r). c = κ · m_k · sign(⟨r̂, v_k⟩) · v_k | \|⟨r̂, v_k⟩\| > τ | α, κ ∈ {0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0}, τ |

v_k and m_k are fitted under the same fold exclusions as the ridge model that produced r̂.

**Variants and controls of the selection rule.**

- **S⁺**: S with the λ grid extended to {…, 2.0, 3, 5, 10} plus a "pure direction" level, where the score of swap a is −mean_t (δ_a,t · r̂_t ÷ |r̂_t|).
- **S_dir**: only the pure-direction level; tunes (α, τ).
- **S⁺_cheap**: same grid as S⁺, but all 14·L_w swaps are scored on an additive approximation of their outputs built from one sampled row and one sampled column of the swap grid (accounted cost 28 + L_w forward passes per replaceable window); the realised gain uses the true output of the chosen swap. If the chosen swap lies outside the sampled row and column, deployment needs one more forward pass.
- **S_donor** (another window's menu): window w scores, with its own r̂, the swap shifts {δ_{d,a}} of a donor window d (same three-level speed tier, another day, nearest in 1 + |v0|; chosen without any label) and its output is ŷ_c(w) + δ_{d,a*}. Marginal cost one forward pass given a stored library of shifts.
- **S_perm** (another window's prediction): S with r̂ replaced by the r̂ of the next replaceable window in the same fold and speed tier; own menu.
- **S_rand58**: S restricted to 58 swaps drawn at random without replacement from the window's own 14·L_w.

## 4. Results

**4.1 Increment over C-med, action rate (share of all 2,915 windows), mean realised increment on acted windows and win rate (window-weighted), forward passes per window (median).**

| Arm | Increment over C-med | State | Per seed | Action rate | Mean on acted; win rate | Forwards |
|---|---|---|---|---|---|---|
| C | +0.33 [−0.29, 0.96] | D | +0.40, +0.55, +0.06 | 84.2% | +0.4; 36.9% | 1 |
| CG | +1.70 [−0.45, 3.86] | E | +2.34, +2.26, +0.51 | 14.9% | +8.3; 57.1% | 1 |
| S | +7.62 [4.74, 10.50] | A | +8.03, +8.72, +6.12 | 53.2% | +12.4; 56.2% | 435 |
| N1 | +2.09 [0.16, 4.01] | B | +2.23, +2.75, +1.28 | 10.7% | +15.6; 55.6% | 1 |
| N2 | +2.09 [0.17, 4.01] | B | +2.23, +2.76, +1.28 | 10.7% | +15.6; 55.6% | 1 |
| N3 | +2.01 [0.01, 4.01] | B | +2.22, +2.73, +1.07 | 11.7% | +15.4; 55.8% | 1 |
| N4 | +2.01 [0.07, 3.95] | B | +2.28, +2.79, +0.96 | 10.8% | +14.9; 55.4% | 1 |
| N5 | +2.12 [0.34, 3.89] | B | +2.94, +2.29, +1.11 | 11.0% | +18.4; 57.7% | 1 |
| N6 | +5.12 [2.44, 7.80] | A | +5.28, +5.70, +4.37 | 54.0% | +8.5; 50.1% | 1 |
| S⁺ | +7.64 [4.32, 10.96] | A | +9.20, +7.29, +6.44 | 49.3% | +13.4; 56.0% | 435 |
| S_dir | +2.30 [−0.97, 5.57] | E | +5.73, +1.44, −0.26 | 17.7% | −29.9; 52.8% | 435 |
| S⁺_cheap | +8.38 [5.00, 11.76] | A | +8.34, +8.24, +8.57 | 54.4% | +12.7; 56.2% | 59 |
| S_donor | +4.38 [1.81, 6.95] | A | +4.33, +4.51, +4.30 | 48.4% | +7.5; 56.1% | 1 |
| S_perm | −0.45 [−1.21, 0.32] | D | −0.32, −1.12, +0.10 | 9.5% | −1.2; 48.5% | 435 |
| S_rand58 | +6.82 [4.04, 9.59] | A | +7.20, +7.24, +6.01 | 59.8% | +9.9; 55.9% | 59 |

S_dir per seed: action rates 38.3%, 14.3%, 0.4%; mean on acted +10.1, +0.5, −100.4. In S⁺_cheap, 86.7% of acted windows chose a swap outside the sampled row and column.

**4.2 Pre-specified endpoints.**

| Endpoint | Value | State | Per seed (state) |
|---|---|---|---|
| K1 = S − N1 | +5.53 [2.91, 8.15] | A | +5.79 (A), +5.97 (A), +4.84 (A) |
| K2 = S − N2 | +5.53 [2.91, 8.15] | A | +5.79 (A), +5.96 (A), +4.84 (A) |
| K3 = S − N3 | +5.61 [2.94, 8.29] | A | +5.81 (A), +5.99 (A), +5.04 (A) |
| K4 = S − N4 | +5.61 [2.95, 8.27] | A | +5.75 (A), +5.93 (A), +5.15 (A) |
| K5 = S − N5 | +5.51 [3.01, 8.00] | A | +5.08 (A), +6.43 (A), +5.01 (A) |
| K6 = S − N6 | +2.50 [0.63, 4.37] | B | +2.74 [−0.05, 5.54] (E), +3.02 [0.60, 5.43] (B), +1.74 [−1.03, 4.52] (E) |
| E7 = S − S_donor | +3.24 [0.86, 5.62] | A | +3.70 (A), +4.20 (A), +1.82 [−1.84, 5.47] (E) |

The pre-written reading rule had four cases: all seven in state A; some K_j with u < Δ; E7 with u < Δ; anything else. The result falls under "anything else".

**4.3 Other contrasts (descriptive).**

| Contrast | Value |
|---|---|
| N6 − CG | +3.42 [1.49, 5.34] (per seed +2.94, +3.44, +3.86) |
| N1 … N5 − CG | +0.38, +0.39, +0.30, +0.31, +0.41; all bands contain 0 |
| S⁺ − S | +0.02 [−1.21, 1.25] |
| S_dir − S | −5.32 [−8.74, −1.90] |
| S − S_perm | +8.07 [4.97, 11.16] |
| S⁺ − N6 | +2.52 [0.23, 4.81] |
| S⁺_cheap − S⁺ | +0.74 [−1.02, 2.49] |
| (S_rand58 − C-med) ÷ (S − C-med) | 0.894 |
| (S⁺_cheap − C-med) ÷ (S⁺ − C-med) | 1.097 |

**4.4 Chosen parameters over the 15 fold × seed cells.**

| Arm | α | Other |
|---|---|---|
| S | 0.1 in 15 | λ = 2.0 in 8 |
| N1–N4 | 0.1 in 15 | s = 150 (grid end) in 11–12; for N1, τ on g(r̂) between 145 and 320 |
| N5 | 0.1 in 15 | b = 150 in 12; λ 0.2–1.0 |
| N6 | 0.1 in 15 | κ = 0.3 in 7, 0.5 in 7, 0.75 in 1; τ on \|⟨r̂, v_k⟩\| ≈ 1.7–5.7 in 14, "act everywhere" in 1 |
| S⁺ | 0.1 in 15 | λ ≥ 3 in 9; pure direction in 0; λ = 10 in 0 |
| S⁺_cheap | 0.1 in 15 | λ ≥ 3 in 12; λ = 10 in 1 |
| S_dir | 0.1 in 8, 1e7 in 5 | — |
| S_donor | 0.1 in 15 | λ 0.7–1.5; λ = 2.0 in 0 |
| S_perm | 0.1 in 3, 1e7 in 4 | λ = 2.0 in 6 |
| S_rand58 | 0.1 in 15 | λ = 2.0 in 10 |

## 5. Context for question 7

A replication on a second dataset is planned: the same architecture retrained with three seeds on the Waymo Open Motion Dataset, about 5,900 evaluation windows whose labels have not been read, with all definitions, endpoints and predictions fixed and timestamped before any label is read. The baseline there is the speed-stratified median correction fitted on the other evaluation folds; Δ there is 1% of the mean native error on that set; intervals are 98.33% scenario-level bootstrap. By a rule timestamped before the results of section 4 were known, the main one-forward comparator there is the arm among N1–N6 with the largest increment over C-med in section 4.

## 6. Questions

Answer in order. Commit to positions and numbers.

1. **What is and is not established** by section 4 about where the +7.62 of S(F0) comes from? Go through the four groups of evidence (N1–N5 versus N6; S_dir and S⁺ versus S; S_donor and S_perm; S_rand58 and S⁺_cheap) and say what each rules in or out. Name the most tempting overclaim in each direction.
2. **Mechanism for N6.** With the same r̂, N1–N5 gain about +2.0 at an action rate near 11%, and N6 gains +5.12 at 54% with a win rate of 50.1%. Give the one mechanism you consider most likely, state what it predicts that alternatives do not, and say what N6 implies about the earlier account that "r̂ supplies a usable direction but not a usable step".
3. **What S adds beyond N6.** Is K6 = +2.50 [0.63, 4.37] a fair estimate of what the window's swap forward passes add over the best one-forward rule, or is it biased, and in which direction (consider that N6 is the best of six comparators after the fact, that S was fixed beforehand, and how each arm was tuned)? Would a rule that applies N6 and then selects a swap be expected to add to N6? Give a number for that combined arm's increment over N6.
4. **Decomposition.** Can the +7.62 be split into a part available from one forward pass, a part available from a generic menu of shifts, and a part that needs the window's own swap forward passes? Give the split with numbers, or say precisely why it is not well defined.
5. **Artefact.** Name the single most likely way N6's +5.12, or K6, is not what it appears to be; say which fact in section 4 points to it; give one check that needs no new labels.
6. **Next experiment.** Specify the single most informative next experiment on this development set (a second one only if it is cheap and answers a different question): arms, endpoint, the reading of each outcome, and your predicted value.
7. **The paper and probabilities.** (a) The strongest statement about selection versus correction that is defensible from sections 2–4 as they stand, and the statement that would be overreach. (b) Probabilities on held-out days of this dataset with everything fixed in advance: S − C-med ≥ Δ with l > 0; N6 − C-med ≥ Δ with l > 0; S − N6 in state A; S − N6 with u < Δ; S_rand58 keeps at least 80% of S's increment. (c) For the second dataset of section 5, three probabilities that sum to 1 for S − N6: state A; state C or D; anything else. Also the probability that S − baseline is in state A there, and the probability that N6 − baseline is in state A there.
