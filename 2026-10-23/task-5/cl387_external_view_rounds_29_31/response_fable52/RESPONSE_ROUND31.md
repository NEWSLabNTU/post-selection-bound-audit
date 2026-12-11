# Consultation round 31: answers to P3.1, P3.3, P4, P5, P6 and P9

All comparisons below use the settled bands: nominal 98.75%, linear percentiles 0.00625/0.99375 of 20,000 common scenario-resampling rows, ratios recomputed within each row. A band is NA if any required draw is undefined. I also propose, as a new convention, that comparisons use unrounded values and that division by zero counts as undefined, never ±∞.

## P3.1 — Independence qualifier on retest sentences

**Choice: B.** Add the qualifier to branches 3–5 and leave the branch-2 diagnostics verbatim.

**Reasons.**
- The retest bands come from the same scenario resampling as the search bands, so the assumption applies equally. The 15:46 ruling is silent for retest, not prohibitive, and Addendum 03 governs nuPlan only.
- C would change sentences approved verbatim at 16:44. It would also make the 01:02 provenance note ("same wording as Addendum 03") false, and that item is not open.
- The diagnostics are still covered by the draft's general band statement (WD:281–296), which already says bands assume independent scenarios.

**Exact sentences.**
- Branch 3: "At the nominal 98.75% lower limits (treating scenarios as independent), each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation."
- Branch 4: "At the nominal 98.75% lower limits (treating scenarios as independent), each checkpoint's own winners keep at least half of their normalized excess over cross-seed transfer under a 0.1 m perturbation."
- Branch 5: "Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale (nominal 98.75% bands, treating scenarios as independent)."

Branch 5 has no band label, so the qualifier would have nothing to attach to. The words "nominal 98.75% bands" are therefore a second addition and need approval together with the qualifier.

**Assumption versus fact.**
- Verified: one window per eligible scenario, scenario-equal aggregation, and common resampling rows.
- Assumed and untested: independence between scenarios. "Treating … as" marks it as an assumption.
- Not covered by the bands: training variability and any familywise guarantee.

**Numerical rules (settled, unchanged).** S and S′ are dimensionless and read at 0.1 m only. R is divided by H̄′_B, T by H̄_B, and S by 1−T.

| Branch | Rule | Equality |
|---|---|---|
| 2 | any upper limit u < 0 | u = 0 does not trigger |
| 3 | all six lower limits l ≥ 0.80 | 0.80 passes |
| 4 | all six l ≥ 0.50 | 0.50 passes |
| 5 | all six bands l ≤ 0 ≤ u ≤ 0.20 | all equalities pass |

T = 1 or T′ = 1 makes S or S′ undefined, and H̄′ = 0 makes its dependent ratios undefined. In either case the band is NA and the settled missing-input rule applies.

**Would change the choice.**
- Evidence that the 15:46 omission for retest was deliberate would point to A.
- An explicit amendment of the 16:44 wording plus a revised provenance note would allow C.
- A known grouping of scenarios would call for changing the resampling unit, not the wording.

**Missing.** The intent behind the 15:46 omission; the approved English rendering of "假定场景彼此独立"; whether scenarios share a source-level grouping.

## P3.3 — Timing of row-key resolution and prediction seals

**Choice: Sealing A and Gate B.**

**Reasons.**
- The freeze exists to fix rules before truth is read. Positive-amplitude predictions contain no truth, so ordering their seals against the freeze adds no protection.
- CL308 already treats the producer pin, individual seals and final code freeze as separate dated records. Its pre-read freeze binds an already timestamped addendum, so the addendum freeze comes earlier.
- Sealing B and Gate C would tie the freeze to seed three and to an execution yield. The Gate K event was a resumable yield (return code 4), not a failed key check.
- Gate B matters because the P9 rules presuppose a verified grid. Stating that dependency in the addendum makes a truth read without receipts a registered deviation.
- To avoid two diverging specifications, the addendum should incorporate the gates by reference.

**Addendum text.** "No evaluation truth is read for any seed until every item-9/10 gate and check of CL308 (P, T, U, K, R, V, pseudo-truth, Seal) has a signed passing receipt for all three seeds and all positive-amplitude predictions are sealed with SHA. Gate definitions and tolerances are those of CL308 [version/hash]; this addendum neither restates nor alters them."

