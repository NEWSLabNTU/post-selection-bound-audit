# Consultation round 30: nuPlan training-exposure design

Please answer D1–D8 and T1–T4: 12 questions. This packet is self-contained. No option is endorsed. Draft proposals and historical observations are distinguished from approved rules. Consequences are design implications, not experimental results. Source keys and line numbers refer to the companion SOURCES_R29_R31_v2.md; all material needed to answer appears here. Original-language excerpts are verbatim; English explanations summarize them. Ruling times are UTC+08:00.

## Background and settled boundaries

The AutoBot study asks how input-object selection affects ego prediction, what hindsight improvement exists and what policies can realize. J is Top-1 ADE over +0.1–3.0 seconds in mm; H is the best legal single-swap gain including zero abstention. Hdel uses the policy-legal deletion space, not all possible deletions: 14 non-ego slots on replaceable windows, zero otherwise. U denotes a specified policy's realized gain, not an interchangeable label for every strategy. nuPlan averages windows within recording, recordings within day and eligible days equally. Systems are reported individually and by arithmetic mean, without ensembling or seed selection. No evaluation windows means day NA; an evaluated window with an abstaining action has zero action gain. [ST:8,70–83,257,263,269–274; EXP:13]

nuPlan is the main AutoBot study; WOMD is a separate cross-dataset replication trained on WOMD and aggregated equally by eligible scenario. Cross-dataset results do not isolate a dataset effect. The frozen nuPlan family remains θ1 = U_Pdel, θ2 = Del_sel − Del_rand, θ3 = F_excess_Gdirect and θ4 = F_Gdirect. Formal population inference remains closed: nominal bands describe variability conditional on their assumptions and fixed fits, without p-values, significance or confidence-interval claims. The operational Δ = 3.1852250056378315 mm is 1% of development native error, fixed before policy gains; it is not automatically an exposure-effect threshold for J, H or a new increment. [WREG:9–13; ST:70–74,198–213,234–248,409; PA4:44]

For the single held-out nuPlan measurement, the **18 November 21:52 / 19 November 15:46** endpoint order is N6 − C-med primary, S − N6 key secondary, S − C-med descriptive. C-med is development-fitted median calibration; N6 adds a gated principal-axis signed correction; S is the original S(F0) swap-offset policy. H_cv, G_direct and P_del remain descriptive references. The CL290 policy arms T1 and T2 and their offset library are excluded; this does not refer to the questions T1/T2 below. The three new held-out contrasts have both nominal 98.75% bands, explicitly unvalidated for these contrasts; that authorization does not automatically cover development exposure contrasts or every exposure stratum. [R2152:15–19; R1546:24–28; C259:52–57,77; HD:29–33]

The held-out bands are city-stratified studentized day resampling and vehicle-ID/date two-way clustering. For 0 and Δ separately, distinguish outside both on the same side, outside only the day band, inside both, and outside only the cluster band. The wider band limits wording; the second case exposes reliance on independence, and the fourth does not strengthen the conclusion. Cluster V = V_ID + V_date − V_day with each G/(G−1) correction; nonpositive combined V uses the largest component and is flagged. A city stratum with at most one effective day or degenerate resampling makes the registered day band unavailable; do not merge strata or fill zeros. [ST:218–225,237,259; R1546:25]

The cluster recipe uses t quantile 0.99375 and df=min(effective IDs,effective dates)−1. Its nonpositive-variance fallback does not resolve insufficient effective clusters. This is the full-set recipe, not a completed or authorized stratum-specific procedure for D8. [ST:218,225]

Settled chronology:

