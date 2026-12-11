# WOMD Methods and table legends
Tier 1 - An incorrect denominator or pooling level can change the interpretation and can be corrected before formal evaluation.
Action: none

## Methods

### Evaluation population and error metric

The Waymo Open Motion Dataset (WOMD) analysis uses the registered validation split and three model checkpoints trained with different seeds. The analysis unit is one ego-vehicle prediction window per scenario. A window is eligible when all 30 future scoring frames, frames 21–50 after the frame-20 anchor, are valid. Write *C* for the number of eligible windows retained by native preprocessing and *F* for the number of eligible windows with a registered native preprocessing failure. The final analysis set contains the retained windows, so n = C. The eligibility rule requires C > 0 and F ≤ ⌊(C + F)/100⌋. Let *L* be the number of objects available to enter the model's context from outside it. A replaceable scene has L ≥ 1 and 14 occupied non-ego context slots. The final analysis set includes scenes with L = 0.

Average displacement error (ADE) is the mean Euclidean position error over the 30 scoring frames in anchor-aligned coordinates, expressed in millimetres (mm). For top-1 ADE, each prediction contributes its highest-probability trajectory, with ties broken by stored mode order. The native prediction S₀ uses the original context. The gain of a method is the reduction in ADE relative to S₀. The contrast A − B is the gain of A minus the gain of B on the same scene and checkpoint, or equivalently the ADE of B minus the ADE of A. Positive values favor A.

### Correction policies and paired comparisons

C-eval is a cross-fitted correction of the native trajectory. Within each speed stratum, it subtracts the component-wise median signed prediction error at each future frame. The table is fitted on replaceable scenes in the permitted folds and applied to all final scenes. A missing entry in the ten-stratum table uses the corresponding entry from a three-stratum table fitted on the same scenes. The analysis uses five scenario folds. It excludes the evaluated fold when fitting its correction and uses inner held-out folds for tuning residual-based policies. The residual predictor is a ridge regression on context, speed and native-prediction features available before scoring. Its target is the two-coordinate residual over the 30 future frames after baseline correction.

N6 uses the principal axis of the uncentered training residuals in the recipient's speed stratum. The ridge prediction determines the sign of the correction along that axis, and its absolute projection determines whether the correction is applied. The step size is a tuned fraction of the stratum's median residual norm. The policy applies the step on a replaceable scene when the axis and projection are defined, the projection is nonzero and its absolute value exceeds the tuned threshold. M1 acts on the same scenes and step sizes as N6, using the full predicted residual direction in place of the stratum axis. A zero norm in M1 retains the N6 correction. The paired contrast N6−M1 therefore measures the effect of changing the correction direction under a common activation rule and step size.

M2 substitutes the predicted residual from a different, eligible scene in the same coarse speed stratum. The donor is selected from the registered error-rank-neighbor pool. The donor prediction comes from a ridge fit that excludes the recipient's outer evaluation fold and the donor's fold. M2 retains the recipient's axis and step size and N6's tuned ridge penalty and numeric gate threshold, and reapplies the gate using the donor projection. The resulting set of scenes receiving corrections can differ from N6's. M2−C-eval measures the incremental gain of the resulting donor policy over cross-fitted baseline correction. Both contrasts describe the evaluated policies. For each contrast, the target is mean paired ADE gain across all final scenes, with zero incremental gain for scenes where the relevant policy falls back to C-eval. This includes nonreplaceable scenes and gate-off scenes. The acted-on subset is reported as support information where applicable.

### Checkpoint eligibility and uncertainty

For each checkpoint, the usability contrast is the mean paired difference in top-1 ADE between the native prediction and the registered constant-velocity (CV) reference, on final scenes where both can be scored. A checkpoint passes when the upper limit of its 95% bootstrap interval is finite and strictly below zero. Pooled arm contrasts require at least two passing checkpoints. We average the paired differences from passing checkpoints within each scene with equal weight, then average those scene-level differences with equal weight. When two checkpoints pass, the pooled result is labelled as based on two of the three registered checkpoints. With one passing checkpoint, its estimates are descriptive. With none, the usability outcomes are reported and pooled estimates remain unavailable.

