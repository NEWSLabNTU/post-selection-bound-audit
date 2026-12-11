# Research packet (round 21): what a window's own swap forward passes add on top of a one-forward correction

This packet is self-contained and reports definitions and results only. It contains no interpretation by the authors and none of their predictions. Units are millimetres (mm). Everything is on one development set; brackets are nominal 98.75% day-level bootstrap bands, descriptive only. The experiment in sections 3–5 was designed after the results in section 2 had been seen; its arms, its single primary endpoint, the reading of each outcome and the thresholds of section 3 were written and timestamped before it was run. It was run once.

## 1. Setting

- **Predictor.** A frozen trajectory predictor (AutoBot, three training seeds). One forward pass outputs 6 modes; the evaluated prediction is the Top-1 mode ŷ_0; loss: ego Top-1 ADE over 30 frames (3 s). Native error e = ŷ_0 − y, mean |e| ≈ 318.
- **Swaps.** The input holds at most 14 surrounding agents; a window has L_w excluded candidates (median 31). A swap replaces one included agent by one excluded candidate: 14·L_w swaps per window (median 435), one extra forward pass each, all outputs stored. δ_a = ŷ_a − ŷ_0 (mean |δ_a| ≈ 19).
- **Development set.** 2,915 windows from 40 vehicle-days; 2,455 have L_w ≥ 1 ("replaceable"). Gains are averaged window → recording → vehicle-day; windows where a method does not act count as 0. Everything tuned is chosen by nested five-fold cross-validation over vehicle-days.
- **Δ = 3.185**: the pre-registered smallest gain treated as material. States of a contrast (band [l, u], point p): A: l > 0 and p ≥ Δ. B: l > 0, p < Δ, u ≥ Δ. C: l > 0, u < Δ. D: l ≤ 0, u < Δ. E: l ≤ 0, u ≥ Δ.
- **Baseline C-med.** Subtract the speed-decile median of e (fitted on other days): ŷ_c = ŷ_0 − ẽ. Gain 13.66. Residual r = e − ẽ. All numbers below are increments over C-med.
- **Prediction r̂.** Ridge regression of r (60 outputs) on 36 features available after one forward pass. g(·) = mean_t|·_t| in mm.

## 2. Earlier arms (previous experiment; one run)

- **S (selection).** p = λ r̂; score each own swap by g(p) − g(p + δ_a); take the best; act where the score > τ; output ŷ_c + δ. About 435 forward passes.
- **N6 (sign step, one forward).** Per speed decile k, from training residuals: v_k = first right singular vector of the uncentred residual matrix, scaled to g(v_k) = 1; m_k = median of g(r). Correction c = κ·m_k·sign(⟨r̂, v_k⟩)·v_k where |⟨r̂, v_k⟩| > τ. Chosen κ: 0.3 or 0.5 in 14 of 15 fold × seed cells.
- **N1 (fixed step along r̂, one forward).** c = r̂ rescaled to g(c) = s, one global s ∈ {5, …, 150} mm, applied where g(r̂) > τ. Chosen: s = 150 (grid end) in 12 of 15 cells, τ on g(r̂) between 145 and 320.
- **CG (gated correction).** ŷ_c − λ r̂ where g(λ r̂) > τ.
- **S_donor.** S's rule applied, with the window's own r̂, to the swap shifts of one other window (same speed tier, another day, nearest in speed rank; chosen without labels); output ŷ_c + δ_donor. One forward given a stored library.

| Arm | Increment over C-med | Action rate | Mean on acted; win rate |
|---|---|---|---|
| CG | +1.70 [−0.45, 3.86] | 14.9% | +8.3; 57.1% |
| N1 | +2.09 [0.16, 4.01] | 10.7% | +15.6; 55.6% |
| N6 | +5.12 [2.44, 7.80] | 54.0% | +8.5; 50.1% |
| S_donor | +4.38 [1.81, 6.95] | 48.4% | +7.5; 56.1% |
| S | +7.62 [4.74, 10.50] | 53.2% | +12.4; 56.2% |

