# 口径页（CG 补臂）：两个没读的 nuPlan 留出格，都要补上整段修正这个主对手

Tier 3 - 若漏掉，标签合上以后补不回来，留出格就没有论文的主比较；恢复途径：签字前改本稿，签字后另出更正件 [N01]。
Action: none
写于 2026-12-29 13:18，主线总表（二）（Claude 对话）。收件：负责人；签后由他转统筹 [N01]。配口径页定稿一起用 [C01]；那一份一字不改 [N01]。不放行构建、前向或接标签 [N01]。

## 一　漏了什么

- 论文的主对照是带门的整段修正 CG(F0)，负责人 12 月 26 日 00:44 定的 [C03]。
- MTR nuPlan 的接标签程序只带七条轨迹臂，再加 S，没有它 [C04]。Codex 查出来的 [N02]；我写口径页时漏了 [N02]。
- **Wayformer nuPlan 留出也没有** [C06]。那份计划写在 12 月 22 日，早于改主对照 [N02]。
- 误差是距离的平均，连续修正的误差没法从存下的标量里倒推 [N02]。所以要在接标签之前把动作冻好 [N02]。
- AutoBot nuPlan 留出已经读过、关上了，补不了；论文照实写它的对手是 N6 [N02]。

## 二　补哪两条臂

记 e 为岭回归在本窗预测的残差，C 为校准输出，长度取各帧平均 [N02]。

| 臂 | 动作 | 出手 | 参数从哪来 |
|---|---|---|---|
| **CG(F0)**，主对手 | C 减去 λe | λe 的长度大于门槛 | 自己在开发集上选，流程照 S 的终拟合 |
| **CG_S**，同参整段修正 | C 减去 S 的 λe | 同样的长度大于 **S 的门槛** | 直接用已封存的 S：岭权重、λ、门槛都不动 [C09] |

**CG(F0) 怎么选参。** Codex 说从修正臂的候选里单取 κ = 0，独立选参 [N02]。这是对的：κ = 0 时 201 份未来全同，几何中位数就是那一点，分数就是门分数，网格与选参函数也相同 [C07][C08]。**不能**拿修正臂胜出的那组参数，直接把 κ 改成 0：那可能是另一条策略 [N02]。

**CG_S 是我加的，有三个用处** [N02]：
- 它不用任何新拟合，也不碰开发标签：留出登记要求封存 S 的 λ、权重和门槛 [C09]，算它只要这几样 [N02]。
- 它与 S 只差一件事：S 必须从本窗菜单里挑，它不受菜单限制 [N02]。先验、尺度、门槛都相同 [N02]。
- S 出手的窗，它一定也出手。推导：S 的分数是 λe 的长度减去“离它有多远”，不会比 λe 的长度大 [N02]。随机查 20,000 组，S 出手 8,414 次，没有一次例外 [N02]。

没有合法替换的窗，两条臂都不出手，与现有 N6 和 S 的写法一致 [C17]。

它的门槛是替 S 挑的，所以它是同参对照，不顶替 CG(F0) 当主对手 [N02]。

## 三　MTR nuPlan 留出

1. **CG(F0) 与 CG_S 都加，和第五节那一对分开验收。** CG(F0) 自己就有用：S − CG(F0) 是论文的主比较 [C03]。那一对来不及，它照样要 [N02]。它是主对手：接标签前若还没好，先问负责人是等还是舍，不自动跳过 [N02]。
2. 第五节那一对，照补充 04 的定义 [C10]，另定四点 [N02]：
   - 选参照终拟合的五折流程，整车日分折；验证折不进先验、校准和供窗 [N02]。
   - 终拟合用全部开发集；供窗是全部开发集可替换窗，按车速取最近 201 个，每个供窗的误差用排除它自己那一折的先验算 [N02]。
   - 201 份与 101 份两套动作都冻；两套落在不同的档，两份都报，不写谁胜 [C11][N02]。
   - 不带借菜单的臂。所以 F1 为正，只写胜过直接修正那一半 [C12]。
3. 报什么 [N02]：S − CG(F0)、S − CG_S、F1、F2、F3。都是描述量，主终点和关键次要终点不变 [N02]。全体合格窗，不出手记零，权重与两条名义带照 nuPlan 其他描述量，抽号另开一条流 [N02]。
4. 恒等核对：F1 =（S − CG(F0)）+ F2 − F3，逐窗成立 [N02]。
5. 证书账上照搬正式账冻结的位移，与口径页第三节第 2 条相同 [C01]。
6. 缺哪条报缺哪条：负责人若舍了 CG(F0)，F3 与 S − CG(F0) 记缺，不拿 N6、M1、C-med 顶替；那一对没好，整对记未做 [N02]。

