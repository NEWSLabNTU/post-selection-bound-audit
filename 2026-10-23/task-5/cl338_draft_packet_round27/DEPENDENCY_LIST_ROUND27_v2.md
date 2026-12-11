# Round 27 v2 · Dependency list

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

A held-out analysis could estimate repeatability of conditional associations on eligible recordings. A matched gate could compare alternative window choices at a specified action rule. Name each policy, target baseline, window population, point or band rule, train/test split, zero-denominator convention, and label-free batch count matching versus a fixed gate for arriving windows. Selecting a reference or stratum after viewing confirmation changes what can be claimed. N6 corrects an output and S chooses a swap. A single random-swap comparator or a common H denominator need not measure the same thing for both. For a rate-matched reference, a raw fold count does not give a matched day-weighted rate. The first draft excludes confirmation unless written into 7b. The old challenger comparisons were superseded. The three current held-out contrasts and any added diagnostics must be identified separately.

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

## Additional original-source checks for the revised options

These checks supplement the option-by-option decision dependencies above. They document the specifications, observed contrasts, open details and wording checks that changed the packet or were explicitly retained.

### Finding 1

Defined C-med’s training and scoring populations, the common F0 ridge specification and separate tuning, S’s calibrated swap output, and N6’s two signed steps and projection gate. Moved the native-oracle caveat next to both output definitions.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:15-18` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52-57` · `cl248_forward_information/SPEC_CL248_v1_1.md:17` · `cl253_swap_information_final_and_cg_f1/code/cl253_run.py:219-236` · `cl253_swap_information_final_and_cg_f1/code/cl253_run.py:262-270` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-49` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-21` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:182` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:187`

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:17`

> - 总体：可替换窗口；其余窗口增量记 0。U 在全部 2,915 个窗口上零扩展、日等权。

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:53-55`

> - v_k：该层训练窗口的残差排成 (n_k, 60) 矩阵（不去均值），取 `numpy.linalg.svd` 的第一右奇异向量，排成 (30, 2)；符号取使 x 分量之和 ≥ 0 的那个；再缩放到 mean_t |v_k,t| = 1。
> - m_k：该层训练窗口 `gate_score(r)` 的中位数（mm）。
> - 对层为 k 的窗口：内积 ⟨r̂, v_k⟩ 按 60 维向量计算；修正 c = (κ · m_k ÷ 1000) · sign(⟨r̂, v_k⟩) · v_k；内积为 0、或该层没有训练窗口时不出手。出手门槛：|⟨r̂, v_k⟩| > τ（P6 网格，分数为这个绝对值）。

`cl248_forward_information/SPEC_CL248_v1_1.md:17`

> | F0 | CL245 R-learn-rep 的 36 列（ctx 18 维、N_w/100、L_w/100、v0、S0 输出摘要 15 列） | 1 |

`cl253_swap_information_final_and_cg_f1/code/cl253_run.py:265-266`

>                 m = allowed[K] & repl
>                 fits[key] = Q.Ridge(X[fs][m], R_of[K][m].reshape(-1, 60), alpha)

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:48`

> - 模式 c：分数 g(p) − g(p + δ)；输出 ŷ_c + δ*（即 S 的输出形式，不保留 N6 的修正）。

### Finding 2

Specified the summary features, clipped standardized inputs, network, weighted sampling, MSE target scaling, optimizer and no gradient clipping. P_diff uses window rows and a difficulty target. The 8,192-row sampling unit for G_direct is an action.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:63` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:88` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:92` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124-134` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:7-12` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:13-20` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:9`

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:88`

> **G_direct 的输入 x(o, i)，111 维**：rank(5)；h(o)、h(i)、h(i) − h(o)、|h(i) − h(o)|（64）；ctx(18)；c(o)、c(i)、c(i) − c(o)、|c(i) − c(o)|（24）。结构来自 Q2 的 `shared120`（`features.py` f34ca786），各列按新链的字段重写，不声称与旧链逐列等价。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:92`

