# Consultation round 29 — answers to O1 and O3–O21

## Choices at a glance

| ID | Choice |
|---|---|
| O1 | B — omit C-train |
| O3 | Unit C (day means); Presentation B (paired point, no band) |
| O4 | P_diff A; system J B; pair-average J B |
| O5 | C — at least 30 windows and at least 5 vehicle-days, both tables, no merges |
| O6 | A — specified five-fold final fit, outputs sealed unread |
| O7 | Weight A (equal windows); Speed A (average rank) |
| O8 | A — add the three speed bands |
| O9 | Style A, naming the development fit of the calibration once |
| O10 | A — report it |
| O11 | A — points only |
| O12 | N6 − M1: C; M2 − C-med: B; both nominal 98.75% bands |
| O13 | A, plus native J, native H and C-med − S0 as context; no ratios, no reference contrasts |
| O14 | B — freeze separately, 7b cites version and SHA |
| O15 | A — show the computable band alone, no paired reading |
| O16 | A — all replaceable windows, as an exclusive partition |
| O17 | C — both, with the same-support held-out value as the reference |
| O18 | D — the pair N6 − C-med and S − N6 |
| O19 | A — other held-out days |
| O20 | B — both nominal 98.75% bands, for N6 and for S |
| O21 | A — complete one-machine rebuild, with key-level reconciliation added |

## Conventions used in several answers

- **R1, display-support rule.**
  - A value averaged over a restricted support is displayed only if that support has at least 30 windows and at least 5 vehicle-days.
  - Windows are the eligible windows of that system in that support; days are vehicle-days with at least one such window.
  - Exactly 30 and exactly 5 pass; 29 or 4 fail.
  - A failing support shows window, recording and day counts only. A support with no windows is NA with counts 0/0/0, never 0.
  - A three-system mean is displayed only if all three systems pass.
  - Basis: the frozen B5 rule. The values are day-equal means, so a window minimum alone can leave a one-day "mean". The numbers are not derived from held-out data, whose counts are unknown.
- **R2, band position.** Bands are treated as closed: a reference equal to an endpoint is inside. Point comparisons stay strict, as settled. I did not find the frozen four-case rule's own endpoint convention; R2 is my proposal for it too.
- **R3, quantiles.** Hyndman–Fan type 7, window-equal, in float64 with no rounding before comparison.
- **R4, new band scopes.** Where I recommend a band not yet authorized, it is the same pair (city-stratified studentized day resampling; vehicle-ID/date clustering) at nominal 98.75%. It is labelled nominal, unvalidated and designed after viewing development gains, and is read against 0 only. Δ has no defined meaning for mechanism or allocation contrasts. Each needs an explicit recorded ruling before the seal.
- **Why some new contrasts get bands and others do not.** I extend bands to four contrasts whose only content is a sign and which readers would otherwise judge by eye (O12, O20). I do not extend them to the following:
  - N6-1se − N6, which is degenerate by construction (O3).
  - Native totals, where a band would rebuild the voided endpoint (O11).
  - Any stratum cell, which is settled as points only.

---

## O1

**Choice: B — omit C-train − S0.**

**Reasons.**
- No ruling authorizes a new nuPlan arm; WOMD's W3 does not.
- The double-gated table does not exist yet. Unlike O8, O10 and O11, which re-tabulate sealed quantities, it is a new fitted correction that would reach the single read never having been executed. A development dry run would be a new one-forward-correction experiment, which is closed, and no exception like P_diff's exists.
- It would not measure what it is offered to measure. C-train differs from C-med in more than the absence of development labels:
  - a different population (51,814 training ego records against development replaceable windows);
  - a speed gate on both fitting and application;
  - cut points from the training v0 distribution;
  - window-equal fitting with no recording identities.
- If these are the predictors' own training records, the fitted medians are also in-sample residuals. That is an inference from the packet, not a verified fact.
- The −18.34 mm all-speed result says nothing in either direction about the double-gated version, so I do not use it as evidence.
- Cost acknowledged: with a single read, an omitted quantity cannot be recovered later.

**What would change it.**
- An explicit ruling authorizing the arm.
- An executable frozen by hash before 7b, with rules for equality, fallback and empty support.
- Evidence about whether the training residuals are in-sample.
- If A were ruled in:
  - v0 = 0.5 m/s is inside the gate for both fitting and application.
  - An empty decile falls back to the P3 bin, restricted to 0.5 ≤ v0 < 5 and v0 ≥ 5.
  - No eligible fitting record in the fallback bin means zero correction; no eligible evaluation window on a day means NA.
  - Scope is one point per system and mean, with no band.

**Missing.** Whether CL254's training records are the predictors' training set; training recording identities; any authorization.

## O3

**Choice: Unit C (hierarchical day means); Presentation B (explicit paired-difference point, no band).**