- **17 November 00:21 and 00:26:** the core predictor-exposure comparison requires two new trainings; the original checkpoints must be preserved. Census, placebo and four layers were accepted. **00:31:** Las Vegas ID crossing, an initial pair with additions decided only by precision, and completion of the defined development work before confirmation unlock were confirmed. **09:40:** selector-exposure layer 3 became optional. [R0021:24; R0026:6–16; R0031:10; R0940:4,9–10]
- **18 November 21:52:** “选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。” New development experiments in selection and one-forward correction are closed; frozen noise-control execution is separately excepted. The scope of new exposure-policy calculations is D2, not an assumed exemption. [R2152:15]
- **19 November 15:46:** “共同观察普查与安慰剂校准可先做；设计先送独立复审再冻结；重训等 WOMD 第三颗种子训完。” Thus census/placebo may proceed first, the design needs review and freeze, and the retraining trigger is actual completion of WOMD seed three, not a calendar estimate. [R1546:48]
- **19 November 21:15/21:39:** P_diff has only a one-fit-per-system development exception with no development outputs read, including its accuracy. The added P_diff, W-N6/W-S, A-S and B1–B3 analyses are secondary descriptions designed after development gains were viewed. This is not permission for other exposure-policy experiments. [R2115:20–21,39–40; R2139:27–30]
- Final policies, thresholds, estimands, analysis and exposure definitions/readings must be frozen before confirmation inputs; 7b must be approved; actions and reference selections must then be sealed before the one label connection. Complete and adjudicate the registered dependence diagnostic D2 before 7b; that diagnostic's name is distinct from question D2 below. Report the full eligible held-out set before exposure strata. [POL:209; ST:74,427,440; R1546:28; REV:45–47]

## Verified design facts and estimands

Development contains 2,915 ego windows, 146 recordings and 40 vehicle-days, with 14 recorded vehicle IDs and 34 dates. All 14 IDs occur in predictor training. Thirteen dates overlap training and involve 14 development days. **Only five development days have verified same-city/same-date overlap**, not eight; the larger count equates unverified city strings. City-unknown is not a city. Confirmation contains 243 recordings and 243 vehicle-days before eligibility: one recording per day, with 631 other confirmation-side recordings unselected. The correction was confirmed at 22:46. Confirmation eligible counts remain unknown. [ST:111; REV:73,81–85; G369:23–31; SPL:33,39–40; R2246:17–21]

Development out-of-fold grouping is **vehicle-day**, not vehicle ID. The frozen fold rule sorts within each city layer by SHA256("selector-fold-v1|" + vehicle_day) and cycles through folds 0–4. All recordings/windows of a day remain together; unverified-city days have their own layer. Thus an ID can appear in both training and evaluation folds. [POL:39–40,51,215]

The proposed core crossing uses X = {12,16,17,26,38} with 16 development days and Y = {35,47} with 10. The 26 days comprise 23 registered Las Vegas days and three unverified-city days, all three in Y. The other 14 development days form the proposed control support, including one unverified-city day. M_X removes the union of X IDs' training days and training days sharing any X development date, across IDs/cities; M_Y does the analogous Y removal. [EXP:77–89; REV:74–86]

| Training removal | Vehicle-days | Recordings | DB shards |
|---|---:|---:|---:|
| M_X | 22 | 69 | 1,006 |
| M_Y | 23 | 81 | 1,184 |

These are **not sample counts**. Remaining counts are 117/495/4,309 and 116/483/4,131 respectively. Remaining H5 sample counts and update-step counts have not been verified. The formal training list had 705,832 samples. Its H5 identity fields were center_objects_id, scenario_id and dataset_name; its file-list fields were kalman_difficulty and h5_path. No direct recording key was available. A verified complete sample-to-recording/day mapping is therefore an execution dependency, not an established capability. [REV:85,111,151–152; G369:28,31–32; C254R:1362,1368]

The crossing switches ID presence cleanly, but not every exposure channel. For X/Y/other development days, M_X's ID coverage is 0/10/14 and same-date coverage 0/1/10; M_Y's corresponding counts are 16/0/14 and 1/0/10. X and Y share two calendar dates. These facts do not verify common-object futures or physical vehicle identity. [REV:86,108; EXP:150]

