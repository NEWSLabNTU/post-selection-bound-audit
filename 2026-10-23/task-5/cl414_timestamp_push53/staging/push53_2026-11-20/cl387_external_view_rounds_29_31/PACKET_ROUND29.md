# Consultation round 29: nuPlan held-out registration, second round

Please answer O1 and O3–O21: 20 questions. O2 is resolved and is not a question. This packet supplies the information needed to answer without local files or another packet. No option is endorsed. An option described in a source is not necessarily authorized under the current rules. Consequences below are design implications, not observed outcomes. Source keys and line numbers identify the audit trail in SOURCES_R29_R31_v2.md; necessary definitions and governing excerpts are reproduced here. Original-language quotations are verbatim; adjacent English explanations are translations or summaries. All ruling times are UTC+08:00.

## Background and settled boundaries

The study measures how changing a predictor's selected input objects changes its ego trajectory error, how much hindsight improvement is available, and how much a policy using available information can realize. J is Top-1 ADE over +0.1 to +3.0 seconds, in millimetres. S0 is the native prediction. H is the largest legal single-swap gain including abstention at zero; with L outside candidates and 14 occupied non-ego slots there are 14L legal swaps. A policy contrast A − B denotes gain J(B) − J(A): positive means lower error under A. Native swap headroom does not bound a direct trajectory correction. [ST:8,94,269–274; HD:19; P25:9–11]

nuPlan is the main AutoBot study; WOMD is a separately trained cross-dataset replication with scenario-equal aggregation, not a controlled estimate of a dataset effect. nuPlan averages windows within recording, recordings within vehicle-day, then eligible days equally, and reports the three systems separately and their arithmetic mean, without ensembling or selecting a seed. An evaluated window with no action contributes zero action gain; a day with no evaluation windows is NA, not zero. Development has 2,915 ego windows, 146 recordings and 40 vehicle-days. Confirmation has 243 recordings and 243 vehicle-days before eligibility filtering: exactly one recording per day. Another 631 confirmation-side recordings were not selected. Eligible held-out counts are unknown. [WREG:9–13; ST:71,77–83,111,234–238,263; SPL:29,33,39–40]

The frozen four-parameter family remains θ1 = U_Pdel, θ2 = Del_sel − Del_rand, θ3 = F_excess_Gdirect and θ4 = F_Gdirect; all are day-equal gains in mm. Formal population inference remains closed. Report realized gains on eligible held-out recordings, not performance on unseen physical vehicles, dates or cities. The operational reference is Δ = 3.1852250056378315 mm, obtained from 1% of the three systems' development native-error mean before policy gains were viewed. It is not a universal practical-effect threshold. [ST:70–74,198–213,234–248,409; PA4:44]

The following are settled, not being reopened:

- **18 November 21:52; reaffirmed 19 November 15:46:** N6 − C-med is primary; S − N6 is key secondary; S − C-med is descriptive. H_cv, G_direct and P_del remain descriptive references, and the original four parameters remain intact. The three new contrasts receive both nominal 98.75% bands, labelled nominal and unvalidated for these contrasts. T1, T2 and their offset library are excluded. [R2152:15–19; R1546:24–28]
- **Frozen 13 November 11:18, extended 19 November 15:46:** the two bands are city-stratified studentized day resampling and vehicle-ID/date two-way clustering. For 0 and Δ separately, report whether the reference is (1) outside both on the same side, (2) outside only the day band, (3) inside both, or (4) outside only the cluster band. Wording follows the wider band; case 2 discloses dependence on the independence assumption; case 4 does not strengthen the conclusion. Neither is a confidence interval or a significance test. The cluster variance is V_ID + V_date − V_day with each component's G/(G−1) correction, t quantile 0.99375 and df = min(effective IDs, effective dates)−1. If combined V ≤ 0, use the largest component and flag it. This fallback is not itself a missing band. [ST:1,216–225; R1546:25]
- **18 November 21:52:** “选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。” Selection and one-forward correction experiments on development are closed. The already frozen noise-control execution is separately excepted. **19 November 21:15 and 21:39:** P_diff has a narrow exception: one fit per system on all 40 development days, 20 inputs, target native J/100, 3,000 updates, no inner search, no development outputs read, including its own accuracy. Seal the fitted parameters before unlock. [R2152:15; R2115:40; R2139:27–30]
- **19 November 21:15, 21:26, 21:39 and 21:43:** P_diff, W-N6, W-S, A-S and B1–B3 are “看过 dev 收益之后设计的次要描述” — secondary descriptions designed after viewing development gains. The primary stratum is P_diff quintile × L band (1–26, 27–52, ≥53); actual-native-error strata are descriptive. Five reference contrasts have both nominal 98.75% bands; stratum cells have points only. [R2115:17–21,34–40; R2126:26–40; R2139:19–37; R2143:16–18]
- **19 November 22:46:** “录制内（留出集上即车日内）匹配” is the corrected unit. Within-recording matching is within-day matching here. System-wide matching remains the headline reference; the allocation difference concerns allocation between days. [R2246:16–21; E03:23–31]
- **17 November 00:31 and 09:40; 19 November 15:46:** the defined development exposure work precedes confirmation unlock; selector-exposure layer 3 is optional. The census and placebo calibration may proceed first; retraining waits for completion of WOMD seed three. Approval of 7b remains necessary. Policies and analysis must be frozen before any confirmation input; actions and reference choices must be sealed before the single label connection. [R0031:10; R0940:4,9–10; R1546:28,48; POL:209; ST:440]

