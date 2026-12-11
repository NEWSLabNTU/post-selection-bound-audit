# Round 29 response

These are recommendations from this packet alone, not evidence of execution, approval, or held-out results. The settled endpoint hierarchy, four-parameter family, development closure, and single label connection remain in force. A recommended addition must be incorporated into the frozen registration before it is run. Throughout, a gain is in millimetres and A minus B means J(B) minus J(A).

## O1 — Omit C-train

**Choice: B.** Omit the proposed double-gated C-train comparison. It is a new calibration specification with unresolved fitting and fallback details, rather than a re-expression of the existing all-speed table. Its distinct scientific question is useful, but does not justify adding this preparation dependency to the present registration. The historical negative development result is not evidence that the proposed double-gated policy would be harmful.

There is no new C-train fit, application subset, point, or band under this choice. C-med remains the primary baseline. In particular, neither the historical all-speed table nor its post-hoc speed-restricted application may be relabelled as the proposed double-gated result.

**Would change the choice:** a separately approved need to measure calibration without development-label fitting, together with a completely specified, prospectively sealed double-gated implementation that can be prepared without reopening development experiments.

**Missing facts:** that scientific priority, a verified double-gated implementation, training identity/support information, its fallback rules, preparation costs, and its held-out support and effect. The effect is not needed to make this choice and must not be used retrospectively to decide inclusion.

## O3 — Day units; explicit paired point

**Choice: unit C, presentation B.** Use hierarchical vehicle-day means for the one-standard-error calculation, and display the paired N6-1se minus N6 point alongside the two arm points. This matches the study's unit weighting and makes the policy difference visible without adding a new uncertainty claim.

For the selected ordinary N6 row, average its C-med-relative inner-held-out gains over all eligible windows in each recording, then recordings in each day. Include evaluated abstentions as zero; exclude a day with no evaluation windows as unavailable, not zero. With m eligible day means d_i, use s squared = sum((d_i minus mean(d)) squared)/(m minus 1), and SE = s/sqrt(m). Both s and SE are in mm; m counts days, not recordings or windows. Require m at least 2, with equality admitted. If m is below 2, or any required gain or SE is uncomputable, stop selection of this arm and report it unavailable; do not replace SE with zero or substitute ordinary N6.

Keep the selected alpha and kappa fixed. Among the inherited 12 threshold indices, admit exactly those with U greater than or equal to U-star minus SE; equality qualifies, with no extra tolerance. Choose the lowest inherited P6 action-rate statistic and then the smallest original grid index. Preserve duplicate threshold indices. This answer does not redefine P6's rate statistic; its precise denominator must be bound before execution because the packet does not reproduce it. If SE is exactly zero, only rows at or above U-star qualify under the exact inequality.

Retain the ordinary finite-score, score strictly greater than threshold action rule: equality at a finite threshold abstains. Positive infinity is the all-abstain threshold, negative infinity admits every finite otherwise legal score, and a nonfinite score never acts. These are inherited gates, not the inclusive one-SE comparison. The new paired point averages paired window gains through the same recording/day hierarchy and reports each system and the arithmetic mean of all three. A missing system makes that mean NA. No band is commissioned for this contrast; label it “point only; band not specified,” rather than a failed band.

**Would change the choice:** a revised estimand explicitly weighting windows or recordings, or a prospectively justified requirement for a separately authorized band. Neither is present.

**Missing facts:** final inner-fold support, the exact inherited P6 action-rate denominator, the verified final arm implementation and sealed parameters. No empirical nuPlan validation of this arm is established.

## O4 — Held-out cutoffs from frozen algorithms

**Choice: P_diff A; system native J B; pair-average native J B.** Compute P_diff cutoffs after approved label-free access and seal them with selections before labels. Compute both types of native-J cutoffs during the sole label connection, exclusively for descriptive stratification. Development P_diff cutoffs are unavailable under the explicit output embargo. No new development J summary is authorized here.

Use equal-window Hyndman–Fan type-7 quantiles at probabilities 0.20, 0.40, 0.60 and 0.80. These dimensionless probabilities have the finite eligible window sample as their empirical denominator. For sorted values x_1 through x_n, set h = 1 + (n minus 1)p and linearly interpolate between adjacent order statistics; at an integer h use that order statistic exactly. Use each system's eligible replaceable windows for its P_diff and J cutoffs, and paired eligible replaceable windows with both finite J values for each pair's (J_a + J_b)/2 cutoffs. P_diff remains in the model's registered output scale; J and pair-average J are in mm.