- **作用：** 留出格上能回答“换对象有没有胜过直接修正”这句主问题 [N02]。
- **会改什么：** 多五行描述量 [N02]。
- **花费：** CG(F0) 随三颗终拟合多选一次参；CG_S 只是多算一次减法 [N02]。
- **不做会丢什么：** 见第一节，补不回 [N02]。

## 四　Wayformer nuPlan 留出

1. **两条都加，先做 CG_S。** CG_S 只读已封存的 S 参数和无标签账，算出动作，在接标签之前封存；与其他臂存同样四个误差标量 [N02]。
2. CG(F0) 要在开发标签上另选一次参，这次开发拟合要负责人单批 [N02]。它与 P09 的其他前件并行，统筹先报入口、输入和估时 [N02]。其他前件先齐而它没好，由负责人定等还是舍 [N02]。舍了，就由 CG_S 顶一个同参对照，论文写明不是主对手 [N02]。
3. 那一格的最后增补写过“本格不再新增分析项” [C13]。所以要负责人点头破例 [N01]。12 月 25 日他同意过多留一个 N6 起点，两个没读的 nuPlan 格都算在内 [C14]，有先例 [N02]。论文里标明这一项是读留出之前、12 月 29 日补定的 [N02]。

- **作用：** WOMD 上，Wayformer 的 S 胜过全部十条固定修正 [N02]。这是“换对象真有用”很强的一条证据，nuPlan 留出上最该验的就是它 [N02]。
- **会改什么：** 多两行：S − CG(F0) 与 S − CG_S [N02]。若为正，WOMD 上的正面结论在另一个数据集、没看过的留出上也站住 [N02]。若为负，nuPlan 上直接修正更好 [N02]。若含零，两边都不写胜 [N02]。
- **花费：** CG_S 是一个小的无标签步骤；CG(F0) 是一次开发拟合，时长未查到，由统筹报 [N02]。
- **不做会丢什么：** 这一格读完只能说 S 胜没胜 N6，说不了胜没胜整段修正 [N02]。

## 五　验收要抓到的错

| 性质 | 该失败的例子 |
|---|---|
| S 出手的窗，CG_S 都出手 [N02] | 门槛接成了 N6 的 |
| 只放一个替换、且它正好等于 −λe 时，S 与 CG_S 的动作逐位相同 [N02] | λe 的正负号反了 |
| CG(F0) 与修正臂只准 κ = 0 时逐窗逐位相同 [C07] | 拿 κ = 1 胜出的参数改成 κ = 0 |
| F1 的恒等式逐窗成立 [N02] | 减法写反；CG 误接成 CG_S |

## 六　关于独立性

MTR、AutoBot、Wayformer 三个留出格用的是同一批录制 [C16]。论文可以说新增的比较在看到该模型的留出结果之前就写定；不能说是另一批独立场景的验证 [N02]。Codex 的提醒，我同意 [N02]。

## 七　请负责人签的一句

> 同意这页口径（CG 补臂） [N01]。MTR nuPlan 留出加 CG(F0) 与 CG_S，与第五节那一对分开验收 [N01]；Wayformer nuPlan 留出破例加同样两条 [N01]。CG(F0) 到时没好，由我定等还是舍 [N01]。不放行 Wayformer 的开发拟合、构建、前向或接标签 [N01]。

```claims
C01 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C03 | output | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | regex 主对照换成带门的整段修正 | exactly 1
C04 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 41 | contains "TRAJECTORY_ARMS = ('S0', 'C-med', 'N6', 'n6u', 'M1', 'M2', 'N6-1se')"
C06 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 20 | contains "每颗每窗的 C-med、N6、N6 去门、S、M1、M2 各留"
C07 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 233 | contains "修正臂与 CG(F0)、借菜单的与 S_donor"
C08 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 19 | contains "# CG and S"
C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "校准表、常数、主轴、系数、N6 与 S 各自的 α"
C10 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C11 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 183 | contains "只用这 201 份里速度排名第奇数的 101 份"
C12 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 254 | contains "F1 为正只写胜过直接修正那一半"
C13 | output | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | regex 本页登记后，本格不再新增分析项 | exactly 1
C14 | line | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | 9 | contains "没读的两个 nuPlan 格"
C17 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\check_dev_chain.py | 84 | contains "if not x['L']:"
C16 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 71 | contains "count as one shared sample"
N01 | nocode | 本件的定级、收件、性质与请签的句子
N02 | nocode | 我的推导、验算、判断与建议
```