> **标准化**：对每一次拟合、每个策略自己的训练动作表，把 P5 的行权重除以它们的和，用 float64 在整张训练表上（不是在抽出的批上）算加权总体均值与加权总体方差。训练表上标准差小于 1e-6 的列记入掩码，此后对任何输入都输出 0；其余列减去存下的均值、除以存下的标准差，截到 [−10, 10]，再转成模型的数据类型。训练表权重和为 0 时该次拟合停止，不产出模型。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124-128`

> - **网络**：标准化后的输入 → LayerNorm(d) → 线性(d, 64) → SiLU → 线性(64, 32) → SiLU → 线性(32, 1)；d = 111 或 43。结构同 Q2 的 `Ranker`（`train_select.py` 9a20d4d2）。
> - **损失**：均方误差，标签除以 100（dm）；预测分乘回 100 后以 mm 报告。MSE 是固定的，不作为超参数。
> - **样本权重**：动作的权重 = 1 ÷（所在训练日的 recording 数 × 所在 recording 的评估窗口数 × 该窗口的动作数）。每个评估窗口有它在三级聚合里的份量，可替换窗口把这份量平分给自己的动作；不可替换的窗口没有训练行，所以各训练日的权重总和并不相同，等于该日可替换窗口所占的份量。留下的权重在整张训练表上归一，不按日、不按 recording 再归一。它是与零扩展的日等权目标对齐的回归权重，不等于直接最大化 U。（v0.1、v0.2 写"每个训练日的总权重相同"，有误。）
> - **抽样**：训练表的行按 window_id 的 UTF-8 字节序、槽位号、候选 ID 字节序排列。每一步按归一后的权重有放回地抽 8,192 行，批内不再加权。
> - **优化**：AdamW，学习率 1e-3 恒定，β = (0.9, 0.999)，ε = 1e-8，权重衰减 1e-4，FP32；每步一次参数更新。预算网格 T ∈ {1,000, 3,000, 10,000}：一次训练到 10,000 步，在第 1,000、3,000、10,000 次更新之后立即各存一个快照。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:9`

> - 登记 v1.0 P5 把梯度裁剪留到训练脚本冻结时写定。取"不裁剪"。

### Finding 3

Restored the inference the B draft proposes about whether history can predict future proximity. Kept the reviewer-facing limitation outside the table.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:7-12` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38-43`

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38`

> | L3 的 U 明显超过 Δ，L0–L2 不超过 | 支持 (i)：缺的是"未来谁会接近 ego"这一信息，历史预测不了它 |

### Finding 4

Identified F3 versus F1, the common full menu in both S arms, and each of E3–E5. The voting arm can take fewer than the 5% quota if too few windows have a positive flip fraction.

`cl248_forward_information/SPEC_CL248_v1_1.md:17-22` · `cl248_forward_information/SPEC_CL248_v1_1.md:33-38` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:73-84` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:88-116` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:18-29` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-28`

`cl248_forward_information/SPEC_CL248_v1_1.md:18`

> | F1 | F0 + S0 的 6 个原生模态：ŷ_mix − ŷ_0 的 60 维（ŷ_mix = Σ p_k ŷ_0^k，p 归一）；按概率加权的模态离散度（逐时刻 x、y 的加权标准差，60 维）；Top-1 概率；概率熵 | 1 |

`cl248_forward_information/SPEC_CL248_v1_1.md:20`

> | F3 | F1 + 全部合法替换上 δ_a 的同样两组统计（120 维） | 1 + 14 L_w |

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:83`

> - 终点 E1 = S(F3) − S(F1)；E2 = CG(F3) − CG(F1)。

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:95`

> 出手配额 Q = ⌈q · n_rep⌉；按分数从大到小取前 Q 个，并列按 dev 窗口序号小者在前。

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:99-102`

> - **投票臂 V**：分数 f_w；只在 f_w > 0 的窗口中取前 Q 个；动作：Top-1 换成 M[m_vote]，增量 = `corr_gain(r, −(M[m_vote] − M[k0]))`。每窗前向数 1 + 14 L_w。
> - **差距臂 G**：分数 −(p_(1) − p_(2))（概率先按存储的和归一；即差距最小者优先）；动作：Top-1 换成概率第二高的模态 k2（并列取小下标）。每窗前向数 1。
> - q ∈ {0.02, 0.05, 0.10, 0.20}。每格报告两臂对 C-med 的增量与带、出手窗口上的胜率、两臂出手集合的 Jaccard，以及 V − G 的配对差。
> - 终点 E3 = V − G，q = 0.05。

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:106`

> 动作固定为 ŷ_c + 0.5 d_w。出手集合为可替换窗口中分数最大的 Q 个，q = 0.05（另报 0.02、0.10、0.20）。五种分数：

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:111-116`