Assign Q1 to x less than or equal to q1, Q2 to q1 less than x less than or equal to q2, and similarly through Q4; Q5 has x greater than q4. Ties stay together in the lower eligible interval; never split by row ID to force equal counts. Duplicate cutoffs create empty intervening bins. A constant finite sample, including n = 1, puts every row in Q1. With n = 0 all cutoffs and memberships are NA. Exclude nonfinite scores only from the corresponding cutoff calculation and table; report their counts separately, and do not impute or change actions. Label native-J strata as outcome-defined, batch-relative descriptions.

**Would change the choice:** for native J only, a demonstrably pre-existing, same-definition development artifact whose fixed scale is scientifically required. Evidence must include its full hash, timestamp, system/pair identities, population and eligibility, units, weighting, quantile algorithm and tie rules. None of this can override the P_diff embargo without a new ruling.

**Missing facts:** such an existing artifact, realized finite-score counts, cutoff values, ties and missingness. These values are execution outputs, not reasons to redesign the algorithm.

## O5 — Both window and day minima; no merging

**Choice: C for both P_diff by L and actual J by L.** Display a numerical cell point only when its relevant conditional support has at least 30 windows and at least 5 vehicle-days. Both equalities qualify. These are counts of distinct included windows and days, not percentages; there is no ratio denominator. This deliberately adopts B5's existing display precedent for the new tables, not a claim of adequate precision or validated coverage.

Report window, recording and day counts for every cell. If either minimum fails, show counts and “point suppressed: sparse support”; do not fill zero. A structurally empty cell has zero counts and an NA estimate. Missing difficulty or L is separately tabulated as unclassified, not made into a substantive stratum. Even a large cell has NA for a statistic whose mathematical denominator is unavailable. Apply the minima to the actual support of each statistic if it is narrower than the cell's advertised support.

Allow no merges, either within quintiles or across the fixed L bands. The integer L boundaries remain 1–26, 27–52, and at least 53; 26 belongs to the first band, 27 and 52 to the second, and 53 to the third. L = 0 is outside the replaceable-window table; missing or invalid L is an eligibility/integrity issue, not a fourth band. Retain the separately frozen B1 rule of excluding within-cell correlations with fewer than 30 windows; do not silently add the five-day rule to that existing summary.

Report the number of suppressed cells and the distinct window/recording/day counts they cover, separately from unclassified and undefined-statistic counts. Day counts across cells can overlap and must not be summed as if disjoint. Also report B1's own excluded cells and window counts separately.

**Would change the choice:** a pre-unlock scientific requirement to expose every mathematically defined sparse-cell estimate, with explicit acceptance of the resulting instability. Observed cell gains must not determine the display rule.

**Missing facts:** eligible cell sizes, overlap of days across cells, and missingness. No supplied information establishes precision at either minimum.

## O6 — Specify a sealed final fit with restricted outputs

**Choice: A, with internal selection objectives and sealed numerical outputs.** Specify the analogous final procedure; do not claim an unverified existing entry is equivalent. Option C is unavailable as permission to inspect or publish new development performance under the closure.

Use the inherited five folds: within each city sort vehicle-days by SHA256 of the exact string “selector-fold-v1|” plus the canonical vehicle_day identifier, then cycle through fold labels 0–4. All recordings and windows of a day stay together. Five is a fixed fold count, not a minimum-support heuristic; inability to instantiate a required fit makes that fit unavailable rather than permitting a different fold count. Bind the canonical identifier encoding and tie handling to the inherited implementation.

For inner held-out fold f, K contains f, and contains any outer exclusion if an already-required nested operation is involved. Fit calibration, standardization, the residual model and the axis without K. For each residual-training row h, construct its calibration residual using a calibration table excluding K union {fold(h)}. The axis and residual fit share the same outer exclusion set K and the corresponding cross-fitted residual rows. No held-out-fold truth enters a training residual, axis, standardizer or calibration table.

Fit C-med with window-equal signed-error medians separately by time and coordinate among training-side replaceable rows in the inherited P10 bins. Keep the same-training-set P3 fallback: speed below 0.5 m/s, speed at least 0.5 but below 5 m/s, and speed at least 5 m/s. Equality at 0.5 is middle and equality at 5 is upper. No extra fallback for an empty P3 support is supplied by the packet: the exact inherited behavior must be bound before execution, or the affected final fit cannot be released. Do not invent a global median or zero calibration and call it inherited.

Generate the required out-of-fold development scores internally for each arm's existing grid. For this final procedure, specify the pooled out-of-fold development score rows as the training-side source for ordinary gate quantiles; never use confirmation score quantiles for policy gates. Use the inherited window-equal type-7 gate grid, including its two infinite thresholds, its final zero threshold and duplicate indices. Evaluate each candidate's own zero-expanded hierarchical U and apply the inherited arm-specific tie ordering. The inherited U tie tolerance is 0.000001 mm on the absolute difference between comparable candidate U values; equality is a tie. Nonfinite candidate scores/objectives cannot win selection; a missing required objective stops that arm's selection rather than being assigned a favorable value. N6-1se instead uses O3's exact inclusive comparison with no added tolerance.