The retraining draft keeps the same configuration, initialization seed 20261007, lineage rules, 100 epochs and final-epoch checkpoint; only the training list differs. Equal epochs need not imply equal update counts after filtering. Actual retained samples, update counts, loader behavior and last-batch handling remain unverified. Equal-update training would change this contract, rather than merely specify T1's imbalance threshold. [EXP:91; ST:76; REV:152–153]

For a common paired Q and its day contributions, the draft defines:

- e_X = mean_X[Q(M_X)−Q(M_Y)], e_Y = mean_Y[Q(M_Y)−Q(M_X)]; e = (e_X+e_Y)/2.
- δ = (e_X−e_Y)/2; c = mean_other14[Q(M_X)−Q(M_Y)].
- Under a common additive model difference m, with block-specific removal contrasts τ_X and τ_Y and no extra model×block terms, e_X = m+τ_X, e_Y = −m+τ_Y, e = (τ_X+τ_Y)/2 and δ = m+(τ_X−τ_Y)/2. With extra original-direction model differences h_X,h_Y, e also includes (h_X−h_Y)/2. Agreement of c and δ does not establish absence of such terms.
- Equal-block e gives each X day weight 1/32 and each Y day 1/20. Weighting blocks 16/26 and 10/26 leaves (6/26)m; it answers a different question. Under an independent-block approximation, Var(e) = (s²_X/16+s²_Y/10)/4; shared IDs/dates/fits may introduce covariance. Resampling all 26 days and taking an ordinary mean does not preserve e.
- Three formal-seed placebo contrasts share models: if a_s = (mean_X Q_s−mean_Y Q_s)/2, e_ij = a_i−a_j and e_13 = e_12+e_23. They are not three independent retraining replications or a calibrated deletion-null distribution. [EXP:100–113; REV:35–41; G369:30]

Positive e means Q increases after the joint training deletion: for J, more error; for H, more hindsight room; for U, more realized policy gain. It does not universally mean better performance. [REV:19]

The draft census uses same-city anchor distance/time matches, jointly ≤100 m and ≤10 s, and jointly ≤300 m and ≤60 s. Counts and actual matches are unknown. An anchor match neither proves common-object future exposure nor makes a nonmatch proof of no exposure. Cross-midnight matches need particular attention because deletion is date-based. [EXP:58–60; REV:17,109]

The draft's optional mixed folds cannot meet their stated construction: per-ID development day counts are 4,2,1,3,6,6,4. Strict alternation within each ID yields at most 14 days in one fold and at least 12, never 16/10. ID 17 has only one day, so cannot appear on both sides without splitting a day. Twenty salted partitions share the same data; they are not independent replications. [REV:24,83,115,132; G369:27]

## Questions

### D1 — Q and the target of each layer

**(a) Decision.** Specify quantities and their estimands separately for census, core retraining/placebo, optional selector refitting and held-out strata.

**(b) Governing text.** “暴露检验第三层可以降为可选”; “冻结的四参数族不动；只读一次。” [R0940:4; R1546:27] For legal Hdel, “N_w ≤ K 的窗口 H^del_w = 0”. [ST:271]

**(c) Verified facts.** Historical U refers to first-round policies. Skipping layer 3 removes U(mixed)−U(isolated), but does not prevent reporting core predictor quantities. If U is defined only on the 26 crossing days, c(U) on the other 14 days is undefined. [EXP:100,131–138; REV:24,39,126]

G_direct is a learned scorer of legal single-swap gains; P_del is a learned scorer of legal deletion gains. Each chooses its highest-scoring action and acts only when that score exceeds its threshold, resolving action ties by registered ledger/slot order. Their U is native-relative gain with zero for abstention. N6/S's second-round increments instead use C-med as baseline. Learned scores, calibration tables and prediction offsets are predictor-specific; transferring a fixed fitted policy to a changed predictor and refitting for that predictor are distinct operations whose permission is D2's question. [POL:109–119,124–128,168; HD:29–33]

