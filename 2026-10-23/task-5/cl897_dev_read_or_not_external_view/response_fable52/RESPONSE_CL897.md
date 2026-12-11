**Decision:** no dev read. I choose option B, amended: change the reference and the registered statistic, and do the label-free work on the uncorrected stage now. My probability that option A's three-system E band excludes zero is 0.35.

Two derivations carry most of what follows.

- **M is not separate evidence from E.** M = 2E − (1 − 2π)·C_A, where C_A is A's contribution to mean x. Its band is essentially C_A's band (1.92 against 1.84).
- **Gain is bounded by displacement.** By the per-frame triangle inequality, |J_a − J_b| ≤ D_ab for any two arms in a window, where D_ab is the ADE between their Top-1 outputs over the same 30 frames. So x_i = ρ_i·D_i with ρ_i in [−1, 1], where D_i is the label-free distance between S(F0)'s and N6's outputs.
- **E splits into a mechanical part and an efficiency part.** Let σ be group G's share of displacement mass, Σ_G wD / Σ_A wD. Then E = E_D + (σ − π)·C_A, with E_D = C_G − σ·C_A = σ(1 − σ)·D_A·(ρ_G − ρ_rest). The second term of E is what heavy-tailed displacement gives at flat efficiency; only E_D says anything about selection.

## 1. Probability and worth of option A

**Probability: 0.35** that the E band excludes zero (positive side; under 0.01 negative).

- **Expected E is about 0.9 mm, ±0.8.** S(F0) already abstains where little moves, so A should be less heavy-tailed than S-PI-med's acted set. I expect a share of 55–60% rather than 72%. The spread allows for N6's gain being spread evenly, which would make E much larger.
- **Half-width is about 1.3 mm.** A real displacement grouping tracks |x|, so the |x|-proportional row applies, giving a standard error near 0.5.
- **E_D is far less likely to resolve.** From the section 3 medians and the top-fifth composition I estimate σ ≈ 0.6 for S-PI-med. That is my estimate, not a measurement. It makes about 0.9 of the projected 1.2 mm mechanical and leaves E_D near 0.3 mm. My probability that an E_D band excludes zero on dev is 0.10.

What the paper could write in each outcome:

- **Band excludes zero:** "On dev (exploratory), the top displacement fifth of S(F0)'s acted windows carries more of S(F0) − N6 than its weight share." It could not write "beyond heavy tails", because E > 0 is nearly forced by the bound.
- **Band includes zero:** "Not resolved on dev." Section 5 already licenses that sentence.

One outcome is writable today and the other is predicted by geometry, so the read is not worth one logged truth read per system.

The sentence the paper can state instead: "On the development set S(F0) − N6 (+2.50 mm [0.63, 4.37]) is too small to localise: a resolution check made without the real grouping gives a half-width of 0.8–1.3 mm for the enrichment of any fifth of acted windows; the split is registered for the confirmatory sets."

## 2. The right reference

The |x|-proportional grouping is not the right reference, for three reasons.

- It selects on truth through |x|, while displacement is fixed before truth.
- It is sign-blind. Algebraically its E equals π·C_A·(R − 1), where R is the |x|-weighted mean of x over the product of mean x and mean |x|. Your 0.679 gives R ≈ 2.5. That is a tail-and-skew index of x and nothing more.
- It ignores the bound |x| ≤ D.

**Better null: flat efficiency.** ρ is independent of D within A. Operationally, permute ρ_i = x_i/D_i across acted windows within system and city stratum, holding D fixed. In closed form, the expected share of any group equals its displacement-mass share σ.

What it predicts that the |x|-proportional reference does not:

- A single label-free number per group before any read, for every fifth and every cell. The gain-against-displacement-mass curve lies on the diagonal.
- Cell-level expectations. On my rough estimate A-alone's displacement-mass share is about 40%, close to its 46.9% gain share. The "both" cell holds about 5% of displacement mass and carries −1.26%. Under this null the anomaly is that true mode changes move far and gain nothing, not that A-alone is special.

**Threshold.** The sentence says more than "gains are heavy-tailed" only if the gain share exceeds the displacement-mass share, that is, E_D > 0 with its band. If only E > 0 holds, the sentence allowed is "the gain lies where the displacement is, in proportion to it".

## 3. Registered statistic

**One choice: E_D**, in mm, for the top fifth of A by D (the distance between S(F0)'s and N6's outputs), through the registered band path. It is linear in x with label-free coefficients. Print C_G, C_A, π and σ beside it so that E and the plain share can be recovered.

Why not the others:

- **M** mostly re-measures C_A.
- **The plain share** is a ratio over a denominator whose dev band runs from about 0.45 to 4.1.
- **E** tests a null that the bound already excludes.

**Gate:** the C_A band must exceed zero. Otherwise print the table only, with "no gain beyond correction in acted windows to localise".