**Rules, per system.**
- **Gains.** Take the selected N6 row's inner-held-out gain per window, J(C-med) − J(N6) in mm, with 0 for abstaining windows.
- **Aggregation.** Windows are equal within a recording, and recordings equal within a day.
- **m.** m is the number of development days with at least one inner-held-out evaluated window (expected 40). Days with none are excluded, not set to zero.
- **SE.** s is the standard deviation of the m day means with denominator m − 1; SE = s/√m, in mm.
- **m < 2.** SE is not computable. N6-1se is NA for that system and the three-system mean is NA. Do not substitute N6 or SE = 0. m = 2 computes.
- **s = 0.** SE = 0 and the candidates are the rows with U ≥ U*.
- **Candidates.** Among the 12 rows at fixed (α*, κ*), a row qualifies if its U is finite and U ≥ U* − SE, where U* is the selected N6 row's U.
  - Exact equality qualifies.
  - Comparison is in float64 with no added tolerance; the 10⁻⁶ mm tie tolerance does not apply here.
- **Pick.** Take the lowest action rate, then the smaller grid index, with duplicate indices preserved. Held-out actions still require a finite score strictly above the chosen threshold.
- **Display.** Per system and mean:
  - N6 − C-med and N6-1se − C-med.
  - The paired point N6-1se − N6 = J(N6) − J(N6-1se), positive meaning lower error under N6-1se.
  - Both action rates (raw and day-equal).
  - The two grid indices.
  - The fixed note "no band was specified for this contrast".

**Reasons.**
- Folds, U and the estimand are all day-level. Windows and recordings within a day are not separate units of the fold design, so window or recording units would understate SE and make the rule nearly inert.
- The WOMD scenario unit is that dataset's aggregation unit; the day is its nuPlan analogue, and the shared core already has a day aggregation.
- The paired point is arithmetic on identical zero-expanded support and adds no scope.
- A band is not worth opening, for three reasons:
  - The arm has never run on real nuPlan.
  - It acts on a subset of N6's windows with identical steps, so the difference is minus N6's gain on the dropped windows. If the two thresholds coincide, every daily difference is 0 and resampling is degenerate.
  - Total abstention has U = 0, so whenever U* ≤ SE the arm never acts and the contrast equals −(N6 − C-med), which is already banded.
- That collapse is a design implication to be written into the registration, not an observed outcome.

**What would change it.**
- A different unit: evidence that the frozen core's nuPlan path uses one.
- Adding a band: an explicit ruling.

**Missing.**
- Which action rate P6 uses for "lowest rate", raw or day-equal. I assume the P6 rate as coded.
- Which scores the inner threshold quantiles are computed over.

## O4

**Choice.** P_diff: A. System native J: B. Pair-average J: B. P_diff option B is unavailable because it requires reading development P_diff outputs, which is prohibited.

**Algorithm (all three).**
- Cutoffs c1–c4 are R3 quantiles at 0.2, 0.4, 0.6 and 0.8.
- Assignment: Q1 is x ≤ c1; Qk is c(k−1) < x ≤ ck; Q5 is x > c4. A value equal to a cutoff goes to the lower quintile.
- Tied values always share a quintile, with no splitting by window ID.
- If cutoffs coincide, the quintiles between them are empty and shown as empty, not re-split.
- A constant variable puts all windows in Q1, leaves Q2–Q5 empty and flags the dimension "degenerate".
- A non-finite or missing value excludes the window from that table only. It goes to an "unavailable" row with counts and stays in all full-set contrasts.
- With no windows, the cutoffs are NA.

**Sources and timing.**
- **P_diff.**
  - Computed per system over eligible replaceable held-out windows with a finite score.
  - Algorithm frozen in the registration.
  - Computed after 7b from label-free inputs.
  - Cutoffs and cell memberships sealed with actions before the label connection.
- **System J.** Computed per system over eligible replaceable windows with finite J, inside the single label connection. It is labelled outcome-defined and descriptive and is never an input to any selection.
- **Pair-average J.** Computed per seed pair over paired windows with both J finite, on (J_a + J_b)/2, inside the same connection.

**Reasons.**
- Batch-relative P_diff cutoffs are the only option that respects the output prohibition.
- For J, no same-definition existing artifact is evidenced, and new development J summaries are not authorized.
- The original B1 used quintiles of the analysed sample, so batch-relative held-out cutoffs are the same definition.
- Caveat to print: outcome-defined strata produce mechanical gradients in gains that are differences of J.

**What would change it.**
- J option A would become available only with all of:
  - A hashed artifact predating this round.
  - Proof of the same J definition, support, system and quantile rule.
  - A ruling that binding it is not a new development read.
- Even then, option A would give uneven held-out cells.

**Missing.**
- The interpolation rule the original B1 used. I commit to type 7.
- The exact definition of "replaceable".
- The seed-pair mapping.

## O5

**Choice: C for both tables — rule R1 (at least 30 windows and at least 5 vehicle-days).**

**Rules.**
- **Common to both tables.**
  - R1 applies per system and per cell, to the support each quantity is averaged over.
  - No merges of any kind, whether of adjacent quintiles or of L bands.
  - Predefined margins (each quintile over all L, each L band over all quintiles) are reported under the same rule. They are not merges.
  - Report, per system and table, the number of suppressed cells and the windows and days in them.
