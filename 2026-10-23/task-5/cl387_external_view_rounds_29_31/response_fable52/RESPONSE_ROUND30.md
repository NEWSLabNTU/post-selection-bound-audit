# Round 30 responses: nuPlan training-exposure design

**Selections in one view.** D1: J/H/Hdel only on development, three second-round contrasts on held-out strata. D2: B. D3: A with a known-city sensitivity. D4: path A. D5: equal-block e with block displays (B, containing A), nominal 95%. D6: A. D7: skip. D8: four marginals, consolidated in 7b. T1: 10% of mean retained samples, stop before training. T2: no interpretation boundary. T3: J half-width against Δ, at most one addition. T4: both scales fixed, numbers only.

These are recommendations; none of them is thereby authorized or completed.

---

## D1 — Q and the target of each layer

**Selection.**
- **Layer 1:** counts, coverage and match sets, plus a predeclared exclusion sensitivity for J, H and Hdel only.
- **Layer 2 and placebo:** option A, J/H/Hdel alone.
- **Layer 3:** not enabled (see D2, D7).
- **Layer 4:** N6−C-med, S−N6 and S−C-med, mirroring the full-set endpoint order. No historical U in strata. Native totals stay with O11.

| Layer | Q and estimand | Unit, sign | Baseline | Fitting history | Pairing | Zeros / NA | c support |
|---|---|---|---|---|---|---|---|
| 1 Census | Unique development windows and days with ≥1 anchor match, per scale, against the original, M_X-retained and M_Y-retained lists | Counts and % of block windows/days; no sign | None; no model output | None | n/a | Unknown city or failed checks = indeterminate, never 0 | Reported for X, Y and other-14 |
| 1 Exclusion sensitivity | e, e_X, e_Y, c for J/H/Hdel after removing matched windows | mm; as layer 2 | As layer 2 | None | Same windows removed from both models; recording and day weights recomputed | Day with no remaining window = NA; points and coverage only | Other-14 after the same exclusion |
| 2 Core | e, e_X, e_Y, δ, c for J, H, Hdel: effect of the joint ID + same-date deletion, conditional on two fixed fits | mm; positive = Q higher after deletion (J: more error; H/Hdel: more hindsight room; never "better") | J: none. H/Hdel: each model's own native prediction | No fitted policy; oracles recomputed per predictor | Windows valid under both M_X and M_Y; window → recording → day | H ≥ 0 with abstention; Hdel = 0 on non-replaceable windows; day with no common window = NA | Other 14 days (13 known-city, 1 unverified) |
| 2 Placebo | a_s, e_ij, δ_ij, c_ij for the same Q on the three formal checkpoints | mm; order i<j fixed | Same | Existing checkpoints, same list | Identical masks and weights | Same | Same 14 days |
| 3 Selector | Not estimated | — | — | — | — | Status "skipped" | — |
| 4 Held-out strata | Side means and unseen−seen differences of the three contrasts; observational | mm; registered sign of each contrast | C-med, N6, C-med respectively | Final all-development fits, sealed before inputs | Same windows across arms | Abstention = 0; day with no evaluation windows = NA | n/a |

**Reasons.**
- J/H/Hdel are defined on all 40 days for any predictor, so c exists. A U defined only on the 26 crossing days would leave c undefined.
- Scores, calibration tables and offsets are predictor-specific. Options B and C therefore need a permission that D2 does not find.
- e measures mainly ID presence. Same-date coverage is 0 versus 1 of 16 for X days and 0 versus 1 of 10 for Y days, so the date channel is barely switched.
- S−C-med is the exact sum of the other two on common windows. It adds no demand on support, and showing it avoids selective omission.
- Layer 4 has no interventional development analogue under this selection. Only an O11 decision to stratify J would supply one.

**Would change the choice.** An itemized ruling permitting fixed-policy scoring on M_X/M_Y (D2 option C) would allow layer-2 option B. An O11 decision could add J to layer 4.