Bootstrap replicates sample *n* scenarios with replacement from the common set of final scenes, preserving the pairing of methods and checkpoints within each sampled scene. The first 2,000 resamples and the subsequent 18,000 resamples are generated in sequence from one NumPy PCG64 generator initialized with seed 20261115. The first 2,000 constitute the registered bootstrap for the usability and earlier single-checkpoint analyses. The two pooled arm contrasts use all 20,000 resamples for both intervals. We use linear percentile interpolation, with quantiles 0.025 and 0.975 for the primary 95% interval and 0.00625 and 0.99375 for the nominal 98.75% companion interval. The intervals condition on the saved checkpoints and fits and treat scenarios as independent. The fits are held fixed across resamples.

A descriptive sign reading uses the primary interval. A lower endpoint above zero favors the first method, an upper endpoint below zero favors the second, and an interval containing zero, including at either endpoint, leaves the comparison unresolved. The companion interval is classified by the same rule. If classifications differ, the primary reading is retained and flagged as level-dependent. If a required replicate is undefined, its dependent interval is unavailable. A finite point estimate remains reportable when its interval is unavailable. The primary and companion intervals are reported for the same pooled contrast and matched resamples.

### Support and missing values

We report support in distinct scenes for validation analyses and in records for training-only summaries. The full resampling frame can be larger than the support for a statistic. In the perturbation retest, the replaceable-scene count covers scenes with at least one outside candidate. Within-scene agreement averages finite correlations between matched original and perturbed swap gains. Among replaceable scenes, a scene is counted as excluded when it has fewer than two matched swap gains or the gains are constant in either prediction set. The exclusion count is a count rather than a correlation. Within a bootstrap replicate, each occurrence of an excluded scene contributes one, and nonreplaceable scenes contribute zero to that count. We distinguish a structural zero defined by the analysis, a suppressed summary whose support is too small for disclosure, and an estimate that is not estimable from the available inputs.

## Table legends

### Main WOMD results table

**Trajectory prediction, replacement controls and paired correction contrasts on the Waymo Open Motion Dataset (WOMD).** The validation unit is one eligible ego-vehicle window per scenario. The final resampling frame contains n = □ scenes. The number of passing checkpoints is □ out of three. Supports are numbers of distinct scenes unless a training-record or action denominator is specified. Each gain is a reduction in average displacement error (ADE), in millimetres. A positive contrast favors the first-named method. The symbols distinguish a structural zero, a suppressed value (with support shown), and NA for a value that is not estimable or unavailable (with reason shown). An estimate and its interval have separate availability. Pooling and interval levels are indicated with each panel.

### A. Evaluation population and checkpoint usability

**Scene eligibility and paired comparison with constant velocity.** Counts trace raw validation scenes to retained and future-valid windows, with exclusions shown by reason. Training scenes, training targets and update steps are separate counts. For each checkpoint, n = □ counts final scenes with both native and constant-velocity (CV) errors available. The paired contrast is native minus CV top-1 ADE (mm), with a 95% scene-bootstrap interval from 2,000 resamples. A finite upper endpoint below zero is required to pass. Report the paired estimate □, interval [□, □], and gate result □. The all-final native ADE summary has its own support.

### B. Replacement headroom, additivity and context controls

**Potential gain from context edits and the effect of the candidate budget.** Replacement headroom is the maximum of zero and the best signed replacement gain. The policy-legal deletion estimate uses replaceable scenes and contributes zero in nonreplaceable scenes. Unrestricted deletion and the best of eligible replacement and deletion are shown separately. Overall error and headroom summaries give equal weight to final scenes. The boundary swap uses the farthest occupied slot and nearest outside candidate on scenes where both are available. Additive fits separate outgoing-slot and incoming-object effects on scenes with at least two candidates. Held-out cells preserve every row and column in training, and unavailable splits and undefined R² are counted separately. Candidate-budget summaries use scenes with at least 32 outside candidates. The best of 32 uses 100 within-scene samples of 32 candidate columns, retaining all 14 slots, with separate signed and abstaining versions. The slot-order control removes and appends the same object and is summarized over scenes with occupied slots. Each cell reports support □ and the applicable estimate and interval □.

