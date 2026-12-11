# Pre-freeze review of registration addendum v0.3

**Verdict: do not freeze as written.** The identity, its proof and the 0.80 / 0.50 conversion are correct. Ten items block the freeze; the most serious is the window-specificity criterion, which uses the wrong reference rate.

## MUST

**1. §3.2 (also §3.8, §4): the majority-class rate is the wrong reference.**
- Problem: if the donor sign is unrelated to sign(D), expected agreement is q·π₊ + (1 − q)·π₋, where π₊ and π₋ are the shares of positive and negative donor projections. That is at most max(q, 1 − q), with equality only when all donor signs are the majority sign.
- With balanced donor signs the expected agreement is 0.5, so the criterion fails whenever |q − 0.5| > 0.05, however uninformative the donors are.
- It can also pass wrongly: at q = 0.7, a donor direction that is right 70% of the time on both sides passes.
- Development passed only because q ≈ 0.5 there.
- Replace the first two bullets of 3.2 with:

  "The statement 'the sign information is specific to the window' may be written if, at every seed, |A − c| ≤ 0.05. A is the donor agreement. c = q·π₊ + (1 − q)·π₋ is the agreement expected if the donor sign were unrelated to sign(D). q is the share of D > 0; π₊ and π₋ are the means, over actions and their donors, of the indicators 'donor projection > 0' and 'donor projection < 0' (a zero counts in neither). A, q, π₊ and π₋ are all computed on the actions with |D| > 1 mm whose window has a non-empty donor pool; each action has weight 1 and contributes the mean over its donors. max(q, 1 − q) is reported and has no role."

- In 3.8, replace "the donor-minus-majority difference" with "A − c".

**2. §3.2 and §4: the specificity sentence can be printed where there is nothing to be specific about.**
- Problem: the criterion looks only at the donor. At a site with L < 0.50 the sentence can still be written. "Reduced agreement" is then true only because p contains the guaranteed gain side.
- Add to 3.2: "The statement may be written only at a site whose L tier is Confirmed. A and c are reported at every site."
- Replace the §4 sentence with:

  "At {sites}, the projection on another window's error direction ({site donor rule}) agreed with the sign of the effect for {A} of actions, against {c} expected if it carried no sign information (within 0.05 at every seed). The own-direction figure is p = {p}, whose gain side is guaranteed by D ≤ g."

**3. §4: the headline template is not mechanical and can mislead.** There are five problems:
- S4 has no slot: it is "never counted among confirmed sites", but nothing says where it goes.
- NA sites vanish silently.
- The fallback says "not confirmed" for confirmatory sites at 0.50–0.80, which section 2 calls "Partly".
- "Instead" does not say whether the development clause and S3 survive.
- The "on average" rule of section 2 has no slot.

Replace the template and its bullets with:

"Sentence A (always): 'On the development set, where this account was found, L = {L_dev}.'

Sentence B (S1–S3 only): 'In pre-registered replication, the first-order sign account of harmful deletions was confirmed at {sites with L ≥ 0.80}, held only in part at {sites with 0.50 ≤ L < 0.80}, was not confirmed at {sites with L < 0.50}, and could not be evaluated at {sites with L = NA} ({reason}).' Each site is followed by '(L = {value})', and by ', on average over seeds' where the section 2 seed rule applies. Empty lists are omitted with their clause.

If neither S1 nor S2 has L ≥ 0.80, sentence B is preceded by: 'No confirmatory site reached the confirmation line L ≥ 0.80.' Nothing is removed.

S3 is named 'the second architecture on the held-out recordings (the same recordings as S2)'.

Sentence C (always): 'A same-sample check on a second architecture, on the development recordings, gave L = {value or NA}.' S4 appears nowhere else."

**4. §7 and the preamble: the disclosure is false for S4.**
- Problem: S4 uses the development recordings, whose truth was read for CL474 itself and will be read again in anchor step 2.
- Replace the last sentence of §7 with: "The registered replication tests the loss side and window-specificity at three sites whose truth had not been read for it (S1–S3; S2 and S3 share recordings). S4 uses the development recordings on which the analysis was found, with a second architecture, and is not an independent replication."
- Replace the preamble sentence with: "No truth of S1, S2 or S3 may be read for this analysis before that. The truth of S4's recordings is the development truth already read for CL474."