> 4. rank(g_nat) + rank(g_sw)；
> 5. rank(g_nat) + rank(f)。
> 
> rank 为可替换窗口内的平均秩（`cl240_core.avg_ranks`），值大者秩大。
> 
> - 终点 E4 = 分数 5 − 分数 1；E5 = 分数 4 − 分数 1（q = 0.05 的配对差）。

### Finding 5

Added the direction-only, permuted-residual and sampled-menu controls with their contrasts, bands and the sampled-menu retention denominator.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:61-69` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:55` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:63-69`

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:62`

> - **S_dir(F0)**：只用纯方向档，联合选 (α, τ)。

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:66-67`

> - **S_perm(F0)**（别的窗口的预测）：S(F0) 的打分先验换成另一个窗口的 r̂。配对规则：同一外层折设定下，把与 w 同折、同 P3 速度层的可替换窗口按 dev 序号排成一列，w 用列中下一个窗口的 r̂（最后一个用第一个的）；列长为 1 的窗口不出手并计数。动作集、实现收益、网格与调参同 S(F0)。
> - **S_rand58(F0)**（随机 58 个替换）：每个窗口从自己的 14 L_w 个替换中无放回抽取 min(58, 14 L_w) 个，随机流为 `numpy.random.Generator(numpy.random.PCG64(numpy.random.SeedSequence([20261118, 59, 窗口的 dev 序号])))` 的 `choice`；三个系统用同一批下标。抽出的下标按升序排列后再调用 `best_first`。S 只在这个子集上打分与选择；网格与调参同 S(F0)。每窗前向数 1 + min(58, 14 L_w)。

`cl259_direction_prior_selection_controls/REPORT_CL259.md:55`

> | S_rand58(F0) | +6.815 [+4.041, +9.590] | 甲 | +7.198 [+4.260, +10.136] | 甲 | +7.237 [+4.285, +10.190] | 甲 | +6.011 [+1.393, +10.629] | 甲 |

`cl259_direction_prior_selection_controls/REPORT_CL259.md:66-69`

> | S_dir(F0) − S(F0) | -5.317 [-8.737, -1.898] | 带含 0 → 没有可检出的差别；带下端 > 0 → 只用方向更好；带上端 < 0 → 幅度信息有用 | 带上端 < 0 |
> | S(F0) − S_perm(F0) | +8.065 [+4.974, +11.156] | 带下端 > 0 → 本窗口自己的 r̂ 带来额外收益 | 带下端 > 0 |
> | S_perm(F0) − C-med | -0.445 [-1.214, +0.324] | 带下端 > 0 → 换成别的窗口的 r̂ 之后仍有收益 | 带下端 ≤ 0 |
> | S_rand58 的保留比例 (S_rand58 − C-med) ÷ (S(F0) − C-med) | 0.894 | ≥ 0.8 记为"随机的小菜单基本够" | ≥ 0.8 |

### Finding 6

Paired the influential-window result with the prewritten discount rule, its zero trigger, two-day sensitivity, speed-stratum breadth and both planning decisions.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:29-39` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:35-53`

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:37`

> | 去掉贡献最大的 3% 窗口后的总均值 | ≤ 0 | 不适用 |

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:39`

> 读法：某个对象触发"折扣"，则此后引用它的点值时并列"去掉最大两天后的均值"，留出集的规划用后者；B 触发时，K6 的状态乙按戊对待。都不触发，则点值照原样使用。这些是广度与集中度的标志，不否定加权均值本身，也不说明速度的因果作用。

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:40`

> | 去掉最大两天后的均值 ÷ 全部均值 | 0.8795 | < 0.60 | 不成立 | 0.7735 | < 0.50 | 不成立 |

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:42`

> | C_k > 0 的十分位数 | 7 | < 7 | 不成立 | 7 | < 6 | 不成立 |

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:45`

> | 去掉贡献最大的 3% 窗口后的总均值 | +0.264282 | ≤ 0 | 不成立 | — | 不适用 | — |

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:49-51`

> | 总均值（mm） | +5.118463 | +2.501494 |
> | 去掉最大两天后 38 天的均值（mm） | +4.501925 | +1.935003 |
> | 判定 | 不折扣 | 不折扣 |

### Finding 7

Identified the three estimates as day-equal summaries, 2,432 windows per system, and supplied the amendment’s L ≥ 2 rule, validity exclusions, hierarchy and counts.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:22` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:200-203` · `cl231_policy_stage_real_run/REPORT_CL231.md:1082-1083`

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:22`