### C. Agreement and transfer across checkpoints

**Rank agreement and directional transfer between eligible checkpoint pairs.** Across-scene Spearman correlations of replacement headroom use either all final scenes or replaceable scenes, as labelled. The mean within-scene rank correlation uses replaceable scenes with defined correlations between matched swap gains. The exclusion count includes scenes with too few matched gains or a constant gain vector on either side. A directional transfer evaluates the source checkpoint's best positive replacement on the target checkpoint. Source abstentions contribute zero to the scene mean. Transfer ratios divide the mean transferred gain by the mean headroom of the target on the same final scene set. Same-action fractions use all replaceable scenes and count joint abstentions separately. The outgoing-versus-incoming rank comparison uses scenes with at least two candidates and nonconstant effect vectors on both sides. The transfer decomposition retains a separate contribution from scenes with a single candidate. The conditional rank analyses report their own support, excluded strata and counts. Primary 95% and nominal 98.75% auxiliary intervals are labelled where applicable. The ordinary transfer ratios are point estimates. Pair supports, estimates and interval endpoints are □.

### D. Exploratory annotation controls

**Association of annotated object selection with estimated outgoing and incoming effects.** The panel uses annotated final scenes with at least two outside candidates and a defined statistic. The selection-rate, distance, permutation and endpoint controls retain their own scene supports. Signed comparisons test higher effects for selected incoming objects and higher effects for unselected outgoing objects. Absolute comparisons test larger effect magnitudes for selected objects on either side. Unmatched annotation IDs and endpoint abstentions have separate counts. Estimates are exploratory. Defined scene supports n = □, estimates □ and 95% intervals [□, □] are reported by row. A matched signal grade is indeterminate below 150 supporting scenes.

### E. Translation search and perturbation retest

**Matched-budget translation search and retest of discrete replacements.** Single-object and all-object translation search each use 14L attempts per scene at amplitudes of 0.1, 0.3, 1 and 3 m. The search ratio divides mean nonnegative best translation gain by mean replacement headroom for the same checkpoint across all final scenes. The matched-budget version uses scenes with L ≥ 32 and compares the first 32 trials per slot for single-object translation or first 448 trials per scene for all-object translation with the abstaining 32-candidate replacement estimate. Perturbation retest uses 0.01 and 0.1 m. It applies the original winner to the perturbed prediction set, evaluates gain relative to that set's native prediction and divides the mean gain by its mean replacement headroom. Each incoming transfer uses the corresponding target's headroom. The mean of two incoming ratios requires both directions. The same-winner fraction divides the number of matching non-abstaining actions by the number of replaceable scenes.

For each checkpoint and retest amplitude, report the full resampling frame □, replaceable-scene count □, count with defined within-scene correlations □ and exclusion count □. The nominal 98.75% exclusion-count interval [□, □] uses 20,000 resamples of the full frame. Each sampled occurrence of an excluded replaceable scene contributes one. Zero is a valid exclusion count. For four or fewer replaceable scenes, report the count and suppress both endpoints. If the replaceable support is unverified, show the interval as unavailable and give the reason. Search and retest readings require all three checkpoints to pass and their respective registered inputs and checks to be available.

### F. Placebo controls and longitudinal error profiles

**Donor, sign and rotation placebos and signed longitudinal error.** Placebo gains are computed separately for the replacement menu and the six native trajectories. For each checkpoint, the donor ratio divides mean placebo headroom on donor-supported scenes by mean headroom under the observed future on the full menu population. Sign and rotation use the full final set for both means. Nonreplaceable scenes contribute structural zeros to eligible replacement summaries. An empty donor pool gives an unavailable donor numerator for that scene. Report numerator and denominator supports separately (□ and □), the ratio □ and its 95% interval [□, □], with seed ratios averaged across passing checkpoints for the combined point estimate. Longitudinal prediction error is predicted minus observed position in metres at 1, 2 and 3 s. Evaluation cells weight scenes equally and training cells weight records equally. Speed strata are below 0.5, 0.5 to below 5, and at least 5 m/s. Missing acceleration is retained in the speed-only totals and excluded from crossed cells. Evaluation mean intervals are 95%. Training summaries are point estimates. Cells with four or fewer distinct supporting units show counts with summaries suppressed.

