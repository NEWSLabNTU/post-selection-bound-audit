## 1 · W1 baseline

**Choice: C-eval.** Register W1 = S − C-eval, with S fitted on the cross-fitted residuals as drafted. W2, W4 and the identity W1 = W2 + W4 stay unchanged. W3 stays C-train − S0, and C-eval − C-train stays separate. State A would support one statement: the gain of selection beyond local speed calibration seen on nuPlan development (+7.62 mm) reappeared on retrained WOMD.

**Reason.**
1. C-eval is the analogue of the development-fold C-med behind the only measured nuPlan W1; no W1 was measured under C-train or S0 residual fits, so neither can be a replication.
2. Under C-train or S0 the ridge can learn leftover speed-calibration mismatch through v₀, so a positive result would mix recalibration with selection, which is a different claim.
3. The training-fitted table is fragile: the nuPlan all-speed fit lost 18.34 mm, the doubly gated version is unmeasured (+13.95 is arithmetic), and WOMD support per decile is unknown.
4. Another baseline needs differently fitted policies and breaks the per-scenario identity.
5. The reading is limited: S and C-eval both use labelled evaluation folds, so this is a cross-fitted gain with no sealed confirmation, not a label-free claim.

## 2 · WOMD order

**Choice: keep the draft order.**
- **Primary, W4 = N6 − C-eval.** Claim: a one-forward correction gains beyond local calibration on retrained WOMD. Only state A permits "the nuPlan gain reappeared".
- **Key secondary, W2 = S − N6.** Claim: whether the complete full-search policy adds to the complete one-forward policy. It carries no replication verdict and no attribution to components.
- **Secondary, W1 = S − C-eval.** Reported as their sum.
- **Secondary, W3.** No replication verdict.

Marginal 95% bands, states A–E and no gating all stay as drafted.

**Reason.**
1. W4 and W2 partition W1 on every scenario, so they separate "does anything beyond calibration transfer?" from "is search worth its cost?" (nuPlan median 435 forwards against one).
2. Every contrast is reported with its own marginal state and nothing gates, so order changes emphasis, not evidence, and WOMD truth is unread.
3. The wording must disclose that the order was adopted at 21:52 on 18 November, after CL259 and CL290, with N6 the best of six and S(F0) the best of three on the same days; the net selection bias is unknown.
4. W3 cannot lead because its nuPlan reference is unmeasured arithmetic.
5. The bands condition on fixed checkpoints, fits and Δ_W and assume scenario independence; below two passing seeds no state exists.

## 3 · nuPlan held-out order

**Choice: N6 − C-med leads; S − N6 is key secondary.**

- **Reference:** C-med, N6 and S refit on all 40 development days and frozen, using no confirmation labels.
- **Population:** eligible confirmation recordings, three-seed mean, day-equal over eligible days (ineligible days are NA), abstentions zero-extended, Δ = 3.18523 mm.
- **Licensed sentences:** "On held-out recordings, frozen N6 changed three-second ADE by X mm beyond frozen calibration", and "frozen S differed from N6 by Y mm". Each point is compared with zero and Δ descriptively, with no claim about unseen vehicles, dates or cities.
- **Also reported, descriptively:** S − C-med, and the gains over native of C-med, N6 and S.
- **Superseded:** the unfrozen largest-U challenger rule, its total-gain-over-native primary, and its challenger − G_direct secondary.
- **Retained:**
  - the single read whatever development showed;
  - H_cv, G_direct and P_del as descriptive references only;
  - the frozen four-parameter Stage 2 family and its wording rules, untouched;
  - the eligible-day denominator.
- **Bands (scope decision):** extend both frozen constructions unchanged to these two contrasts, as a separately labelled family marked "nominal, unvalidated for these contrasts". The wider band governs wording through the four-case rule. Use no p-values, significance or confidence-interval language and no A–E verdicts. Give points only if a city stratum has at most one eligible day.
- **Fixed before unlock:**
  - a timestamped freeze of weights, thresholds, calibration table and code;
  - completion of the development exposure work;
  - the four exposure indicators' strata and readings frozen in an approved 7b, with diagnostics;
  - this role list and band scope.
- **After unlock:** the common-observation census and the matched-window exclusion sensitivity.

**Reason.**
1. An incremental contrast over frozen calibration isolates what the policy adds, whereas total gain over native would mostly restate calibration (+13.66 mm on development).
2. Putting N6 first separates the cheap one-forward gain from the extra bought by search.
3. The split holds out recordings only: 26 of 27 confirmation IDs and 44 of 86 dates occur in training, and a modelled within-ID correlation of 0.02 raised noncoverage to 0.094.
4. N6 was the best of six and 67 windows carried nearly all its development gain, so days-improved and concentration should accompany the point.
5. Exposure strata differ in city and route mix, and only one ID is unseen in training, so they describe and do not explain.

## 4 · Level for the two descriptive readings

**Choice: fixed marginal 95% for both contrasts, with the same rule for each.** Print the 98.75% band from the same rows beside it, and tag the sentence "level-dependent" when the two levels give different readings.

**Reason.**
1. These readings are separate and gate nothing, which is the logic that moved the endpoints to marginal 95%, and a shared level keeps N6 − M1 comparable with W4.
2. The only coverage evidence is for 95% bands (93.8–94.85%); none exists for 98.75% tails or for these two contrasts.
3. Acceptance of 95% here was inferred from silence, so this is an explicit decision; P13 and P14 are scored at both levels, so my forecasts do not depend on it.
4. A directional sentence means the nominal band for the pooled mean of stored paired gains excludes zero, with fits and checkpoints fixed. For N6 − M1 it compares directions at identical acted windows and steps; for M2 it describes the whole donor policy, not a mechanism.
5. A zero-containing band means unresolved, never equivalence; NA is distinct; and M2's band also ignores donor reuse.

## Standing question 1

1. **Choice 1:** a measured nuPlan W1 with S fitted on residuals to the doubly gated training table. If positive, I would add or switch to a C-train W1 as a label-free-baseline claim.
2. **Choice 2:** the expected WOMD band width relative to Δ_W. If W4 could only return state E while W1 could resolve, I would lead with W1.
3. **Choice 3:** whether the confirmation calibration reference is truly label-free and frozen from development. If not, total gain over native must lead.
4. **Choice 4:** coverage of these two contrasts under refitting and donor reuse. A one-sided miss rate above 4% at 95% would move me to the wider level or point-only sentences.

## Standing question 2

I needed and did not find:

- qualifying WOMD training records per fitted decile;
- any measured doubly gated C-train gain or band;
- any measured W1 under C-train or S0;
- final eligible WOMD scenario count, seed pass counts, retrained error scale and Δ_W;
- the precision of any WOMD contrast;
- the forward cost of S on WOMD;
- how calibration is fitted for nuPlan confirmation (I assumed all 40 development days, frozen);
- eligible confirmation days, IDs and dates, in total and per city stratum, and the number of city strata;
- whether 7b is approved and the development exposure work complete;
- any prior scope decision or validation for bands on the new N6/S confirmation family;
- coverage evidence for N6 − M1 and M2 − C-eval, for 98.75% tails, and under scenario dependence;
- the lead's explicit approval of 95% for these two readings.