**(d) Options.** Layer 1: report match counts/coverage/sets alone, or add exclusion sensitivities for explicitly authorized Q, gaining outcome context but extending access/calculation scope. Layer 2/placebo: A, J/H/defined Hdel alone; B, also a pre-fixed out-of-fold policy and C-med/N6/S increments, measuring a fixed policy under predictor changes; C, refit for each predictor, measuring adaptation as well as predictor change and requiring D2 authorization. Layer 3, if enabled: first-round G_direct/P_del to examine the earlier procedure, or an approved second-round chain with additional fitting cost. Layer 4: N6−C-med, S−N6, S−C-med, or a predeclared subset; the source also allows a smaller subset alongside historical U. More quantities broaden coverage but do not increase sparse-layer support. Native totals remain a distinct round-29 O11 decision.

**(e) Links.** The layer-4 choice is round-29 O18; D2, D5/D6 and T2/T3 depend on Q.

**(f) Request.** Provide a layer-by-layer table of Q, unit, sign, baseline, fitting history, common-window pairing, zeros/NA and c support. Choose and justify, name choice-changing facts and missing information.

### D2 — Development closure and what counts as completed exposure work

**(a) Decision.** Define permitted exposure-policy computations and the optional layer's completion status.

**(b) Governing text.** “选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。” [R2152:15] “暴露检验：做。” and the census/placebo/retraining sequence remain approved. [R1546:48] “confirmation 的解锁排在暴露检验 dev 部分之后。” [R0031:10]

**(c) Verified facts.** These texts establish closure and the exposure programme but do not enumerate whether frozen-policy exposure scoring or fold-changing refits are within the permitted intersection. Final all-development fitting for held-out deployment is authorized separately from inspecting new same-data performance. [REV:15,127; R1546:28]

**(d) Options.** A: interpret closure as covering new arms, tuning and selection research while permitting pre-sealed existing-policy exposure scoring; permit fold changes only if explicitly treated as the optional diagnostic. This adds comparability to policy endpoints and requires locked folds/outputs. B: treat all new development selection/correction evaluations as closed; retain core retraining and native/oracle quantities, census and compliant placebo, and skip layer 3. This limits policy evidence while retaining predictor evidence. C: grant an itemized limited exception defining quantities, refits, outputs and a stopping point; this allows tailored coverage with additional specification and disclosure.

**(e) Links.** D1/D7 and round-29 O6. Do not confuse this question with the frozen dependence diagnostic also named D2.

**(f) Request.** Choose A/B/C; list allowed operations, prohibited extensions and the enabled/skipped/uncompleted status of layer 3 for the pre-unlock completion condition. Give reasons, choice-changing facts and missing evidence.

### D3 — Geographic and date support

**(a) Decision.** Handle the three city-unknown crossing days and define the geographic estimand.

**(b) Governing text.** “交叉重训只在拉斯维加斯做”. [R0031:10] For unverified origin, “不当作一个城市，也不猜城市。” [POL:51]

**(c) Verified facts.** Seven IDs yield 26 days, but only 23 are recorded Las Vegas; three unknown days are in Y. Same-city/same-date overlap is five verified days. [REV:82–85; G369:25–28]

**(d) Options.** A: keep the approved seven-ID/26-day crossing and explicitly disclose city status, preserving its blocks/deletion lists. A sensitivity restricted to known-city days changes Y support and weights but shows that subset. B: change the main domain to verified Las Vegas only, requiring an explicit scope change and recomputation of blocks, deletion rules and denominators. For unknown-city contributions, either report an indeterminate category or specify an authorized bounding/sensitivity treatment; neither turns an unknown string into verified city identity.

**(e) Links.** D4 matching, D5 weights, D7 folds and D8 strata.

**(f) Request.** Choose the main domain and optional sensitivity; state which objects must be re-registered, reasons, choice-changing facts and missing city evidence.

### D4 — Anchor access and matching procedure

**(a) Decision.** Define a permitted anchor-data path and precise paired census/exclusion procedure.

**(b) Governing text.** The draft states “只用时间戳与 ego 在锚点帧的位置，不读未来帧，不读任何模型输出” and requires check_split/access logging. [EXP:59] Census-first permission is explicit. [R1546:48]