C-med is a development-fitted, speed-stratified median trajectory correction. N6 adds a signed, scaled residual principal-axis step, gated by the absolute projection of a ridge-predicted residual onto that axis. Empty training bins or zero projection force abstention. S means the original S(F0), which scores legal swap offsets using a predicted-residual prior, applies its selected offset over C-med when its gate opens, and retains its original λ grid ending at 2.0. M1 keeps N6's action windows and step magnitudes but uses the full predicted-residual direction. M2 substitutes a donor window's predicted residual, keeps the recipient's axis and magnitude, and reapplies the gate. [C259PY:212–233,368–405; C259:15–18,52–57,77; HD:29–33; D290:59–60; SUP290:19; F290:36]

For reference matching, W-N6 and W-S select the highest P_diff scores among windows where the corresponding ungated action exists, matching either the system's total action count or each recording's count. Ties use window-ID byte order. A-S averages all legal swap actions exactly on S's own action windows. Report both the raw acted-window fraction and the day-equal mean of the action indicator, plus the fraction of policy-action windows omitted by each reference. None of these choices uses held-out labels. [R2126:26–55; R2139:33–37; R2143:16]

**Fixed calibration and residual contract.** C-med fits signed native-error medians separately by time and coordinate, with equal weights among training-side replaceable windows in P10 ego-speed deciles, and applies the correction to all scoreable windows. An empty P10 bin falls back to the same training set's P3 bin: v0<0.5, 0.5≤v0<5, and v0≥5 m/s. For a residual training row h under exclusion set K, the calibration table excludes K∪{fold(h)}. Standardization uses training data only; N6's axis and residual fit use the same exclusion set. These are inherited definitions, not proof of a final executable. [HD:29–35; C259:13–18,52–57; C259PY:218–233; POL:92–94,157; ST:321]

**Inherited tuning and transfer.** Each N6/S arm selects its own parameters from its own zero-expanded inner-held-out U. Both use α∈{0.1,10,10³,10⁵,10⁷}; N6 uses κ∈{0.05,0.1,0.2,0.3,0.5,0.75,1.0}, and S uses λ∈{0.1,0.2,0.3,0.5,0.7,1.0,1.5,2.0}. Within the inherited 10⁻⁶ mm U tie tolerance, N6 chooses smaller κ, then larger α, then P6's lower action rate/smaller grid index; S chooses smaller λ, then larger α, then the same P6 rate/index order. The ordinary threshold grid is reproduced in O3. Numerical thresholds transfer unchanged to evaluation, with no evaluation-fold quantile recomputation. N6-1se's inclusive inequality and no-added-tolerance rule remain separate. [C259:13–17,56; C253:75–78; POL:154–164; HD:65]

**Difficulty and B2.** P_diff fits one row per replaceable development window, using 18 context features plus N/100 and L/100 with hierarchical window weights; N is the window's object count and L its outside-candidate count. It predicts native difficulty J. B2 separately reports, for N6 and S in each system, weighted ROC AUC with the action indicator as the binary label and native J or P_diff as the score. Ties receive half credit; weights follow the recording/day hierarchy. B2 measures discrimination between acted-on and abstained windows, whereas O10's correlation measures prediction of native difficulty. The prohibition on all P_diff development outputs remains. [HD:73–75,95; R2139:20–30]

**Five reference contrasts and action baseline.** The five are N6−W-N6(system-wide), N6−W-N6(within-recording), S−W-S(system-wide), S−W-S(within-recording), and S−A-S. A-S is the exact mean of all legal actions' gains on the same C-med baseline on S's action windows, with zero increment elsewhere; it is not the gain of an averaged correction vector. Removing S's threshold for W-S preserves the finite-best-score check. These definitions do not select O13's cell contents or authorize a band for O20's allocation difference. [HD:77,85–87; R2139:33–37; C259PY:387–388]

**Conditional support and system means.** Restrict windows first, average remaining windows within each recording, remaining recordings within each day, then remaining days; report all three support counts. Empty conditional support is NA. Applicable unconditional policy increments retain zero expansion. A required system value of NA makes the three-system mean NA; do not drop that system. For an authorized band on a system mean, pair and average daily contributions before resampling, rather than averaging endpoints. New ratio summaries and new band scopes remain the questions below. [POL:175–177; PA4:42; HD:53]