After selection, fit final C-med on all 40 development days. For full-fit residual training use K empty, so row h's calibration still excludes fold(h); fit the final residual model, axis and standardization on the permitted all-development training population. Retain each arm's own selected parameters. Transfer the selected numerical threshold unchanged to confirmation. If binding the inherited executable reveals that the proposed pooled score construction is not equivalent to the inherited final-threshold contract, resolve and freeze that difference before execution; do not silently change the contract after observing development objectives.

Permitted internal uses are fitting, the prescribed selection comparisons, and constructing the final artifacts. Seal final parameters, calibration/axis/standardization artifacts, numerical thresholds, selected indices, and the candidate-selection audit record. Candidate U values, action rates, selected U, new fitted predictions, residual-quality summaries and accuracy must not be read or reported as new development results. Before unlock, expose only non-outcome implementation identity, configuration, fold membership/support, hashes, completion status and mechanical integrity failures. Do not optimize using even those outputs. Sealed numerical artifacts may be consumed by the approved evaluator, not reviewed for renewed variant selection.

P_diff retains its separate narrow exception: one fit per system, all 40 days, the stipulated 20 inputs and J/100 target, and exactly 3,000 updates. The counts are fixed, not tunable limits; inability to complete that recipe is a failed preparation. Do not read any development P_diff output, including training accuracy, fitted scores, cutoffs or quality statistics. Seal its parameters before unlock.

**Would change the choice:** a fully identified, independently evidenced equivalent final entry would permit B without changing any definitions. New development reporting requires an explicit authorization naming each output; precedent alone is insufficient.

**Missing facts:** full final-entry identity/equivalence, canonical fold encoding, exact gate-source equivalence and P6 rate definition, complete empty-fallback behavior, final fit success and seals. These are release-blocking implementation bindings, not permission for a development validation experiment.

## O7 — Equal-window regressions and ranked speed

**Choice: weight A, speed A, for both regressions.** Use equal windows and average ranks of speed. This preserves the starting rank-regression interpretation and the window-based B1 correlation summary. Hierarchical B2 weights do not implicitly redefine B1.

For each seed pair, use one common complete-case replaceable-window support containing both finite H values, both finite native J values, valid L and finite cached anchor speed v0 from the bound construction. Use ranks averaged over exact ties for both H responses and for both J values, L and v0. Fit each H-rank response by ordinary least squares on the identical design matrix containing an intercept and those four ranked covariates. Each included window has weight 1/n, where n is the pair's complete-case window count. Correlate the two residual vectors by equal-window Pearson correlation on exactly those n rows. No speed categories or physical-speed linear term are added.

Use the mathematical least-squares projection onto the design's column space for rank deficiency; redundant or constant covariates do not justify adding a ridge penalty or dropping rows. Report design rank and n minus rank as residual degrees of freedom. Bind a deterministic numerical rank routine before execution; its implementation tolerance is not supplied here. Constant H ranks, zero residual variance, fewer than 2 complete rows, or a nonfinite calculation yield NA with a reason. Exactly 2 rows meet the row-count condition but do not override the positive-residual-variance requirement. Correlation is dimensionless; its denominator is the product of the two residual Euclidean norms. A zero denominator, including exact zero, is undefined, not a zero correlation.

Exclude missing-speed and other incomplete rows only from this paired descriptive analysis, and report reason counts and window/recording/day support. Do not change policy actions. A construction-defined invalid speed follows the same missing-data treatment; do not invent a new physical speed filter.

**Would change the choice:** an explicit requirement that B1 estimate a day-weighted association would support a fully specified weighted-rank, weighted-regression and weighted-correlation alternative. Changing just the regression weights would not suffice.

**Missing facts:** cached-speed provenance and validity checks, actual complete-case counts, rank deficiencies, and the numerical projection routine's binding.

## O8 — No added speed table

**Choice: B.** Omit the extra three-band descriptive speed table. Speed is already an adjustment variable in B1, while the new primary descriptive stratification is difficulty by L. This avoids an additional table whose scientific role and quantities have not been established.

The inherited speed bins used in calibration or other already-authorized analyses remain unchanged; their existence does not authorize this display.

**Would change the choice:** a prospectively stated speed-specific scientific question requiring a separate profile, with a fixed quantity list and support rule before access.

**Missing facts:** that use case and eligible speed-band support. Neither is necessary to omit the table.

## O9 — Observed signed gains with empirical scope

**Choice: B.** Use observed-gain wording that names development-fitted calibration and eligible held-out recordings. The following are complete sentence templates; fill values only from the sealed analysis:

