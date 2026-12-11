# Round 27 · Dependency list

Internal drafting record. Each section identifies the decision it bears on, the original sources and the rule text used to check the packet. Source ranges are one-based. Quoted text retains the language of the original.

## Decision status and the two independent commitments

The lead’s 15:46 disposition is provisional for 05 and B only. The exposure work and non-ego registration provide the boundaries of the separate commitments. Independent review precedes the exposure freeze. Retraining waits for the third WOMD seed. The 00:26 record qualified the earlier interpretation of the retraining decision, 00:31 confirmed its scope and sequence, and 09:40 made the selector layer optional. This chronology keeps a held-out adaptation from implicitly authorizing an unlock.

`cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:24-28` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1553_option_C_and_round27.md:7-8` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1553_option_C_and_round27.md:23` · `cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:15-21` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0016_0021_noise_controls_and_retraining.md:24-29` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0026_four_layers_and_backup.md:14-21` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4-10` · `cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md:4-10` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:45-54` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md:9-18`

`cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:48-51`

> 1. **暴露检验：做。** 共同观察普查与安慰剂校准可先做；设计先送独立复审再冻结；重训等 WOMD 第三颗种子训完。
> 2. **非自车实验：做。** 照已冻结的登记。
> 3. **策略补充说明 05：** 不单独在 dev 上做，条件分析并进留出集报告。
> 4. **信息上界实验 B：** 不做。

`cl336_rulings_rounds25_26/RULINGS_2026-11-19_1553_option_C_and_round27.md:23`

> 3. **nuPlan 待办第 3、4 项**（策略补充说明 05、信息上界 B）合成第 27 轮问询，照现行规程：Codex 起草，独立预审，审查方把关。问询回来之前，记录照 15:46 的写法。

`cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:10`

> 3. "这三项"指审查方 00:26 之后列出的三项，全部确认：交叉重训只在拉斯维加斯做；先做一对种子、按精度规则决定是否追加；confirmation 的解锁排在暴露检验 dev 部分之后。

`cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md:9-10`

> 2. 暴露检验第三层（选择器暴露）降为可选。
> 3. confirmation 照登记跑一次，排在暴露检验 dev 部分之后。

`cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md:11-12`

> 1. 这是看过三颗种子自车 dev 结果之后提出的**补充实验**，不是原登记的确认性检验：不改变 θ1–θ4，不触碰 confirmation 或 sealed，只在 dev 上做；结论只到 oracle 层，不检验非自车的决策时可兑现性。
> 2. **是否执行不取决于策略阶段的结果**：本登记冻结后，计算在策略阶段结束后进行。"策略阶段结束"指策略阶段真实标签结果的报告交付之时；策略阶段若因任何原因中止，本实验仍照常执行。除第 7 节的停止条件外，不因任何结果取消、扩大或改变。

## Original comparison and reporting contract

The denominator for the positive control is all windows with zero extension. The action, outcome, hierarchical weights, folds, strict threshold and interpretation of Δ apply to decisions about both items. The four parameters and the descriptive B* have separate purposes. First-round gains fix the numerical-only branch of 05. The before/after boundary is the first viewing of policy gains, not the end of computing the OOF actions.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:8` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70-74` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:267-271` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:409` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:13-15` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:35-44` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:48-58` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:98-119` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-196` · `cl231_policy_stage_real_run/REPORT_CL231.md:87` · `cl231_policy_stage_real_run/REPORT_CL231.md:93-111` · `cl231_policy_stage_real_run/REPORT_CL231.md:208-215` · `cl231_policy_stage_real_run/REPORT_CL231.md:1082`

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194`

> **阳性对照** [已裁定 11-13 18:06]：取 {S0, R_swap, H_cv, G_direct, P_del} 各自的三系统平均、全部窗口 U 的最大值；严格大于冻结的 Δ 才通过，相等不通过。H_cv（调阈值版）、G_direct、P_del 用嵌套 OOF 动作，R_swap 用精确期望，S0 为 0。G_rank、强制出手诊断、H_cv 的 τ = 0 版本不计。某个策略或系统拟合失败时，评估记为未完成，不得略去后照常判定。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:196`

> **B*** [已登记：V1.2 §4.4；`F1_SPEC_v1.md` §1 定其为描述性]：在 {S0, R_swap, H_cv, G_direct} 中取 development matched（40 个 recording）上三系统平均的日等权 Top-1 ADE 最小者，用嵌套 OOF 动作；严格相等时按此名称顺序。只作描述性比较。