S − N6 = +2.50 [0.63, 4.37] (state B; per seed E, B, E). N6 was the best of six one-forward arms after the fact. With r̂ taken from another window of the same fold and speed tier, S gave −0.45 [−1.21, 0.32].

## 3. Concentration of the stored gains (no labels read; thresholds fixed beforehand)

For N6 − C-med and for S − N6, three-seed average per window:

| Statistic | N6 − C-med | S − N6 | Flag if |
|---|---|---|---|
| Days (of 40) with positive mean | 33 | 27 | < 26 / < 24 |
| Mean without the two largest days ÷ full mean | 0.880 | 0.774 | < 0.60 / < 0.50 |
| Largest day ÷ sum of days | 0.083 | 0.144 | > 0.20 / > 0.25 |
| Speed deciles (of 10) with positive contribution | 7 | 7 | < 7 / < 6 |
| Largest decile share (two largest) | 0.318 (0.524) | 0.280 (0.449) | > 0.35 (0.55) / > 0.40 (0.60) |
| Total after zeroing the 3% of non-zero windows with the largest contribution | +0.264 (67 of 2,206 windows zeroed; they carry 4.85 of 5.12) | not computed | ≤ 0 |

No flag was triggered. N6's contributions by speed decile (slowest to fastest): −0.01, −0.02, −0.01, 0.19, 0.54, 0.44, 1.63, 0.79, 1.05, 0.53.

## 4. The new experiment: arms

N6 is frozen as fitted (its α, κ, τ per fold and seed); its correction is c_6 (zero where it abstains).