**Ordered sequence.**
1. Training-side error/displacement tables and C-train values are sealed. Only counts, speed distributions and hashes are reported (existing embargo).
2. **Scientific addendum freeze and timestamp.** This follows step 1 and the rulings on these six questions. It does not wait for Gate K, seed three's production or any positive seal. The reviewer may read training-side values only after it.
3. Execution track in CL308's order, unordered relative to step 2:
   - P/T/U/K (K restarted from the beginning) and pseudo-truth array checks;
   - full R/V, with R investigations resolved;
   - **qualified producer pin**, as its own dated record;
   - positive production and **per-seed seals**, each dated.
4. Final prospective code freeze, binding the timestamped addendum and full release evidence.
5. **Final reader release.** This requires all three seeds trained, the timestamped addendum, complete signed seals and gate receipts, and integrated scorer/stand-in equivalence. Each seed then gets one truth read, and a failed run stops.

**What may proceed while a prerequisite is pending.**
- While seed three trains: gates, pin, production and seals for seeds one and two.
- While K or the seals are pending: the addendum freeze and post-freeze reading of training-side tables.
- While the freeze is pending: truth-free execution, but no reviewer reading of training-side values.
- Truth is never read early.

**Gate numbers (CL308, settled).**

| Gate | Rule | Boundary and uncomputable handling |
|---|---|---|
| R | maximum trajectory-component difference ≤ 0.001 m, Top-1 unchanged | above 0.0001 m, including exactly 0.001 m: investigate before pin; exactly 0.0001 m needs no investigation; above 0.001 m or any Top-1 change fails; a non-finite field fails |
| K | zero missing, extra, duplicate or transposed rows | one such row fails |
| V | bitwise agreement | no tolerance |

**Would change the choice.**
- A K failure (not a yield) that forces a key-schema change would require a dated pre-truth amendment for the affected rules.
- If the addendum's rules require production not in the pinned plan, the pin must follow the freeze.
- A frozen-registration clause ordering seals before the addendum would point to Sealing B.

**Missing.** See the execution checks in the final section. One decision fact is also missing: whether the training-side tables are per seed, in which case step 2 waits for seed three's training but not its production.

## P4 — Placement and scope of the search qualifier

**Choice: Placement A (inside the parentheses) and Scope A (no qualifier on the √14 sentence).**

**Reasons.**
- The ruling adds the qualifier immediately after the band-label instruction, so it qualifies the limits.
- A separate sentence (Placement C) can become detached from the claim.
- The √14 sentence states displacement geometry, which does not depend on independence. It is also only ever printed next to the N1b high sentence, which carries the qualifier.

**Exact final text.**
- High: "For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits, treating scenarios as independent)."
- √14, unchanged: "If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count."
- Low: "With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits, treating scenarios as independent)."

**Numerical rules (settled).** ρ = P̄/H̄ and ρ_b = P̄_b/H̄ are dimensionless, with the same-seed, same-support H̄ as denominator.

| Branch | Rule | Equality |
|---|---|---|
| High | l > 0.50 ("more than half") | 0.50 fails |
| Low | u ≤ 0.20 ("at most one fifth") | 0.20 passes |

H̄ = 0 in the point estimate or in any row makes the ratio undefined and the band NA; P5 then applies.

**Would change the choice.**
- A ruling that the assumption qualifies the whole claim would point to Placement B.
- A rewrite of the √14 sentence into a band-based contrast would point to Scope B.

**Missing.** The approved English rendering of the qualifier.

## P5 — Missing bands in the search reading

**Choice: A.** Require all six bands first, as an explicit WOMD exception to WD:282 that applies to the search reading only.

**Reasons.**
- A and B differ in only one configuration: one method has three lower limits above 0.50 while the other method has a missing band. In every other configuration both give numbers only, because the low branch can never be true with a band missing.
- Ordinary undefined-draw missingness cannot produce that configuration. ρ and ρ_b share H̄ and the common rows, so an undefined denominator makes both methods' bands NA for that seed. This is my inference from the definitions and needs confirmation.
- A one-method gap therefore signals a production or scoring fault in one arm. That is the wrong moment for a headline sentence, and the √14 sentence's "only N1b" condition would be undecidable.
- A also means the search sentences are issued under the same conditions in both studies. This is adopted by this WOMD ruling, not inherited from nuPlan.