> 5. 窗内 Spearman：只在 L_w ≥ 2 的窗口上算（冻结稿 B8 (1) 的字面）。

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262`

>   - Spearman 一律用平均秩；任一变量为常数时记 NA。窗内相关先在窗口算，NA 的窗口不进入汇总，三级聚合只在有效窗口上做，同时报告有效窗口数与有效日数。跨窗口的相关（如 B3 第 1 项）在有效窗口上窗口等权一次计算，不先按日算再平均，并报告有效窗口数。**〔v0.8〕**

`cl231_policy_stage_real_run/REPORT_CL231.md:1082-1083`

> | top1.spearman | 0.009760650752063808 | 0.024639760385767685 | 0.007114780052225436 |
> | top1.spearman 计数 | n_windows 2432, n_days 40 | n_windows 2432, n_days 40 | n_windows 2432, n_days 40 |

### Finding 8

Added the final development fit, freeze and sealing order, four exposure indicators, overlap counts and observational interpretation. The 44 training dates are an overall overlap count. The same-city qualification applies to the training-date stratum.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:10` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:22-32` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23-28`

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164`

> **最终策略（B 线，交给 7b）**：同一程序用在全部 40 天上——五折留出分数选 (T*, τ*)，再在 40 天上拟合，数值 τ* 原样带到 confirmation。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`

> 每个系统：特征代码与列清单的 SHA；标准化参数与常数列掩码；G_direct 与 P_del 的权重；H_cv、G_direct、P_del 各自的 (T*, τ*)（H_cv 没有 T）；强制出手诊断的定义；分析代码。全部在 confirmation 的任何输入被读取之前封存。confirmation 上的动作先全部生成并封存，再连接标签（`STAT_INFERENCE_REGISTRATION_V1.md` §4.2）。A 线在 confirmation 上的做法不在本稿范围内，留到 7b；本稿不授权任何 confirmation 上的拟合或读取。

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:10`

> - 流程：全部开发只在 dev 上做（嵌套 OOF，分折照第一轮的折表）；选定的策略连同权重、阈值、分析代码冻结并打时间戳；然后在从未打开的 confirmation 上运行一次。不在 confirmation 上做任何选择。

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:28`

> - confirmation 的 27 个编号里，26 个在训练集，14 个在 dev；86 个日期里，44 个在训练集，29 个在 dev。

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:143`

> - 追加：把 confirmation 的 vehicle-day 按四个二值标签分层——编号是否在 dev、日期是否在 dev、日期是否在训练集（同城）、编号是否在训练集——报告 U、H̄、J(S0) 的分层值，以及"未见过 − 见过"的差和名义区间。信息量最大的是"编号是否在 dev"（13 个未见，14 个见过）。

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:145`

> - 这些是观察性的比较（不同层的城市和路线构成不同），与第二、三层的干预结果并列解读，不单独下因果结论。

### Finding 9

Removed the recurring omission claims and moved the development-run implication for 05. A single paragraph after the evidence pairs measurement, inference limit, missing comparison and preserved findings for each draft. The separate held-out option remains beside Question 1.

`cl338_draft_packet_round27/PACKET_ROUND27_v1.md:52` · `cl338_draft_packet_round27/PACKET_ROUND27_v1.md:91` · `cl338_draft_packet_round27/PACKET_ROUND27_v1.md:93` · `cl338_draft_packet_round27/PACKET_ROUND27_v1.md:95` · `cl338_draft_packet_round27/PACKET_ROUND27_v1.md:97` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:5-9` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-55` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:12` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38-47` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-16` · `cl340_precheck_round27/GATE_RECORD_ROUND27_v1.md:26` · `cl343_gate_round27_after_precheck/GATE_RECORD_ROUND27_AFTER_PRECHECK.md:34-38`

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-9`

> - 要排除的另一种解释：G_direct 的收益（如果有）只是因为它挑中了难的场景，而不是因为它知道该换哪个对象；"哪些场景有提升空间在种子之间稳定"也可能只是因为难的场景基线误差大、候选多。
> - 本补充说明**不改动**已冻结的策略阶段（登记 v1.0、补充说明 01–04、代码 v1.2）及其任何输出。新增的量都是诊断：不进 θ1–θ4、阳性对照、B*，不带到 confirmation（除非 7b 另行写入）。
> - 写稿时已经看过什么：三颗种子的 oracle 层结果与跨种子相关（含未控制的 Spearman 0.82–0.85）已经看过，所以第 2 节 B1、B3 是事后提出的分析。**策略收益没有任何人看过**：CL231 的 R-own 于 11-16 22:19 结束，执行方报告未打开任何结果；第 1 节与第 2 节 B2 写于看到任何策略收益之前。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:12`

> 本实验是诊断，不是部署方案；只在 dev 上做，不碰 confirmation 与封存集。**写稿时已经看过 CL231 的全部 dev 结果**；本设计是看过结果之后提出的，论文里如实标明。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16`