“Across the eligible held-out nuPlan recordings, with windows averaged within recording, recordings within vehicle-day and days equally, frozen N6 had an observed signed Top-1 ADE gain over the +0.1 to +3.0 second horizon of {g_N6_C} mm relative to development-fitted C-med ({system_or_three_system_mean}; positive denotes lower error, zero no observed change, and negative higher error), with {band_status_and_reference_reading}.”

“On the same eligible held-out recording support and with the same aggregation, frozen S had an observed signed Top-1 ADE gain over the +0.1 to +3.0 second horizon of {g_S_N6} mm relative to N6 ({system_or_three_system_mean}; positive denotes lower error, zero no observed change, and negative higher error), with {band_status_and_reference_reading}.”

When both required bands exist, the final field identifies both nominal 98.75% methods, explicitly states that they are unvalidated for this contrast, and gives the frozen wider-band reading separately against 0 mm and Delta = 3.1852250056378315 mm. These are gain references, not ratio denominators. A finite point exceeds a reference only if strictly greater; equality does not exceed. A reference touching a band endpoint is inside the closed band. Include the independence-dependence disclosure for the day-only exclusion case; cluster-only exclusion does not strengthen the reading. Neither display is called a confidence interval or significance test, and Delta is an operational reference rather than universal practical importance.

With one band missing, replace the field by “only the {method} nominal band available, {limits} mm; the {other} band is unavailable because {reason}, so the paired-band reading is unavailable.” With both missing use “both nominal bands unavailable ({reasons}); point description only.” An unavailable point replaces the numerical gain clause by “had no computable signed Top-1 ADE gain estimate ({reason})”; never print NA as if it were a numerical gain. The claim concerns these eligible recordings, not unseen vehicles, dates, cities or a population effect.

**Would change the choice:** journal space or a reporting template could justify a shorter equivalent sentence, but not broader scope or omission of missing-band qualifications.

**Missing facts:** all held-out point/band values, their availability reasons and final support. The magnitude of development selection bias remains unknown.

## O10 — Report held-out score-quality points

**Choice: A.** Report equal-window pooled Spearman correlation between P_diff and native J separately for each system. This directly identifies how well the difficulty score orders native error; B2's action-discrimination AUC answers a different question.

Freeze the intended eligible replaceable-window support and missing-value algorithm before labels. After selections and references are sealed, calculate the statistic once in the single label connection. On that support use the rows with finite P_diff and native J, give both variables average ranks over exact ties, and compute their equal-window Pearson correlation. Report intended, finite-pair and excluded counts, including recordings and days; no score revision or action reselection follows the result.

The statistic is dimensionless with denominator equal to the product of the two centered-rank norms. Require at least 2 finite pairs and both norms strictly greater than zero. Equality at zero makes the statistic NA; a constant variable, nonfinite calculation, or fewer pairs also gives NA with its reason. Report the arithmetic mean of the three system correlations as a separately labelled “mean of system correlations,” not a correlation formed by pooling systems or averaging day correlations. Its denominator is exactly 3 systems; any required NA makes the mean NA. Do not attach a band.

**Would change the choice:** a pre-unlock reporting constraint that rules out this additional score-quality output. A disappointing score-quality result is not grounds to omit it.

**Missing facts:** realized finite-pair coverage, constancy, correlations and label-independent support binding. Development quality remains intentionally unread.

## O11 — Native-relative totals, points only

**Choice: A.** Show C-med minus S0, N6 minus S0 and S minus S0 together as descriptive points, per system and as the required arithmetic three-system mean. This makes calibration's contribution visible without restoring the superseded native-relative primary endpoint.

Use identical eligible scoreable-window support for all three totals within a system, the fixed window/recording/day aggregation, and mm units. A policy abstention leaves its C-med correction in place; it does not make the entire native-relative gain zero. The calibration-relative increment is zero in that case. Preserve the additive identities on common support. If an arm's required values are unavailable, report its total NA and propagate that NA to the three-system mean rather than dropping it. These totals receive no new bands, thresholds or directional band-based sentences.

**Would change the choice:** a clear restriction to an incremental-only report that makes the baseline context redundant elsewhere.

**Missing facts:** native and calibrated errors, complete common support, and final arm availability.

## O12 — Both contrasts remain point-only descriptions

**Choice: A for N6 minus M1; A for M2 minus C-med.** Report paired hierarchical points in mm, per system and as the three-system mean. Commission no band and no band-based positive/negative/unresolved interpretation for either contrast. This is consistent with the descriptive-arm status and avoids importing WOMD's separate ruling.