- **P_diff × L.** Memberships and counts are sealed before labels.
- **Actual J × L.** Counts exist only after the label connection.

**Reasons.**
- Cell values are day-equal means, so 30 windows from one or two days is not a mean over days; the conjunction addresses that.
- B5 is a frozen precedent in the same report, so this adds no second sparse-cell convention.
- Showing every point (option A) would put single-day means of a quantity that was heavily concentrated on development into the tables.
- Merging would change the settled L dimension and make resolution depend on the data.
- The numbers 30 and 5 rest on precedent and on the structure of the estimand, not on a calculation from held-out counts.

**What would change it.**
- A ruling that suppressed values must still be visible, which is option A.
- Knowledge that eligible windows are too few for most cells to pass. That cannot be known before 7b, and the rule must be frozen now.

**Missing.** Held-out windows per day and cell sizes.

## O6

**Choice: A — specify the five-fold final fit; seal all outputs; read no new development performance.** B is unavailable because no equivalent final entry is evidenced. I do not assume C's authorization.

**Procedure, per system; arms keep their inherited grids, tie rules and definitions.**
1. **Folds.** Use the existing assignment unchanged: within city, sort by SHA256("selector-fold-v1|" + vehicle_day) and cycle through folds 0–4. A whole day stays in one fold.
2. **Scoring fold k.** The exclusion set is K = {k}.
   - The C-med table used to evaluate fold k is fitted on the other four folds.
   - A residual training row h in fold j ≠ k takes its calibration from a table excluding {k, j}.
   - Standardization, N6's axis and the ridge fit use folds other than k only.
3. **Selection.** Pool the five inner-held-out folds into the day-equal, zero-expanded U for each grid row. Select N6 and S each from its own U, with the inherited tolerance and tie order. Compute SE and the N6-1se threshold under O3. M1 and M2 inherit N6's row.
4. **Refit on all 40 days.** K is empty.
   - Each residual training row takes its calibration from a table excluding its own fold.
   - The C-med table, standardization, axis and ridge fit use all 40 days.
5. **Transfer.** The numeric thresholds carry over unchanged, with no held-out quantile recomputation. Disclose that scores from the 40-day model need not reproduce the target action rate.
6. **Order.** C-med, then N6 and its derivatives, then S. P_diff runs separately under its own exception.

**Permitted outputs.**
- **Sealed and unread until after the held-out read.**
  - Parameter artifacts: tables, constants, axes, coefficients, α*, κ*, λ*, both thresholds, grid indices and SE.
  - The internal candidate table of U and action rates.
- **Readable log, limited to:**
  - Exit status.
  - SHA-256 of code, inputs and outputs.
  - Day, recording and window counts per fold.
  - The count of P10-to-P3 fallbacks.
  - Non-finite flags.
  - The value of m.
- **Not readable before the read.**
  - Any U, gain, action rate, J summary, cross-arm comparison or plot.
  - The selected parameter values themselves. They leak performance: a threshold of +∞ reveals that no acting row had U above the abstention row's zero.
- **Separate authorization (round-30 D2).** Reporting the sealed selection table after the read. I do not grant it here.
- P_diff's prohibition is unchanged.

**Reasons.** The final fit is authorized, but new development performance is not. Option C's readouts would be new development numbers under the closure.

**What would change it.**
- Evidence of a hash-identified existing final entry equivalent for all three arms would move this to B.
- A ruling naming each development summary would move it to C.
- For D2 to decide: whether one yes/no flag per arm, "selected row is total abstention", may be read. Without it the single read could be spent on a primary contrast that is zero by construction. My default is that it is not read.

**Missing.**
- A verified second-round final executable.
- Which scores the threshold quantiles are computed over.
- The P6 action-rate definition.

## O7

**Choice: Weight A (equal windows) for both regressions and for the residual correlation; Speed A (average rank).**

**Rules.**
- **Support.** Per seed pair: paired replaceable windows with H_a, H_b, J_a, J_b, L and v0 all finite.
- **Design.** Both regressions share one design: intercept, rank(J_a), rank(J_b), rank(L), rank(v0). Ranks are average ranks computed on that support.
- **Speed source.** The cached anchor ego speed v0 in m/s, the same scalar used for P3/P10 binning. It is one covariate, because it is common to both seeds.
- **Missing speed.** The window is dropped from the adjusted analysis and from O17's same-support value, and counted.
- **Constant covariate.** Drop the column and flag it.
- **Collinearity.**
  - Process columns in the order intercept, J_a, J_b, L, v0.
  - Project each column on those already retained and take the ratio of its residual sum of squares to its own centred sum of squares.
  - A ratio ≤ 10⁻¹⁰ drops the column and flags it; equality drops it.
  - A column with zero centred sum of squares is a constant covariate and falls under the previous rule.
  - Basis for 10⁻¹⁰: ranks are multiples of 0.5, so exact dependence is the only realistic case.
- **Minimum n.** With p retained columns, the adjusted correlation needs n ≥ p + 2. n = p + 2 computes; fewer gives NA.
- **Constant response or zero-variance residual.** NA.