`cl231_policy_stage_real_run/REPORT_CL231.md:97`

> - 第一次查看策略收益是 2026-11-17 09:16（+08:00），在三次运行结束、取回文件并核对 SHA 与 CONFIG 之后。运行期间只看过进度行（步骤名、用时、内存）与驱动状态。

`cl231_policy_stage_real_run/REPORT_CL231.md:111`

> **阳性对照**：values S0 0.0、R_swap −1.3268731740276534、H_cv 0.5313456956234818、G_direct −1.5765848614085816、P_del −1.0058710909463209；max 0.5313456956234818，Δ 3.1852250056378315，status `fail`，incomplete_reason `[]`。**B*** = H_cv（matched 40 个 recording 上三系统平均 Top-1 ADE：H_cv 300.695，S0 302.058，R_swap 303.398，G_direct 303.791）。

## Choice 1 · Run 05 as drafted on development

The reviewer drafted 05 under the pre-result mandate. P_diff is a window-level difficulty learner. Its target is native error, distinct from G_direct’s action gain. Preserve the proposed 3,000-step versus inner-selected budget decision, the rate-match versus separate-threshold decision and the review-before-freeze question. Report its held-out rank quality. It is the gate alone in D1/D2 that depends on predicted difficulty. D1 borrows the learned action, D2 and D3 use a uniform expectation. Use the same fold count and deterministic tie-break, zero extension and paired window/action substitutions. The original development numbers can test descriptive associations, but the registered numerical-only fallback prevents a gate- or action-superiority reading here.

`cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:16-21` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-42` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:57-61` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:84-92` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:98-109` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:122-129` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:147-166` · `cl231_policy_stage_real_run/REPORT_CL231.md:208-214`

`cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:18-19`

> > * 跨种子相关和策略增益都做一次条件分析：控制基线误差 S0 ADE 和超出容量的车辆数 N−K 之后，看还剩多少。
> > * 加一个只用"预测难度"做决策的参照策略。这一项要进登记才能算数，所以只能放进后续的补充说明，不能改动已冻结的策略阶段。

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:15-20`

> - 输入（20 维，只有窗口级的量，不含任何动作级特征）：登记 P3 的 ctx（18 维）、N_w ÷ 100、L_w ÷ 100。
> - 目标：该系统的原生误差 J_w(S0)（Top-1 ADE，mm，除以 100）。
> - 训练行：每个可替换窗口一行，权重为它在三级聚合里的份量。
> - 网络、损失、优化器、标准化、样本抽取、种子派生规则与 G_direct 相同（登记 P5；输入维数 d = 20）。预算固定取 T = 3,000 步，不调 [待裁定]。
> - 嵌套方式：对每个外层折 a，在其余四折的天上拟合，给折 a 的可替换窗口打分。没有阈值要选，所以不需要内层折。
> - 另报它的留出预测质量：预测难度与 J_w(S0) 的 Spearman（可替换窗口，各外层折合并）。

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:24-32`

> 记 n_a 为 G_direct 主版本在外层折 a 实际出手的窗口数。
> 
> | 参照 | 在哪些窗口出手 | 执行什么动作 |
> |---|---|---|
> | D1 难度门 + G_direct 的动作 | 折 a 的可替换窗口里预测难度最高的 n_a 个（并列按 window_id 字节序） | 该折 G_direct 模型在该窗口排第一的动作 |
> | D2 难度门 + 随机替换 | 同 D1 | 该窗口全部合法替换收益的均值（精确期望） |
> | D3 G_direct 的门 + 随机替换 | G_direct 实际出手的窗口 | 同 D2 |
> 
> n_a = 0 的折，三个参照在该折都是 0。

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:36-42`

> - 每个系统与三系统平均：U(G_direct)、U(D1)、U(D2)、U(D3)（全部窗口、零扩展、日等权，带登记的名义带），以及
>   - **选窗的价值** = U(G_direct) − U(D1)：动作相同、出手数相同，只换了选窗方式；
>   - **选动作的价值** = U(G_direct) − U(D3)：窗口相同，只换了动作；U(D1) − U(D2) 是难度门下的同一个量。
> - 读法（事先写定）：
>   - 选窗的价值的名义带含 0：不能说 G_direct 的选窗优于按难度选窗。
>   - 选动作的价值的名义带含 0：不能说 G_direct 知道该换哪个对象。
>   - G_direct 的三系统平均 U 没有超过 Δ 时，上面两条只列数值，不解读。

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:59-61`