A positive finite N6-minus-M1 point means lower observed error under N6 on this support; a negative point means lower observed error under M1, and exact zero means equal observed aggregate error. M2-minus-C-med has the same signed convention for the complete donor policy. An unavailable point is NA. None of these point signs is evidence of a population direction or an isolated mechanism. M1 holds action windows and step magnitudes fixed; M2 can change its acted-on set, so its gain cannot isolate donor direction alone.

Band method, level and governing band are “not specified by this recommendation,” not “failed to compute.” Endpoint-touching and crossing rules consequently do not generate a reading here. If a band is later explicitly authorized before access, its method, level and missingness rules must be frozen then; development's level and WOMD's level are not implicit authority.

**Would change the choice:** an independently justified, prospectively approved need to characterize variability for these descriptive contrasts under stated dependence assumptions.

**Missing facts:** verified M1/M2 final implementation, donor coverage, realized points and any separate authorization for new bands. No such authorization is inferred.

## O13 — Cell schema: action and gain points plus native context

**Choice: A plus B; omit C and D.** Use the following schema in both P_diff-by-L and native-J-by-L tables. Native headroom is context, not a denominator for direct-correction realization. Keep the five reference contrasts in their separately authorized full-set display.

For every system and cell report: the difficulty cutoff values and L interval; window/recording/day counts; nonfinite/unclassified and sparse-display status; mean native J in mm; mean native H in mm; N6 and S raw acted-window fractions; N6 and S hierarchical mean action indicators; and hierarchical gains N6 minus C-med, S minus N6 and S minus C-med in mm. Report points only under O5. A system's three increments use the same cell support and retain their additive identity.

Restrict to the cell's eligible replaceable windows first. The raw action fraction is number of policy actions divided by that cell's eligible windows; its unit is a fraction of windows. The hierarchical action fraction averages a zero-or-one action indicator within recording, recordings within day, then days equally. Each inner denominator is the number of retained units at that level. Both lie on the closed interval from 0 to 1 when defined; exact zero is a legitimate no-action rate. Empty support yields NA, not zero. Gain increments include structural abstentions as zero on this conditional population. Mean H is the best legal single-swap gain relative to S0, including abstention, over the existing 14L legal action domain. It is not best direct correction over C-med. A negative H is an integrity failure, not a negative realization denominator to repair.

No realization ratio or policy-specific headroom is introduced, so there is no positive, negative or zero headroom denominator to regularize. If a ratio is proposed later, it requires a separately frozen action domain, common support and numerator/denominator definition; this answer does not authorize it. Zero raw count denominators and unavailable hierarchy levels are NA, with counts of undefined cells; never fill a ratio with zero. Missing L or nonfinite difficulty is reported outside the defined table, as in O4/O5.

Report all three systems. Where all three corresponding statistics are displayable and defined, show their arithmetic mean with denominator exactly 3; any required NA makes it NA, and any suppressed constituent suppresses the displayed mean. Per-system quintiles can select different windows, so label the mean as an average of system-specific conditional summaries, not as a paired estimate on one shared cell population. No average of interval endpoints is involved.

**Would change the choice:** an explicit scientific need for a realization metric with a legal, policy-specific C-med action domain, or for localized reference contrasts. Native H alone is not that definition.

**Missing facts:** realized cell supports, action counts, gain/headroom values, and any policy-specific headroom definition. The latter is unnecessary for the chosen schema.

## O14 — Separate frozen registration, bound into 7b

**Choice: B.** Freeze the second-round registration separately and have 7b identify its exact version, full SHA-256 and timestamp. This distinguishes scientific specification from the approval record while requiring exact bindings; a filename or draft number does not unlock data.

Before requesting or relying on approval, the 7b materials must bind: the resolved second-round choices and their authorized scope; final model plans and fitting/output restrictions; D2's required execution and adjudication; pre-unlock supplemental registrations; completed required development-exposure work and definitions for later held-out exposure/common-observation sensitivity; the optional-layer-3 inclusion decision; the permitted confirmation manifest and H5 construction; ledger coverage, retention and budget; code/configuration/model hashes; and the policy, reference, matching, stratification and analysis specifications. Missing required evidence prevents release. A later substantive edit requires a new version/hash and renewed approval of the changed binding before access.

Freeze policies and analysis before any confirmation input, including listing. Only after explicit 7b approval may the bound input construction and label-free scoring proceed. Seal the complete actions, donor/reference identities, P_diff cutoffs and matching decisions before the sole label connection. Within that connection calculate only frozen outputs, including the predeclared native-J descriptive cutoffs. Do not reinterpret a label-free input read as pre-approval permissible access.

**Would change the choice:** an established review system that reliably binds and signs one consolidated package would make A equally workable, without weakening any gate.