**Decision table (in priority order).**

| Situation | Reading |
|---|---|
| Any seed's usability gate fails or cannot be computed | Search readings inapplicable; report passing seeds' numbers only. A missing noise band is not a gate failure. |
| Gates pass; any of the six bands is missing, NA or non-finite | Numbers only; name the band and the cause; finite points are still reported. This includes "N1 three l > 0.50, one N1b band NA". |
| Six bands; both methods have all three l > 0.50 | Both high sentences. |
| Only N1 has all three l > 0.50 | N1 high sentence. |
| Only N1b has all three l > 0.50 | N1b high sentence plus the √14 sentence. |
| Neither method has all three, and all six u ≤ 0.20 | Low sentence. |
| Neither method has all three, and some u > 0.20 | Numbers only. |

Boundaries: l = 0.50 fails that seed for high, and u = 0.20 passes low. With six bands present every predicate is decidable.

**Usability gate (settled).** The gate is the two-sided 95% scenario-bootstrap upper bound of model-minus-constant-velocity Top-1 ADE, in mm. It uses 2,000 rows, means over defined scenarios, and missing-ignoring percentiles. The bound must be below 0; exactly 0 fails, and an uncomputable bound counts as not passed.

**Would change the choice.**
- A legitimate mechanism for method-specific NA, such as different supports or rows per method, would point to B.
- So would a requirement for a single missing-data logic across the addendum.

**Missing.** Confirmation that both ratios use identical rows and support; whether partial outputs of a stopped truth run are usable; the precision convention for comparisons.

## P6 — Auxiliary 98.75% bands and two meanings of level dependence

**Choice: Scope A (pooled readout only), Label B (revise), Distinction B (add a sentence).**

**Reasons.**
- The 15:46 ruling lists the 98.75% band beside a reading, and only the pooled quantity has a reading. Per-seed auxiliary bands would add six bands that govern nothing.
- The 15:46 ruling made "只用于判分的带" (a band used only for scoring) inaccurate as a current description. The 12:22 record stays verbatim in the sources.
- The two "depends on level" flags can diverge, as the P14 illustration shows, so the text should say so.

**Label.** "另行提取的 98.75% 带（同一批行；用于 P13/P14 判分，并列于两个描述读法旁）". In English: "separately extracted 98.75% band (same rows; used to score P13/P14 and listed beside the two descriptive readings)".

**Distinction sentence.** "'Depends on level' has two separate uses. (i) Descriptive reading: for pooled N6−M1 and M2−C-eval the reading is set by the 95% band; the same-row 98.75% band is listed beside it, and if it would give a different category the 95% reading is kept and marked 'depends on level'. (ii) Forecast scoring: P13's event (band contains zero) and P14's event (upper limit below zero) are each evaluated at both levels; agreement scores hit or miss, disagreement is recorded 'depends on level, not scored'. The two flags are evaluated independently."

Because same-row percentile bands are nested, the only possible reading change is from resolved at 95% to unresolved at 98.75%.

**Rules.**
- **Quantity.** Paired gains in mm, averaged across usable seeds within each scenario, then scenario-resampled. No ratio is involved.
- **Levels.** 95% uses percentiles 0.025/0.975; 98.75% uses 0.00625/0.99375, on the same rows.
- **Zero-touching.** l = 0 or u = 0 counts as containing zero. The reading is then unresolved, P13's event is true and P14's event is false.
- **Auxiliary band NA.** Keep the 95% reading and mark "98.75% band unavailable". Assert neither agreement nor "depends on level".
- **Scoring with an NA band.** Agreement cannot be established, so record "not scored: band unavailable". This fills a gap in the rule without changing it, and needs confirmation.
- **Fewer than two usable seeds.** There is no pooled band, reading or flag at either level. Per-seed points and 95% bands remain descriptive.
- **Caveat.** Bands condition on stored fits and checkpoints. The level does not repair shared fits or donor reuse.

**Would change the choice.**
- Scope B would be needed if P13/P14 are registered per seed.

**Missing.** The scored object of P13/P14 (pooled or per seed); the row count for these bands (98.75% tails on 2,000 rows would rest on about 12 rows per side); the forecast text on NA bands and insufficient seeds.

## P9 — Missing row or action key in step 1a