**5. §0 and §2: the Confirmed reading claims more than L measures.**
- Problem: g = D + (convexity gap), so for D < 0, g < 0 holds exactly when the gap is smaller than |D|. An action with D = −50 mm and g = −0.1 mm counts as agreement although almost all of its effect is the gap. L therefore does not show a "first-order regime" or approximate linearity.
- By the same identity, g < 0 implies D < 0 always. L is the share of harmful deletions that the projection flags, not a two-sided accuracy.
- Replace §0 "What carries information" item 1, second sentence, with: "This holds exactly when the convexity gap g − D is smaller than |D|. It does not by itself show that the gap is small relative to |D|. Since g < 0 implies D < 0, L is the share of harmful deletions flagged by the projection."
- Replace the Confirmed row with: "Confirmed: for most deletions that raise the error by more than 1 mm, the first-order projection of the displacement on the window's own error direction (computed post hoc from the truth) has the sign of the effect."

**6. §1.6 and §3.6: the symbol L is used for two things.**
- Problem: "windows with L = 0" and "Windows with L ≥ 1 only" refer to a window-level quantity, not the statistic. Read as the statistic, "L ≥ 1" means windows where every harmful deletion agrees.
- Replace in 1.6: "…including windows with n_L = 0, where n_L is the window-level quantity selected at `cl474_run.py:{lines}` and is not the statistic L of section 2."
- Replace in 3.6: "Windows with n_L ≥ 1 only."
- The authors must supply the line reference; I do not have the file.

**7. §3.8 with §5 S1: the seed-mean interval cannot be computed at S1, and the bootstrap is under-specified.**
- Problem: S1 emits "per-seed aggregates only" from three separate reads, but the seed-mean interval needs per-replicate values under a shared resample. This cannot be recovered after the read.
- Also undefined: window order, the draw call, the site_index convention, donor handling, empty replicates and the percentile rule.
- Replace the Method bullet with:

  "Method: window-clustered percentile bootstrap, 1,000 replicates. The site's eligible windows are sorted ascending by window key; n is their number. If the list differs between seeds, intervals are NA and this is reported. site_index is 0 for S0-dev and 1–4 for S1–S4. One `numpy.random.Generator(PCG64(SeedSequence([20261122, 35, site_index])))` is created; replicate b = 0…999, in order, draws `rng.integers(0, n, size=n)`. The same index arrays are used at every seed. A window drawn k times contributes its actions k times. Donor draws are those of the full sample and are not redrawn. Every quantity (including q, π₊, π₋) is recomputed per replicate. A replicate with an empty support at any seed is dropped for that statistic, and the number dropped is reported. Percentiles use `numpy.percentile` with linear interpolation."

- Add to §5 S1 Outputs: "For each replicate, each per-seed read writes the numerators and denominators of L_seed, p_seed, A, q, π₊ and π₋. The joint reader forms seed means and intervals from these."

**8. §8.5 against §5 S2: failure handling is contradictory.**
- Problem: 8.5 says any failure stops; S2 says a failure gives NA cells. A stop inside the single label join would endanger the frozen endpoints, which contradicts "no registered element is changed".
- Replace 8.5 with: "Single pass. Each truth-reading run is one pass. A failure inside this addendum's module is caught at the module boundary: its cells are NA with the reason, and the host read and every registered endpoint continue unchanged. There is no re-read and no repair-and-rerun without a ruling. This applies to the S1 stage as well."

**9. §8.1: "adds only" excludes outputs the addendum requires.**
- Problem: the list omits the switched / not-switched split, which the Partly reading requires, and the 3.6 variants.
- Replace the list with: "L, its supports and its switched / not-switched split; q, π₊, π₋, A and A − c; the gain-side check; r; the section 3.6 variants; empty-pool counts; the bootstrap."

**10. §3.3 and §3.6: the identity does not cover every variant.**
- Problem: D ≤ g needs D and g to be computed from the same pair of trajectories. If the fixed-baseline-mode variant keeps the best-mode D, a switched action can have D > 0 with g ≤ 0 legitimately. The check would then flag a fault that is not one, and the 3.1 sentence would be false for that variant.
- Replace 3.3 with: "Gain-side check. For the primary definition and the swap and Top-1 variants, at the 1 mm dead zone: among actions with D > 1 mm, the fraction with g > 0. It must be 1. An empty support gives NA, not a fault. A value below 1 indicates an implementation fault; it is reported, and the site's results are flagged. The check is not applied to the fixed-baseline-mode projection."
- Replace the 3.6 bullet with: "The fixed-baseline-mode projection (g with Y_{k*(S0)}(a) in place of Y_{k*(a)}(a); D unchanged). D ≤ g is not guaranteed for switched actions here, and the 3.1 sentence is not attached."
- If `cl474_core.py` also fixes the mode in D, the identity does hold; say so instead.