**Missing.** The registered sign convention of the held-out contrasts; H and Hdel levels on development; windows per block; the O11 and O18 outcomes.

---

## D2 — Development closure

**Selection: B.**

**Allowed.**
1. The census under D4.
2. Placebo re-aggregation of J/H/Hdel from the three formal checkpoints.
3. Training M_X and M_Y with seed 20261007, after design review and freeze and after WOMD seed three has actually completed.
4. F3 gate evaluation.
5. J/H/Hdel on the 40 development days, with e, δ, c, bands and leave-one-out and exclusion sensitivities.
6. The conditional 20261008 pair under T3.
7. Items already excepted separately: frozen noise-control execution, the P_diff single fit with no outputs read, and final all-development fitting for deployment without inspecting same-data performance.

**Prohibited.**
- Applying or refitting G_direct, P_del, C-med, N6, S, P_diff or the CL290 arms on M_X/M_Y or under new folds.
- Any U, θ-type quantity or policy increment on retrained predictors.
- New thresholds, tuning or fold tables.
- Sham-deletion training, or equal-update training.
- Adding Q after values are seen, or using exposure results to alter frozen policies or estimands.

**Layer 3 status.** Record it as "skipped — optional layer not enabled", in the frozen design, before any retrained-model evaluation. The pre-unlock completion condition is then layers 1 and 2, including T3's terminal state. "Uncompleted" would apply only if the layer were enabled and left unfinished.

**Reasons.**
- The closure text is unqualified for the selection and correction line.
- The later "暴露检验：做" does not enumerate policy scoring.
- The P_diff exception is explicitly not a general permission.
- Option A rests on an interpretation that I cannot make on the authors' behalf.
- Option C requires a ruling that does not exist. B needs no new authorization and keeps the predictor evidence.

**Would change the choice.** A written itemized exception from the owner of the 21:52 ruling, naming quantities, refits, outputs and a stopping point. That would move the choice to C, not A.

**Missing.** Whether the closure was intended to cover fixed-policy transfer; the O6 outcome.

---

## D3 — Geographic and date support

**Selection: A.** Keep the seven-ID, 26-day crossing, with its blocks and deletion lists unchanged.

- **Label.** Call it the "seven-ID crossing: 23 recorded Las Vegas days plus 3 city-unverified days, all in Y". Do not call it a verified Las Vegas effect.
- **Sensitivity.** A known-city subset of X = 16 and Y = 7 days on the same models. Weights are 1/32 per X day and 1/14 per Y day.
- **Unknown days.** The three unknown days are reported as an indeterminate category, with a point mean and no band. No city is guessed and no bounding is applied.
- **Control.** c is also shown on its 13 known-city days.

The sensitivity is a subset display. It is not design B, because the models still reflect the deletion of dates belonging to the three days.

**Re-register (text only).** The 23+3 support statement; five (not eight) verified same-city/same-date days; the 13+1 control composition; the sensitivity weights; and the note that X and Y share two dates.

**Reasons.**
- The crossing was confirmed as an ID crossing.
- Option B would change blocks, deletion rules and denominators. It would cut Y, which has only two IDs, to seven days.
- Not guessing a city is honoured by disclosure rather than by exclusion.

**Would change the choice.** Verified city for the three days; or a ruling that "只在拉斯维加斯做" was meant at day level, which would mean B with full re-registration.

**Missing.** City evidence for the four unverified development days. Whether deletion dates are local or UTC.

---

## D4 — Anchor access and matching

**Selection: path A.** Use history-only absolute anchor positions, unified absolute timestamps and city metadata. Bind the source SHA, field list, split, window scope and safe-key output, with check_split and access logging.

If no complete verified A source exists, the census is not executable. Path B then needs its own prior authorization, and I do not assume it. No confirmation access is taken before 7b.

