# Design packet (round 20): how to measure what a window's own swap forward passes add beyond one forward pass

This packet is self-contained. It describes results already obtained and an experiment that has not been designed yet. It does not say which design choices the authors lean towards, and it contains none of their predictions. Units are millimetres (mm). Everything is on one development set; brackets are nominal 98.75% day-level bootstrap bands.

## 1. Setting

- **Predictor.** A frozen trajectory predictor (three training seeds). One forward pass outputs 6 modes; the evaluated prediction is the Top-1 mode ŷ_0; the loss is ego Top-1 ADE over 30 frames (3 s). Native error e = ŷ_0 − y, mean |e| ≈ 318.
- **Swaps.** The input holds at most 14 surrounding agents; a window has L_w excluded candidates (median 31). A swap replaces one included agent by one excluded candidate: 14·L_w swaps per window (median 435), one extra forward pass each, all outputs stored. δ_a = ŷ_a − ŷ_0 is the shift caused by swap a (mean |δ_a| ≈ 19).
- **Development set.** 2,915 windows from 40 vehicle-days; 2,455 have L_w ≥ 1 ("replaceable"). Gains are averaged window → recording → vehicle-day; windows where a method does not act count as 0. Everything tuned is chosen by nested five-fold cross-validation over vehicle-days (outer fold a; models fitted on the other four folds; tuning on inner hold-out predictions inside those four folds).
- **Δ = 3.185**: the pre-registered smallest gain treated as material. States of a contrast with band [l, u] and point p: A: l > 0 and p ≥ Δ. B: l > 0, p < Δ, u ≥ Δ. C: l > 0, u < Δ. D: l ≤ 0, u < Δ. E: l ≤ 0, u ≥ Δ.
- **Baseline C-med.** Subtract the speed-decile median of e (fitted on other days) from ŷ_0: ŷ_c = ŷ_0 − ẽ. Gain 13.66. Residual r = e − ẽ. All numbers below are increments over C-med.
- **Prediction r̂.** A ridge regression of r (60 outputs) on 36 features available after one forward pass (agent-history summaries, ego speed, summaries of the native output). g(·) = mean_t|·_t| in mm.

## 2. Arms already run (one run, specification written beforehand)

Each arm tunes its own ridge strength α, its scale and its threshold τ by its own inner-holdout gain.

- **S (selection).** p = λ r̂. Score each swap by g(p) − g(p + δ_a); take the best; act where the score > τ. Output: the stored model output of that swap, shifted by −ẽ. λ ∈ {0.1, …, 2.0}. About 435 forward passes.
- **CG (gated correction).** Output ŷ_c − p where g(p) > τ. One forward pass.
- **N6 (sign step).** Per speed decile k, from the training windows' residuals: v_k = first right singular vector of the uncentred (n_k × 60) residual matrix, scaled to g(v_k) = 1; m_k = median of g(r). Correction c = κ·m_k·sign(⟨r̂, v_k⟩)·v_k, applied where |⟨r̂, v_k⟩| > τ; κ ∈ {0.05, …, 1.0}. One forward pass. Chosen κ: 0.3 or 0.5 in 14 of 15 fold × seed cells.
- **N1–N5.** Five other one-forward corrections built from r̂ (fixed step along r̂, clipped r̂, r̂ projected on smooth bases or on native-mode differences, longitudinal clip).
- **S_donor.** Window w scores, with its own r̂, the swap shifts of one donor window (same speed tier, another day, nearest in speed; chosen without labels); output ŷ_c(w) + δ_{d,a*}. One forward pass given a stored library of shifts.
- **S_perm.** S with r̂ taken from another window of the same fold and speed tier.
- **S_rand58.** S restricted to 58 random swaps of the window's own.