## SHOULD

**1. §2 tier comparison.** Floating-point means can misread a boundary: (0.7 + 0.8 + 0.9)/3 evaluates to 0.7999999999999999. Add: "Tier and 0.05 comparisons are made in exact rational arithmetic from integer counts. Printed values have three decimals; if a printed value equals a tier line that the exact value does not, more decimals are printed."

**2. §2 tier lines.** Replace the last sentence with: "They were adopted with the development L (0.914–0.922) already known; q = 0.5 matches the development q."

**3. §3.1 tier name on p.** Since p ≥ q, the CL474 tier on p can be top with L below 0.50 (q = 0.8 and L = 0.55 give p = 0.91). Replace "Reported with the CL474 tier name" with "Reported without a tier name".

**4. §2 seeds rule.** It is one-sided. Replace "below the lower bound of" with "outside".

**5. §3 header.** Replace "no decision role except 3.2" with "no tier role; 3.2 gates one sentence, 3.3 flags faults, 3.4 accompanies the Partly reading".

**6. §3.4.** Add: "The supports of each split are reported; an empty split is NA."

**7. §3.5.** Add: "r is NA where the denominator is 0, and the count is reported. Percentiles use linear interpolation, per seed."

**8. §3.6 window-weighted versions.** Add: "Each statistic is computed within each window that has non-empty support, then averaged over those windows."

**9. §3.2 one-percent rule.** Replace with: "If, at any seed, more than 1% of the eligible windows have an empty donor pool…".

**10. §8.4.** "The bounds above" has no referent, and typed bounds conflict with 8.2. Replace with: "…lies inside closed bounds derived by script from `RESULTS_CL474.json` and logged (expected: [0.9215, 0.9231], [0.9157, 0.9185], [0.9131, 0.9150])." Add: "Step 1 precedes the freeze. Step 2 follows it and precedes every site read; a step-2 failure blocks all site reads."

**11. §8.3.** Add a count-level self-check: "At every seed, the p numerator equals the number of actions with D > 1 mm plus the L numerator."

## Checked and fine

- **§0:** the identity and proof are correct, including b = 0. It holds for any mode rule as long as D and g use the same trajectory pair.
- **§1:** definitions 1–5 and 7 are consistent with the identity, and the units are consistent.
- **§2:** p = q + (1 − q)·L is exact per seed with the stated strictness, and 0.90 → 0.80 and 0.75 → 0.50 at q = 0.5. Development values agree (0.5 + 0.5 × 0.9177 = 0.959). L can take any value in [0, 1], so it is not trivial.
- **§3:** the mandatory sentence in 3.1 is correct, and 3.7 raises nothing.
- **§4:** a separate table with status filled in advance is defensible.
- **§5:** treating S2 and S3 as one sample and excluding S4 from confirmation is defensible.
- **§6:** consistent with 3.2 once MUST 1 fixes the denominator.
- **§7:** the first two sentences are correct.
- **§8:** the typed bounds contain the §0 values.
- **§9:** the list is appropriate.

## Missing facts

- The four reference files, in particular:
  - the dead zone of p;
  - the fixed-baseline-mode and Top-1 definitions;
  - `Group.finish`;
  - Spearman tie handling.
- The definition of "eligible windows", the treatment of windows with invalid frames, and whether the window list is identical across seeds.
- The meaning of the window-level "L", and of J0 and J1.
- The CL474 donor rule:
  - matching;
  - behaviour with fewer than 20 candidates;
  - the coordinate frame in which a donor direction is applied.
- Whether WOMD item-12 donors are matched at all.
- Whether the 0.90 / 0.75 lines were fixed before the development p was seen.
- Development q, π₊ and π₋ per seed, so development A − c is unknown.
- Whether Wayformer development outputs have already been scored against truth.
- The window key and its ordering.
- How the L bounds were derived from the stored outputs.