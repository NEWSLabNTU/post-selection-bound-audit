# 三个 WOMD 新模型与第二个 nuPlan 留出格的读前判读表

Tier 1 - 解释若混淆终点会改变论文结论。以原登记、实际过门名单和各格正式汇总为准。
Action: none

记录时钟为 2026-12-20 23:41:00 +08:00。我尚未见这三格主读数或 Wayformer 留出结果。本件提前列明我会如何读数，属于主线分析备忘。未改合同、补授权或改任何程序，不是另一次预注册。此前看过两种架构的结果，也看过 AutoBot 留出结果。三模型共用 WOMD 情景，这是一种新架构上的事前预测检验，不能声称用了三个独立新测试集。[C35][C43][C47][C49][C59][C157][C168][C170][C193][C194]

## 先读原终点，保留每个模型的方向和分辨率

| 问题 | 读法与能改变结论的结果 |
|---|---|
| 资格 | 先列三个注册实例的原门、共同支持、参与均值名单、配对与缺格。三颗路径先收齐各自状态。按本模型协议处理不足三颗。R3 两颗通过则每处写明三过二，一颗只报该颗、不给合并状态，零颗只报门与归档。不得只挑好看的颗。[C170][C193][C194] |
| 主终点 W4 | 同信息一次前向修正相对评估折校准的改善。下端为正支持该模型下有改善。上端小于零则该实现更差。跨零保留方向未定。先核 W3、B−W3，比较训练校准时另用同支持的直接差，不能用两条边际带相减作检验。[C59][C60][C170][C193] |
| 关键次要终点 W2 | S 对 N6 的增量。逐模型给原 95% 情景配对带和该模型的 Δ。若任何一格上端达到或超过 Δ，就不能再概括为“所有已测 WOMD 模型的上端均低于 Δ”。若该格下端为正且点值达到 Δ，直接报告有实质点值的正例。上端小于零要报 N6 更优，不能说成平手。[C170][C193][C194] |
| 八列同读 | 依次列 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1。核 W1=W4+W2。按模型原信息集记账，DenseTNT、NDPNet 的 F0-29 与 MTR 的 36 列配置分列。不能将模型间差别全归给网络结构。W1 只回答整套 S 对校准的净值。[C59][C60][C170][C193] |

按各模型原状态顺序先判 A，再到 E。若下端正、点值达到 Δ，记 A，但不声称下端达到 Δ。下端正而点值低于 Δ，按上端是否达到 Δ 分 B、C。下端非正，按上端低于、达到或超过 Δ 分 D、E。即使 D 也需看是否整带为负。点值、区间、原状态和未定义原因分别保留。没有跨模型共同显著性保证。[C170][C193]

## 同次补表有就解释，缺就留空

在同一颗同一场景上先定义 $X=J(C)-J(S)$，$Y=J(C)-J(N6)$，$d=X-Y$。三者均为正值表示改善。过门颗等权。点值可平均，非线性统计须注明先按颗算再平均还是按总金额算。合并带用同索引场景内先合并再重抽。[C60][C64][C65][C66][C170][C187]

1. **收益如何相抵。** 分开报净多改善、净少损及其反向代价。净多改善正而净少损负，排除“平均增量全由少亏带来”。反向时同理。两项皆正或不同颗反号就照报。该分解以 C 为参照，不能读作方向、动作或门的净因果效应。[C61][C64][C65]
2. **谁在哪些窗占优。** $P=E(d_+)$，$N=E((-d)_+)$，$P-N=W2$。先复核补表两项正部之和与直接正金额相等、两项反向代价之和与直接负金额相等。$Q_D=P/(P+N)$ 是按绝对改变量加权的优势份额。按已有定义对通过颗的金额等权后取比。量为零时不定义。它不能说明胜率或可预测性。[C60][C61][C64][C65]
3. **只补 S 弃权是否够。** $W_{\rm off}=W2-D_A$。保留 S 出手窗，弃权时连真值都准看的二选一，相对 S 的改善至多且恰为 $(T_{\rm off}-W_{\rm off})/2$。若 $W2$ 加此数仍小于 Δ，则该类补救在本样本连点值都达不到 Δ。若不小于，只保留可能性。若 $W2$ 已到 Δ，避免宣称必须再挑窗。保留缺字段，不重复访问。[C59][C60][C187]
4. **不能用现有列回答的题。** 默认为无 P_diff 配额消融、真实非零差值数、择优的跨颗复现、分速度表和位移效率。S 出手数不等于两臂有差异的窗数。空菜单双回退在程序中按容差核查，不能借此推出精确的非零率。DenseTNT 不为这些分析改动八列主表与 33 列补表，其他两模型也仅按其获准范围取交集。[C59][C60][C187][C198]