**Development-only selection history and concentration; not a prediction of held-out results.** N6 had the largest development point gain among six one-forward correction variants; the retained S(F0) had the largest point gain among three compared feature versions. The endpoint hierarchy followed these development results; the net selection bias is unknown. N6−C-med was positive on 33 of 40 development days. Zeroing the largest 67 weighted window contributions among 2,206 nonzero windows while keeping the aggregation denominators fixed reduced the mean from +5.118 to +0.264 mm. These historical facts neither validate a band nor change the settled hierarchy, and do not establish held-out concentration. [HD:129–131; P27:21; D290:83]

## Questions

### O1 — Include training-fitted calibration?

**(a) Decision.** Whether to add C-train − S0 as a descriptive held-out quantity, fitting only training records with v0 ≥ 0.5 m/s and applying only to evaluation windows with v0 ≥ 0.5 m/s.

**(b) Governing text.** “H_cv、G_direct、P_del 只作描述；冻结的四参数族不动；只读一次。” The original roles and single read remain fixed. [R1546:27]

**(c) Verified facts.** CL254 fitted its training tables over the training-record population without this fitting-speed restriction; its report records 4,585 training records below 0.5 m/s and says training recording identities were unavailable. Removing low-speed application cells after the fact does not establish the proposed double-gated effect. WOMD's W3 does not authorize a nuPlan arm. [C254S:65–79; C254R:11–12,1368; O:7–14]

The particular all-speed T10 table used each system's own signed native prediction-error trajectories from 51,814 eligible training ego records. Ego identity followed the verified center-object rule; scored future frames 21–50 and history frames 19–20 had to be valid. Speed-decile cuts came from those training records' v0; each bin's correction was the window-equal median at each time and coordinate, subtracted from the native prediction. Applied to all 2,915 development windows, its three-system gain E_T=U(G_T10) was −18.34 mm, with a nominal 98.75% day band [−26.03,−10.66]. This is the historical all-speed result; the proposed double-gated support and effect remain unknown, and its fallback/application rules remain to be specified. [C254S:19–21,65–69; C254R:17–23; HD:29]

**(d) Options.** A: include the double-gated table, freeze its fitting/application/fallback rules and report its native-relative gain; this measures calibration without development-label fitting and adds a preparation/reporting obligation. B: omit it; this preserves the established report but supplies no such held-out comparison. C-med remains the primary baseline under either option.

**(e) Links.** O6 final fitting, O11 native-relative totals, O21 eligibility.

**(f) Answer requested.** Choose A or B and explain why, what evidence would change the choice and what is missing. If A, specify equality at 0.5, empty-bin and no-eligible-record handling, and the exact report scope.

### O3 — N6-1se unit and paired presentation

**(a) Decision.** Choose the units entering SE = s/√m and, separately, the presentation of N6-1se − N6.

**(b) Governing text.** “在同一 (α*, κ*) 的 12 个门槛里，取内层留出收益 U ≥ U* − SE 的那些当中出手率最低的一个（含全不出手）”; “出手率相同取网格号小的”. Hold α*, κ* fixed; use the selected N6 row's SE, include structural zeros and retain the exact inequality and tie rule. “写定后不在 nuPlan 开发集上验证”. [R2250:18,30; R2152:18]

**(c) Verified facts.** The WOMD definition uses scenario units. The shared core includes a synthetic nuPlan day aggregation and stops for fewer than two units. CL298's real nuPlan nine-arm comparison excluded N6-1se; it supplies no empirical nuPlan validation for this arm. [C298PY:73–95,388–398; C298S:134–135; C298R:268]

Use the selected N6 row's C-med-relative, zero-expanded inner-held-out gains; after the chosen unit aggregation, s is the sample standard deviation with denominator m−1. Only the SE unit is open within this definition. The fixed 12-row ordinary gate grid is, in order: +∞; target action rates 0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00, using window-equal Hyndman–Fan type-7 quantiles at 1−rate, with 1.00 mapped to −∞; then zero. Preserve duplicate indices. Ordinary actions require a finite score strictly >τ; equality at a finite threshold abstains. This strict action rule differs from the inclusive U≥U*−SE candidate rule. [HD:65–67; C298PY:388–398; POL:145–154; C259PY:387]

**(d) Options.** Unit A: windows, retaining window variation and recording-length influence. Unit B: recording means, retaining between-recording variation. Unit C: hierarchical day means, retaining between-day variation. The choices change m, SE and eligibility of thresholds. Development recordings and days differ even though held-out recordings and days coincide. Presentation A: the two arms' points only; B: an explicit paired-difference point; C: paired point plus a separately specified nominal band. These successively expose arm levels, the contrast, and its conditional variability, with increasing reporting scope.

**(e) Links.** O6 fitting and O12/O15 band conventions.

**(f) Answer requested.** Select one unit and one presentation; state the aggregation, treatment of m < 2, equality at U*−SE and any missing band. Give the band method/level if chosen, reasons, change-of-choice evidence and missing facts.

