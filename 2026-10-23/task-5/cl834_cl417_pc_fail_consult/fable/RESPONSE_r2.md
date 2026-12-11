# CL834 r2 consultation reply

**Recommendation: C.** Record FAIL, run B before the release walk-through (not in parallel) with a placebo analysis added, and start training the 20261008 pair now under a signed amendment. The |m| ≥ τ attribution is consistent with the data but not shown by them, and the draft text states it too firmly.

## Q1. Other explanations the audits do not exclude

The four numbers only fix τ_X + τ_Y = 6.89 mm. Any m fits: m between 7.48 and 14.37 gives both τ ≥ 0, and anything outside gives one negative τ. What the data show directly is that M_X is worse nearly everywhere (16/19 X days, 18/20 Y days), including on Y windows it trained on. The window-weighted gaps (15.26 and 7.39 mm) give e ≈ 3.94, so this is not a weighting artefact.

Not excluded by section 4:

1. **Arm gap that differs by block (h_X ≠ h_Y).** e = 3.45 is about 32% of δ. If M_X's deficit is that much larger on X-type driving than on Y-type, e is reproduced with no exposure effect. The day bootstrap does not cover this.
   - Check: on shared days, measure the per-vehicle spread of d and form placebo pseudo-blocks from shared vehicles, where the true exposure contrast is 0. Compare 3.45 with the spread of placebo e.
2. **Unequal τ with a smaller m**, including τ_Y ≤ 0. Block Y is 2 vehicles and block X is 5, so equal τ is not guaranteed.
   - Check: the shared-day mean c from option B.
3. **Chance training-path alignment** (the registered rival).
   - Check: only a second pair separates it.
4. **The manifest → trainer → checkpoint chain.** The audits bind manifests to launch records and ledgers to checkpoint digests. The packet does not state the link between launch record and checkpoint, or that the loader consumed the manifest. The data argue only weakly against a full swap: it predicts e < 0, but the band's lower end is 0.24.
   - Check: read the global step from the digest-bound checkpoint files. 413,700 = 100 × ⌈529,498/128⌉ and 411,100 = 100 × ⌈526,206/128⌉, so the step counts identify which retained set each fit used. Batch size 128 is my inference; please confirm it.
5. **A scoring-side asymmetry that makes M_X globally worse.** This is harmless to e under additivity, but it would mean the 11 mm is not a property of the fits.
   - Check: compare the arms' epoch-100 training loss in the training logs, which is free.

The "e band above 0" is also fragile. Leave-one-out point estimates fall to 1.56 mm, and the registered H and Hdel e bands both include 0. The packet does not define H and Hdel, so I cannot interpret them further.

## Q2. Choice, and what B can deliver

I would not choose A. It attributes the failure to an unmeasured m, and the one sentence it would publish rests on a band that clears 0 by 0.24 mm. The irreversible step is reading development labels, and everything below uses training labels only.

A failed control also weakens the development result itself. A null there could not be read as "no exposure effect", because the pipeline has not been shown to detect an effect as registered.

**What B can and cannot do** (my estimates, treating shared days as independent of block days, as the band does):

- B cannot strengthen e, because τ̂_X + τ̂_Y = 6.89 whatever c is. It only splits the sum.
- Both τ bands cannot exclude 0 together. The lower-side band distances are already about 3.3 mm (Y) and 5.9 mm (X) before adding c's variance, and they sum to more than 6.89.
- The chance that the τ_Y band excludes 0 is roughly 20–45%. This assumes τ_X = τ_Y ≈ 3.45 and a shared-day SD of 6–12 mm, with the upper end needing all 97 days. It is lower if τ_Y < τ_X.
- The 14 h cost quote is for 39 days. All 97 days would be about 35 h if build time scales linearly.

B's real value is c itself, whose band will be tight, plus the placebo analysis.

| Shared-day result | Reading | Paper may say |
|---|---|---|
| c within about 7.5–14.4 and placebo spread well under 3.4 mm | Named case supported; both τ̂ positive | Control not met; post hoc, the measured arm gap and τ̂_X, τ̂_Y with bands (at most one excludes 0); proceed, "this pair" only |
| c in range but placebo spread about 3 mm or more | e is within block-level heterogeneity of m | Control not met; no directional e(J) sentence; development e is not interpretable from one pair |
| c clearly below 7.5 or above 14.4 | One block shows no exposure effect after removing m, or m does not transfer | Control failed; hold |
| c near 0 | No general arm gap; the pattern is block-specific | Hold and hunt for a fault |