> 每一级都用与 G_direct 完全相同的训练、阈值选择与嵌套评估程序（策略登记 P5、P6；代码 v1.2 的训练、选择、评估部分一行不改），只在 111 维输入后面追加该级的特征列。

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:47`

> 不需要训练预测器，不需要新的前向。每一级一次策略流程（GPU 上 G_direct 部分约 3 h，CL231 实测的 R-own 约 8.7 h 含全部策略）；五级合计约 12–15 h 计算时间，可与 WOMD 训练共卡。L3 需要一次 dev 未来位置的读取与特征生成。

`cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15`

> - 第 1 条：选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。噪声对照（CL286）是已冻结登记的执行，不在此列。

### Finding 10

Specified both action-rate denominators, re-aggregation and counts on conditional support, common support for realization ratios, and propagation of undefined system ratios. CL240 reports both aggregations. Its 0.7764 is the ratio of means, while 0.7775 is the mean ratio.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-182` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:187-188` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md:13-15` · `cl231_policy_stage_real_run/REPORT_CL231.md:217` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:19` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:53-55`

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175`

> - 每个量按系统分别报，另报三系统的算术平均。任一系统的值为 NA 时，平均记 NA，不丢掉该系统。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:177`

> - 条件均值（只在某个窗口子集上的均值）：先定出窗口集合，再在每个 recording 内对留下的窗口取平均，在每天内对留下的 recording 取平均，最后对留下的天取平均，并报告留下的窗口数、recording 数、天数。集合为空时条件均值、份额、分位数、最小值都记 NA；U、动作率与零扩展的分量仍为 0。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:181-182`

> 2. 动作率：出手窗口数 ÷ 评估窗口数，以及出手指示量的全部窗口日等权均值。
> 3. regret 与兑现比值。替换类策略对 H̄（替换 oracle）；P_del 对 H̄^del（删除 oracle，冻结稿 B1）。P_del 的 U ÷ H̄ 若列出，标明是跨动作空间的尺度比较。比值都是均值之比；分母为 0 记 NA。

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:187`

> 8. 两个窗口域：全部评估窗口（主）；只在可替换窗口上的条件均值（第 1、3、4 项并列给出，分子与 oracle 分母用同一窗口域）。

`cl240_placebo_truth_and_round2/REPORT_CL240.md:19`

> | ρ_pl = H̄′(供体) ÷ H̄ | 0.7895 | 0.7859 | 0.7570 | 0.7764（0.7775） |

`cl240_placebo_truth_and_round2/REPORT_CL240.md:55`

> 4. **三颗平均的比值**（ρ_pl、W̄′ ÷ W̄）有两种算法，两种都报：主列是"三颗平均的 H̄′ ÷ 三颗平均的 H̄"，括号内是"三个比值的平均"。读法第 6 节的阈值没有说用哪一种，本报告不选。

### Finding 11

Left the binary-label/continuous-score assignment and AUC weighting open, as in the draft.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:51` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:55`

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:51`

> B2. **策略出手与难度**（每个系统，可替换窗口）：G_direct 的出手指示量对 J_w(S0) 的 AUC；按 J_w(S0) 五分位分层的 U、H̄ 与兑现比（点值）。

### Finding 12

Specified the top-n rule’s dependence on the full batch’s decisions and scores, its independence from labels, and the advance gate needed for individual arrivals.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-32` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:24`

> 记 n_a 为 G_direct 主版本在外层折 a 实际出手的窗口数。

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:26`

> | 参照 | 在哪些窗口出手 | 执行什么动作 |

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`

> 每个系统：特征代码与列清单的 SHA；标准化参数与常数列掩码；G_direct 与 P_del 的权重；H_cv、G_direct、P_del 各自的 (T*, τ*)（H_cv 没有 T）；强制出手诊断的定义；分析代码。全部在 confirmation 的任何输入被读取之前封存。confirmation 上的动作先全部生成并封存，再连接标签（`STAT_INFERENCE_REGISTRATION_V1.md` §4.2）。A 线在 confirmation 上的做法不在本稿范围内，留到 7b；本稿不授权任何 confirmation 上的拟合或读取。

### Finding 13

Identified the 17% result as mean headroom across two separately evaluated rotations.

`cl240_placebo_truth_and_round2/REPORT_CL240.md:71-73` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:157-167`