**Procedure.**
- **Match.** A development window and a training sample match when they are in the same verified city, their planar distance is ≤ R and their absolute time difference is ≤ T, jointly. Scales are in T4.
- **Indicators.** For each window compute m0, mX and mY: at least one match in the original list, the M_X-retained list and the M_Y-retained list.
- **Denominators.** Unique development windows per block, and days with at least one matched window out of 16/10/14.
- **Deduplication.** A window counts once however many training samples it matches. The number of distinct matched training recordings is reported separately.
- **Exclusion set.** Windows with m0 = 1 at the given scale are removed from both models. Recording and day weights and coverage are then recomputed.
- **Checks.** All positions in a city must share one map frame, in metres. Timestamps must share one epoch and unit and be monotone within a recording. Ego-relative coordinates and the nominal history grid are not acceptable. A recording that fails a check makes its windows indeterminate.
- **Unknown city.** On either side the predicate is indeterminate. It is neither a match nor a non-match, and it is counted separately.
- **Cross-midnight.** Match on absolute time regardless of date label. Flag pairs whose date labels differ. Verify from the manifests whether each such training sample was actually retained in M_X and in M_Y, and report X windows with mX = 1 and Y windows with mY = 1 as residual-exposure counts.
- **NA.** A day with no remaining window is NA. A block with no valid day makes e NA.

**Reasons.** Path A needs no label-guarded connection. Because deletion is by date, cross-midnight pairs are the main remaining anchor-level leak.

**Would change the choice.** A demonstration that no history-only absolute source exists, together with an explicit path-B authorization.

**Missing.** Source existence and completeness; coordinate frames; clock alignment across vehicles; the date convention; the sample-to-recording mapping needed for mX and mY.

---

## D5 — Weighting, bands and controls

**Selection: B (which contains A), with D's treatment for sparse groups.** Add leave-one-ID-out and leave-one-date-out points.

- **Pairing.** The day contribution is d = Q(M_X) − Q(M_Y) on common windows, aggregated window → recording → day. Y days enter e_Y with the sign reversed.
- **Weights.** e = (e_X + e_Y)/2, giving 1/32 per X day and 1/20 per Y day. The 26-day equal-day mean is not reported as an exposure effect, because it leaves (6/26)m.
- **Resampling.** Days are resampled with replacement within block, at fixed block sizes, with no further city stratification. B = 9,999, with the seed fixed in the design.
- **Standard error.** SE² = (s²_X/n_X + s²_Y/n_Y)/4, with n−1 variances, recomputed in every resample.
- **Band.** [e − t*₀.₉₇₅·SE, e − t*₀.₀₂₅·SE], nominal two-sided 95%. It is unvalidated and conditional on the two fixed fits and on day independence.
- **Other bands.** e_X, e_Y and c get one-sample analogues. δ and c−δ get the three-stratum analogue.
- **Valid day.** A day needs at least one common window.
- **Minimum support.** A band needs at least 5 valid days in every block used. Exactly 5 gives a band; 4 or fewer gives points and coverage only. The basis is that 4 days give only 35 distinct resamples per block, against 126 for 5.
- **Degeneracy.** Resamples with zero or non-finite SE are discarded and counted. The band is unavailable if more than 1% of B is discarded (exactly 1% leaves it available), or if the observed SE is 0.
- **c−δ.** It is reported numerically only. Under the additive model it reflects −(τ_X−τ_Y)/2 plus support and interaction differences. Agreement does not validate identification.

**Reasons and assumptions.**
- Equal-block e is the only option that cancels a common model difference m.
- X has 5 IDs and Y only 2. Day bands therefore overstate the number of independent units.
- I add no development cluster band. One is not authorized, and with two Y IDs it would have 1 degree of freedom.
- The 98.75% level belongs to the four-parameter family and is not imported.
- Shared dates and shared fits may add covariance that the band ignores.

**Would change the choice.** Evidence of strong within-ID correlation would mean points plus leave-one-out only. An authorized development cluster method would also change it.