**Reasons.**
- The starting definition is an unweighted partial Spearman. O17's reference is window-equal, so equal weights keep the adjusted and unadjusted values comparable.
- Hierarchical weights on unweighted ranks have no coherent definition without also defining weighted ranks.
- B1 asks about window-level agreement of H between seeds, not a day-equal mean.
- Rank encoding keeps every term on one scale, is invariant to monotone transforms and handles the mass of near-stationary windows through ties.
- Limitation to print: a rank term removes only monotone speed dependence, and recording length influences the result. Report recording and day counts.

**What would change it.**
- Evidence that the H–speed relation is non-monotone would favour categories at the B5 boundaries.
- A ruling that B1 should be day-equal would require weighted ranks to be defined as well.

**Missing.** Whether cached v0 can be negative; the seed-pair mapping.

## O8

**Choice: A — add a one-way table over the three frozen speed bands.**

**Rules.**
- **Bands.** Stationary is v0 < 0.5 m/s; low speed is 0.5 ≤ v0 < 5; driving is v0 ≥ 5. So 0.5 sits in the middle band and 5 in the upper.
- **Missing v0.** Non-finite v0 goes to an "unavailable" row with counts only.
- **Per band, per system and mean.**
  - Window, recording and day counts.
  - Mean native J.
  - N6 and S action rates (raw and day-equal).
  - Restricted-support increments C-med − S0, N6 − C-med and S − N6 in mm.
- **Limits.** Points only, R1 applies, and there is no crossing with difficulty or L. Label it a secondary description designed after viewing development gains.

**Reasons.**
- Speed is the one dimension along which the baseline differs by construction: C-med is speed-binned and M2 donors are speed-tier-matched.
- Neither the difficulty × L tables nor the B1 covariate shows where the increments sit by speed.
- The bands and support rule are already frozen, so no new threshold is introduced.
- It is a re-tabulation that cannot be recovered after the single read.

**What would change it.** A ruling capping descriptive tables, or evidence that no development speed summary exists to compare against. The table would still stand alone.

**Missing.** The development speed summaries' exact quantities.

## O9

**Choice: Style A (signed change, frozen policies, three-second ADE), naming once that the calibration was fitted on development.** "Observed gain" presupposes a sign; a signed quantity with stated direction does not.

**Sentence 1.**
"Across the {D} eligible held-out vehicle-days ({R} recordings, one per day), the frozen N6 policy changed three-second Top-1 ADE relative to the frozen, development-fitted speed-stratified calibration by a signed gain of {g} mm (calibration error minus N6 error; positive means lower error under N6), the mean of three separately trained systems ({a}, {b}, {c} mm), each a day-equal mean; this describes these recordings and is not an estimate for unseen vehicles, dates or cities."

**Sentence 2.**
"On the same vehicle-days, the frozen S policy changed three-second Top-1 ADE relative to frozen N6 by a signed gain of {g} mm (N6 error minus S error; positive means lower error under S; systems {a}, {b}, {c} mm)."

**Band clause appended to each.**
"Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [{l},{u}] mm (city-stratified day resampling) and [{l},{u}] mm (vehicle-ID/date clustering)."

Then one of the following, once for zero and once for Δ:
- **Case 1:** "{Zero | Δ} lies {below | above} both bands."
- **Case 2:** "{Zero | Δ} lies outside the day-resampling band only; that separation depends on treating vehicle-days as independent, and the contrast is described as not separated from {zero | Δ}."
- **Case 3:** "{Zero | Δ} lies inside both bands."
- **Case 4:** "{Zero | Δ} lies outside the cluster band only; this does not strengthen the description."

**Other rules.**
- Δ is printed as "Δ = 3.185 mm (1% of development native error; an operational reference, not a practical-effect threshold)". Comparisons use the full value 3.1852250056378315.
- Values are printed with their sign to three decimals, and comparisons use unrounded values.
- No "improved" or "achieved". A negative value is followed by "(error was higher under …)", and exactly 0 by "(no difference)".
- If a band is unavailable, the O15 sentence replaces the case sentence.

**What would change it.** A ruling on what "先报 A" requires, if it means something other than "primary first".

**Missing.** The referent of "A" in ST:238; the reporting precision convention.

## O10

**Choice: A — report it.**

**Rules.**
- **Support.** Eligible replaceable held-out windows with finite P_diff. The list is sealed before labels. Windows whose J turns out non-finite are dropped and counted.
- **Statistic.** Per system, the Spearman correlation between that system's P_diff and its native J, with average ranks and equal windows.
- **Displays.** Three per-system values and their arithmetic mean. The mean is NA if any system is NA, and is labelled a summary, not a pooled correlation.
- **Undefined.** A constant variable gives NA.
- **Support minimum and counts.** Displayed under R1. Report windows, recordings, days and both exclusion counts.
- **Limits.** No band, and no revision of any score afterwards.

**Reasons.**
- P_diff defines the W-N6 and W-S references and the primary strata.
- Its development accuracy may never be read, so this is the only place its quality can be known.
- Without it, a reader cannot tell "N6 does not beat difficulty-matched selection" from "the difficulty score carried no ranking information".
- It needs no extra label read.
- Caveat to print: the fit target was hierarchically weighted J/100, while this statistic is window-equal.