### O4 — Sources and timing of quintile cutoffs

**(a) Decision.** Specify cutoffs separately for system P_diff, system native J, and the pair-average native J used in B1.

**(b) Governing text.** “不读 P_diff 在 dev 上的任何结果，包括它自己的 dev 精度”; “主分层仍是 P_diff 五分位 × L 档。” [R2139:19,29]

**(c) Verified facts.** B1's original cells use (J_a + J_b)/2 quintiles; the per-system action/difficulty analysis uses system J. Actual J requires labels and cannot be a label-free selection variable. [A05:46–51]

**(d) Options.** P_diff A: compute batch-relative held-out cutoffs from label-free scores after 7b, using an algorithm frozen beforehand; this adapts the bins to the batch. P_diff B: development-score cutoffs provide a common scale but require prohibited development-output reading, so are unavailable under the settled exception. Include this source-listed option in your assessment without assuming permission. Actual J A: bind already existing, same-definition development cutoffs, if evidenced; this keeps a fixed scale but may produce uneven held-out cells. Actual J B: freeze an algorithm and calculate descriptive held-out cutoffs in the sole label connection; this gives within-batch, outcome-defined strata. New development J summaries are not automatically authorized by either option.

**(e) Links.** O5 sparsity, O7 B1, O13 contents and O10 score quality.

**(f) Answer requested.** Choose each source and timing; give the quantile/interpolation, tie, boundary, constant-score and missing-value rules. Identify what evidence is needed for existing cutoffs and what would change your choice.

### O5 — Sparse cells in the new strata

**(a) Decision.** Set support and display rules for P_diff × L and actual J × L separately.

**(b) Governing text.** “分层格子只报点值。” [R2139:37] The frozen B5 precedent is “层内窗口少于 30 个或 vehicle-day 少于 5 个时只报窗口数与天数。” [ST:323]

**(c) Verified facts.** B1 already excludes cells below 30 windows from its within-cell correlation summary and reports excluded counts. That existing rule and B5's two-unit display rule are separate from deciding the new cells' rule. [A05:48; PA2:23; O:44–52]

**(d) Options.** A: show each defined point with its support, preserving coverage while exposing small-cell variation. B: select minimum support, then show counts only or merge predefined adjacent cells; this suppresses points or changes resolution. Thirty windows is one candidate, not an adopted threshold for these new cells. C: adopt the B5 conjunction, at least 30 windows and at least five days; this requires both window volume and day coverage. Merging that replaces the settled L dimensions needs a distinct scope decision.

**(e) Links.** O4 cutoff ties, O13 cell contents and O18 exposure displays.

**(f) Answer requested.** Give numerical minima in both units, equality, empty/missing cells, exact permitted merges and excluded-count reporting. Explain the basis, choice-changing facts and unresolved information.

### O6 — Final fitting on all development days and output limits

**(a) Decision.** Specify inner folds, residual/calibration exclusion sets, cutoff transfer, fitting order and permitted outputs for final C-med/N6/S fitting.

**(b) Governing text.** “同一天的全部 recording 与窗口在同一折。” [POL:40] “五折留出分数选 (T*, τ*)，再在 40 天上拟合，数值 τ* 原样带到 confirmation。” [POL:164] The 21:52 closure quoted above remains applicable; final fitting was incorporated by the 15:46 ruling. [R2152:15; R1546:28]

**(c) Verified facts.** The existing fold rule sorts within city by SHA256("selector-fold-v1|" + vehicle_day), then cycles through folds 0–4. Nested fits exclude both outer and inner days; the inspected second-round driver uses its corresponding nested exclusions and each arm's own grid. The first-round final procedure also reports candidate U, action rates and selected U, but that precedent does not establish a final executable entry for all three second-round arms or permission to inspect new development performance. [POL:39–40,156–166; C259:13–18,52–57; C259PY:212–233,277–291,368–391,506–524]

**(d) Options.** A: specify the analogous five-fold final fitting procedure, retaining the arm definitions; use necessary training objectives internally and seal outputs without inspecting new performance. B: bind an existing equivalent final entry after its identity and equivalence are evidenced; this reduces new specification but requires that evidence. C: also retain/read/report named development summaries as in first-round P6; this provides selection records but requires explicit authorization of each new numerical output under the closure. None permits new grids or variant selection.

**(e) Links.** O3, O4, O19; round-30 D2 asks the related authorization boundary.

**(f) Answer requested.** Choose an execution/output arrangement and enumerate permitted outputs and uses; identify missing implementation evidence, reasons and change-of-choice facts. Keep the independent P_diff output prohibition intact.

### O7 — B1 regression weights and speed encoding

**(a) Decision.** Choose weights for both rank regressions and encode ego speed.

**(b) Governing text.** “B1 的调整变量加入自车速度”. [R2115:19] The starting definition is “H 的秩对三个协变量的秩（含截距）做最小二乘，取残差；报告两组残差的 Pearson 相关。” [A05:47; draft definition carried to held-out B1]