**Missing.** Day-level variance of d; the registered resample count and seed, if they already exist.

---

## D6 — Placebo use

**Selection: A.** The placebo is a descriptive negative control on identical masks, Q and weights.

- **Reported.** a_s, the three signed e_ij (noting that e_13 = e_12 + e_23, so only two are independent), δ_ij and c_ij, with the D5 bands.
- **Excluded uses.** No threshold or mapping (so there is no pre-value mapping and no units to specify). No "within placebo range, therefore no effect". No null-distribution, quantile or calibration language. No pooling as three replications.
- **What it can establish.** Only the observed seed×block scale under an identical list. The core pair shares a seed and changes the list, so the two are not exchangeable.
- **If the 20261008 pair is added.** Compare the two same-seed deletion contrasts directly.
- **Sham deletion.** Not selected. It would need new authorization and training.

The T3 rule should be sealed before placebo values are read, although placebo execution is permitted earlier. My T3 cutoff does not depend on placebo values.

**Would change the choice.** An authorized sham-deletion pair, or many more seeds, would be needed before any calibration claim.

**Missing.** Run-to-run nondeterminism at a fixed seed.

---

## D7 — Optional selector folds

**Selection: A, skip.**

- **Authorization and status.** The 09:40 ruling permits skipping. The status is "skipped", recorded before the freeze, and outside the pre-unlock completion condition.
- **Reporting.** No U(mixed)−U(isolated) and no selector-exposure claim. The limitation is stated: existing out-of-fold policy estimates are day-out, not ID-out, so an ID can sit in both training and evaluation folds.

**Reasons.**
- D2 = B closes it.
- The stated 16/10 strict-alternation split cannot be built. Achievable sizes are 12/14 to 14/12.
- ID 17 has one day.
- Compatible inner folds are unspecified.
- The contrast is a resplitting difference, not an identified memory effect.

**Per-evaluation-day training support.** No fold table exists, so none is "actual". By construction, isolation would give X evaluation days 10 training days and Y evaluation days 16, with zero same-ID days in both. Per-ID seen rates for B/C designs cannot be stated. No failure rules are needed while the layer is skipped.

**Would change the choice.** A D2-C exception together with a re-reviewed, feasible fold and inner-fold specification.

**Missing.** A valid fold table and nested binding.

---

## D8 — Held-out strata and 7b

**Selection.** Display A (four marginal binary displays), plus the frozen Stage-2 any-appearance date display kept separate and unchanged. No 16-cell outcome tables. One counts-only joint support table is included to show how the indicators overlap. The second-round registration is incorporated into 7b: one document, one SHA, one approval.

- **Order.** The full eligible set is reported first.
- **Per side.** Report eligible windows, recordings, days, IDs, dates and city mix. The side mean is day-equal. The difference is unseen − seen.
- **Indeterminate.** For the same-city indicator, days of unknown city form a third, indeterminate category outside the difference.
- **Bands.** I propose, for 7b approval, the day band only: city-stratified, studentized, nominal 98.75% to match the parent contrast. It is explicitly unvalidated and assumes independent days. Strata get no cluster band and no four-way 0/Δ wording.
- **Band conditions.** A side band needs at least 5 eligible days (exactly 5 qualifies), at least 2 IDs, at least 2 dates, and no city stratum with one or fewer effective days. There is no merging and no zero-fill. Otherwise points and counts only.
- **Difference band.** It needs both sides to qualify. It is labelled as ignoring cross-side ID/date dependence.
- **Empty or sparse sides.** An empty side is NA and so is its difference. The training-ID indicator's 26/1 split puts a single vehicle on one side. That side is labelled single-vehicle and has no band.

**Remaining before approval.** The registered dependence diagnostic D2, adjudicated. Exposure development completion (layers 1–2; layer 3 skipped). The final-fit plans. Ledger and budget. Sealing of actions and reference selections. The actual 7b approval.