| Region | Sentence allowed | My probability given the gate |
|---|---|---|
| E_D band above 0 | "Beyond correction, selection gains more per millimetre where its output departs most from the corrected output; concentration exceeds what displacement accounts for." | 0.30 |
| Band contains 0 | "The gain beyond correction lies where the displacement lies; not distinguishable from proportional (E_D ± half-width)." | 0.60 |
| Band below 0 | "Large moves are less efficient; the gain beyond correction comes disproportionately from small adjustments." | 0.10 |

These probabilities are soft because the WOMD scene count is not stated.

## 4. Two constructions with better resolution

**1. Efficiency at matched displacement.** Compare ρ = x/D between windows where the top mode changes (definition B) and windows where it does not, within system and displacement stratum.

- **Why it resolves better:** ρ is bounded, and the mm-scale tail sits entirely in label-free D.
- **If large displacement is what matters:** the difference in ρ is about zero at matched D, and ρ does not fall with D among no-change windows.
- **If a real mode change is what matters:** ρ is higher in B windows at matched D, and flat in D elsewhere.
- **Check without a new read:** rerun the section 5 fake-group procedure on stored S-PI-med gains divided by displacement.

**2. Within-window, between-system contrast.** For windows acted on in at least two systems, relate each system's deviation of x from the window mean to its deviations in D and in B.

- **Why it resolves better:** truth, scene difficulty and day cancel, and those are what the day-level band is made of.
- **If large displacement is what matters:** the sibling that moves farther gains more, and B adds nothing given D.
- **If a real mode change is what matters:** at similar D, the sibling that changes mode gains more.
- **Conditions:** it needs several seeds on the confirmatory set, which the packet does not state for WOMD. Count discordant windows label-free before registering it.

## 5. Choice

**Option B, amended.**

1. No dev read.
2. Now, with no truth read: compute σ for S-PI-med's fifths and four cells from stored outputs. Then compute E_D with bands from the stored gains. This is option C's larger effect (8.9 mm) on the stage where the chosen action is already stored.
3. Register E_D as in section 3, with the flat-efficiency reference replacing the |x|-proportional one.
4. Write the supplement so both confirmatory reads store the chosen action, S(F0)'s and N6's outputs, and both top-mode indices.

Against option C as posed: I put 0.85 on its E band excluding zero under either hypothesis, because gain ≤ displacement. It therefore tells us little, and it drops "beyond correction".

## 6. Narrowest sentence, widening evidence and flags

**Sentence:** "On the development set and the uncorrected baseline (S-PI-med, three seeds, exploratory point estimates), the fifth of acted windows whose selected output moves farthest carries about 72% of the realised gain (59–77% across seeds). Windows in which the predictor's own top mode changes are 2.1% of acted windows and carry no more than their weight share. The roughly half of the gain earlier attributed to mode flips sits in windows that only the nearest-mode definition labels as flips, 86% of which keep the same top mode. Since a window's gain cannot exceed its displacement, part of this concentration is geometric."

**What would widen it:**

- σ and E_D on the uncorrected stage would support "more than proportional to displacement".
- Bands on the section 4 shares.
- Matched-displacement efficiency for B windows would support "mode change is not what matters".
- The confirmatory E_D would support "beyond correction" and "beyond nuPlan dev".

**Numbers to check:**

- **12.75% against section 4.** The 12.75% in section 2 equals the pooled count share (939/7,363). Section 4's weight shares for definition A sum to 13.23%.
- **Count and weight columns.** "Both" and "B alone" weight shares equal their count shares to two decimals (1.78, 0.31), while A-alone and neither shift by 0.48. Check whether the two columns were mixed.
- **Flip step against A-labelled windows.** Section 2 gives 0.639, 0.551, 0.247 (ratio 0.517). Section 4's A-labelled windows carry 54.7%, 49.3%, 23.5% (average 45.7%). Either these are different quantities, and the reading in section 4 equates them, or one is wrong.
- **Averaging convention.** Section 4's three-system figures are not means of the per-system figures (46.93 against 43.41; 71.65 against 69.68; −1.26 against −0.94). This is consistent with a ratio of averages, but the table does not say so.
- **Top-fifth counts.** 199 + 30 + 257 = 486 of 491. The remaining 5 would be about two thirds of all B-alone windows, which is odd for windows that stay nearest S0's top mode.
- **The withheld points are recoverable.** The |x|-proportional averages give C_A ≈ 2.29, so the outside-A contribution is about +0.21. N6 nets about zero where S(F0) abstains.
- **"About nothing" holds for S-PI-med only.** For S-PI-mean, top-mode-change windows carry 3.8% on 4.7% weight. Seed 3 differs from the others by a factor of two throughout.
- **Count fifths against π.** Fifths are 20% by count, but E needs the weight share.
- **Undefined or unstated.** Displacement on the corrected stage is undefined (from which output?). The WOMD seed count and scene count are not stated. The confirmatory bands are 95% scenario-level against 98.75% day-level on dev, so dev half-widths do not transfer.