**What would change it.** A ruling that the P_diff output prohibition extends to held-out accuracy.

**Missing.** None beyond authorization.

## O11

**Choice: A — show C-med − S0, N6 − S0 and S − S0. Points only: per system and mean, with counts. No band, no four-case reading, no comparison with Δ.**

**Reasons.**
- N6 − C-med is a gain over a baseline whose own held-out behaviour is otherwise invisible. If C-med − S0 is zero or negative, a positive primary contrast does not mean N6 is below native error, and the report must show that.
- Bands are withheld because N6 − S0 and S − S0 are the voided endpoint. Attaching the band apparatus would restore it in function.
- Fixed caption: "Native-relative totals are context; the former endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0)."
- Mandatory sentence if the C-med − S0 mean is not strictly greater than 0: "The calibration baseline did not have lower error than the native prediction on these recordings."

**What would change it.**
- A ruling that any display of N6 − S0 or S − S0 conflicts with the voiding. In that case I would keep C-med − S0 alone.
- A ruling extending bands to C-med − S0.

**Missing.** Authorization for the display.

## O12

**Choice.**
- **N6 − M1: C** — point, both R4 bands, and fixed sentences.
- **M2 − C-med: B** — point and both R4 bands, with a fixed caption and no directional sentence.
- The level is 98.75% for both. The WOMD 95% display is WOMD-specific and would add a second level to the nuPlan report.

**Rules.**
- **Bands.** Computed on paired daily differences. For the three-system mean, average the daily contributions before resampling.
- **Positions.** The four-case position is stated against 0 only, under R2. The point is "positive" only if strictly greater than 0.
- **N6 − M1 sentences.**
  - Case 1 with zero below both bands: "With action windows and step magnitudes held at N6's, the principal-axis step had lower error than the full predicted-residual direction by {g} mm on these recordings under both dependence treatments."
  - Case 1 with zero above both bands: the same sentence with "higher error".
  - Cases 2–4: "The direction of N6 − M1 is unresolved ({g} mm)", plus the case-2 or case-4 disclosure.
  - Either band missing: the O15 sentence, with no direction stated.
  - Appended always: "Descriptive; N6 was the largest of six development variants, and this is not a test of the axis restriction."
- **M2 − C-med caption.** "M2 − C-med is the gain of a whole policy in which the gate is reapplied to a donor window's predicted residual; its action set differs from N6's and it does not isolate the source of N6's gain. Donor assignment is treated as fixed in both bands."

**Reasons.**
- M1 is a controlled contrast (same windows, same magnitudes), so a constrained sign statement can be supported.
- M2 changes the action set, and the packet says it is a whole-policy result.
- A point alone on contrasts this noisy would be read as a sign anyway. Development showed 67 windows carrying the N6 mean.
- CL290 already attached 98.75% day bands to these two contrasts on development.
- Fixing the sentences beforehand prevents wording being chosen after the read.

**What would change it.**
- A ruling that descriptive arms get points only, which would move both to A.
- Evidence that M2's cross-day donor dependence invalidates day resampling even as a description.

**Missing.** Whether M1 was among the six development variants; authorization for the two band scopes.

## O13

**Choice: option A's quantities, plus three context columns. No headroom ratios, no realization ratios, no reference contrasts in cells.** The same schema serves both tables. Each cell is given per system and as the three-system mean.

| # | Quantity | Unit | Support and denominator |
|---|---|---|---|
| 1 | Window, recording and day counts | counts | replaceable windows in the cell |
| 2 | Mean native J | mm | cell windows |
| 3 | Mean native H, labelled "single-swap headroom relative to S0; not a bound on N6 or S increments" | mm | cell windows |
| 4 | C-med − S0 | mm | cell windows |
| 5 | N6 and S action rates: raw (acted cell windows / cell windows) and day-equal mean of the action indicator | fraction | cell windows; zero windows gives NA, not 0 |
| 6 | N6 − C-med and S − N6, with abstaining windows contributing 0 | mm | cell windows |

**Rules.**
- **Weights.** Restrict to the cell, then windows equal within recording, recordings equal within day, and remaining days equal.
- **L bands.** 1–26, 27–52 and ≥ 53: 26 is in the first, 27 and 52 in the second, 53 in the third. L = 0 is outside the table and counted.
- **Three-system value.** The arithmetic mean of same-labelled cells, NA if any system is NA or suppressed. Note that quintile membership differs by system.
- **Derived quantity.** S − C-med is not printed; it is the sum of the two increments on identical support.
- **Limits.** R1 applies. Points only.

**Reasons.**
- **Ratios.** Native H does not bound N6's correction or S's increment, so a gain-to-H ratio has no "share realized" meaning. A policy-specific best action over C-med is not a defined quantity and would be a new hindsight construction.
- **Reference contrasts.** W-N6 and W-S select the highest P_diff, so in P_diff strata they sit almost entirely in the top quintile by construction. Cell-level reference contrasts would mostly display that mechanism.
- **H.** H is included as scale because it is the study's own quantity for available improvement.