**Missing facts:** actual registration/version hashes, D2 and exposure completion, final model plans and seals, retention/budget approval, construction binding, and 7b approval. These are required release evidence, not established facts.

## O15 — Preserve the available individual band

**Choice: A.** If exactly one required band is available, show the finite point, that band's method/level/limits and the other band's specific unavailability reason. State “paired-band reading unavailable.” Apply this symmetrically to day-only and cluster-only availability. If both are unavailable, show the point and both reasons. If the point itself is not finite, report NA and the cause, without a directional claim.

For a finite point, strict comparison with 0 mm or Delta = 3.1852250056378315 mm remains permitted as an observed point comparison: equality does not exceed the reference. For an individual finite closed band [l,u], a reference r is inside when l is at most r and r is at most u, including either endpoint. Otherwise it is outside that individual band only. Do not assign one of the frozen four paired cases or call the available band the wider band. Nonfinite or invalid limits make that band unavailable.

The day band is unavailable if any required city stratum has at most 1 effective day, including equality at 1, or if its registered resampling is degenerate; do not merge strata or fill zero. Preserve the cluster formula and corrections. Its G/(G minus 1) component correction requires the relevant effective group count greater than 1, and its df = min(effective IDs, effective dates) minus 1 must be positive; failure to compute the registered components/quantile yields NA. If combined V is at most 0 mm squared, equality included, use the largest component and flag the fallback. A finite valid fallback with positive df is not automatically a missing band; an exactly zero fallback variance does not itself make the cluster band missing. Do not transfer the day method's degeneracy rule to replace the specified cluster behavior.

When both bands exist, retain the frozen four-case/wider-band rule. Any anomalous configuration not covered by that rule must be reported explicitly without inventing a favorable category.

**Would change the choice:** a pre-existing mandatory report format forbidding partial-band display; it would not justify treating one band as a complete paired reading.

**Missing facts:** effective group/city counts, variance components, resampling degeneracy, final band availability and implementation of any anomalous paired-band classification.

## O16 — Conditional zero-projection denominator

**Choice: B.** Empty-bin frequency uses all eligible replaceable windows; exact-zero projection frequency uses only nonempty-bin windows with a computable finite projection. These answer different questions and must not be added as percentages.

Let N be all eligible replaceable windows, E those with no fitted N6 axis because the required training bin is empty, F those with a nonempty bin and a finite projection, Z the subset of F with projection exactly zero, and Q the nonempty-bin windows whose projection or prerequisites are nonfinite/uncomputable. Report N, E, F, Z and Q, and reconcile E + F + Q = N. A nonexistent axis belongs to E, never Z. Positive and negative floating-point zero both count as exact zero; no epsilon neighborhood is introduced. A finite nonzero projection belongs to F but not Z regardless of its magnitude.

Report E/N as the raw empty-bin fraction and Z/F as the raw conditional zero-projection fraction. Also show Q/(N minus E) as the raw nonfinite-projection fraction among nonempty-bin windows. Fractions are dimensionless, with counts in windows; an optional percentage is exactly 100 times the stated fraction. A positive denominator and zero numerator gives a true zero; a zero denominator gives NA. Show hierarchical counterparts separately by restricting to each stated denominator population and averaging the event indicator through recordings and days, with support counts. These are not interchangeable with raw fractions.

Empty bins and exact zero enforce the inherited abstention. Q is a failed computation, not a measured zero: require investigation and report the affected action/analysis availability according to the frozen integrity contract, rather than silently crediting an ordinary structural abstention. Present these counts beside the sealed selection-disagreement summaries; reference omissions use omitted policy-action windows divided by policy-action windows, with a zero action denominator reported NA.

**Would change the choice:** a primary interest in unconditional lost action shares could justify additionally displaying Z/N, but would not erase the conditional denominator or unmeasurable category.

**Missing facts:** realized bin/projection coverage, nonfinite causes, the exact final N6 effective-bin construction, and any bound failure behavior for nonfinite predictions.

## O17 — Same-support held-out unadjusted reference

**Choice: A.** Use unadjusted held-out Spearman correlations on exactly the complete-case pair support used by O7. This isolates the effect of adjustment within the observed sample; historical development values change both adjustment and population and are unnecessary in this reference column.

Use equal-window average ranks of the two H values, with Pearson correlation of those ranks. Display the pair's window/recording/day counts beside both unadjusted and adjusted values. Fewer than 2 paired observations, zero rank variance in either H, or nonfinite computation yields NA; exactly 2 observations meets the count requirement only. The dimensionless correlation denominator is the product of centered-rank norms; equality at zero is undefined. Adjusted NA does not erase a defined unadjusted value, but an adjustment difference requiring both is NA. Preserve B1's separate window-count-weighted within-cell summary and its existing exclusions.