### G. Corrections, replacement policies and endpoints

**Paired changes in top-1 ADE across final WOMD scenes.** The primary endpoint compares the principal-axis correction (N6) with the cross-fitted baseline correction (C-eval). The key secondary endpoint compares the residual-guided replacement policy with N6. The other endpoints compare residual-guided replacement with C-eval and the training-derived median correction with the native prediction. Endpoint states use their marginal 95% intervals and a margin of 1% of mean native ADE across passing checkpoints. The descriptive contrasts below have their own zero-based interval readings.

**Direction control.** N6 minus M1 compares a stratum-axis correction with a correction along the full predicted residual. Both act on the same scenes with the same step size. The estimate is the mean paired gain difference in mm across all final scenes, including zero differences on inactive scenes. Report scene support □, passing checkpoints □, pooled estimate □, primary 95% interval [□, □], and nominal 98.75% companion interval [□, □].

**Donor control.** M2 minus C-eval measures the incremental gain, in mm, of a policy that substitutes a matched donor residual prediction and reruns the activation gate while retaining the recipient's axis and step size. It describes that policy relative to cross-fitted baseline correction. All final scenes contribute to the paired mean, and scenes where M2 leaves C-eval unchanged contribute zero. Report scene support □, passing checkpoints □, pooled estimate □, primary 95% interval [□, □], and nominal 98.75% companion interval [□, □].

Both controls average passing checkpoints within each scene before resampling. The two levels use the same 20,000 scene resamples for each contrast. An interval touching zero is unresolved. A level-dependent comparison retains its primary reading. Unavailable companion intervals are marked NA with a reason, and an available primary interval and reading are retained. A single-checkpoint band is reported at its own scope.

### H. Prospective forecasts and disclosure

**Forecasts evaluated at their registered scope.** The pooled forecast series uses the applicable passing checkpoints and distinguishes binary events from unscored categorical forecasts. State-dependent forecast bands use 1 − 0.05/3, about 98.33%. The two comparisons with companion bands assess their forecast events separately at the primary and companion levels. Missing required intervals and disagreements across levels have separate unscored statuses. A second forecast series evaluates its applicable individual checkpoints, pairs or directions, with each non-scorable event identified. Outcome tallies and realized categories are □. The disclosure appendix gives the prespecified accompanying text.

### I. Projection-sign replication

**Agreement between projected and realized gain signs for context deletions.** A harmful action has realized gain below −1 mm. The loss-side agreement fraction uses these actions as its denominator and counts those with a negative projected gain. The bound-certified share and sign agreement use actions with absolute realized gain above 1 mm. Primary estimates use the six-mode scoring rule, with probability-winning top-1 and switched versus unchanged mode summaries shown separately. State action counts and distinct supporting scene counts separately. Donor and own-direction summaries share the donor-supported comparison set. Small-cell suppression uses distinct supporting scenes, even when the estimate is an action fraction. Seed summaries are descriptive. With at least two passing checkpoints and the required inputs, the site summary weights those checkpoints equally. Its descriptive 95% intervals use 1,000 resamples with replicate indices aligned for the site calculation. Counts, estimates, endpoints and site reading are □.

## 审阅备注

### 第 0 步与读者解释

1. 派发摘要与相邻 PASS 回执一致。C01–C11 的本地字节与回执相符。三份外部 SKILL.md 均按绑定清单逐份核 SHA 后读取。授权材料未见与派发理由相抵触的原文。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10]
2. 读者先判断同场景差值改变的是方向还是整个策略。N6−M1 固定出手场景与步长。M2−C-eval 描述重新判门的供体策略，可因供体折改变预测模型和出手集合。两条均为登记的描述性对比，论文表注不承接机制归因。[C02][C03][C06][C07]
3. 独立单位、分母与区间术语沿登记约束。场景为配对和重抽单位，checkpoint 是场景内等权预测副本。登记量 145 的候选实现以全体 *n* 调 `addendum_cell`。文中写的是可替换支持下的出版规则，其实际执行边界仍待最终候选核验。[C02][C03][C05][C07]