> 1. P_diff 的预算固定为 3,000 步（建议），还是照 G_direct 的程序在内层选。
> 2. D1–D3 的出手数用 G_direct 的实际出手数对齐（建议），还是各自按登记的选择准则选阈值。
> 3. 本补充说明冻结前是否送跨家族复审（建议与训练暴露检验设计一并送）。

## Choice 1 · Control native error and excess count

B1 residualizes both sets of headroom ranks on both error ranks and L, then checks stratification with a cell-size threshold. Cross-seed correlations use replaceable windows and equal window ranks. The frozen B5 bins have a separate L=0 level absent from this support. Under B2 the realized error is used to describe firing, never as a prospective input. The written B2 does not jointly adjust policy gain for both covariates requested by the lead. B3 gives marginal rank correlations. All three B analyses are point-only; B1/B3 already had unadjusted oracle evidence. Separate port precedent describes coincident cuts, constant ranks and empty support but does not settle the nuPlan adaptation.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:44-55` · `cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:16-19` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:318-324` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:36-40` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-189` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:127-132`

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:46-55`

> B1. **跨种子 H 的稳定性，控制难度与候选数之后**。每对种子、可替换窗口上：
>   - 偏相关：把 H_a、H_b 与协变量 J_a(S0)、J_b(S0)、L_w 各自转成平均秩；H 的秩对三个协变量的秩（含截距）做最小二乘，取残差；报告两组残差的 Pearson 相关。
>   - 分层：按 (J_a(S0) + J_b(S0)) ÷ 2 的五分位 × L_w 的 B5 切点分格；格内算 H_a 与 H_b 的 Spearman，按格内窗口数加权平均；少于 30 个窗口的格不计，并报告被排除的窗口数。
>   - 与未控制的值（0.851 / 0.830 / 0.823）并列。
> 
> B2. **策略出手与难度**（每个系统，可替换窗口）：G_direct 的出手指示量对 J_w(S0) 的 AUC；按 J_w(S0) 五分位分层的 U、H̄ 与兑现比（点值）。
> 
> B3. **H 与难度**（每颗种子，可替换窗口）：Spearman(H_w, J_w(S0)) 与 Spearman(H_w, L_w)。
> 
> 全部只报点值，属描述性分析；论文里标明 B1、B3 是事后提出的。

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:320`

> - **按 L_w**：四层——L_w = 0；1–26；27–52；≥ 53（A6 的三分位点，来自只读场景历史的计数）。

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:129-130`

> - 偏相关：把 H_a、H_b 与协变量 E_a、E_b（各自的原生误差）、L（截断外候选数）各自转成平均秩；H 的秩对三个协变量的秩（含截距）做最小二乘，取残差；报告两组残差的 Pearson 相关。
> - 分层：按 (E_a + E_b) ÷ 2 的五分位 × L 的三分位分格；格内算 H_a 与 H_b 的 Spearman，按格内窗口数加权平均；少于 30 个窗口的格不计，并报告被排除的窗口数。

## Choice 1 · Adapt to confirmation or to N6 and S

A held-out analysis could estimate repeatability of conditional associations on eligible recordings. A matched gate could compare alternative window choices at a specified action rule. Name each policy, target baseline, window population, point or band rule, train/test split, zero-denominator convention, and retrospective count match versus transport of a fixed threshold. Selecting a reference or stratum after viewing confirmation changes what can be claimed. N6 corrects an output and S chooses a swap. A single random-swap comparator or a common H denominator need not measure the same thing for both. For a rate-matched reference, a raw fold count does not give a matched day-weighted rate. The first draft excludes confirmation unless written into 7b. The old challenger comparisons were superseded. The three current held-out contrasts and any added diagnostics must be identified separately.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-9` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:24-42` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-21` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52-57` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23-28` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:233-238`

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:8`

> - 本补充说明**不改动**已冻结的策略阶段（登记 v1.0、补充说明 01–04、代码 v1.2）及其任何输出。新增的量都是诊断：不进 θ1–θ4、阳性对照、B*，不带到 confirmation（除非 7b 另行写入）。

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:37-38`