**(c) Verified facts.** First-round policy coordinates are ego-relative and time uses a nominal history grid; these are not automatically comparable absolute cross-vehicle anchors. Census source availability, coordinate compatibility and time alignment are unverified. [POL:52,63; REV:129,155]

**(d) Options.** A: bind approved history-only absolute positions, unified times and city metadata, recording source SHA, fields, split, window scope and safe-key output. This avoids a future-label connection but requires a complete verified source. B: if access requires a truth-guarded source, specify the authorized development census purpose, guard/check_split path and each logged access before opening it; this may use the available source but adds an access prerequisite. Neither grants confirmation access before 7b. Unknown city/cross-midnight cases may be indeterminate or covered by an explicitly authorized paired sensitivity. For either path, count unique matched development windows and days, deduplicate repeated targets/matches, remove the same windows from both model observations, then recompute recording/day weights and coverage. Verify what each model actually retained across midnight.

**(e) Links.** D3, D5, T4 and D8's later held-out census.

**(f) Request.** Choose a source path and give denominator, deduplication, coordinate/time checks, unknown/cross-midnight and NA rules. State required access evidence, reasons and choice-changing facts.

### D5 — Weighting, bands and control comparisons

**(a) Decision.** Choose the primary weighted contrast and uncertainty/sensitivity display.

**(b) Governing text.** Frozen aggregation: “窗口差值先在 recording 内平均 → 同一 vehicle-day 的 recording 均值再平均 → vehicle-day 等权”. [ST:71] The draft then defines “暴露效应 e = (e_X + e_Y) ÷ 2”. [EXP:103] These are within-day/block and between-block choices, respectively.

**(c) Verified facts.** The algebra above shows equal-block cancellation of a common m, unequal day weights and the residual m under 26-day weighting. δ is not a pure model effect without additional assumptions; c has different support. The old fixed-OOF bands exclude refitting uncertainty and vehicle/date dependence. [REV:35–41; POL:214–215]

The exposure draft currently proposes nominal 95% paired studentized day bands. That proposal needs the block-weighting repair discussed here. Existing development policy summaries instead use nominal 98.75% city-stratified studentized bands on fixed OOF daily contributions, without refitting uncertainty or a development two-way cluster band. These are distinct precedents; D5's method and level remain open, and neither is automatically the held-out authorization. [EXP:105; POL:176; ST:225]

**(d) Options.** A: retain equal-block e with paired within-block day resampling and matching studentization; this preserves the two-block target. B: additionally display both block points and conditional bands, exposing opposing effects and adding uncertainty summaries. C: make the 26-day equal-day quantity primary, changing the target and requiring treatment of the uncancelled model term. D: points and coverage only for sparse/degenerate groups, avoiding unsupported precision but leaving width-based T3 unexecutable unless a separate rule is supplied. ID/date leave-one-out sensitivities can supplement these choices, revealing influential groups without establishing coverage.

**(e) Links.** D1/D3/D6 and T2/T3.

**(f) Request.** Choose a coherent package; define pairing, weights, resampling strata, standard error, band level, valid-day requirements, degeneracy/NA and c−δ interpretation. Explain assumptions, choice-changing evidence and missing facts.

### D6 — Use of placebo comparisons

**(a) Decision.** How existing-seed contrasts inform effect or precision rules.

**(b) Governing text.** “安慰剂校准” uses “现有三颗种子的表”. [R0026:8] “先做一对种子、按精度规则决定是否追加”. [R0031:10]

**(c) Verified facts.** Formal seeds share the same training list; the proposed pair shares seed 20261007 but changes lists. Three placebo pair differences have only two linearly independent signed contrasts. Their absolute maximum is not an established quantile of a deletion-null distribution. [C254R:1362; EXP:91; REV:41]