**(c) Verified facts.** Those covariates are both seeds' native J and L. Their average ranks, the two H rank responses and the intercept remain. B1's cell correlation weights are window counts; B2's AUC weights are hierarchical. Neither settles these regression weights. [A05:47–48; R2139:20–24]

**(d) Options.** Weight A: equal windows, giving each observation equal influence; B: hierarchical weights, aligning influence with day/recording aggregation. Speed A: average rank, adjusting its order; B: predefined category indicators, adjusting between-category differences; C: continuous speed, adjusting linearly in physical units. Each controls a different aspect of speed, with different residual correlations possible.

**(e) Links.** O4, O8 and O17.

**(f) Answer requested.** Select weights and encoding for both regressions; specify the speed source, any category boundaries and handling of rank deficiency, constant variables and missing speed. Give reasons, change-of-choice facts and omissions.

### O8 — Add three speed strata?

**(a) Decision.** Whether to add descriptive speed tables.

**(b) Governing text.** Frozen B5: “静止 v0 < 0.5 m/s；低速 0.5 ≤ v0 < 5 m/s；行驶 v0 ≥ 5 m/s。” [ST:321] The settled new main dimension remains “P_diff 五分位 × L 档”. [R2115:37]

**(c) Verified facts.** The earlier policy display uses cached anchor speed and B5's display rule. Adding speed as a B1 covariate does not itself approve a separate table. [POL:189; O:82–88]

**(d) Options.** A: include the three fixed speed bands, permitting comparison with development speed summaries while adding quantities and sparse-cell handling to specify. B: omit the table, retaining difficulty × L and speed adjustment in B1, with no separate speed profile.

**(e) Links.** O5, O7, O13.

**(f) Answer requested.** Choose A/B; if A, list quantities and support rules, preserving 0.5 in the middle band and 5 in the upper band. State reasons, change-of-choice evidence and missing facts.

### O9 — Wording for the two leading contrasts

**(a) Decision.** Choose an English sentence style for each leading contrast.

**(b) Governing text.** “论文主句先报 A”; “措辞区分"留出的 recording"与"没见过的车辆或日期"，现有切分只支持前者”. [ST:238]

**(c) Verified facts.** The source offers two styles, one emphasizing frozen policies and three-second ADE, the other observed gain and development-fitted calibration. They have identical endpoint roles and scope; neither is adopted. The alternatives below paraphrase their substance, not earlier answers' text. [O:94–101; A26C:11; A26F:35]

The point-comparison boundary is already fixed: a finite point exceeds 0 or Δ only when strictly greater; equality does not exceed the reference, and an unavailable value is NA. O9 selects sentence style and band qualification, not that boundary. [HD:51; PA4:44]

**(d) Options.** A: describe the signed three-second ADE change under frozen N6 relative to frozen calibration, then the signed S–N6 difference; this makes the prediction horizon and frozen policies explicit. B: describe the observed N6 gain over calibration fitted on development, then the observed S gain over N6; this makes the empirical status and baseline fitting explicit. Both must identify eligible held-out recordings, units, direction and applicable wider-band limitations. Negative values must remain signed.

**(e) Links.** O12, O15 and O20 presentation consistency.

**(f) Answer requested.** Choose a style or supply a justified alternative; draft the two complete sentences, including neutral treatment of zero/negative gains and unavailable bands. Give change-of-choice facts and missing information.

### O10 — Report held-out P_diff ranking quality?

**(a) Decision.** Whether to report pooled Spearman(P_diff, native J) after action sealing in the single label connection.

**(b) Governing text.** “参照的选择与策略动作一起，在接入标签之前封存”; “不读 P_diff 在 dev 上的任何结果，包括它自己的 dev 精度”. [R2126:55; R2139:29]

**(c) Verified facts.** The earlier draft proposed pooled, replaceable-window prediction-quality reporting. Cross-window Spearman uses average ranks, equal windows and NA for a constant variable; it is not a mean of day correlations. That proposal does not itself authorize a held-out readout. [A05:20; ST:262; O:107–114]

**(d) Options.** A: report the correlation on support fixed before labels, providing a direct score-quality description and another descriptive output. B: omit it, retaining score-based selection, strata and B2 without a separate quality statistic. Neither requires another label read or allows score revision.

**(e) Links.** O4 cutoff source and O13 stratum interpretation.

**(f) Answer requested.** Choose A/B; if A, define support, per-system and combined displays, missing/constant handling and counts. Give reasons, evidence that would change the choice and missing facts.

### O11 — Native-relative totals for all three arms

**(a) Decision.** Whether C-med − S0, N6 − S0 and S − S0 should appear together descriptively.

**(b) Governing text.** “第二轮草稿原来的主终点（挑战者对原生的总收益）与次要终点（挑战者 − G_direct）作废。” [R1546:26]