| Arm | Increment over C-med | Action rate | Mean increment on acted windows; win rate | Forward passes (median) |
|---|---|---|---|---|
| CG | +1.70 [−0.45, 3.86] | 14.9% | +8.3; 57.1% | 1 |
| N1–N5 | +2.0 to +2.1 (bands exclude 0, state B) | ≈ 11% | +15 to +18; ≈ 56% | 1 |
| N6 | +5.12 [2.44, 7.80] | 54.0% | +8.5; 50.1% | 1 |
| S_donor | +4.38 [1.81, 6.95] | 48.4% | +7.5; 56.1% | 1 |
| S | +7.62 [4.74, 10.50] | 53.2% | +12.4; 56.2% | 435 |
| S_rand58 | +6.82 [4.04, 9.59] | 59.8% | +9.9; 55.9% | 59 |
| S_perm | −0.45 [−1.21, 0.32] | 9.5% | −1.2; 48.5% | 435 |

Paired contrasts: S − N6 = +2.50 [0.63, 4.37] (state B; per seed E, B, E). S − S_donor = +3.24 [0.86, 5.62]. N6 − CG = +3.42 [1.49, 5.34]. N6 was the best of the six one-forward arms after the fact; S with this feature set was the best of three feature sets in an earlier run. No arm combines N6 with a donor menu or with the window's own swaps.

Stored and available without reading labels again: for every window and seed, each arm's total gain, whether it acted and its gate score; the window's day, fold, speed and speed decile.

## 3. The question the next experiment must answer

How much do the window's own swap forward passes add beyond the best policy that uses one forward pass (plus anything that can be stored in advance)? The answer must come from a contrast with a reading fixed before the run. The experiment will read the development labels once per seed. It is the latest of about twenty analyses on this development set; a held-out set of similar size exists and has not been touched.

Two designs have been put forward.

- **Design A (sequential).** Apply N6 as fitted, with its gate, giving correction c_6 (zero where N6 abstains). Then score each of the window's own swaps by g(q) − g(q + δ_a) with q = λ r̂ − c_6, add the best shift if its score clears a gate, tuning λ and the gate on inner days. Endpoint: paired gain over N6.
- **Design B (nested menus).** A one-forward menu G of shifts added to ŷ_c: sign steps ±κ·m_k·v_k,j along the first few singular vectors j at several κ levels, plus the swap shifts of a few label-free donor windows. G+O is the same menu plus the window's own swaps. Both use the S score and the same nested tuning. Endpoint: (G+O) − G.

## 4. Questions

Answer in order. Take a position on each; "it depends" only with the one fact it depends on.

1. **Estimand.** State precisely what each design's endpoint estimates and what it does not. Which design (A, B, both, or a third you specify) should carry the primary endpoint, and why?
2. **Making the one-forward side fair.** In design B the size of G is a free choice, and a richer G makes the endpoint smaller. Give the principle that fixes G without arbitrariness, then the concrete G: number of axes, κ levels, number of donors and how they are chosen. Say whether, under the S score, the sign-step candidates reproduce N6 (N6 decides by the sign of ⟨r̂, v_k⟩ and gates on its size; the S score ranks by g(p) − g(p + δ)), and if not, how N6 should be nested so that G cannot fall below N6 by construction of the scoring rather than for a substantive reason. State how the result is read if G comes out below N6.
3. **Commensurability.** Sign steps are of order κ·m_k (tens to hundreds of mm); swap shifts average 19 mm. Does a single scale λ and a single gate treat the two kinds of candidate fairly inside one menu? If not, specify the change.
4. **Endpoints and reading.** List the endpoints (as few as possible), the reading of each state, and which contrasts are descriptive only. Say what, if anything, in this experiment should decide which arms are carried to the held-out test.
5. **Concentration check on stored outputs (no labels read).** For N6's +5.12 and for S − N6: which statistics by day and by speed decile, and which thresholds, fixed in advance, should make a reader discount the magnitude? Give the exact statistics and thresholds.
6. **Cheap mechanism arms.** Three have been suggested: N6 with r̂ taken from another window; N6 with one pooled step instead of the per-decile m_k; a fixed-step correction along r̂ with step κ·m_k and a low gate. Which are worth including, what does each outcome mean, and is any other cheap arm more informative?
7. **Predictions.** For the endpoints you chose in question 4: point prediction, 80% interval, and probability of each state.
8. **The flaw.** Name the single most serious way this experiment, as you have specified it, could give a misleading answer, and the design element that guards against it.