**What would change it.** A ruling requiring ratios. In that case use ratios of means on identical support; a denominator of 0 or below gives NA, and NA counts are reported.

**Missing.** Confirmation that H is computed for every eligible held-out window in every system.

## O14

**Choice: B — freeze the registration separately now; 7b cites its version and SHA-256.**

**Reasons.**
- The registration governs work that happens before 7b: the final fit and its output limits (O6), the P_diff fit and the exposure definitions.
- Under A the text would stay editable while that development-side work runs. Under B its freeze is timestamped before the work.
- B's cost is exact cross-file binding, which is met by the manifest below.

**Checklist for 7b; each item needs an artifact, a hash and a date.**
1. Registration version and SHA-256, with an amendment log. Any change makes a new version, and 7b cites the last.
2. D2 execution and adjudication ruling.
3. Sealed final-fit artifacts for all arms and systems, with run logs showing only the outputs permitted in O6.
4. Sealed P_diff parameters and an attestation that no development output was read.
5. Predictor checkpoint hashes and model-plan bindings, including WOMD seed-three status where retraining depends on it.
6. Pre-unlock supplemental registrations.
7. Exposure work:
   - Layers 1–2 complete.
   - Layer 3 stated as done or not done.
   - The four indicator definitions frozen.
   - The census and paired-sensitivity readings frozen.
8. Ledger retention and budget.
9. O21 construction specification: writer hash, machine identity, and the input manifest's hash, not its contents.
10. Analysis code hash and an end-to-end test on synthetic data.
11. The sealing sequence:
    - Approval.
    - Build.
    - Label-free scores, actions, reference choices, P_diff cutoffs and donor map.
    - Seal.
    - Single label connection.
12. Attestation that no confirmation data or results were read or listed.
13. Approval record naming the approver, the time and the exact hash set.

Neither the freeze nor any filename is unlock approval.

**What would change it.** If every development-side computation were already sealed, or the approving body required a single document, A would be equivalent.

**Missing.** Completion status of items 2–8; who approves 7b.

## O15

**Choice: A.**

**Rules, the same whichever band is missing.**
- **Point.** A finite point is always shown. Its strict comparisons with 0 and Δ remain point statements.
- **One band available.**
  - Show its endpoints, labelled "single nominal 98.75% band; paired reading unavailable".
  - Show the other band's status and reason.
  - Make no four-case classification and no "outside" statement for 0 or Δ in the text.
  - Fixed sentence: "Only the {day-resampling | cluster} band could be computed ({reason}); no two-band reading is made."
  - If the surviving band is the day band, add "this band assumes independent vehicle-days".
  - If it is the cluster band, add "this band alone does not support a directional statement".
- **Both missing.** Point and both reasons only.
- **Point NA.** Everything is NA, with reasons.
- **Day band unavailable.** Any city stratum has ≤ 1 effective days, or resampling is degenerate. No strata are merged and no zeros filled.
- **Cluster band available with flag.** The combined V ≤ 0 fallback to the largest component counts as available, and the paired reading proceeds with the flag.
- **Cluster band unavailable.** My proposal, for cases the packet does not cover:
  - min(effective IDs, effective dates) < 2, so df < 1. Exactly 2 computes with df = 1.
  - The largest component is ≤ 0. Exactly 0 is unavailable, not a zero-width band.
- **Scope.** All banded contrasts, settled and newly recommended.

**Reasons.**
- Unavailability comes from data structure, not from results, so showing the surviving band discards nothing and manufactures nothing.
- Withholding any position statement keeps one band from standing in for the paired rule.

**What would change it.** Evidence that single bands were being read as paired ones would favour B.

**Missing.** The frozen definition of "effective" counts; the endpoint convention (R2).

## O16

**Choice: A — all eligible replaceable windows as the denominator for both, reported as an exclusive partition.**

**Rules, per system.**
- **Partition.** Each replaceable window falls in exactly one category:
  1. **Empty training bin.** There is no axis, and the projection is "not measurable", never zero.
  2. **Non-finite projection.** The bin is non-empty but the projection is NaN or ±∞. This forces abstention and is counted separately.
  3. **Zero projection.** The bin is non-empty and the projection is exactly 0.0 in float64, including −0.0, with no tolerance.
  4. **In N6's pool.** The projection is finite and non-zero; subnormal values count as non-zero.
- **Reported.**
  - The four counts.
  - Each count divided by all replaceable windows (the raw rate).
  - The day-equal mean of each indicator.
  - The count of non-empty-bin windows, so the conditional zero-projection rate can be derived.
- **Uncomputable.** With no replaceable windows the rates are NA.
- **S.** The count of windows failing S's finite-best-score check is shown alongside, on the same denominator, because it defines the W-S pool.

**Reasons.**
- Shares of one denominator add up and state directly how much of the population N6 could never act on.
- The partition makes the unmeasurable-versus-measured-zero distinction explicit, which was option B's only advantage.

**What would change it.** If no bins are empty on held-out, A and B coincide.