### 既有表与规格映射

| 表或分面 | 对应登记量与依据 |
| --- | --- |
| A | 001–009、268–269。人口、帧有效性、资格门和原生 ADE。[C03][C04][C07] |
| B | 010–053。符号、有限支持、候选预算及槽位顺序。[C03][C04][C07] |
| C | 054–085、159–162、231。双方向、目标分母、共同支持和补充描述。[C03][C04][C07] |
| D | 086–128。探索地位、逐指标支持、两侧方向和匹配信号门。[C03][C04][C07] |
| E | 129–158。搜索、重测、完整性和三种计数口径。145 的出版判断依已接收白名单。[C02][C03][C04][C05][C07] |
| F | 163–208。菜单、供体、校准前纵向剖面与训练记录。[C03][C04][C05][C07] |
| G | 209–235。臂定义定位 210、219、221、222，配对推断定位 225、228、229。状态与描述读法各沿各自条款。[C02][C03][C04][C07] |
| H | 236–267、270–272。正式状态与预测带分开。附录 A 八条冻结披露沿 v0.3 对照粘贴。[C03][C04][C07] |
| I | 273–286。用已接收空表与逐量索引所载统计、支持和状态。[C03][C04] |

| 分面 | 比较 | 合并 A95 主带 | 合并 A98 旁带 | 读表键 |
| --- | --- | --- | --- | --- |
| G contrast | N6−M1 | 225 | 228 | 同运行、同一比较、pooled 与区间水平。可对账 `descriptive.N6-M1` 的 `A95` 和 `companion.A98`。[C02][C04][C07] |
| G contrast | M2−C-eval | 222 | 229 | 同运行、同一比较、pooled 与区间水平。可对账 `descriptive.M2-C-eval` 的 `A95` 和 `companion.A98`。[C02][C04][C07] |

无合并时，229 可能出现 pooled/A95 的空占位，228 可能无对应行。用完整键和缺失状态识别。单种子带保留其自身层级，不能补合并单元。正文在附录编号尚未排定时采用可替换的表注段落标题。[C02][C03][C04]

### 验收计划

本地检查 `records/check_womd_methods_legends.py` 绑定于 C11，录入计划摘要后运行，记录于 `records/WOMD_METHODS_LEGENDS_CHECK.txt`。反例仅在内存构造。会话扫描脚本绑定于 C12。[C11][C12]

| 任务属性 | 判据来源与检查 | 正例 | 单字段反例 |
| --- | --- | --- | --- |
| 臂角色、估计对象和方向 | v0.3 配对约定、正式接收记录、主表 G。人工逐句复核及脚本核 Methods 和表注方向。[C02][C03][C07][C11] | N6 minus M1 的正值有利于 N6 | 表注反转对比方向 |
| 分母、排除与小格 | 发布白名单的 145 和规格排除条件。对照相邻方法与表注，再查分母标签。[C02][C05][C07][C11] | 以四个可替换场景为小格边界 | 以四个全体场景替换边界支持 |
| 资格、合并、重抽和区间 | 规格共同矩阵与接收记录。核 quantile、方向、来源及失效情况。[C02][C07][C11] | 222 主带、229 旁带，同池同抽样 | 把 222 换为 225，或另一次单改 companion 上端分位 |
| 空白与一致性 | 派发与 r3 空表。核 A–I 覆盖、术语、结果空格与局部引用隔离。[C01][C03][C11] | 结果空位为 □ | 把一个结果格填成观测数 |

### 前提文件与写作技能