>   - **选窗的价值** = U(G_direct) − U(D1)：动作相同、出手数相同，只换了选窗方式；
>   - **选动作的价值** = U(G_direct) − U(D3)：窗口相同，只换了动作；U(D1) − U(D2) 是难度门下的同一个量。

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:53-55`

> - v_k：该层训练窗口的残差排成 (n_k, 60) 矩阵（不去均值），取 `numpy.linalg.svd` 的第一右奇异向量，排成 (30, 2)；符号取使 x 分量之和 ≥ 0 的那个；再缩放到 mean_t |v_k,t| = 1。
> - m_k：该层训练窗口 `gate_score(r)` 的中位数（mm）。
> - 对层为 k 的窗口：内积 ⟨r̂, v_k⟩ 按 60 维向量计算；修正 c = (κ · m_k ÷ 1000) · sign(⟨r̂, v_k⟩) · v_k；内积为 0、或该层没有训练窗口时不出手。出手门槛：|⟨r̂, v_k⟩| > τ（P6 网格，分数为这个绝对值）。

`cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:24-28`

>    - nuPlan 留出集以 N6 − 校准为主，S − N6 为关键次要。
>    - 三个新对比都配带：N6 − 校准、S − N6、S − 校准。冻结的两条名义 98.75% 带（日级分层学生化带与车辆 ID / 日期双向聚类带）照原写法延伸到这三个对比，标"名义、对这些对比未验证"。措辞照四种情形的规则，按较宽的那条带定，不用显著性、p 值、置信区间的说法。
>    - 第二轮草稿原来的主终点（挑战者对原生的总收益）与次要终点（挑战者 − G_direct）作废。
>    - H_cv、G_direct、P_del 只作描述；冻结的四参数族不动；只读一次。
>    - 解封前要冻结的内容见两份回答。暴露检验的 dev 部分照 11-17 00:31 的确认，须先完成。

## Choice 1 · Drop and disclose, or substitute a narrower diagnostic

Disclosure can preserve the mandate, timing, failed original gate and subsequent policy changes. It supplies no estimate of adjusted seed agreement, difficulty prediction quality, matched gate value, or action value. A subset such as B1 alone would answer a conditional headroom question while leaving the related selection counterfactuals open. Concentration identifies influential weighted gains and does not measure those counterfactuals. Keep those limitations separate from the result for the frozen four parameters.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-9` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:34-55` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:16-20` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:39-53` · `cl231_policy_stage_real_run/REPORT_CL231.md:102-111` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57`

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:42`

>   - G_direct 的三系统平均 U 没有超过 Δ 时，上面两条只列数值，不解读。

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:53-55`

> B3. **H 与难度**（每颗种子，可替换窗口）：Spearman(H_w, J_w(S0)) 与 Spearman(H_w, L_w)。
> 
> 全部只报点值，属描述性分析；论文里标明 B1、B3 是事后提出的。

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:45`

> | 去掉贡献最大的 3% 窗口后的总均值 | +0.264282 | ≤ 0 | 不成立 | — | 不适用 | — |

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:53`

> A 的去 3%：值不为 0 的窗口 2206 个，去掉 67 个。

## Choice 2 · Run B as drafted

B was authorized after unblinding. Its learner, budgets, nested evaluation, gate, action choice, information sets, eligibility, outputs and paired comparisons are essential to its interpretation. It is a development diagnostic. Cached swap outputs lower retrospective cost but do not lower the deployment forward count. L3/L4 depend on true ego-relative geometry; deciding not to supply the ego error directly does not remove that dependence. The draft permits consideration of a deletion version, leaves feature definitions and pre-freeze review open and gives a compute estimate. A repeated dev comparison does not supply held-out performance, causal proof of interaction or an architecture-independent information ceiling.

`cl231_policy_stage_real_run/REPORT_CL231.md:93-97` · `cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md:3-17` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:3-28` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:30-53` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:122-129` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:145-160` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-189` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:200-203` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md:11-17` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:3-4` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:456`

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:12`

> 本实验是诊断，不是部署方案；只在 dev 上做，不碰 confirmation 与封存集。**写稿时已经看过 CL231 的全部 dev 结果**；本设计是看过结果之后提出的，论文里如实标明。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16`

> 每一级都用与 G_direct 完全相同的训练、阈值选择与嵌套评估程序（策略登记 P5、P6；代码 v1.2 的训练、选择、评估部分一行不改），只在 111 维输入后面追加该级的特征列。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:20-28`