`cl240_placebo_truth_and_round2/REPORT_CL240.md:73`

> 10. e′_t 绕原点逆时针旋转 90°，即 (x, y) → (−y, x)；旋转 270° 即 (x, y) → (y, −x)。两者各算一次 H′_w、W′_w 后取平均。

`cl240_placebo_truth_and_round2/REPORT_CL240.md:162`

> | ρ（符号翻转） | 0.7464 | 0.7191 | 0.6722 | 0.7100（0.7126） |

`cl240_placebo_truth_and_round2/REPORT_CL240.md:167`

> | ρ（旋转） | 0.1904 | 0.1709 | 0.1614 | 0.1733（0.1742） |

### Finding 14

Kept both decision questions and both standing questions. The five-sentence cap covers reasons only. Listed alternatives and any proposed alternative require specifications and consequences. The missing-facts list is outside both caps.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:37-42` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:52-57` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:95-102` · `cl343_gate_round27_after_precheck/DISPATCH_CODEX_REVISE_PACKET_ROUND27_v2.md:23-25`

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51`

> - `PACKET_ROUND<n>_v1.md`: the packet, in English, self-contained, with an answer format (choice, reason in at most five sentences, the change-condition fact, then the missing-facts list; a word limit).

`cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:42`

> - **Also ask:** what each option could and could not establish for the paper.

`cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:57`

> - **Also ask:** what each option could and could not establish.

### Finding 15

Identified the 1% margin as a provisional operational reference and bounded the practical interpretation of a crossing.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71-74`

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:73`

> | Δ 的形式 | Δ（mm）= 0.01 × dev 上按 vehicle-day 等权计算的 S0 Top-1 ADE 均值。只用 S0 基线，在查看任何策略收益之前计算并固定；θ 仍是绝对 mm 效应；1% 是暂定的操作性参考，不是通用的实质收益标准。保守因子 c 及其规则在策略结果解盲前确定 | 11-03 16:40 第 5 条 |

### Finding 16

Rechecked the dated rulings. Both v1 chronology passages are retained verbatim. The initial drafting dispatch’s description conflicts with the dated originals.

`cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:15-21` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-9` · `cl231_policy_stage_real_run/REPORT_CL231.md:93-98` · `cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md:9-17` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:7-12` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:27`

`cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:18-19`

> > * 跨种子相关和策略增益都做一次条件分析：控制基线误差 S0 ADE 和超出容量的车辆数 N−K 之后，看还剩多少。
> > * 加一个只用"预测难度"做决策的参照策略。这一项要进登记才能算数，所以只能放进后续的补充说明，不能改动已冻结的策略阶段。

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:9`

> - 写稿时已经看过什么：三颗种子的 oracle 层结果与跨种子相关（含未控制的 Spearman 0.82–0.85）已经看过，所以第 2 节 B1、B3 是事后提出的分析。**策略收益没有任何人看过**：CL231 的 R-own 于 11-16 22:19 结束，执行方报告未打开任何结果；第 1 节与第 2 节 B2 写于看到任何策略收益之前。

`cl231_policy_stage_real_run/REPORT_CL231.md:97`

> - 第一次查看策略收益是 2026-11-17 09:16（+08:00），在三次运行结束、取回文件并核对 SHA 与 CONFIG 之后。运行期间只看过进度行（步骤名、用时、内存）与驱动状态。

`cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md:9-11`

> ## 09:33（原文照录）
> 
> > 同意A+B

### Finding 17

Rephrased the three equal-weight levels from the registration. The prior response was used solely to check wording. The packet gives no respondent attribution.

`cl291_external_view_round20/response_codex/RESPONSE_ROUND20.md:3` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:7` · `cl343_gate_round27_after_precheck/GATE_RECORD_ROUND27_AFTER_PRECHECK.md:34`

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71`

> | 聚合 | 窗口差值先在 recording 内平均 → 同一 vehicle-day 的 recording 均值再平均 → vehicle-day 等权 | `F1_SPEC_v1.md` §1（协议第 227–229 行） |