**Would change the choice:** a stated need for an additional development comparison with properly matched provenance would favor C, with distinct dataset/support labels, not replacing this held-out reference.

**Missing facts:** paired held-out support and correlation availability; the historical values do not supply these.

## O18 — Two increments, point-only exposure displays

**Choice: D, specifically N6 minus C-med and S minus N6.** In each of the four binary exposure comparisons show these increments alongside mean native H and J. This preserves the distinction between the leading correction gain and the additional selection gain; a third increment would be their sum on common support. These displays do not change the full-set endpoint hierarchy.

For each indicator classify eligible windows using the frozen identity/date crosswalk, with the training-date comparison requiring same-city overlap. Restrict to seen or unseen first, then average remaining windows within recording, recordings within day, and days equally. Retain zero policy increments for evaluated abstentions. Report counts of windows, recordings, days, IDs and dates on each side, plus unknown classifications. Do not turn an unknown label into unseen, and do not substitute the any-city training-date count for the same-city indicator.

Display each system's conditional points and the arithmetic three-system mean when all required constituents are displayable. For each quantity the difference is mean(unseen) minus mean(seen), in mm. Positive gain differences mean a larger observed gain on unseen; positive J differences mean larger native error there. Differences concern observationally different groups and city/route mixtures, not the causal effect of exposure.

Apply the O5 display minima to each side: at least 30 windows and at least 5 days, both equalities allowed. If either side is sparse, show both sides' support/status and suppress any difference requiring that side. Empty support gives NA; unknown classifications are counted separately. No merges and no new exposure-stratum or difference bands are added. Where one side is displayable and the other is not, retain the displayable point without a numerical difference. Full eligible results precede these displays; the separately required common-observation census and paired exclusion sensitivity must be defined and bound in 7b before their authorized later execution.

**Would change the choice:** an explicit scientific need to emphasize the combined increment could justify adding S minus C-med before unlock, without creating additional independent support or a new band.

**Missing facts:** eligible/joint exposure support, same-city training-date overlap, identity and matched-observation definitions, completed development exposure work and any separately approved sensitivity-band scope.

## O19 — Other held-out days as M2 donors

**Choice: A.** Use a label-free held-out donor library scored by the sealed final model. This avoids constructing a new development prediction library under the output closure and preserves a donor comparison within the evaluated batch. It requires complete batch inputs only after 7b and conditions the description on that batch and donor reuse.

Within each system use eligible replaceable donor windows in the recipient's inherited P3 speed tier and a different vehicle-day. P3 boundaries are below 0.5, at least 0.5 but below 5, and at least 5 m/s; equality goes to the middle and upper tier respectively. Use the same final residual predictor and selected N6 alpha as the recipient, with the recipient's axis and step magnitude. Donor candidates need finite computable predictions; action eligibility is not chosen using donor outcomes or whether the donor itself acted.

To complete the rank-nearest specification prospectively, rank the key 1 + absolute v0 with average ranks over all eligible windows in that system/tier's batch, before excluding the recipient day from candidates; choose the candidate minimizing absolute rank distance to the recipient. The ranking key uses the registered speed-number convention; it orders speeds and is not a physical displacement. Exact distance ties go to window-ID byte order. Rank distance is dimensionless, has no denominator and no maximum-distance cutoff. Preserve recipient-day exclusion even if its speed is the closest. This precise common-rank convention must be sealed before batch scoring, not selected for favorable coverage.

Allow unlimited reuse of a donor and report distinct donors and reuse counts. If the legal candidate set is empty, abstain: the M2 increment over C-med is exactly zero on that evaluated recipient and remains in unconditional denominators. Missing/nonfinite recipient prerequisites are not an empty donor set and must be reported as computation failures. Reapply the recipient's original N6 gate using the donor prediction; equality at the finite gate threshold abstains. Seal every recipient-to-donor identity, prediction artifact, action and empty-pool status before labels. Do not reassign donors after any gain is seen.

**Would change the choice:** a deployment requirement that recipients be processed before any other held-out day is available, with explicit authorization and a fully specified exclusion convention for a presealed development library.

**Missing facts:** donor coverage and reuse, final predictor identity, canonical day/window keys, speed-key implementation equivalence and actual finite-prediction support.

## O20 — Allocation differences as points only

**Choice: A for both N6 and S.** Report each within-recording reference gain minus its system-wide reference gain as a paired hierarchical point in mm, per system and as the arithmetic three-system mean. Compute the difference from matched window-level contributions on common support, not by subtracting rounded summaries. This describes allocation between days because each confirmation recording is one day.