**(c) Verified facts.** N6 − C-med and S − N6 are incremental contrasts; S − C-med is their sum on common support. Native totals additionally expose calibration's contribution. Their role is still open. [HD:41; O:120–126]

**(d) Options.** A: show all three native totals, adding baseline-scale context and table entries. B: omit them, concentrating the report on the three calibration/policy contrasts while leaving native totals unreadable directly from that table. Neither restores the superseded primary or automatically extends the two-band authorization.

**(e) Links.** O1, O13, O18.

**(f) Answer requested.** Choose A/B; if A, specify point/band scope explicitly. Give reasons, change-of-choice facts and missing information.

### O12 — Readings and bands for N6 − M1 and M2 − C-med

**(a) Decision.** Whether to attach interpretation sentences and which bands govern them.

**(b) Governing text.** “描述臂（不进入判定）为 M1”; the same clause includes M2 and N6-1se. [R2152:18] “N6 − M1、M2 − C-eval 两个描述读法定在固定 95%，同一批行的 98.75% 带列在旁边。” This later clause is WOMD-specific, not nuPlan approval. [R1546:30; P26:123]

**(c) Verified facts.** CL290's development precedent used 98.75% day bands. M1 holds action windows and magnitudes fixed; M2 reapplies the gate and can change the action set. Thus an M2 gain is a whole-policy result, not isolated proof of the source of N6's gain. [D290:59–64,81; SUP290:19]

**(d) Options.** A: points only, with no band-based directional sentence. B: points and a predetermined nominal band, without a directional reading. C: points, specified bands and explicit positive/negative/unresolved/missing-band sentences. These add, respectively, the observed contrast, variability, and a constrained interpretation. The 98.75% development convention and WOMD's fixed 95% plus 98.75% display are precedents to assess, not defaults.

**(e) Links.** O3, O15, O19 and O20; coordinate all new descriptive-band scopes.

**(f) Answer requested.** Choose independently for the two contrasts; specify method, level, governing band, equality at zero, crossings and missingness. Draft any sentences, state their limitations, reasons and missing facts.

### O13 — Which quantities appear inside difficulty × L cells?

**(a) Decision.** Choose quantities, support and denominators for both difficulty tables.

**(b) Governing text.** “分层格子只报点值。” [R2139:37] “分母为 0 的比值记 NA，报告 NA 的个数，不填 0。” [ST:261]

**(c) Verified facts.** Native H concerns legal replacement relative to S0; it does not bound N6's direct correction or S's increment over C-med. Original B2 concerned G_direct; its list is not an adopted N6/S cell list. [ST:269–274; A05:51; O:148–150]

**(d) Options.** A: N6/S action rates and calibration-relative increments, showing where they act and gain. B: include headroom, adding available-action scale but requiring a defined baseline and action domain. C: include realization ratios, adding a relative scale but potentially undefined denominators. D: include the five reference-contrast points, adding selection/action comparisons and more cells. A predetermined subset or combination is also source-listed. For ratios distinguish native H from any policy-specific best available action over C-med; take ratios of means on identical support, then specify the three-system summary.

**(e) Links.** O4/O5, O11 and O18.

**(f) Answer requested.** Provide a complete cell schema, units, weights, numerator/denominator domains, zero/negative-denominator treatment and system aggregation. Explain choices, change-of-choice facts and missing definitions.

### O14 — Registration document and 7b

**(a) Decision.** How the second-round registration (called v0.2 in earlier rulings; current draft v0.3) becomes part of 7b.

**(b) Governing text.** “全部在 confirmation 的任何输入被读取之前封存。” [POL:209] “在 7b 获批之前读取或列出 confirmation 的数据与结果” is included under “始终不做”. [ST:440]

**(c) Verified facts.** Required remaining bindings include D2 execution/adjudication, model plans, pre-unlock supplemental registrations, ledger retention/budget, policy and analysis sealing, and exposure completion/definitions. Their completion and 7b approval are not established by the supplied draft. [ST:74,88,424–430; HD:111–125]

**(d) Options.** A: freeze this registration as a component inside the 7b materials, closing remaining items there; this consolidates review. B: freeze it separately and have 7b cite version and SHA while closing the other items; this separates documents but requires exact cross-file bindings. Neither filename nor draft freeze constitutes unlock approval.

**(e) Links.** The same organizational decision is round-30 D8; O6/O18/O21 supply dependencies.

**(f) Answer requested.** Choose A/B and specify the completion/evidence/approval checklist, reasons, missing facts and what would change the choice.

### O15 — Only one band is available

**(a) Decision.** Presentation when a day band is unavailable but a cluster band exists, and vice versa.

**(b) Governing text.** “某个城市层的有效日数 ≤ 1 时，登记代码判该区间不可用，如实报告，不合并层、不填零。” [ST:237] Degenerate resampling also makes the day band unavailable. [ST:259]

**(c) Verified facts.** The wider-band four-case rule requires both bands; a V ≤ 0 maximum-component fallback remains part of the cluster method and does not alone make it unavailable. [ST:218–223; O:168–174]