**Would change the choice.** Eligible supports showing most sides fail the band conditions would mean points only throughout. An authorized stratum cluster procedure would also change it.

**Missing.** Eligible counts; same-city training-date counts; joint cells; which side is "seen" in each quoted pair; how the registered band treats days of unknown city.

---

## T1 — Training-sample imbalance

**Selection: A, a hard stop before training.**

- **Formula.** r = |N_X − N_Y| / ((N_X + N_Y)/2), where N is the number of retained H5 samples in each arm's final list, out of 705,832.
- **Rule.** Stop if r > 0.10. Exactly 0.10 proceeds. The signed N_X − N_Y is also reported.
- **Update steps.** The same formula and threshold apply to planned optimizer steps over 100 epochs. A breach of either stops.
- **Stage.** After the manifests are built and counted, and before any launch.
- **Integrity check.** Removed samples must map exactly to the registered 22/69 and 23/81 days/recordings. A mismatch stops.
- **Uncomputable counts.** No training. Day, recording or shard counts are never substituted.
- **After a stop.** Manifests, counts and deviations are still reported, and the matter goes to a ruling. Equal-update training is a contract change and is not adopted here.

**Basis.**
- Retained size is what each model sees. Under fixed epochs it also sets the update count.
- A common size effect m cancels in e, so the rule guards against gross departure rather than calibrating precision.
- Retained shards differ by 178 of a mean 4,220, which is 4.2%. Removed shards differ by 16.3% of their mean, which is why the denominator must be stated.
- A sample-level value above 10% would mean samples do not track shards, or a filtering error.
- The value 10% is a convention with no independent derivation.

**Would change the choice.** Verified counts far from the shard proportion; evidence that J is highly sensitive to a 5–10% size difference.

**Missing.** The lineage mapping; retained samples; batch size; last-batch and loader behaviour.

---

## T2 — Interpretation boundaries

**Selection: C.** No interpretation boundary for J, H or Hdel. Δ is not imported as an effect threshold.

- **Permitted readings.** The point and nominal band in mm. A ratio to the block-equal mean level of the same Q over the 26 days, averaged over the two models, in percent. The ratio is NA if that level is 0 or NA.
- **Direction.** Direction is described only when the band excludes 0. A band endpoint exactly at 0 counts as including 0.
- **Not permitted.** "Negligible", "below practical importance", "no exposure effect".
- **NA.** No reading.

**Reasons.** No scientific magnitude for exposure effects on J, H or Hdel is established in the packet. A placebo mapping would carry no coverage meaning.

**Would change the choice.** A substantively justified, Q-specific magnitude fixed before any values are read.

**Missing.** Such a justification.

---

## T3 — Precision trigger and final readings

**Selection: A.**

- **Trigger Q.** Equal-block e(J) on the 26-day support, seed pair 20261007.
- **Statistic.** w = (U − L)/2 of the nominal 95% band, in mm.
- **Rule.** Add the 20261008 pair if w > Δ = 3.1852250056378315 mm. w = Δ means no addition. There is no renormalization. The cutoff equals 1% of the frozen development native error, 318.52250056378315 mm.
- **Maximum additions.** One pair, which is two trainings.
- **Status of Δ here.** It is adopted explicitly as a resolution target, because it is the only magnitude fixed before any gains were seen. It is not an effect threshold, and meeting it licenses no "unimportant" claim.

**Order.**
1. T1 and the pipeline and numerical checks.
2. The F3 gate for each arm: both two-sided 95% upper bounds strictly below 0, with equality failing.
3. A sealed trigger record, produced by a script that outputs no point, L or U.
4. The addition, if triggered.
5. Points are opened and read from the terminal estimate.

**Trigger record contents.** Gate flags, band availability, w, the comparison with Δ, the decision, script and input hashes, and a timestamp.

