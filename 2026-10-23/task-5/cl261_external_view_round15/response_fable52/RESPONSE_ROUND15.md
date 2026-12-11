**Bottom line:** S(F0) is probably a real development-set effect, but the evidence points to "a weak direction signal spent on a bounded step", not to "swap passes carry information" or "selection beats correction". One cheap one-forward control decides which paper this is.

## 1. What is and is not established

**(i) Information in the swap passes**

- **Established (development set only):** three pre-specified read-outs found none.
  - As features: C(F3) − C(F1) = −0.20 [−0.74, 0.34] and CG(F3) − CG(F1) = −0.12 [−1.95, 1.72], both upper limits below Δ. S(F3) − S(F1) = −2.12 [−4.26, 0.02].
  - As votes: V − G = +0.12 [−1.70, 1.93] at the pre-specified q, and both rules lose at larger q.
  - As gates: g_sw and f trail g_nat by about 2.6, and adding f to g_nat is worse (−2.24 [−4.41, −0.07]).
  - The hindsight bounds are mostly geometry: 78% (swaps) and 83% (native modes) survive a donor error.
- **Not established:** that the passes carry no information. Only per-time moments of δ, a mode vote and two size scores were tested. In S(F0) the swap outputs serve as a menu of steps, and whether the window's own menu matters is untested.
- **Overclaim up:** "S(F0) shows the swap passes are informative." Its features are one-forward; the passes only supply candidate steps.
- **Overclaim down:** "435 passes buy nothing." The largest increment in the packet uses them.

**(ii) Selection as a way to act on r̂**

- **Established:** under honest nested tuning, S(F0) beats C-med by +7.62 [4.74, 10.50] and CG(F0) by +5.92 [3.45, 8.38], with α = 0.1 in 15 of 15 cells. Section 5.2 shows the gated F1 correction is aligned with the window's own residual (real − placebo +5.4 to +6.6, bands exclude 0), though its net gain is not distinguishable from 0.
- **Not established:** that selection as such is the cause. S differs from C and CG in action set, step-size rule, gate and λ grid all at once. The advantage shrinks to +2.72 and +0.72 with richer features, S(F0) was not a pre-specified endpoint, and nothing is held out.
- **Overclaim up:** "choosing among real model outputs is the right way to use a weak error predictor."
- **Overclaim down:** "it is a tuning artefact because earlier protocols gave +1.04 and +0.05." Those protocols imposed C's λ or a squared-error α on S.

## 2. Mechanism for S(F0)

**Derivation.** For |δ| small relative to |p|, |p_t + δ_t| ≈ |p_t| + ⟨û_t, δ_t⟩ + |δ_⊥,t|²/(2λ|r̂_t|), with û_t = r̂_t/|r̂_t|. So the score is ≈ mean_t⟨−û_t, δ_a,t⟩ minus a term that vanishes as λ grows.

At λ = 1.5–2 the rule therefore picks the most extreme swap in the predicted direction and ignores |r̂|. The "predicted gain" is the extent of the swap cloud in that direction, not a gain estimate, which is why it reads 64.0 against 14.5 realised. With τ ≈ 2 there is almost no gate.

**Mechanism (committed).** r̂ at α = 0.1 carries roughly one usable bit per window: the sign of the residual along the dominant error axis. I infer it is right about 57–60% of the time, from the 56/44 win split and the realised/predicted ratio of 0.23. Its magnitude is unusable under ADE, because a ridge fit targets a heavy-tailed conditional mean.

- S spends the bit on a bounded, on-axis step of roughly 60–90 mm in 53% of windows.
- C must take a step λ|r̂| with one global λ, so it settles at 0.1, a few millimetres.
- CG can only act where |r̂| is large, which is 15% of windows.

The table supports this: gain per acted window is the same (14.4 for CG, 14.5 for S), and the whole contrast is action rate (0.38 × 14.5 ≈ 5.5 against 5.92). Coupled tuning had the same α = 0.1 with λ = 0.1 and gave +1.04, so λ alone accounts for about 6.6 mm.

**What it predicts that alternatives do not:**

- S is flat for λ from 1.5 to ∞, and replacing p by unit vectors loses less than 1 mm.
- Rescaling |r̂| arbitrarily per window leaves S unchanged and destroys CG.
- A one-forward sign-step (section 4 below) recovers most of S.
- Running S on another window's swap shifts keeps at least 70% of the gain.

A "window-specific menu" mechanism predicts the last two fail. A "calibrated selection" mechanism predicts an interior λ and predicted ≈ realised, which is already contradicted.

## 3. Artefact

**Most likely:** the +7.62 is real as a number but mislabelled. It is a grid effect. S's λ grid lets it leave the "step ∝ |r̂|" family, and C and CG were never offered a capped, direction-only step.

**Fact pointing to it:** λ ≥ 1.5 in 14 of 15 cells and at the ceiling in 8, despite a tie rule favouring small λ. The 64.0 against 14.5 gap points the same way.

I do not think the nested tuning leaks, since α is perfectly stable. The remaining risks are these:

- It is the best of 9 arms under a third protocol.
- It is a thin-margin bet: 44% of acted windows lose, so a 3–4 point drop in sign accuracy halves the gain.
- τ is bimodal (≈ 2 against 13–34), so the gate is not identified.