**(d) Options.** A: descriptive negative controls on identical masks/Q/weights, supplying historical seed×block scale. B: use a Q-specific deterministic mapping from them to a threshold, sealed before reading placebo values; this is reproducible but cannot claim deletion-null calibration. C: use externally justified substantive/precision scales and show placebo alongside, reducing dependence on internal scale. If T3 triggers the approved additional 20261008 pair, compare the two same-seed deletion contrasts directly; this adds relevant replication with two more trainings. An additional size-matched sham deletion not targeting the focal IDs could examine composition effects, but needs new authorization and training beyond the initial pair.

**(e) Links.** D1/D5 and T2/T3.

**(f) Request.** Choose uses and exclusions; specify any pre-value mapping and its units, what it can establish, choice-changing facts and missing information.

### D7 — Optional selector folds

**(a) Decision.** Skip the layer or choose an implementable isolation/mixing comparison.

**(b) Governing text.** “暴露检验第三层（选择器暴露）降为可选。” [R0940:9] “同一天的全部 recording 与窗口在同一折。” [POL:40]

**(c) Verified facts.** The claimed strict-alternation 16/10 split cannot be produced; its achievable sizes are 12/14 through 14/12. A single-day ID cannot be both trained-on and evaluated out-of-day. Existing five-fold/nested bindings do not prove a two-fold wrapper works; excluding both folds can leave no training days. [REV:24,83,115; G369:27]

As written, the original proposal repeats the comparison for all three formal predictors plus M_X and M_Y. Isolation fits on X and evaluates Y, then reverses them. Mixing orders days within ID by salted SHA-256, salts 0–19, alternates them between folds, and averages partitions. Fitting and budget/threshold selection stay within the training side; held-out contributions from both sides form U, and the contrast is U(mixed)−U(isolated). It is diagnostic, outside θ1–θ4, the positive control and B*. The infeasible fold construction above remains a defect of this proposal. [EXP:131–138]

The inherited first-round action-row weight is 1/(training-day recording count × recording evaluation-window count × window action count), normalized across the complete training table, without renormalizing each day. The update-budget grid is 1,000/3,000/10,000. The 12 thresholds are +∞; window-equal HF7 quantiles for target action rates 0.01,0.02,0.05,0.10,0.15,0.25,0.35,0.50,0.75,1.00 (the last maps to −∞); then zero. Keep duplicate indices and act only for score>τ. Select zero-expanded day-equal U within 10⁻⁶ mm of its maximum, then lower action rate, smaller budget and smaller index. Standardization and selection stay inside training; numerical τ transfers unchanged to evaluation. A compatible inner-fold construction for the repaired two-fold experiment still needs specification; replacing the outer table alone is insufficient. [POL:126–128,145–164]

**(d) Options.** A: skip, yielding no selector-intervention estimate and avoiding a fold-comparison prerequisite. B: retain 16/10 sizes but relax within-ID alternation, disclosing each ID's actual seen-in-training rate. C: retain balanced within-ID allocation with 12–14-day fold sizes, then define how to match training size; this changes the comparison. For B/C fix compatible inner folds, eligibility, standardization and thresholds; if a fit is undefined, report NA under a specified rule. Salt averaging and duplicate partitions must be defined. Mixing minus isolation is a resplitting-procedure difference; a 2×2 display does not automatically identify independent predictor/selector-memory contributions.

**(e) Links.** D1/D2/D3/D5.

**(f) Request.** Choose A/B/C, state authorization and pre-unlock status, give actual per-evaluation-day training support and failure rules, and identify missing evidence or facts that would change the choice.

### D8 — Held-out exposure strata and 7b

**(a) Decision.** Fix strata, layer differences, band scope and document organization before unlock.

**(b) Governing text.** “confirmation 的账本保留内容、预算与其余安排” are assigned to “7b”. [ST:430] “全部在 confirmation 的任何输入被读取之前封存。” [POL:209]