**Missing.** Which bins N6's "training quantile bin" refers to and how held-out windows are assigned to them.

## O17

**Choice: C — both, in separate labelled columns.**

**Rules.**
- **Reference for the adjustment.** The unadjusted Spearman on exactly the O7 support (same windows, average ranks, equal windows), per pair.
- **Historical column.** 0.851 / 0.830 / 0.823, labelled "development, original support, computed before this registration".
- **No differences.** No difference is computed between the columns.
- **Undefined.** A constant H in either seed gives NA. An NA in the adjusted value does not suppress a defined unadjusted value, or the reverse.
- **Counts and support.** Show n per pair; R1 applies.

**Reasons.**
- Only the same-support value isolates what adjustment does.
- The development values are already known and cost no read. Shown separately, they give a replication check on seed-to-seed H agreement without being confused with the adjustment effect.

**What would change it.** If the development values used a different pairing or support definition that cannot be labelled accurately, drop to A.

**Missing.** The pair-to-value mapping and the development support definition.

## O18

**Choice: D — the predetermined pair N6 − C-med and S − N6, beside mean H and native J.** S − C-med is their sum and is not printed. Given O11's choice, C-med − S0 is added as one context row, because exposure to development vehicles and dates bears most directly on a development-fitted calibration.

**Rules.**
- **Order.** The full eligible set is reported first.
- **Sides.** A vehicle-day lies wholly on one side of each indicator. Each side value is the day-equal mean over that side's days.
- **Difference.** Unseen minus seen; positive means a larger value on the unseen side.
- **Side display.** A side is displayed under R1, with its counts of windows, days, vehicle IDs and dates.
- **Difference display.** The difference is displayed only if both sides pass R1 and each has at least 2 distinct units of the indicator's own kind: IDs for ID indicators, dates for date indicators.
  - Exactly 2 passes. With 1, the side values are still shown, and the difference is replaced by "not displayed: single-unit side".
  - Basis: with one unit, the side difference cannot be separated from that unit even descriptively. The training-ID split is 26/1 before eligibility.
- **Unknown status.** A window with unknown indicator status goes to an "unknown" row with counts and is on neither side.
- **Training-date indicator.** If the same-city indicator cannot be computed before the seal, the whole comparison is NA. The any-city figure (44 of 86) is not substituted.
- **Limits.** Points only. Label the comparison observational, with city and route mix differing between sides.

**Reasons.**
- The pair follows the settled hierarchy.
- A third printed increment adds no independent days.

**What would change it.**
- Sides too small for any display would make the choice moot.
- A D8 ruling on stratum bands.

**Missing.** Eligible and same-city supports; frozen indicator definitions.

## O19

**Choice: A — other held-out days.**

**Rules, per system.**
- **Recipients.** All eligible replaceable windows.
- **Donor pool.** For a recipient, the pool is eligible replaceable held-out windows that:
  - are on a different vehicle-day;
  - are in the same P3 tier (v0 < 0.5; 0.5 ≤ v0 < 5; v0 ≥ 5 m/s);
  - have a finite predicted residual from the sealed final model of the same system at N6's (α*, κ*).
- **Match.** Rank-nearest on the key 1 + |v0|, as in the bound development code. Ties go to the smallest window ID in byte order.
- **Reuse.** Donors may be reused. Report the number of distinct donors and the maximum uses.
- **Empty pool.** The recipient abstains with zero increment, and is counted.
- **Gate.** Project the donor's predicted residual on the recipient's axis and act only if the absolute projection is finite and strictly above N6's numeric threshold. Zero or non-finite abstains.
- **Sealing.** The recipient-to-donor map is computed from label-free inputs after 7b, hashed, and sealed with the actions before the label connection.
- **No additions.** Add no restriction such as different vehicle ID; that would be a new variant.

**Reasons.**
- Development drew donors from the evaluated population on other days, scored by the applicable model. Held-out donors scored by the frozen final model preserve that meaning.
- Development donors would be scored by a model trained on them. A convention for that would have to be invented, and it mixes in-sample predictions and development composition into a held-out contrast.
- Neither option uses labels.

**What would change it.** Evidence that the label-free inputs cannot be accessed before the seal, or a pre-read guarantee that a tier will have donors from one day only.

**Missing.** The exact rank-nearest algorithm and tie rule in the development code; donor coverage.

## O20

**Choice: B for both N6 and S — explicitly extend both nominal 98.75% bands and the wider-band rule, under R4.**

**Rules.**
- **Quantity.** The gain of the within-recording reference minus the gain of the system-wide reference, positive meaning the within-day-matched reference has lower error.
- **Bands.** Computed on paired daily differences; for the three-system mean, the daily contributions are averaged first.
- **Reading.** The four-case reading is against 0 only, under R2, with the point "positive" only if strictly greater than 0. Wording follows the wider band.
- **Unavailable band.** O15 applies.
- **Identical selections.** If the two selections coincide on every window, the point is exactly 0 and the day band is degenerate. Report that with the share of reference action windows common to both.
- **Unchanged.** The headline remains the system-wide comparison, and no inference is reopened.