These thresholds and the placebo partition rule should be fixed and signed before the shared-day labels are read.

## Q3. Draft disclosure

The numbers are correct (I rechecked the arithmetic and the outward rounding). The problems are in the wording:

- **δ is not the model-wide margin.** "The two arms differed by a model-wide margin (δ = …)" is wrong as written. δ = m + (τ_X − τ_Y)/2, and m is unmeasured.
- **The explanation is presented as established.** "Even when the effect is real" should be marked as an unverified inference.
- **The direction claim holds only for the average.** "In the direction of higher error for the arm that did not train" is false for block Y. Say so plainly.
- **Robustness results are omitted.** The draft leaves out the leave-one-out range, the H and Hdel bands that include 0, and the 16/19 and 18/20 day counts. A referee would call this selective.
- **The deviation is misdescribed.** The registered paper sentence on failure is "none", and the registered step is to hold for the owner's ruling. The deviation is reporting an e(J) sentence at all.
- **The band's limits are understated.** It ignores vehicle clustering (5 and 2 vehicles) as well as retraining, and the registered rival is not named.

Suggested text:

> The pre-registered positive control was not met. On the common training windows of the deleted vehicle-days (19 X and 20 Y days, 12,940 windows), the criterion required a block-balanced band above 0 and both per-block contrasts positive. e(J) = 3.45 mm (nominal 95% studentised day-bootstrap band 0.23 to 6.46; mean J ≈ 420 mm); e_X = 14.37 mm (8.42 to 19.60); e_Y = −7.48 mm (−10.81 to −4.62). On block Y, the arm that trained on these windows had the higher error. M_X had higher error on 16 of 19 X days and 18 of 20 Y days. Under the additive decomposition, δ = 10.93 mm (7.70 to 13.96) is the model-wide arm difference plus half the difference in block effects; these were not separately measured [or: shared-day result]. A model-wide difference exceeding the exposure effect, a case named in the registration, would give this sign pattern; we have not established it. Omitting any one vehicle or date, e(J) ranged from 1.56 to 4.47 mm; the registered descriptive quantities H and Hdel gave e bands including 0 (−1.21 to 3.24; −0.62 to 2.39). Block mapping, pairing and ledgers were audited after the result and found consistent. The registration provides no positive-control claim in this case; [owner's ruling]. Results concern one pair of fits; bands reflect variation among these vehicles' days, not retraining or vehicle-to-vehicle variation, and a training-path difference aligned with the blocks cannot be excluded.

## Q4. Precision and early training

**The estimate is sound as a rough guide.** The plug-in value of 3.63 mm reproduces from the day SDs, and break-even is a variance ratio of about 0.77. Monte Carlo error at 300 draws is about ±0.03.

Its weaknesses:

- The variance ratio is a guess.
- Block X carries about two-thirds of the variance, so check whether one vehicle or date drives its SD of 11.67 mm.
- Day values are assumed normal.

It can be improved without development labels by using development window counts per day and the shared-day table from B, where both arms have the same exposure status. Plan on T3 triggering.

Two things the packet does not settle:

- **Width after pair 2.** Combining pairs on the same days does not shrink the day-sampling component. The packet does not say what happens if w still exceeds Δ after pair 2.
- **Sensitivity.** Δ (3.19 mm) is about the size of the control's whole effect, and that effect was measured on training windows, where exposure is strongest.

**Early training does not change the development inference, and I recommend it.** That holds if:

- the recipe is the frozen one;
- the first completed run is the one used, with its digest sealed and no reruns;
- T3 remains the sole trigger for development scoring.

I would add a signed amendment to rerun the positive control on pair 2 (training labels only), disclosed as post hoc. It is the only check that addresses the registered rival, and it shows whether m is run-to-run noise or a recurring property of the deletion sets.

Making pair 2's development scoring unconditional would be cleaner, but it changes the registered primary analysis. That is the owner's call, and it must be made before any development label is read.