| 角色 | 范围及支撑 |
| --- | --- |
| 前提 | 派发、PASS 回执、接收记录和 r3 主表、逐量索引、发布白名单、验收计划。支撑读者解释 1–3 和两条主旁带映射。[C01][C02][C03][C04][C05][C06] |
| 前提 | 指定 v0.3 规格的资格、矩阵、缺失、臂、支持、读法、预测及相关数量行。支撑解释 2–3 和表注 A–H。表注 I 的依据为已接收 r3 文件。[C03][C04][C07] |
| 工具 | research-core、核对纪律 v4、现行 commit_gate.py、本文验收脚本与本会话的 Codex 工具输入扫描，输出 `records/WOMD_METHODS_LEGENDS_SESSION_SCAN.txt`。扫描从本派发的首个核验工具调用起，变量展开与脚本内读写按下列清单补充。[C08][C09][C10][C11][C12] |
| 背景 | r3 验收计划中的历史偏离说明，未采用历史根目录命中的名称或内容作为写作来源。[C06] |

技能目录基准为 `C:/Users/12254/Downloads/nature-skills-main/nature-skills-main/skills`。三份 SKILL.md 和 nature-writing 的 manifest 已按具体路径加载。统计报告依据仍以派发指定登记材料为准。[C08]

- nature-writing 使用 `manifest.yaml`、`static/core/{stance,workflow,output-format}.md`，以及 `static/fragments/task/manuscript.md`、`paper_type/research.md`、`section/method.md`、`language/zh-to-en.md`、`journal/generic.md`（后五项位于 `static/fragments`），另用 `references/method.md`。[C08]
- nature-shared 使用 `core/{reader-workflow,paper-type-taxonomy,ethics,terminology-ledger,main-text-discipline,consistency-sweep}.md`，作为写作和统计技能依赖。[C08]
- nature-statistics 使用 `references/{statistical-reporting,common-failure-modes,figure-statistics,reviewer-checklist}.md`。[C08]

### 未决项

实际通过的 checkpoint 和数量、各格支持、效应与区间端点、状态和结论方向均待正式输出。最终候选的 145 遮蔽边界与实际公开资格尚待审查。混合权重、展表和候选算法的新解释未在本稿引入。S1 附加的投影量公式与完整程序参数不在本轮点名材料内，图注沿已接收定义写分母和层级，公式若需扩写由统筹从登记文本核定。论文最终方法引文和表号由作者按全稿补齐。本轮限定用本地材料，未联网、运行读取器或打开正式结果。[C01][C02][C03][C04][C05][C07]

```claims
C01 | sha | DISPATCH_CL436_WOMD_METHODS_LEGENDS_r2.md | 86cf8ed27708396e1bcbb5a0e5e3a31733e6ea21de1593a19ed2a44f086ba5b2
C02 | sha | GATE_CL436_TABLE_DESIGN_R3.md | 2638a75e2eccd7205e7ff556770deee5ee11f91d9744339a3a41a071c91123ac
C03 | sha | cl436_results_table_design/DESIGN_CL436_RESULTS_TABLES_r3.md | 7df01d2d701b80322b8acd3a58fedfe2f89841f263aa9cf6db8c8d4eb46f351d
C04 | sha | cl436_results_table_design/FIELD_INDEX_CL436_r3.md | ad4abca5867617a0fc68269f4fd83b349460b892aba6c2d0bc711f866de1973c
C05 | sha | cl436_results_table_design/PUBLICATION_FIELD_ALLOWLIST_r3.md | 8a77938f32c2e0196ae57f68486c5382906e3d9d448b29a3e33f99ceba5b55bb
C06 | sha | cl436_results_table_design/records/ACCEPTANCE_PLAN_r3.md | e42228dab5ad7454c02fc97f6f52115f177702ac70ca727269ec125ab9aa9e3c
C07 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C08 | sha | cl436_results_table_design/NATURE_SKILLS_LOCAL_PATHS.sha256 | adb418ef4405ff460898185fe82192dec3c9eac7a463698dd10b033572ea2d4d
C09 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | sha | cl637_reviewer_tools_v4/commit_gate.py | 0a15c9ddda3055962f1b7ccd6771c8f0f96061fa189d3b576ec188ebd8c2b0b6
C11 | sha | cl436_results_table_design/records/check_womd_methods_legends.py | ec4f39de1ce18e4f634d047e1934faacfd4bfbe592b83c501c617a8533ad92e7
C12 | sha | cl436_results_table_design/records/scan_womd_methods_session.py | 25a80e4cb6953d82197cb0edf9ca3896e05040b72111cc35c5bfad366b762e11
```