**Reasons.**
- The point is already derivable from two banded contrasts. Without a paired band, readers will judge it from the overlap of two highly correlated bands, which is wrong in an unknowable direction.
- Using one method (option C) would discard the dependence comparison that the whole band design exists to show.
- This is consistent with O12: a full-support paired contrast between sealed objects whose only content is its sign.

**What would change it.** A ruling that the 21:39 authorization is exhaustive, which would mean option A with the caption "variability not assessed; do not infer from the two reference bands".

**Missing.** Authorization.

## O21

**Choice: A — complete rebuild of the permitted held-out recordings on one machine, then the common eligibility rule, with B's key-level checks added afterwards.**

**Specification.**
- **Timing.** Nothing is opened, listed or built before 7b approval.
- **Input scope.** Exactly the 243 selected confirmation recordings, taken from the sealed split manifest by hash. The 631 unselected recordings are never built. A failed recording is never replaced from them.
- **Machine.**
  - One machine for the whole build, with no cross-machine stitching.
  - Per-recording restart on the same machine is allowed.
  - Record host, CPU, OS and library versions.
  - Prefer the development build machine, because map-polyline tie order depends on CPU sorting.
  - If it is unavailable, rebuild a development subset on the new machine before 7b and compare bytes and hashes only.
- **Writer.** base_dataset_provenance_cl133.py, bound by its full SHA-256 (prefix 651d3030).
  - The ego movement exemption applies to `sdc_id` only.
  - The native exclusion of objects that moved less than 2 m is unchanged for every other object, and exactly 2 m is retained.
  - That exclusion is unrelated to any 0.5 m/s speed boundary.
- **Context.** Every scene is built with its full prediction-center population, all other objects and the writer's native fallback. Nothing is built per target window.
- **Eligibility.** The development eligibility code is bound by hash and applied unchanged. No rule is written afresh.
- **Identity checks.**
  - The window key is deterministic.
  - No key is duplicated or missing.
  - A key list derived independently by the frozen rule is reconciled against the H5 contents.
- **Counts reported, by city.**
  - Recordings requested, built and failed, with reasons.
  - Candidate, eligible and replaceable windows.
  - Eligible days.
  - Days with no evaluation windows, which are NA and not zero.
- **Failure before the label connection.** Stop and document. Fix only label-blind construction faults. Rebuild the whole set on the same machine. No partial patching.
- **Failure after the label connection.** No rebuild that changes the population; report it.

**Reasons.**
- Development used a complete rebuild, and the documented risks (tie order, center population, fallback) are all avoided by building whole scenes.
- 243 recordings is a bounded job.
- B's benefit, key-level missing and duplicate detection, is obtained by reconciling after the full build without targeted construction.

**What would change it.**
- A resource limit that makes the full build impossible.
- Evidence that targeted construction reproduces full-build bytes on development.

**Missing.**
- The full writer hash.
- The development machine's identity and availability.
- The exact eligibility code and key definition.
- How label values are kept physically separate from label-free inputs inside or beside the H5 until the single connection.

---

## Missing facts

**Answer-critical (a different fact would change a choice or block execution).**
1. Rulings authorizing the new band scopes (O12, O20) and the new descriptive outputs (O8, O10, O11), and the D2 ruling on post-read disclosure of the selection table and on the total-abstention flag (O6).
2. Whether any same-definition development native-J cutoff artifact exists (O4).
3. Whether a verified, hash-identified second-round final fitting entry exists for C-med, N6 and S (O6).
4. Whether CL254's training records are the predictors' own training data, and their recording identities (O1).
5. The P6 action-rate definition used for "lowest action rate", and which scores the threshold quantiles are computed over (O3, O6).
6. The endpoint-equality convention of the frozen four-case rule, and the frozen definition of "effective" IDs, dates and days (O12, O15, O20).
7. The exact development M2 matching algorithm and tie rule (O19).
8. How labels are technically separated from label-free inputs until the single connection (O6, O19, O21).
9. The full writer hash, the eligibility code and key definition, and the development build machine (O21).
10. Whether the same-city training-date indicator is computable, and the frozen exposure definitions (O18).
11. Completion status of exposure work, D2, model-plan bindings, supplemental registrations and 7b approval (O14).
12. Eligible held-out counts of windows, days, cities, IDs and dates. They are unknowable before 7b, and they decide how much of O5, O8, O13, O15, O18 and O19 will be displayable.
13. Whether H is computed for every eligible held-out window in every system and seed pair (O7, O13, O17).

**Refinement only.**
1. The referent of "A" in "论文主句先报 A" (O9).
2. The reporting precision convention (O9).
3. The interpolation rule in the original B1 quintiles (O4).
4. The seed-pair mapping and the support behind 0.851 / 0.830 / 0.823 (O7, O17).
5. Whether cached v0 can be negative, and the exact definitions of "replaceable" and "scoreable" (O7, O8, O13).
6. Whether M1 was among the six development variants (O12).
7. Which bins N6's "training quantile bin" denotes (O16).
8. The development speed summaries available for comparison (O8).
9. The windows-per-recording distribution and donor coverage per speed tier (O5, O19).