**Second-stage rule R(menu; α, λ, τ, mode)** with p = λ r̂(α): mode a scores g(p) − g(p + δ) and outputs ŷ_c − c_6 + δ; mode b scores with q = p − c_6 in place of p, same output; mode c scores like a and outputs ŷ_c + δ (N6's correction dropped). The best shift is used if its score > τ; the τ grid includes "never" and "always".

- **T1 (one forward).** R on a library menu: all swap shifts of the first K donor windows (same speed tier, another day, nearest in speed rank; K ∈ {1, 4, 16}; K = 1 is S_donor's donor). If the stage does not fire, N6's output. (α, λ, τ, mode, K) tuned on T1's own inner-holdout gain.
- **T2.** R on the window's own swaps; if it does not fire, T1's output (T1 frozen). (α, λ, τ, mode) tuned on T2's own inner-holdout gain. Ties prefer the lower firing rate.
- **M1 (direction control, no tuning).** On exactly the windows where N6 acts, replace c_6 by κ·m_k·r̂ ÷ g(r̂): same windows, same step length, direction of the full r̂ instead of ±v_k.
- **M2 (negative control, no tuning).** N6 with all parameters frozen but r̂ taken from the donor window (same speed tier, another day, nearest in speed rank); gate recomputed with that r̂.

Primary endpoint E1 = T2 − (the better of T1 and N6 by point value). Validity endpoint E2 = T1 − N6. Two flags for "library too small" (K = 16 chosen in ≥ 8 of 15 cells; T1[16] − T1[4] > 0.5) would have turned state A into B.

Before any new quantity was computed, the run reproduced the earlier per-window gains and action flags of the baseline, N6, S and S_donor exactly, and passed the nesting identities (T1 with its stage off equals N6; T2 with its stage off equals T1; R with mode c alone reproduces S_donor and S).

## 5. Results

| Quantity | Value |
|---|---|
| N6 − C-med | +5.12 [2.44, 7.80] |
| T1 − C-med | +5.27 [1.63, 8.91] |
| T2 − C-med | +6.64 [2.26, 11.01] |
| S − C-med | +7.62 [4.74, 10.50] |
| **E1 = T2 − T1** | **+1.36 [−0.03, 2.76], state D** (per seed +1.16 D, +1.30 D, +1.63 E) |
| **E2 = T1 − N6** | **+0.15 [−1.18, 1.49], state D** (per seed +0.55, −0.42, +0.33) |
| T2 − N6 | +1.52 [−0.54, 3.57] |
| T2 − S | −0.98 [−3.25, 1.28] |
| S − T1 | +2.35 [−0.18, 4.87] |
| T1 − S_donor | +0.89 [−1.48, 3.27] |
| T1 with K fixed at 1, 4, 16 | +5.33, +5.41, +5.49 |
| M1 − C-med | +5.38 [2.73, 8.04] |
| N6 − M1 | −0.27 [−0.82, 0.29] |
| M2 − C-med | −6.74 [−10.20, −3.28] |
| N6 − M2 | +11.86 [7.96, 15.76] |

Neither library flag held (K = 16 chosen in 5 of 15 cells; T1[16] − T1[4] = +0.08).

Firing rates (all windows, day-weighted): N6 acts 55.1%; T1's library stage fires 9.5%; T2's own-swap stage fires 17.0%; T2 acts overall 59.5%; M2 acts 56.5%.

Chosen settings over the 15 fold × seed cells. T1: K = 1 in 4, K = 4 in 6, K = 16 in 5; mode a in 8, c in 4, b in 3; α = 0.1 in 7 and ≥ 1e5 in 6. T2: mode a in 9, c in 5, b in 1; α = 0.1 in 15; λ = 1.5–2.0 in the ten cells of seeds 1 and 2 and 0.5–1.0 in the five cells of seed 3; τ (on the predicted gain of the best swap, mm) between 48 and 243 in 12 cells and between 2 and 29 in 3. For comparison, S alone chose τ ≈ 2 in 7 cells and 13–34 in 7.

## 6. Questions

Answer in order. Commit to positions and numbers.

1. **What is and is not established** about what the window's own swap forward passes add beyond one forward pass? Reconcile S − N6 = +2.50 [0.63, 4.37] with E1 = +1.36 [−0.03, 2.76] and say which is the better estimate of which quantity. Name the most tempting overclaim in each direction.
2. **Why is T2 below S** (−0.98, band contains 0) although T2 can output what S outputs wherever its own-swap stage fires? Give the one explanation you consider most likely, the fact in section 5 that points to it, and whether a differently built combination of N6 and own swaps should be expected to exceed S, with a number.
3. **Mechanism of the one-forward gain.** M1 is indistinguishable from N6; N1 uses the same direction as M1 and gains +2.09; M2 loses 6.74; the top 3% of windows carry 4.85 of N6's 5.12 while 33 of 40 days are positive. State in one paragraph what the one-forward rule is doing, which earlier account this supports or refutes ("r̂ gives a usable direction but not a usable step"; "the usable information is one sign along a population axis"), and what it implies for how fragile the +5.1 is on new data.
4. **The simplest rule.** Given M1 ≈ N6, specify the one-forward rule you would carry forward as the method (direction, step, gate, what is tuned), and say what you would change, if anything, to make it less dependent on a few percent of windows.
5. **Stop or continue on this development set.** About twenty-one analyses have now been run on these 40 days. Either name the single further development-set experiment that is worth its cost (arms, endpoint, reading, your prediction), or argue that the next step should be the one-shot held-out test and say exactly which arms and which primary endpoint it should have.
6. **The paper.** The strongest constructive claim and the strongest negative claim that sections 2–5 support as they stand, each in one or two sentences, and the claim that would be overreach.
7. **Probabilities.** (a) Held-out days of this dataset, everything fixed in advance: N6 − C-med in state A; M1 − C-med in state A; S − N6 in state A; S − N6 with u < Δ; S − C-med in state A. (b) A second dataset (same architecture retrained on the Waymo Open Motion Dataset, about 5,900 evaluation windows, labels unread, Δ = 1% of native error there, 98.33% scenario-level intervals): three probabilities summing to 1 for S − N6 (state A; C or D; anything else); N6 − baseline in state A; S − baseline in state A.