**(c) Verified facts.** The four binary indicators are ID in development, date in development, date in same-city training and ID in training. Before eligibility, development-ID sides have 14/13 IDs, training-ID sides 26/1; development-date sides 29/57 dates. Training-date overlap 44/86 is any-city, not same-city. Same-city counts, joint cells and eligible supports are unknown. Frozen Stage 2 also reports whether a date appears in development or training at all; preserve that separate definition. [EXP:28,143–145; REV:48,107,133; ST:228,241]

**(d) Options.** A: four marginal binary displays, retaining interpretable observed differences for each indicator. B: also predeclare cross-classified descriptions, up to 16 cells, adding joint-pattern visibility but possible empty/single-ID/single-day cells and no channel identification. Specify layer nominal-band method/level and sparse/unknown/NA wording; full-set two-band authorization is not automatic layer authorization. For documents, either incorporate the second-round registration in 7b or separately freeze it and bind version/SHA from 7b. The former consolidates review; the latter requires cross-file consistency. Both require diagnostics, exposure completion, model plans, ledger/budget and actual approval.

**(e) Links.** Round-29 O14 is the document choice; O18/D1 selects strategy quantities. O12/O15/O20 concern related presentation consistency.

**(f) Request.** Select display and document arrangements; specify support counts (windows, recordings, days, IDs, dates, city mix), unseen-minus-seen differences, sparse/empty/unknown rules, bands and remaining approval evidence. Give reasons and change-of-choice facts.

### T1 — Training-sample imbalance rule

**(a) Decision.** Whether and how imbalance stops training or interpretation.

**(b) Governing text.** The draft says “两者相差超过 10% 即停止报告 [待裁定]”. [EXP:90] Protection remains hard: “重训的任何步骤不得覆盖、移动、重命名或删除它们。” [EXP:123; implements R0021:24]

**(c) Verified facts.** Deleted days/recordings/shards are known; retained samples and steps are not. The 10% proposal lacks a stated denominator or independent justification; day or shard counts cannot substitute. [REV:85,111,140; C254R:1368]

**(d) Options.** A: relative difference, explicitly defining retained samples versus removals and a denominator such as arm mean or original count; this creates a reproducible proportional stop. B: absolute sample or update-step difference, giving a resource/comparability limit in those units. C: disclose imbalance without a hard stop, retaining description while relying more on modeling assumptions. Stopping never suppresses manifests, counts or deviations.

**(e) Links.** D1/D3/D5 and filtering feasibility.

**(f) Request.** Give a concrete value, formula, units, absolute/sign convention, denominator, equality assignment, trigger stage and uncomputable-count action, or explicitly select no hard threshold. Explain the basis and missing/choice-changing facts.

### T2 — Q-specific interpretation boundaries

**(a) Decision.** Set an interpretation boundary for each selected Q, or choose descriptive-only reporting.

**(b) Governing text.** The draft proposes a “判读线” before retrained-model evaluation. [EXP:113] Frozen Δ is “暂定的操作性参考，不是通用的实质收益标准”. [ST:73]

**(c) Verified facts.** J, H and policy increments have different meanings even if measured in mm; the placebo contrasts are not a deletion-null sampling distribution. A mapping chosen after seeing placebo values retains selection freedom. [REV:19,21,41,141]

**(d) Options.** A: Q-specific substantive limits fixed beforehand, interpreting a specified magnitude with a scientific justification. B: a deterministic placebo-to-boundary mapping frozen before values, providing reproducibility without a coverage claim. C: points and descriptive bands only, with a separate precision-addition rule; this avoids substantive-threshold claims but cannot conclude a change is below practical importance.

**(e) Links.** D1/D6 and T3; do not silently import Δ.

**(f) Request.** Give concrete values or fully specified mappings for every Q, sign, units, symmetry/asymmetry, equality and NA actions; or explicitly choose no interpretation boundary. Provide reasons, missing facts and conditions changing the choice.

### T3 — Precision-triggered addition and final readings

**(a) Decision.** Make the approved precision-only addition executable and specify terminal interpretation.

**(b) Governing text.** “先做一对种子、按精度规则决定是否追加”. [R0031:10] Draft: “是否追加只看区间宽度，不看点估计的方向。” [EXP:119]