A positive finite point means the within-day reference has larger observed gain; a negative point means smaller gain; exact zero means no aggregate difference. A missing required component makes the difference NA. Neither the five reference-contrast band authorization nor arithmetic subtraction of their endpoints supplies a band here. State “point only; no allocation-difference band specified.” There is no new band method, level, endpoint crossing rule or uncertainty-based reading. This is consistent with the point-only additional descriptive contrasts in O3/O12, and preserves the system-wide headline comparison.

**Would change the choice:** a prospectively approved reason to examine dependence-sensitive variability specifically for between-day allocation. If approved, both existing nominal methods would be more coherent than opportunistically choosing the available or favorable one.

**Missing facts:** actual sealed matching and coverage, paired reference gains, and any separate authorization for this new band scope.

## O21 — Complete one-machine reconstruction

**Choice: A.** Specify a complete rebuild of the permitted selected held-out recordings on one machine, followed by the bound common eligibility rules. This preserves scene-level context under the documented center-dependent map sorting. It does not establish a held-out count or authorize input access now.

Before unlock, bind the already selected confirmation manifest, without inspecting or listing its inputs. The packet's 243 selected recordings/days are pre-eligibility counts, not an eligibility threshold; the other 631 recordings are not an enlargement pool. Bind the full writer hash and configuration, not merely the supplied hash prefix, plus dependencies, build-machine/CPU sorting behavior, native fallback and construction provenance. The missing full eligibility contract must be reproduced from this exact construction and approved before execution, not supplied ad hoc during the build.

After 7b, build full permitted scene context on that one machine, preserving the scene's prediction-center population, other objects and map processing. Exempt only the ego identified by sdc_id from the native movement-distance exclusion of distance below 2 m. The native non-ego exclusion remains strict below 2 m; exactly 2 m is not excluded by that condition. This distance is not the 0.5 m/s speed condition. Preserve every other inherited validity/filter rule and the writer's native fallback. Do not stitch outputs across machines or build only ego keys while omitting centers that affect sorting.

Reconcile stable recording/day, anchor-time, ego and window identities against the permitted construction; check unique keys, valid center identity, full context, object slots/candidate ordering, required fields and frame validity, and the exact eligibility/exclusion reason for every candidate. Verify the action domain for replaceable windows against the bound slot/candidate contract rather than assuming every scoreable window has legal swaps. Report input and built recording/day/window counts, eligible scoreable and replaceable counts, each exclusion reason, zero-evaluation days and missing/extra/duplicate-key counts. Overlapping exclusion reasons must be labelled as such, with a distinct excluded-window total.

Any unexplained missing, extra, duplicate, incorrectly bound or context-altered key stops release of the affected construction and all dependent paired analyses until resolved under the frozen contract. Do not silently drop windows, alter the population, or fill missing windows with zeros. A day with no eligible evaluation windows is NA. Construction and action identity must be settled before the single label connection; a later integrity failure is reported, not used to authorize another outcome-informed read or rebuild.

**Would change the choice:** proven key-targeted construction equivalence preserving all scene centers/context and native fallback, plus a material resource need, would justify B if frozen before access. No such evidence is supplied.

**Missing facts:** full writer/configuration/dependency identity, exact eligibility and validity contract, approved input manifest/budget, machine binding, construction reconciliation, eligible counts and 7b approval.

## Missing facts

**Answer-critical boundaries and release dependencies.** The packet supports the choices above without held-out outcomes, but does not establish authority to execute every recommended addition. Missing are the resolved and approved registration/7b bindings; D2 adjudication and required development-exposure completion; final model-plan authorization; full final-fitting implementation and equivalence, including ordinary gate-score sourcing, P6 action-rate denominators, fold-key encoding and exhausted calibration fallback behavior; and the full construction writer/hash/configuration, eligibility contract, approved manifest, retention and resource plan. The exact exposure identity/same-city-date and common-observation sensitivity definitions also require binding. These omissions block a claim of readiness, not the independent recommendations. No same-definition pre-existing native-J cutoff artifact is evidenced, so it was not selected. No authorization to inspect P_diff development outputs or reopen development experiments is inferred.

**Implementation checks and facts that could refine the choices.** Missing are all eligible held-out window/recording/day counts; system and paired common support; speed/difficulty/L distributions and missingness; cutoff ties; rank/variance degeneracy and the numerical projection binding; final fitted parameters and seals; donor identity/coverage/reuse and exact ranking implementation equivalence; action, omitted-reference, empty-bin and projection counts; realized native/calibrated errors, headroom and gains; effective city/ID/date counts, variance components and band availability; joint exposure and verified same-city training-date supports; and the size of development-selection bias. The double-gated training calibration's support, fallback implementation, cost and effect are unknown and were not inferred from its all-speed predecessor. These values must not become a basis for retrospective inclusion, tuning, threshold changes, merging or additional label reads.
