**Recommendation in one line:** neither A nor B as written. Use two new arms and one primary contrast: T1 (one forward pass) is N6 as fitted plus a stored-library swap stage; T2 is T1 with the window's own swaps allowed to override; the primary endpoint is T2 − T1.

## 1. Estimand

**Design A** estimates the gain from adding a tuned own-swap stage to N6.
- It can identify whether someone who already runs N6 gains by paying about 435 passes.
- It cannot separate "own swaps" from "any second-stage menu of small shifts selected by r̂". S_donor gets +4.38 with no own passes, so the comparator lacks stored material and the endpoint is biased upward for section 3.
- Its score is also suspect. N6's step (0.3–0.5·m_k) is, by inference, larger than λr̂ along v_k in most acted windows: magnitude-based arms (CG, N1–N5) act on 11–15% of windows, N6 on 54%. So q = λr̂ − c_6 points against the step just taken, and the score rewards swaps that undo N6. A could return about 0 for a scoring reason.

**Design B** estimates the marginal value of own swaps inside one pooled argmax.
- It can identify that value for that menu and that score only.
- It cannot identify the gain beyond the best one-forward policy: G under the S score does not contain N6 (question 2), G+O has more candidates than G, and G's size is free.

**Third design (primary).** It takes A's sequential structure and B's nesting.
- **Second-stage rule R(menu; α, λ, τ, mode):** score g(q) − g(q + δ_a), take the best, act if the score > τ. The τ grid includes +∞.
  - Mode a: q = λr̂, output ŷ_c − c_6 + δ.
  - Mode b (Design A): q = λr̂ − c_6, same output.
  - Mode c (S-type): q = λr̂, output ŷ_c + δ.
- **T1:** N6's output (α, κ, τ frozen per fold × seed cell) unless R(library menu D_K) fires. T1 tunes (α, λ, τ, mode, K) on its own inner gain. It contains N6 (τ = ∞) and an S_donor-type policy (mode c).
- **T2:** if R(own swaps) fires, that output; otherwise T1's output with T1's settings frozen. T2 tunes its own (α, λ, τ, mode). It contains T1, Design A's stage and "S where S fires". Where L_w = 0, T2 ≡ T1.

**What T2 − T1 estimates:** the gain from permitting own-swap override on top of the best one-forward policy on record plus a library. It is a difference of two constructed policies, not of two optima. It overstates if a better one-forward policy exists. It understates if own passes are useful other than as a menu scored by r̂.

## 2. Making the one-forward side fair

**Principle.** The one-forward side gets (i) the best one-forward arm on record, unchanged, and (ii) every resource that is free at test time, sized by that arm's own inner-holdout gain. The ladder's top rung is several times the own menu, and nothing is chosen with sight of the contrast. A richer G that lowers the endpoint is then the answer, not arbitrariness.

**Concrete G.**
- **Axes and κ levels:** one axis, one κ, namely N6 itself, applied by its own rule and not placed in the scored menu. Extra axes or κ levels under the S score are an N3-type arm (about +2.0, already known). Under a sign rule they would be a new untested method. Cost of excluding them: the endpoint reads "beyond N6 + library", not "beyond any sign-step family".
- **Donors:** K ∈ {1, 4, 16}, tuned.
- **Donor rule:** label-free; from the outer-training folds only; same speed decile; at most one donor per vehicle-day; L_d ≥ 1; nearest in speed, ties broken by window ID; same seed. All of a donor's shifts enter the menu.
- **What the K ladder can and cannot identify:** it shows whether library size has saturated within this development set. It cannot show what a scene-matched or much larger library would do.

**Does the S score reproduce N6?** No, for three reasons.
- **Gate.** The score of ±κm_k·v is positive only if λr̂'s component along v exceeds about half the step, so acting is coupled to κ and λ. N6 acts on |⟨r̂, v_k⟩| alone.
- **Step size.** Across κ levels the argmax picks the step that matches λr̂'s projection. That is quantised projection (N3), not a calibrated fixed step.
- **Sign.** g is a mean of per-frame norms, so the preferred sign is not exactly sign⟨r̂, v_k⟩.

N6 is therefore nested structurally, as the frozen first stage, so T1 ≥ N6 except through tuning noise.

**If T1 comes out below N6:**
- If the point is below N6, the primary is read on T2 − N6 instead. This is the smaller contrast, and the rule is fixed now.
- If the band of T1 − N6 lies wholly below 0, the second-stage tuning is unreliable at this sample size and no magnitude is claimed.
- It is never read as "libraries hurt".

## 3. Commensurability

No, a single λ and gate do not treat the two kinds fairly.

- **Gate.** By the triangle inequality the score is at most g(δ): about 19 mm for swaps, and κm_k (tens to hundreds of mm) for sign steps. A τ at swap scale admits every positively scored sign step. A τ at sign-step scale excludes all swaps.
- **Scale.** Swap scores are nearly first-order in δ, so they depend on the direction of p and hardly on λ. Sign-step scores depend on the magnitude of λr̂, which r̂ estimates poorly.

**Change:** no cross-kind argmax. The sign step is decided by N6's rule. Each swap menu (library, own) has its own (α, λ, τ, mode). Priority is own > library > N6.

- **Can identify:** a calibration difference between own and donor shifts, since the gates are separate.
- **Cannot identify:** whether a jointly learned scorer would do better.
- Which mode is chosen is descriptive. Mode c chosen means swaps substitute for N6 rather than add to it.

