# Answers to consultation round 35

## Q-A. Criterion for "window-specific": A2

- **Form:** for each system, on the same denominator as p_seed, compute excess = donor-direction agreement (mean of the 20 draws) minus the majority-class rate. The site value is the mean of the three excesses.
- **Number:** part (ii) may be stated if the site excess is at most 0.05 and donor agreement is at least 0.45. The report states whether every system met it, as in Q-C.

Reasoning:
- A2 is the only option that tests part (ii) as worded.
- A3 would pass with donor agreement at 0.65, where another window's direction clearly beats guessing, and it is nearly implied by the top tier of part (i).
- A1 leaves a headline claim to wording chosen after the read.
- The development excess is 0.009, so 0.05 leaves room for site noise while staying far from 0.959. The 0.45 floor is there because a direction that is systematically wrong is also information.
- If the criterion fails, the text reports the numbers and drops "window-specific". If it passes, the claim is limited to "another window matched on error magnitude", which is all the donor rule tests.

## Q-B. Dead zone: B1

- Keeping 1 mm keeps the analysis identical to the discovery.
- The development data show the choice hardly matters: 0.959 at 1 mm and 0.954 at 0 mm, which implies agreement of about 0.95 even inside the dead zone.
- B2 needs each site's baseline error, which on WOMD is unknown and could only be computed inside the single read. That adds a data-dependent threshold and a failure point.
- B2 also has no clean scale: the only figure given is top-mode error (0.3 m), while D uses the minimum over modes.
- B3 changes the primary and makes the result depend on how exact zeros are scored. Under B1, each site should also report the fraction of actions passing the dead zone.

## Q-C. Seeds: C3

- The mean is the CL474 statistic, so the tier rule stays identical to the discovery.
- C2 replaces it with a minimum of three, which is a different and downward-shifted statistic.
- C1 alone would let a mean of 0.901 hide a system at 0.895.
- Under C3 the three values are printed. If any system falls below the tier, the tier sentence must carry the words "on average".

## Q-D. Deletion population: D1

- The claim is about what determines the sign of a deletion's effect, not about where policies may act.
- D1 is the discovery's primary and matches the published paper's population.
- The L ≥ 1 restriction changed nothing on development (0.960 against 0.959).
- Register it as a reported secondary with no tier of its own.

## Q-E. Donor details: E1 and E3

**Empty pool: E1.**
- A stop consumes the site's only read, and the donor control is secondary to p, which does not need donors.
- Windows with an empty pool should drop out of the donor statistic only, with the count reported.
- Fix a limit now (for example, more than 1% of windows) above which part (ii) is declared "not evaluable" rather than the program halting.

**WOMD draw: E3.**
- CL474's rule cannot be reproduced on WOMD anyway, because WOMD has no vehicle-days.
- E4 adds new, unexercised code inside a single-read reader.
- The reader's looser exclusion can only admit more similar donors, which raises donor agreement and so works against the authors' claim.
- Record the difference as a named site deviation, and word the WOMD statement to the rule actually used.

## Q-F. Status and placement: F2

- Placement must be fixed before the reads and be the same for every site. "Show confirmed sites in the main table" makes placement depend on outcome and contradicts the draft's rule that every site is reported.
- The statistic uses the truth on both sides and is partly algebraic. It is a different kind of result from the decision-time policy endpoints and should not share their table.
- In its own table (discovery row, then all four sites, status column written now), point-value tiers without multiplicity adjustment are defensible. They are reading lines, not tests.
- I do not require F3. I would still print a window-clustered bootstrap interval beside each p as description, and say so when it straddles a tier line; this departs from the draft's no-interval rule.
- The label should be "pre-registered replication of an exploratory finding".

**S4.** It should not be called "confirmatory" without qualification. It is pre-registered with respect to the model, which does not yet exist. But the windows and truth are the ones the finding was discovered on. "Pre-registered same-sample cross-architecture check" is accurate, and it should not be counted among confirmed sites.

**S3.** It adds evidence about architecture, not about sample. S2 and S3 share windows and truth, so their outcomes are correlated and count as one independent sample. The plan therefore has two independent samples (WOMD and nuPlan held-out), not four.

## Risks not asked about

1. **Near-tautology.** g is the first-order term of D, and both need the truth. p is almost fully explained by the share of best-mode switches: 0.94 × 0.982 + 0.06 × 0.594 ≈ 0.959. A site's tier is therefore largely predictable from its switch share and its displacement-to-error ratio. A reviewer will say this is a Taylor expansion, not a mechanism, and that it does not answer the published open question in any form usable at decision time. Register the switch split and that ratio as mandatory co-reports, and word the claim accordingly.

2. **Unit of analysis.** Agreement is pooled over about 13 actions per window, all sharing one truth and one error direction. Windows with many objects dominate, and windows within a recording are correlated. Register a window-level version (the mean of per-window agreement) as a secondary.

3. **No rule for mixed outcomes.** Sites are not pooled, but the paper will still carry one headline sentence. S3 and S4 will also be read long after S1 and S2. Write the sentence for every combination of tiers now.

4. **Chain of analytic choices.** The exploratory signal was a rank correlation on swaps with the top-probability mode. The registered statistic is sign agreement on deletions with the truth-selected best mode. Swaps (0.947) are not clearly in the plan, and the donor pool is ranked by top-mode error while the direction comes from the best mode. Register the top-mode and swap variants as secondaries.

5. **Weak anchor to the published paper.** The magnitude correlation here is 0.645 against the published 0.82–0.89. The setting only partly reproduces the result the finding is meant to extend, and the text should say so.

## Missing facts

**Sample sizes and scale**
- Windows, actions, and recordings or vehicle-days at S1, S2 and S3, and the distribution of actions per window.
- WOMD error magnitudes (stated as unknown), and so the fraction of actions that will pass 1 mm there.
- Development baseline error under the minimum over modes (only top-mode 0.3 m is given), and typical displacement size relative to it.

**Definitions**
- The reason for 1 mm: numerical noise floor or practical relevance.
- How D = 0 or g = 0 is scored at the 0 mm dead zone.
- Whether the unit error direction is per frame or over the whole trajectory, and in which coordinate frame (ego-aligned or global).
- Whether the action's "best mode" is re-selected using the truth. I assumed it is.
- Per-system majority-class rates, and the denominator used for the majority and donor rows.
- Whether "about 20,500 actions" is counted before or after the dead zone.
- The mode-switch share and split for swaps, and the variability across the 20 donor draws.

**WOMD reader**
- Whether WOMD windows have speed tiers, and exactly how the reader's pool is defined.
- Whether several windows can come from one WOMD scenario, so that excluding only the window itself admits near-duplicates.
- Whether all windows' truth is in memory at once, which donor directions require.
- Whether per-action derived scalars (D, g, donor projections) may be written out of the read.
- Whether the reader can be dry-run on dummy truth, and whether the exact code path has reproduced 0.959 on development.

**Sites and registration**
- Whether S3 has its own label read, given that S2 has "one label join", and the order of the S2 and S3 reads.
- Whether the development set is used to train, tune or select the Wayformer, or was used to select AutoBot.
- Whether the held-out recordings are disjoint from development by vehicle-day and location.
- Whether swaps, the top-mode variant and the remaining development-table rows are to be registered at the new sites.
- What the main results table currently contains.
- Whether the published paper's correlations were computed in a comparable way.