**Choice: B.** B is defined here as: an integrity stop ends all retest interpretation, including branch 2, while unaffected numbers are reported.

**Cases.**
- **Absent input.** A source's winner set or a target ledger is unavailable for a declared reason. This is not a stop. The settled rule applies: dependent T/S or T′/S′ are NA with no substitution, a defined negative witness elsewhere may still trigger branch 2, and otherwise later branches are blocked.
- **Genuine abstention** (including L = 0). A present record contributes zero. An absent record is never treated as abstention.
- **Unexpected missing action on the verified grid.** This is an integrity stop.
- **Duplicate key** in a ledger or winner record. This is the same stop; never take the first, the maximum or the average. Registered tie-breaking is not duplication.
- **Wrong binding** (identity fields mismatch). This is the same stop.
- **Zero headroom.** The existing exception is unchanged and is not a stop.

**Trigger.** The count of unresolved, duplicate or misbound winner keys per source × target × amplitude must be zero. The denominator is that source's non-abstaining winners on the common eligible grid. A count of 0 passes, and a count of 1 or more stops. If the join cannot run because input is absent, the absent-input rule applies, not a pass.

**Scope of the stop.**
- T′_B(ε) and S′_B(ε) for the affected target and amplitude are not produced. They are marked "integrity stop", with no partial mean, no dropped scene, no zero, no other winner and no reuse of the remaining source.
- The failure contradicts the verified-grid premise, and with three seeds every S and S′ uses each seed's winners. So no retest sentence is issued from any branch. Any u < 0 is listed in the failure report as an unissued would-be witness.
- A failure at 0.01 m also ends interpretation, because it puts the R(0.01) prerequisite in doubt.
- If key-only checks locate the fault in an original ledger or winner record, the scope extends to every quantity using it, including search ratios. That case needs an owner ruling before any reading.

**Retained outputs.**
- R(ε), H̄′/H̄, T and S as points and bands.
- T′ and S′ for unaffected target/amplitude pairs.
- All of these are labelled "item 10 incomplete, not interpreted".
- The failure report: counts by source, target, amplitude and kind.
- Item 9, which is unaffected.

**One-read rule.** Diagnosis uses stored keys and scalars only. There is no truth re-read, and no repaired rerun enters any reading.

**Reasons.**
- A withholds unaffected measurements while protecting no claim that B does not already block.
- C treats an integrity fault as ordinary missingness and could issue a diagnostic on a grid whose verification has just been contradicted. That conflicts with WD:140 and with the wrapper's Stop.

**Would change the choice.**
- A fault traced to shared production or the scorer would point to A.
- A legitimate way for legal action sets to differ between original and perturbed ledgers would point to C.

**Missing.** Whether post-truth key-only joins may be rerun; the reconciliation list behind "any other" at WD:140; the wrapper's stop granularity.

## Missing facts

**Essential to the decisions.**
- Whether the 15:46 omission of the qualifier from retest was deliberate, and the approved English rendering of the qualifier (P3.1, P4).
- Approval of the added words "nominal 98.75% bands" in branch 5 (P3.1).
- Whether WOMD scenarios share a source-level grouping that undermines independence (P3.1, P4).
- Whether training-side and C-train tables are per seed, which decides whether the freeze waits for seed three's training (P3.3).
- Whether the pinned production plan and stored keyed per-action gains cover every step-1a join without new production (P3.3, P9).
- Whether ρ and ρ_b use identical rows and support, what can make a single method's band missing, and whether partial outputs of a stopped run are usable (P5).
- The precision and rounding convention for threshold comparisons (P4, P5).
- The scored object of P13/P14, their text on NA bands and on fewer than two seeds, and the row count for the descriptive bands (P6).
- Whether post-truth key-only joins may be rerun, the scope of "any other reconciliation failure", and whether legality can differ between original and perturbed ledgers (P9).

**Execution checks (receipts not found).**
- Seed-three training completion.
- Gate K completion after restart, and P/T/U receipts.
- Full R/V results and R-investigation outcomes.
- The qualified producer pin record.
- Positive-production and per-seed seal manifests.
- Pseudo-truth results and integrated scorer/stand-in equivalence.
- Training-side seal hashes.
- The Addendum 04 freeze timestamp.
- Final eligible-scenario counts.
- Usability-gate outcomes and actual band availability.