## 对已有预测的核算口径

下列概率按讨论者前几轮提供的原文记录，不重新给概率，不声称已独立验证其封存时间。只在 DenseTNT 原口径适用时对照。不得在其后看过的格子上再叫作同一条事前预测。[C60][C167][C168]

- 各臂 $Q=(V+h)/(V+2h)$，$h$ 为相对 C 的损失负部幅度。两臂均在 50% 至 70% 的自报概率 0.70。$W2>0$ 时净比例项至少一半的自报概率 0.70。该项为 $(b_S-b_N)(L_S+L_N)/2$，其中 $L=V+2h$，$b=V/L$。先标是否已由符号与大小关系保证，不能当第二条独立正证。[C61][C64][C167]
- $Q_D$ 落在 50% 至 60% 的自报概率 0.65，低于和高于的概率分别为 0.20、0.15。零分母不判。净比例和净改善量不是两条独立证据。[C64][C167]
- 若有同口径 95% 带，记 $s=(u-l)/3.92$，仅是正态等效宽度。对通过的 $K$ 颗计算 $(K^2 s_{\rm pool}^2-\sum_j s_j^2)/(2\sum_{j<k}s_js_k)$。W2 代理值同时小于 W1、W4 的自报概率 0.70。组合和支持不相同、分母为零、越界或缺带时不可判。不能解释为赢家一致率。[C168][C170]
- 每颗的 $4P_jN_j/(n s_j^2)$ 均不超过 40% 的自报概率 0.75。先报告实际非零率 $f$ 是否可得。真实等权单场景方差下有 $4PN/\mathrm{Var}(d)\le f$，分位带换算不继承严格界。另存原报的合并宽度与独立基准之比落在 1.5 至 4.5 的预测，概率 0.70。若原独立基准未锁定是混合正负部还是先逐颗再合并，两式并列，不选有利版本计命中。无可核之量不作命中。[C60][C167][C168][C187]

## 哪一格可以复现挑窗和选动作

Wayformer nuPlan 的第二轮计划保留 W-S、W-N6 的全批及录制内对照、两项分配差与 A-S。固定门下的候选排序、同次数挑窗、同录制动作率挑窗分别报告。若 S−A-S 两带均在零上而 S−N6 未定，说明排序好于均匀动作可以与相对同信息修正未决并存。若难度对照不再成立，限定挑窗结论为 AutoBot。若有明确负带，直接报告反例。只按原口径给次要描述，采用该模型开发集 L 切点。已成功的开发拟合不能代替留出结论。三条 WOMD 线无须等这一格。[C156][C157][C184][C185][C186][C17]

```claims
C17 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C43 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C47 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C49 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C59 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C66 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
C156 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C157 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C167 | sha | T5\cl_mainline_reproducibility_20261220\QUESTION.md | bc930c5edc939c22f826c1fd943030055566153761340eccc7bb94a6c170eb8f
C168 | sha | T5\cl_mainline_reproducibility_20261220\REPORT.md | 954257010812b39fd224df86e3603dd24671e7ca2e129685481b07afae0a452b
C170 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C184 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C185 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C186 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C187 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\executed29.py | c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278
C193 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C194 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C198 | sha | T5\cl1329_keyan11\da29\r2\mtr_sink29_r2.py | db8c0dec10316fbf8bfc60a21bac12ca4de002a743bc5482c889efc04212b6be
```