**(d) Options.** A: give the point, both availability statuses/reasons and the computable band as an individual descriptive display; this preserves information without a complete two-band reading. B: give only the point and reasons whenever either band is missing; this supplies a uniform display but suppresses a computable band. Neither merges cities, invents a replacement method or treats one band as satisfying the paired rule.

**(e) Links.** O3/O12/O20 and exposure-layer sparsity.

**(f) Answer requested.** Choose A/B and give symmetric rules for either/both missing, including finite-point treatment, zero/Δ boundary language and documented fallback. Explain reasons and missing facts.

### O16 — Denominators for forced abstention

**(a) Decision.** Denominators for empty training bins and zero projection.

**(b) Governing text.** “留出集上零投影与空桶出现的频率在解封后报告，与选窗分歧率放在一起。” [R2143:18] N6's pool requires “投影非零，且训练分位桶非空”. [R2126:49]

**(c) Verified facts.** An empty training bin provides no fitted axis on which to measure a zero projection. Counts and denominator conventions remain unspecified. [C259:52–55; O:180–187]

**(d) Options.** A: use all replaceable windows for both rates, expressing lost shares before N6 selection. B: keep that denominator for empty bins but use nonempty-bin, computable-projection windows for zero projections, expressing conditional frequency where an axis exists. B's percentages cannot simply be added; A still must distinguish an unmeasurable projection from a measured zero.

**(e) Links.** O5/O13 support and O21 eligibility.

**(f) Answer requested.** Choose denominators, classify nonfinite projections and empty support, give counts alongside rates, and define exact-zero treatment. Explain reasons, change-of-choice facts and missing information.

### O17 — Unadjusted reference for B1

**(a) Decision.** What unadjusted Spearman accompanies adjusted held-out H correlations?

**(b) Governing text.** “B1、B3 放到留出集上做”; “全部标为"看过 dev 收益之后设计的次要描述"”. [R2115:19–20]

**(c) Verified facts.** The original draft names development unadjusted values 0.851 / 0.830 / 0.823. Its adjusted analysis and within-cell summary are defined on paired seeds' replaceable windows. These are historical reference values, not held-out values. [A05:46–49]

**(d) Options.** A: use unadjusted correlations on the same eligible held-out support, isolating adjustment within this sample. B: use the historical development values, giving a development comparison that also changes sample composition. C: show both with explicit dataset/support labels, providing both comparisons and an extra reference column per pair.

**(e) Links.** O4/O5 and O7.

**(f) Answer requested.** Choose A/B/C; specify support alignment and undefined-correlation handling, reasons, change-of-choice evidence and missing facts.

### O18 — Strategy quantities in the four exposure strata

**(a) Decision.** Which second-round increments accompany mean H and native J in each binary exposure comparison?

**(b) Governing text.** The exposure draft calls for “U、H̄、J(S0) 的分层值，以及"未见过 − 见过"的差”. [EXP:143; draft scope] The later ruling fixes “nuPlan 留出集以 N6 − 校准为主，S − N6 为关键次要。” [R1546:24]

**(c) Verified facts.** The four indicators are ID in development, ID in predictor training, date in development, and date in predictor training in the same city. Historical U was a first-round strategy gain; a full-set hierarchy does not determine every stratum's strategy list. Strata are observational and differ in city/route mix. [EXP:13,143–145; REV:126]

Before eligibility, development-ID sides contain 14/13 IDs, training-ID sides 26/1 IDs, and development-date sides 29/57 dates. Training-date overlap is 44 of 86 dates across any city, not a verified same-city count. Eligible, joint and same-city supports remain unknown. The existing design calls for the full eligible set first, then the exposure displays; after authorized unlock, it also calls for the common-observation census and paired sensitivity excluding the same matched windows. Their definitions/readings must be frozen through 7b; this sequence does not authorize access now or settle the stratum-band scope. [HD:17,101–103; EXP:143–145; REV:107,133]

**(d) Options.** A: N6 − C-med, describing correction beyond calibration. B: S − N6, describing the further selection increment. C: S − C-med, describing their combined increment. D: a predetermined pair or all three, exposing more components at the cost of more sparse-cell readouts. On identical support the three obey an additive identity; adding quantities adds no independent days.

**(e) Links.** This is the held-out-layer part of round-30 D1. D8/O14 govern layers/bands/7b; O11 is a distinct native-total decision.

**(f) Answer requested.** Select the subset; specify support, unseen-minus-seen direction and displays for sparse/unknown sides. Explain reasons, change-of-choice facts and missing information without changing full-set endpoints.

### O19 — M2 donor population

**(a) Decision.** Use other held-out days or development windows as M2 donors?

**(b) Governing text.** “不加同折或训练折的限制”; “M2 取供体在同一 (a, α*) 下的 BASEB 元素，重新过 N6 的门，只做外折；没有供体的窗口不出手。” These are the development implementation's exact provisions. [SUP290:16,19]

