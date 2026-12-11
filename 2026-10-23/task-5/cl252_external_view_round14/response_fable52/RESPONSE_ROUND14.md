## Numbers to check first

Arithmetic I recomputed (table differences, seed means, stratum counts, action rates) reconciles to rounding. These do not, or need a definition:

1. **Section 3, R-mean column.** S-PI-c is said to use the prior λ*·r̂, and λ* = 0 in every fold. A zero prior makes every swap score −mean|δ_a| ≤ 0, so S-PI-c should never act and the increment should be exactly 0. The reported −0.31 [−1.58, 0.97] implies a different prior or negative thresholds.
2. **Section 5.3, grid edges.** Decoupled α is at the ceiling in 60/60 folds; coupled α and λ sit at 0.1, apparently the floor. Neither procedure tuned α in the interior, and the α and λ grids differ between procedures and between uses.
3. **Section 4.2, curve fits.** Quadratic R² (0.92) below linear (0.96) is impossible for nested fits, so these must be single-term fits; say so. Also 0.127 m/s × 3 s = 0.381 m against the reported +0.429 m, which needs an intercept or curvature.
4. **Bands.** 98.75% is Bonferroni for four comparisons; the packet has over thirty. Two headline bands barely clear zero (−0.07 and +0.11).
5. **Section 3, additive approximation.** "The same increments" is +1.12 against +1.04. Also, 59 forwards against L_w + 14 = 45 at the median implies mean L_w ≈ 45.
6. **"Five city groups."** nuPlan has four cities; define the grouping.
7. **C-med's "training folds"** are development-set folds, not the training split. This is not an error, but it matters for question 5.

## 1. What is and is not established

**Established on this development set:**
- After C-med, selection with a learned prior adds about 1.0–1.3 mm. The bands exclude zero, and their upper limits (1.51, 1.82) exclude Δ.
- Correction does not touch the hindsight headroom (ratio 1.004, placebo 0.751), so that headroom is a max-over-candidates quantity, not bias.
- All of the prior's value is its speed stratification (global prior: 0.12 / 0.27).
- With a wrong prior, selection is harmless (≈ 0) while correction is destructive (−43, −59). Selection is a bounded actuator in both directions.
- Native modes hold three times the swap headroom at one forward (166–194 vs 64). 52% of S-PI's gain arrives through the 12.8% of acted windows where the swap flips the Top-1 mode.

**Not established:**
- Anything on held-out data.
- That swaps carry information (question 2).
- That CG(F1) is real (its band includes 0).
- The cause of the bias.
- That native-mode re-ranking works (R-native is 4.18 with a band through zero, and one seed is negative).

**Tempting overclaims:**

| Section | Too positive | Too negative |
|---|---|---|
| 3 | "Selection is complementary to correction; three times C-c." | "Selection adds nothing after correction." |
| 4 | "S-PI is mode switching, so a one-forward re-ranker will reproduce it." | "Correction dominates selection." That rests on −4.76 [−9.45, −0.07], and with the mean prior the gap is only −3.91. |
| 5 | "Registered primary confirmed: extra forwards carry information." | "Swaps carry no information." Only mean and SD of δ were tested; the upper band is 2.70. |

## 2. Extra forward passes

My reading is that there is no evidence of material information, and probably about 0.3 mm of real signal.

The facts in 5.3 make the registered baseline degenerate. With F0 under decoupled tuning, C picks λ = 0, CG acts in two windows, and S is 1.00 below the same features under coupled tuning [−1.84, −0.15]. So the primaries are effectively "F3 method minus C-med", not "swap features minus native features".

The primary S contrast decomposes as 2.43 ≈ 1.00 + 0.44 + 1.00:
- **Tuning failure of F0:** 1.00 (coupled minus decoupled).
- **Native modes:** 0.44 (S(F1) − S(F0 coupled)).
- **Swap statistics:** 1.00 (S(F3) − S(F1)), post hoc, band [−0.71, 2.70].

Only about 41% of the contrast is attributable to swaps, and seed 1 shows −0.09.

Two further points weaken it:
- With α pinned at 10⁴ for sets of 36 to 278 features, effective shrinkage differs by set. If the features are unstandardised, mm-scale trajectory features are barely penalised while F0 is crushed. Set differences then mix information with amplitude.
- CG is the cleaner information test, because its actuator does not use swaps. There F3 is worse than F1 (−0.75 [−2.24, 0.73]). F2 adds nothing with tight bands (upper limits 0.58 and 0.77), so the cheap subset is closed.

The tightest positive hint is C(F3) − C(F1) = +0.26 [−0.04, 0.56].

**Probabilities** for the true gain from swap-derived features over the best native-only features:
- Greater than 0: 0.70.
- At least 1 mm: 0.25.
- At least Δ: 0.04.

## 3. Selection versus correction

Section 3's S − C advantage of 0.71 splits into 0.38 of gating (CG − C) and 0.33 specific to the actuator. Across section 5, S − CG is +0.33, +0.05, −1.62, −1.60 and +0.13. Nothing material is specific to choosing agents. What remains is bounded downside under a wrong prior and an expensive handle for flipping the native mode.

**Mechanism for +0.33 under coupled tuning (my probability 0.6): a borrowed-tuning asymmetry.** α and λ = 0.1 were tuned for always-on C. CG can then only apply 0.1·r̂ or nothing. S keeps free per-window choices: which swap, an amplitude anywhere from 0 to 2|p|, and a gate on achievable score. It is therefore hurt less by the mis-set λ.