> | L0 | 无（即 G_direct） | 是 | — |
> | L1 | 预测器在 S0 下的输出 | 是（一次前向，部署时本来就有） | S0 下 Top-1 模态概率、各模态概率的熵、6 个模态终点的离散度；o 与 i 在锚点帧到 S0 Top-1 预测轨迹的最小距离 |
> | L2 | 预测器在该动作下的输出（不含真值） | 是，但要做与 oracle 同样多的前向 | 该动作下的输出与 S0 输出之差：Top-1 轨迹的平均位移、Top-1 模态是否改变、模态概率的 L1 差、熵的变化 |
> | L3 | 其他对象的真实未来（不含 ego 的未来） | 否（特权信息） | o 与 i 各自真实未来 3 s 内与 ego **真实**未来轨迹的最小距离与发生时刻；o、i 在未来是否有效 |
> | L4 | L2 与 L3 合并 | 否 | L2 与 L3 的列 |
> 
> - L2 用的是账本里已有的每个动作的完整输出（`traj`、`probs`；CL182 的 store 由它们重算，已核），不需要新的前向。
> - L3 用到 ego 与其他对象的未来位置，属于 dev 真值读取，照规则走 `check_split` 并记访问日志。ego 的真实未来只用来算距离特征，不把 ego 的误差或任何收益标签放进特征。
> - 不设"直接给 ego 的真值"这一级：那就是 oracle 本身。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:32`

> 每一级、每个系统与三系统平均：U（带）、出手率、出手动作中有害的比例、兑现比 U ÷ H̄、窗内预测分与实际收益的 Spearman（P8 E-sel 同一定义）、出手窗口上预测均值对实际均值。另报强制出手版本（阈值 −∞）的 U，以区分"会不会选窗"与"会不会选动作"。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:47`

> 不需要训练预测器，不需要新的前向。每一级一次策略流程（GPU 上 G_direct 部分约 3 h，CL231 实测的 R-own 约 8.7 h 含全部策略）；五级合计约 12–15 h 计算时间，可与 WOMD 训练共卡。L3 需要一次 dev 未来位置的读取与特征生成。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:51-53`

> 1. 各级追加列的具体定义（第 1 节为草案）。
> 2. 是否只用 G_direct 的程序（建议），还是同时跑 P_del 的同级版本。
> 3. 冻结前与噪声对照、暴露检验、补充说明 05、WOMD 补充说明 04 一起送跨家族复审（建议）。

## Choice 2 · Reduce levels

L0 anchors the original learner. L1 addresses access to one native forward, L2 to action-output changes, L3 to privileged geometry, and L4 to the combination of L2 and L3. Preserving the common outcome, fits and folds gives a paired contrast. Omitting a matched level removes its direct incremental comparison. In particular, a successful L4 alone cannot separate geometry and swap outputs. A null or imprecise result can reflect the learner, and the point crossing Δ alone does not meet B’s lower-bound criterion. The draft gives four indicative patterns; it supplies no exhaustive ordering for overlaps or mixed results. Removing levels can reduce compute and, if both privileged levels go, avoid the new raw-future feature read.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16-28` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:30-53` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:200-203`

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38-43`

> | L3 的 U 明显超过 Δ，L0–L2 不超过 | 支持 (i)：缺的是"未来谁会接近 ego"这一信息，历史预测不了它 |
> | L3 也不超过 Δ，L2 或 L4 明显超过 | 支持 (ii)：空间主要绑定在预测器自身的反应上 |
> | L1 明显超过 Δ | 可部署的低成本信息就够；作为后续 C 轮登记的依据，本轮不主张部署收益 |
> | 全部不超过 Δ | 在这个学习程序下，连特权信息也学不到；须先检查学习程序本身（例如用 L4 在训练集内的拟合度），不能直接归因 |
> 
> "明显超过"= 三系统平均 U 的名义带下端 > Δ；只有点值超过记"点值超过"，不下结论。各级之间的配对差另报（先逐日平均再重抽）。

## Choice 2 · Drop and disclose, or propose a distinct comparison

Disclose the after-result origin, the superseding development decision and the questions already addressed. The donor experiment changes the target and re-maximizes. CL253 tests three specific uses of swap-output information. CL259 compares entire policies. CL290 tests ordered overrides and includes direction and donor controls. These findings constrain explanations but do not produce B’s matched levels, including the privileged feature contrasts. Reopening development on the closed line needs an explicit change in scope. A different study should name the unmeasured contrast, expected paper claim and information boundary. Merely relabeling these studies as L0–L4 would give unobserved comparisons the status of results.

`cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md:11-17` · `cl240_placebo_truth_and_round2/RULINGS_2026-11-17_1037_1040_round2_start.md:15-17` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-32` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:49-55` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:11-21` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:206-212` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:131-151` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:16-29` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:19-35` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:37-53` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-60` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:32-46` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:62-85` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57`

`cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:51-53`

> - ρ_pl ≥ 0.85（三颗平均）：H 的大部分只要有一个同样大小、同样形状的误差就能取出来，与本窗真实的未来无关；"事后空间主要是对结局取最大"。此时可兑现的收益上界取决于误差方向能否在决策时预测（第二轮登记的 S1）。
> - ρ_pl ≤ 0.60：存在与真实未来对齐的结构，量级为 H̄ − H̄′；选择器的表示与学习是主要矛盾。
> - 介于两者之间：两部分都有，照实报告比例，不用上面任何一句。

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:150`