**(c) Verified facts.** The donor rule uses replaceable windows, the same P3 speed tier, another day and rank-nearest matching by the speed key 1 + |v0|, not outcome matching. Axis and magnitude come from the recipient; predicted donor residuals need no donor label at action time. The development outer-fold rule is not by itself a complete final-model donor rule. [C259:18,65; F290:36]

**(d) Options.** A: other held-out days, using the frozen model on the same batch; this retains batch composition but needs the batch's label-free inputs and permits donor reuse. B: development windows, freezing a donor library before held-out inputs; this permits immediate recipient scoring but mixes development and held-out compositions and requires a specified prediction/exclusion convention. Neither permits reading new development performance or choosing donors by held-out outcomes.

**(e) Links.** O6 final models, O12 M2 reading and O21 support.

**(f) Answer requested.** Choose A/B; specify donor identity, prediction model, ties, reuse, empty-pool abstention and sealing. Give reasons, change-of-choice evidence and missing facts.

### O20 — Bands for allocation differences

**(a) Decision.** Whether within-recording reference gain minus system-wide reference gain receives a band, separately for N6 and S.

**(b) Governing text.** “报告录制内参照减系统级参照的差”. [R2126:34] “录制间分配” is corrected to “车日间分配”. [R2246:18]

**(c) Verified facts.** The five reference contrasts have explicit band authorization; the allocation difference is not a sixth member automatically covered by that ruling. Matching within recording and within day coincide on confirmation. [R2139:34–37; E03:23–31; O:235–243]

**(d) Options.** A: points only, showing the observed allocation change without variability. B: explicitly extend both nominal 98.75% bands and the wider-band rule, showing sensitivity to two dependence assumptions with unvalidated coverage for this contrast. C: specify one of the two methods, giving that method's variability while forgoing a complete two-band reading. None changes the headline system-wide comparison or inferential closure.

**(e) Links.** O12 band consistency, O15 missingness and O13 cell scope.

**(f) Answer requested.** Choose A/B/C, naming method(s), level, zero-boundary and unavailable-band wording; justify consistency with O12 and identify missing/change-of-choice facts.

### O21 — Held-out H5 construction and eligibility

**(a) Decision.** How to specify confirmation construction and eligible-window identity before unlock.

**(b) Governing text.** “对 ego（`sdc_id`）不应用移动距离条件，其余过滤条件与所有非 ego 对象的处理不变”. “同一份数据只在一台机器上构建，不跨机器拼接。” [ST:114,128]

**(c) Verified facts.** Development used a complete rebuild with the ego movement-filter exemption and writer base_dataset_provenance_cl133.py, hash prefix 651d3030. It established the development population, not a held-out eligibility count. Confirmation construction must follow 7b approval; writing the rules now does not permit opening inputs. [ST:111–125,430,440]

The exempted native movement exclusion was distance <2 m, distinct from O1's 0.5 m/s gate. Documented map-polyline tie ordering depends on build-machine CPU sorting and on the full scene's prediction-center population, because map processing sorts centers together. A targeted construction must preserve those centers, other-object context and the bound writer's native fallback. The remaining eligibility contract must be reproduced from that bound construction, not supplied as an unconstrained new rule. This is a documented development construction risk, not an observed held-out discrepancy. [ST:112–114,120,125–128]

**(d) Options.** A: specify a complete rebuild of the permitted held-out recordings on one machine, then apply the common eligibility rule; this maintains input-to-filtered-population traceability and requires full-build resources. B: specify candidate window identities/eligibility first, instantiate those keys only after 7b, then construct and reconcile H5 on one machine; this enables key-level missing/duplicate checks but must preserve scene context and other objects so eligibility is unchanged. Altering the exemption or target population goes beyond either same-definition option.

**(e) Links.** O14 approval/budget, O16 denominators and all reported contrasts.

**(f) Answer requested.** Choose A/B and enumerate input scope, writer binding, eligibility, identity and context checks, counts and failure handling. Give reasons, change-of-choice facts and missing evidence.

## Unknown facts and response format

No held-out eligibility counts, cell sizes, donor coverage, action rates, outcomes or band availability have been established here. A same-definition existing native-J cutoff artifact, a verified final second-round fitting entry and final sealed parameters are not established by these sources. Training double-gated calibration effects are unknown. The completed status of exposure work, D2, model-plan bindings and 7b approval is not established. These are missing facts, not negative findings. [O:14,36–38,62–64,168,187,229,256; HD:111–125]

Answer in English, one section for each of the 20 question IDs, choice first, then reasons, the facts that would change it and missing facts. For every numerical rule, give the value, units, denominator, equality assignment, boundary-touching and uncomputable cases, and its basis; do not leave a new threshold as “small” or “sufficient”. If an option is unavailable under a settled rule, state that rather than silently reopening the rule. End with a section titled **Missing facts**, separating answer-critical facts from those that would only refine implementation.