**Combination after addition.**
- Each day's d is formed within seed, then averaged across seeds with weights 1/2 and 1/2.
- e is computed with the D5 weights.
- Days are resampled synchronously across seeds.
- Both seed-pair contrasts and their difference are shown.
- Windows are those common to all four models.
- Days are never pooled as independent duplicates.

| Situation | Addition | Terminal wording |
|---|---|---|
| First-pair arm fails the gate or is unavailable | None (not a precision condition) | No exposure reading. Core layer incomplete, so unlock waits for a ruling. No automatic substitution or rerun |
| Band unavailable for support or degeneracy | None (same days; an unknown width is not a known width) | Points and coverage only: "precision undetermined" |
| w ≤ Δ, L > 0 or U < 0 | None | "Nominally higher/lower after deletion", with [L, U]; target met |
| w ≤ Δ, L ≤ 0 ≤ U (including touching 0) | None | "Direction not resolved"; band reported; no importance claim |
| w > Δ, any position, including wholly one side | Add | First pair shown as provisional; the reading comes from the combined estimate |
| After addition, combined band wide or uncomputable | None further | "Target not met with 16/10 days and two seed pairs"; points, both pair contrasts |
| Second-pair arm fails the gate | — | First pair alone, labelled "addition triggered, replication unavailable" |

Because T2 registers no bounds, the rows "within", "crossing one" and "crossing both" bounds do not exist. Zero is the only reference line.

**Limitations to disclose.** The stopping rule depends on width. Both pairs use the same days, so the addition mainly replicates across seeds and may not narrow the band. I cannot predict how often the trigger fires.

**Would change the choice.** Known day-level variance showing that Δ is unreachable or trivially met.

**Missing.** That variance; whether the F3 "comparable subset" is defined for new models.

---

## T4 — Proximity scales and size words

**Selection: A.**

- **Scales.** (100 m, 10 s) and (300 m, 60 s). The two conditions are joint. Both inequalities are inclusive (≤). Neither scale is primary; they are nested.
- **Units.** Planar Euclidean distance in metres within one city frame. Absolute timestamp difference in seconds.
- **Comparison.** At stored precision, with no rounding beforehand.
- **Missing fields.** A missing position, time or city is indeterminate.
- **No thresholds.** There are no thresholds on hits, c−δ or scale differences, and no stop or downgrade.
- **Permitted wording.** "k of n windows (p%) on d of D days had ≥1 match at (R,T)", and "c − δ = x mm [band]".
- **Not used.** "Few", "close", "large", "similar". The draft's "应当相近" is replaced by the numeric report.

**Reasons.** The scales have no established empirical basis. Changing them before counts are known has no better basis, and changing them afterwards would be selection.

**Would change the choice.** Localization and clock-error figures, or sensor-range evidence, fixed before counts are read.

**Missing.** Those figures; actual match counts.

---

## Missing facts

**Required for a scientific choice.**
- The intended scope of the 21:52 closure for fixed-policy transfer.
- Whether the 00:31 "Las Vegas" ruling is at ID or day level.
- City of the four unverified development days.
- Local versus UTC date convention.
- Day-level variance of paired differences.
- H and Hdel levels.
- Windows per block.
- Sign convention of the held-out contrasts.
- A substantive magnitude for exposure effects.
- The basis for the proximity scales.
- Within-seed training nondeterminism.
- Which other-14 days carry same-date coverage under each model.
- Confirmation eligible supports, same-city date counts, joint cells and side labels.
- O6, O11, O14 and O18 outcomes.
- Registered resampling constants.

**Implementation prerequisites (none assumed done).**
- A verified sample-to-recording/day mapping.
- Retained sample and step counts, batch size and last-batch handling.
- A history-only absolute anchor source with frame and clock checks.
- Protection and backup state of the original checkpoints.
- Compute resources.
- Actual WOMD seed-three completion.
- Independent design review and freeze.
- F3 results for the new models.
- The adjudicated dependence diagnostic D2.
- Sealed final fits and reference selections.
- 7b approval.