> - **关闭**：五个终点全部为丙或丁。结论写成"在 AutoBot、nuPlan dev 上，线性特征、投票、门槛三种使用方式下，换对象的前向相对一次前向都没有 ≥ Δ 的可兑现增量"；有终点为丙时加一句"其中某某可检出但小于 Δ"。范围仅限这三种使用方式、这一个模型与数据集。

`cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:29`

> E1–E5 的三系统平均状态对应规格 6.1 三个条件中的：**五个终点全部为丙或丁**。

`cl290_own_swap_override/part1/REPORT_CL290_PART1.md:64`

> - 带到留出集的默认规则（设计第 3 节，机械套用）：N6 带；一次前向臂换成 T1（条件：E2 带下端 > 0）：否；带 T2（条件：E1 按读出的状态为甲、乙或戊）：否。

`cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15`

> - 第 1 条：选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。噪声对照（CL286）是已冻结登记的执行，不在此列。

## Review precedents, costs and access

Frozen policy addenda 01–04 preserve the main family. They qualify conditional bands, fix training details, bind real-label inputs to an authorized run and add separately labeled development diagnostics. The CL253 review identified a native-mode voting test that needed distinct modes. CL259 review distinguished training residuals from label-free scoring and flagged a donor-selection leak if scored native error chose the menu; the final specification uses speed rank. The latter reasoning matters when separating a predicted-difficulty gate from a retrospective realized-error stratum. Neither adjacent review adjudicates 05 or B. For B, count numbered access records and cite the split-check rule without reproducing log entries.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md:11-17` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:3-10` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_03.md:3-8` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:3-7` · `cl255_codex_review_cl253_cl254/REVIEW_CODEX_CL253_CL254.md:9` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:3-7` · `cl260_codex_review_cl259/REVIEW_CODEX_CL259_v1_1.md:1-5` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52-57` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:26-28` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:3-4` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:456`

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md:15`

> 窗口域随系统不同的条件均值（第 9 项在出手窗口上的预测均值、实现均值及两者之差，以及任何以"该系统出手的窗口"为域的条件均值）：名义的重抽带只按系统分别给出；三系统的算术平均只报点值，不附带。任一系统的条件均值为 NA 时，平均记 NA（原规定不变）。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_03.md:5`

> - 内容：策略流程代码由 v1.0 改为 v1.1，冻结记录 `T5\cl162_policy_pipeline_code\FREEZE_RECORD_v1_1.md`。改动只在读表入口 `cl162/labels.py`：v1.0 只接受合成标签，没有接入真实标签的路径；v1.1 增加真实标签的路径，并以点名单张表的解锁文件把它限定为一次运行。特征、拟合、阈值选择、嵌套评估、报告的代码逐字节不变，因此登记的分析没有任何改动。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:6`

> - 依据：用户 2026-11-16 08:51 裁定（`RULINGS_2026-11-16_0851_label_variants_and_nonego.md`，4ff820e1907c219a3a9ec2a01ee9e034e1af5cb04a06313af7162245940e8970）；CL223 外部意见（07fbaeb8722cfc1ef12c407dd98e095db5bf1421247ce4c00ddc6d526d30646a）；CL226 复审。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:27`

> - L3 用到 ego 与其他对象的未来位置，属于 dev 真值读取，照规则走 `check_split` 并记访问日志。ego 的真实未来只用来算距离特征，不把 ego 的误差或任何收益标签放进特征。