## 4. Endpoints and reading

**E1 (primary) = T2 − T1**, 98.75% day-level band.

| State | Reading | Carry T2 to held-out? |
|---|---|---|
| A | Own passes add a material amount beyond N6 + library on this set | Yes |
| B | They add something; materiality is open | Yes |
| C | They add less than a material amount | No |
| D | Nothing material; S's edge over N6 is recovered by stored material | No |
| E | The development set cannot tell | Yes |

D does not mean "own passes carry no information", because they were used only as a menu.

**E2 (validity) = T1 − N6.** If l > 0, T1 is the one-forward arm. Otherwise N6 is, and the fallback rule in question 2 applies.

**Descriptive only:** T2 − N6 (A's endpoint), T2 − S, S − T1, T1 − S_donor, override rate, chosen mode and K, per-seed states, and the mechanism arms.

**Carrying to held-out.** Only the E1 state and the sign of E2's band decide.
- N6 is always carried: it was best of six after the fact, so its +5.12 needs confirming.
- T1 replaces N6 only if E2 has l > 0.
- T2 is carried in states A, B or E.
- Held-out primary: T2 minus the carried one-forward arm; or N6 − C-med if T2 is dropped.
- Everything is refit on the full development set and frozen before the single held-out read. Held-out magnitudes are the ones reported.

## 5. Concentration check (stored outputs, no labels)

Let d_i be the day-level increment, averaged over seeds, for the 40 days. Let C_k be the headline recomputed with gains zeroed outside decile k, so ΣC_k equals the headline. Discount if any threshold is met.

| Statistic | N6 (+5.12) | S − N6 (+2.50) |
|---|---|---|
| Days with d_i > 0 | < 26 of 40 | < 24 of 40 |
| Mean after deleting the 2 largest days ÷ full mean | < 0.60 | < 0.50 |
| Largest day ÷ Σd_i | > 0.20 | > 0.25 |
| Deciles with C_k > 0 | < 7 of 10 | < 6 of 10 |
| Largest C_k ÷ ΣC_k (top two) | > 0.35 (> 0.55) | > 0.40 (> 0.60) |

- **Calibration.** The bands imply a day SD of about 6.8 and 4.7. A normal day distribution would give about 31 and 28 positive days, trimmed ratios of 0.86 and 0.81, and largest-day shares of 0.10 and 0.13.
- **Window level, N6 only.** Its win rate is 50.1%, so the gain is asymmetry, not frequency. Discount if removing the top 3% of acted windows by weighted gain makes the net ≤ 0.
- **What "discount" means.** Quote the two-day-trimmed mean beside the point, use it to plan the held-out test, and treat S − N6's state B as E.

## 6. Cheap mechanism arms

- **Fixed step κ·m_k along r̂ (include; most informative of the three).** Tune the gate on N6's grid rather than forcing it low. It differs from N6 only in direction.
  - About equal to N6: the ingredient is a decile-calibrated step with broad action, and r̂'s direction is usable off-axis.
  - About 2 (N1 level): r̂ is reliable only for the sign along v_k. Swap selection must then work through that axis, and E1 should be small.
- **N6 with another window's r̂ (include as a negative control).** Take the partner from a different vehicle-day in the same decile.
  - About 0: N6 needs this window's features.
  - Clearly positive: N6 is partly a stratum-level correction. C-med is then a weak baseline and all increments are inflated.
- **Pooled step (omit).** No outcome changes a reading here.
- **More informative extra arm: N6⁺.** Refit r̂ with six summaries of the window's stored swap outputs added:
  - the signed projection of the mean shift on v_k;
  - g of the mean shift;
  - the median g(δ);
  - the maximum g(δ);
  - the fraction of swaps with ⟨δ, v_k⟩ > 0;
  - L_w.

  N6⁺ − N6 tests own passes as information rather than as a menu. If it is positive while E1 is in D, the answer to section 3 is not "nothing". If both are null, the null is much stronger. It is descriptive only.

## 7. Predictions

| | Point | 80% interval | A | B | C | D | E |
|---|---|---|---|---|---|---|---|
| E1 = T2 − T1 | +2.3 | [0.7, 3.9] | 0.24 | 0.42 | 0.02 | 0.21 | 0.11 |
| E2 = T1 − N6 | +0.9 | [−0.3, 2.3] | 0.05 | 0.25 | 0.04 | 0.48 | 0.18 |

- **Levels:** T1 about 6.0, T2 about 8.3.
- **Band half-widths:** about 1.7 for E1 and 1.6 for E2.
- **Other:** override rate about 35%; modes a or c chosen far more often than b; K = 4 or 16 in most cells.

## 8. The flaw

The most serious risk is a positive E1 read as "beyond the best one-forward policy" when it is only beyond this library. The library is speed-matched and drawn from about 32 training days, far smaller than what could be stored in deployment. A weak stored side inflates E1.

**Guards:**
- The K ladder with a saturation flag: K = 16 chosen in 8 or more of the 15 cells counts as unsaturated.
- A library-halving check: rerun T1 with donors from a random half of the training days. If full minus half exceeds 0.5 mm, the library is still improving with data.

If either fires, E1 is labelled an upper bound and state A is read as B. The opposite risk, a null read as "no information", is covered by N6⁺.