**P(S(F0) ≥ Δ over C-med, held out, frozen) = 0.68.** I expect about +5.

## 4. Fairest one-forward comparator

**Specification (sign-step on the leading residual axis):**

- Use the same F0 ridge at α = 0.1.
- For each speed decile k, take v_k, the first principal shape (30 × 2) of r on training days.
- Output ŷ_c − c_k · sign⟨r̂, v_k⟩ · v_k.
- Set c_k = κ × the decile's median residual size, with κ tuned by its own inner-holdout gain, and an optional gate on |⟨r̂, v_k⟩|.

This uses no swap passes and takes one bit from r̂.

**Prediction:** +4.5 over C-med (80% interval 2 to 7), about 60% of S(F0). This is my least certain number; it depends on how much of r̂ lies on the error axis.

**Decision rule:**

- **Passes not needed:** the comparator reaches +6 or more and the paired S − comparator band lies inside ±Δ.
- **Passes needed:** the comparator is at +3 or less, S − comparator is at least Δ with a band excluding 0, and S on donor menus loses more than half its gain.

## 5. Features

**Mechanism.** The added columns bring magnitude signal in a thin tail and estimation variance everywhere else.

- C and CG are weighted by |p|, so they collect the tail. Section 5.1 shows gain only above about 300 mm, roughly 3% of windows.
- S takes capped steps in the bulk, where it needs only the sign. With 158–278 near-unshrunk coefficients and about 32 effective training days, the sign degrades.
- The tuner's only remedies are a lower λ (S(F1): 0.5–1.0) or a higher α (S(F3): 8 of 15 cells). Both take S out of the extreme-point regime, so S collapses towards CG (S − CG: 5.92, 2.72, 0.72).

**One measurement:** out-of-fold sign accuracy of ⟨r̂, v_k⟩ against ⟨r, v_k⟩ at α = 0.1, split into the bottom 90% and top 5% of |r̂|, for F0, F1 and F3. Confirmation is bulk accuracy falling F0 > F1 > F3 while tail alignment rises from F0 to F1.

## 6. Next steps and the paper

**(a) Experiments, ranked by information per cost.** The first three need no new forward passes.

1. **The comparator of section 4**, with nested tuning and a paired S − comparator contrast. My view changes if it scores +3 or less.
2. **Three controls on S from stored outputs:** λ = ∞; donor-window menus; r̂ permuted within speed decile. My view changes if the donor menu loses more than half (the window's passes matter) or if permuted r̂ keeps more than 2 mm (the gain is not from r̂).
3. **Budget curve:** 58 swaps, random against structured (a few nearest candidates per removed agent). My view changes if the structured subset keeps at least 80%.
4. **One frozen held-out run** of C-med, S(F0), the comparator and the 5.3 cell, with S − C-med and S − comparator as endpoints. It is the costliest and the only confirmatory step, so it goes last, once 1–3 fix what to freeze.

**(b) Strongest defensible contribution now.** A diagnostic, development-set result with three parts:

- Hindsight headroom from input swaps and from native modes is 78–83% geometry.
- Three pre-specified ways of reading information from 435 extra passes are null.
- How a weak error predictor is tuned and used moves its value from +0.05 to +7.6 with identical features.

The single result that would most change its strength is S − comparator on held-out data.

**(c) Probabilities (held out, everything fixed):**

| Event | P |
|---|---|
| S(F0)-type selection adds ≥ Δ over C-med | 0.68 |
| It adds ≥ Δ over the best one-forward correction | 0.25 |
| A version with about 59 passes keeps ≥ 80% of its increment | 0.35 |
| The unfitted 5.3 variant adds ≥ Δ over C-med | 0.20 |

The 5.3 probability is low because the point estimate (2.68) is already below Δ and q = 0.05 sits on a cliff: q = 0.10 gives −0.15.

## Numbers to check

All paired contrasts, per-seed means, the 5.1 bin and cumulative arithmetic and the section 6 ratios reconcile. These do not, or need checking:

- **C(F0) action rate of 84%.** Three of 15 cells chose λ = 0, so a nonzero correction happens in about 67% of windows. The 84% seems to count zero corrections as actions.
- **CG rows.** Action rate × gain per acted window overshoots the increment (2.16 against 1.70, 3.64 against 2.52, 3.86 against 2.40), while C and S rows roughly match. In 5.1 the pooled arithmetic undershoots instead (92 × 99.2 / 2,915 = 3.13 against 4.00). Check the weighting of the per-acted column.
- **64.0 against 63.9.** The predicted gain on S(F0) acted windows nearly equals H̄, a different quantity on a different baseline. It is probably coincidence, but verify the column.
- **98.75% bands.** That level corrects for four comparisons; the packet has at least six pre-specified endpoints.
- **Seeds.** The three-seed band for S(F0) (±2.88) is no narrower than single-seed bands (±2.87, ±2.94), so the seeds are not independent replications.
- **C(F0) repaired** equals the coupled result to every digit. That is plausible if the choices coincide, but the λ grids differ, so confirm it was re-run.
- **Section 2, item 1.** With e = ŷ_0 − y, gain should correlate negatively with the projection of δ on the error direction. The 0.9999 implies an unstated sign convention.
- **"Largest 3 days" in 5.1** does not say whether largest is by size or by contribution. Either way, about half of each increment sits in three days.