- This predicts that S − CG falls to ≤ 0 once CG tunes its own λ. That is what every decoupled arm shows.
- The alternatives are that swaps denoise p onto model-consistent shifts, or supply a sensitivity gate. Those predict S − CG stays positive when CG has its own λ and is concentrated in high-δ-dispersion windows.

**Mechanism for S − CG ≤ 0 with F1 and F2: amplitude limits.** The useful corrections are 170–275 mm in about 5% of windows. The swap menu supplies about 19 mm typically (64 at hindsight best). S also dilutes over 22–34% of windows and pays a max-over-435 noise cost.

- This predicts that in CG-acted windows S's realised shift along −p is at most about a quarter of |p|, and its gain there is a similar fraction of CG's.
- With F3, p is built from δ statistics and so sits within menu scale, hence parity.

## 4. The gated one-forward correction

I expect about 1.5 mm of the +3.10 to be real (80% interval 0 to 3.2). P(> 0) = 0.85, and P(≥ Δ on held-out) = 0.2.

- **Most likely artefact:** a tail sum. About 137 windows receive shifts of 200 mm or more, which works out to roughly 66 mm of gain per acted window (gain-to-shift ratio about 0.26). Five days carry half the gain; removing three leaves 1.32 on average, and 0.22 for seed 1. The band includes 0.
- **Mechanism that would make it real:** argmax is not the best action under ADE. The best mode is not Top-1 in 64% of windows. Where the modes disagree strongly and Top-1's probability is low, moving toward the mixture is right, even though doing so everywhere costs −14.1. Stationary-start and braking windows are the natural home.
- **Separating measurement:** from the stored out-of-fold r̂, sweep the gate threshold from 100 to 450 mm at fixed λ = 1 with no tuning. Record gain per acted window, the per-window win rate, and how far the acted windows overlap across seeds.
  - Real: gain rises monotonically with |p|, win rate is at least 60%, the plateau is broad, and seeds share windows.
  - Artefact: win rate near 50%, gain peaked at the chosen thresholds, and seeds' windows disjoint.

## 5. The speed-stratum bias

| Cause | < 0.5 m/s | ≥ 5 m/s | Overall |
|---|---|---|---|
| Data skew met by a mode-type Top-1 (shared by any such predictor) | 0.80 | 0.30 | 0.40 |
| Specific to this model's Top-1 | 0.10 | 0.42 | 0.35 |
| Train-to-development shift | 0.10 | 0.28 | 0.25 |

**Reasons:**
- **Stopped stratum.** The median error is ≈ 0 with a quadratic mean. That is a departure tail, not a location error, and C-med cannot harvest it.
- **Match to constant velocity.** Top-1's stratum means equal the constant-velocity means within 0.03 m in all three strata, yet are flat across a0 where constant velocity ranges from +4.29 to −2.04. So the model's average predicted speed change is zero per stratum while the truth regresses to the mean.
  - A mode-seeking output predicts this.
  - Pure shift would need constant velocity to be unbiased on training data, which is impossible at standstill.
- **Fast stratum.** C-med's gain needs non-zero medians somewhere, and the roughly linear 1.4%-of-speed profile is a location offset. This part is model-specific or shift, not skew.
- **Mixture mean.** It is +0.16 to +0.26 forward in every stratum, which fits either flattened mode probabilities or a slower development set.

**Deciding measurement:** the same table on training-split windows, with mean and median of e_x for Top-1, the mixture mean and constant velocity.

- **Shift:** Top-1 bias falls below half.
- **Data skew:** means persist and medians are ≈ 0.
- **Model-specific:** medians are non-zero on training data too.

## 6. Next steps and the paper

**(a) Experiments, ranked by information per cost**

1. **Training-split bias table, plus C-med fitted on the training split and applied to development data** (one forward per window). If the training-fitted gain is below about 7, I would reframe C-med as target-domain recalibration.
2. **CG(F1) threshold sweep and a parameter-free variant** (stored outputs). The variant gates on |mixture mean − Top-1| and blends by a fixed fraction. A win rate of at least 60% and at least 2 mm without fitting would move me to P(≥ Δ) ≈ 0.4.
3. **Re-run section 5 with repaired tuning** (stored outputs). Standardise features, extend α to 10⁷ plus intercept-only, give each use its own α and λ on the same grids, and make F3 − F1 the primary. A lower band above about 1 mm for S(F3) − S(F1) would reopen the swap line; otherwise close it.
4. **Held-out confirmation, frozen.** Test C-med, CG(F1), and S through the 59-forward approximation. Run this last, so the held-out set is not spent on a mis-tuned design.

**(b) Strongest defensible contribution**

A diagnostic negative with a cheap positive. A 20% hindsight headroom from agent swapping is mostly a candidate-count artefact: 78% of it is recovered with another window's error, and it is unchanged by correction. Realisable selection gets about 3% at 435 forwards. A one-forward speed-stratified median correction gets 4.3%, and a three-seed average matches selection. After correction, selection adds about 0.3%, below the pre-registered materiality, and half of that is gating.

The placebo-truth, wrong-prior and gating-versus-actuator controls are the reusable method.

The result that would most change its strength is C-med's gain on held-out days with the table fitted on the training split.

**(c) Held-out probabilities**

| Claim | Probability |
|---|---|
| A one-forward native-mode method adds ≥ Δ over C-med | 0.20 |
| Any agent-selection method adds ≥ Δ over the best one-forward correction | 0.04 |
| The bias appears on training-split windows at half or more of its size (0.88 stopped, 0.65 fast) | 0.68 |