**(c) Verified facts.** The draft names 20261007 first and at most one further 20261008 pair. Both use the same development days. A wide band wholly on one side can both trigger more precision and support a directional description; an unknown band is not a known width. [EXP:91,119; REV:113,142]

The required nuPlan F3 gate uses the common comparable development-matched subset and reports full-roster coverage. Both paired vehicle-day-bootstrap two-sided 95% upper bounds must be strictly below zero: model-minus-constant-velocity Top-1 ADE and model-minus-K=6-reference minADE@6. Equality fails. Pipeline and numerical checks also precede interpretation; a failed model cannot establish absence of headroom. The decision below must therefore state how an unavailable or failed required arm affects the precision-only addition, using this gate rather than a full-development Top-1-only or WOMD rule. [ST:79–81; EXP:91; REV:154]

**(d) Options.** A: trigger from one designated Q's width, giving a simple rule while other quantities may remain imprecise. B: combine predeclared Q-specific widths, for example maximum normalized width, covering more quantities and potentially adding more often. Either may reveal widths to the decision procedure before points; this does not permit selecting Q/method/cutoff after seeing widths. After addition, pair within seed first, combine under fixed weights, resample shared days synchronously and show both seed-pair contrasts. Merely pooling days as independent duplicates is incompatible with their shared support.

**(e) Links.** D5/D6, T1/T2.

**(f) Request.** Give the trigger Q(s), numerical full-/half-width cutoff(s), normalization, equality, missing bands and failed-usability-gate handling, maximum additions and sealed trigger record. Supply a complete decision table for bands within bounds, wholly above/below, crossing one/both bounds, touching bounds and unavailable; specify order when precision and interpretation conditions coexist. Define final combination and wording if the second pair remains wide/uncomputable, with adaptive-reporting limitations, reasons and missing facts.

### T4 — Proximity scales and qualitative size words

**(a) Decision.** Finalize proximity scales and any numerical meaning of “few”, “close” or “large”.

**(b) Governing text.** Draft: “(R, T) = (100 m, 10 s) 与 (300 m, 60 s)” and “c 与 δ 应当相近”. [EXP:58,104]

**(c) Verified facts.** The two proposed matches jointly include equality on spatial and temporal distance. No observed hit counts or empirical basis for these scales has been established here. c−δ can reflect block-effect heterogeneity, interactions, control composition and finite-sample variation; agreement does not verify identification. [REV:17,35–40,109,143]

**(d) Options.** A: fix both scales and report counts and c−δ numerically without qualitative thresholds, retaining direct measurements but no categorical “few”/“large” claim. B: register thresholds on hits, c−δ or differences between scales that trigger a stop/downgrade, making actions executable while adding scientific and access-design commitments. Changing R/T or selecting one as primary also requires a specific choice.

**(e) Links.** D3/D4/D5 and T2/T3.

**(f) Request.** Give exact R/T, conjunction and equality rules; for any added decision threshold provide the number, units, denominator, affected quantity, every boundary/NA branch and justification. If no such threshold, state the permitted numerical-only wording. Identify missing and choice-changing facts.

## Unknown facts and response format

Unverified: complete sample lineage for filtering, retained sample/step counts, census anchor sources/compatibility, true common-object exposure, actual match counts, current checkpoint/backup/resource state, WOMD seed-three completion, new models' usability, Q values, band availability, valid new fold tables, authorized final exposure outputs, completed development work and 7b approval. Historical reports do not establish current server state; no servers or protected lists/results were consulted for this packet. [REV:147,151–157; EXP:92; HD:111–125]

Reply in English with one section per D1–D8/T1–T4, selection first, then reasons, choice-changing evidence and missing information. For every numerical rule, give concrete values, units, denominators, equality, boundary-touching and uncomputable cases, and the basis. End with **Missing facts**, distinguishing facts required for a scientific choice from implementation prerequisites. Do not treat a future verification or an option in this packet as already completed or authorized.
