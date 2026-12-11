# DESIGN：CL417 暴露对（v3, M_Y）的 dev 评估

级别 3 - 写错的代价是两臂各自唯一的一次 dev 评分（F3 与全量打分各一次解锁）读在错的流程或错的前提上，读过的标签不能收回；恢复途径是本页及走查、证据清单都在任何解锁之前写成，经 GPT 一侧终审与负责人签字后才执行 [C02]。
Action: none
写于 2026-11-29 10:12，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，模板 [C01]。依据：冻结设计 v1.0 [C02]、11-23 裁定与补充 [C03][C04]、两臂终态把关 [C05][C06]。本页不批准任何运行、解锁或打分。我对各区间的概率在写本页之前另行封存，存放处与摘要只记在台账与给负责人的回复里，不进任何问询材料。

1. **论文句子。** 设计第 0 节的前一问 [C07]：从训练池联合删去一组车辆编号及其 dev 日期后，同一批 dev 窗口上的原生 Top-1 ADE（J）与事后可改善空间（H、Hdel）怎样变化。它服务的论断是：dev 上看到的 headroom 与选择收益不是“预测器在训练时见过同车同日”造成的假象。干净结果能支持的最强句子：首对达到精度目标（w ≤ Δ）且带排除 0 时，按符号写“删去该块编号与日期的拟合，比删去另一块的拟合名义上更高／更低”[C08]；带含 0 时只写“方向未定”并印出带。设计禁止写“没有暴露效应”、等效性或总体发现 [C09]。

2. **对立解释与区分它们的观察。**
   - 两模型的统一差 m（一个模型整体更好）：交叉设计在等块平均里消去，δ 与 c 另报 [C10]。
   - 日难度：同窗配对，在块内消去 [C10]。
   - 单次拟合的随机性（种子 × 块）：首对不能区分；由 T3 触发的第二对种子检验能否重复，安慰剂只描述其尺度，不作零分布 [C11]。
   - 训练量不同：样本数比 0.62%、更新步数比 0.63%，均远低于 T1 线（CL765 把关已核）。
   - 同城同路网：本设计没有跨城干预，第 8 节已写为解释范围之外 [C12]。
   - 删日期与删编号混在一起：设计只认两份联合删表的比较，不归因于单一通道 [C12]。

3. **对照。**
   - 负对照（已登记）：三颗正式种子在同清单上的安慰剂，只作描述，数值封存到 T3 终局 [C11]。
   - 正对照：**登记里没有。** 这是本页最大的缺口：若 dev 上 e(J) 落在 0 附近，读者会问这个流程能不能测出暴露效应。**我的提议（待负责人裁定，属看分数之前的设计修订，须进 GPT 终审）：** 在两块各自的训练窗口上做同样的交叉比较——X 块训练窗口 M_Y 见过、M_X 没见过，Y 块反之——按 e 的同一构造计算“见过减没见过”的 J 差。训练集标签不受保护 [C13]，不动任何 dev 标签。它测的是记忆效应这个已知存在的东西，用来说明同一管线、同一构造在同样的日数下能分辨多大的差。可行性未核：训练 H5 的样本是多中心对象，要先确认能按 dev 的 ego 窗口口径取样，这一步须由执行方读代码回答。

4. **分辨率。** 单位是车日：X 16 日、Y 10 日，对照 14 日。SE(e) = √(s_X²/16 + s_Y²/10)/2 [C14]；两块日间标准差都为 s 时 SE ≈ 0.20 s。学生化重抽的分位数在 10 日时大于 1.96，所以 w ≤ Δ = 3.185 mm 大约要求 s < 7 mm（推断）。s 的实际值要等首对出来；设计已按此规定：w > Δ 即追加一对，至多一次 [C15]。

5. **结果区间。**

| 区间（按冻结的 T3 与终局规则） | 论文可写的句子 | 下一步 |
|---|---|---|
| 完整性或封存事故 | 不写 | 停下，等负责人裁定 [C16] |
| 任一臂 F3 不过 | 不作暴露判读，核心未完成 | 等裁定 [C16] |
| 共同支持不足或 SE 退化，无带 | “精度未定”，只列点与覆盖 | 不追加 |
| 首对 w ≤ Δ，带排除 0 | 按符号写名义方向，附带的端点 | 进第三步（留出前的其余 dev 前提） |
| 首对 w ≤ Δ，带含 0 | “方向未定”，印出带 | 同上 |
| 首对 w > Δ | 首对标暂定 | 追加 20261008 一对：同一入口修订、记录初始权重 [C17]；卡时约两次各 38.5 小时（按 M_Y 的 138,651 秒估算） |
| 追加后合并带 ≤ Δ | 合并点与带，按同一规则写方向 | 同上 |
| 追加后合并带 > Δ 或无带 | “在 16/10 个设计日、两对种子下未达精度目标” | 不再追加 |

   没有两个区间对应同一句子：“方向未定”（精度达到、带含 0）与“未达精度目标”是两句话。我对各区间的概率已另行封存（见文件头）。

6. **最强的构造。** 估计量、带与触发在 11-20 冻结，本页不改。从以往带进来的教训：初始参数已在两臂正式运行里实测并直接相比（11-23 裁定的补救，CL652 已通过）；评估工具对新身份的接入在走查里按代码核，不按名字推断。

7. **花费。** 两臂各一次 F3 解锁与一次全量打分解锁（dev 标签，各臂一次，不可收回）；台账（ledger）的前向不读标签，卡时由执行方按正式种子的历史计时给出（未核）；若触发第二对，另加约 3.2 天卡时（估算）及其评估。暴露 dev 部分挡在 nuPlan 留出集读取之前 [C18]，所以触发与否直接决定留出读取的日期。

```claims
C01 | sha | T5\cl632_skills_release_r3\TEMPLATE_DESIGN_OUTCOME_r3.md | d9733d7245fe8cd7ef96aa31d12453f700f7a87501cb6f0ab5163c0f3d6c987c
C02 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C03 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C04 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 7caabbe24641469d95040415129c82c63165fef758a444625d9a67a4d794308f
C05 | sha | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 529c0609dd054aaab39eebbaab63853f0f586d46f97f4ceb32103f282f2e06ff
C06 | output | T5\cl767_cl417_new_reviewer_reading\CLAIMS_GATE_CL765_MY_TERMINAL_ORIGINALS_3131_2.txt | regex RESULT: PASS | exactly 1
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 9 | contains "从训练池中联合删去某组车辆编号及其 dev 日期后"
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 195 | contains "删去该块编号与日期的拟合，比删去另一块的拟合名义上更高／更低"
C09 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 171 | contains "不得用“可忽略”“低于实际重要性”“没有暴露效应”、等效性或总体发现作结"
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "日难度在块内消去，统一模型差由块间反向等权消去"
C11 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 167 | contains "安慰剂不给零分布"
C12 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 241 | contains "不能单独归因为删编号、删日期或相对未删原池的效果"
C13 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 33 | contains "SPLITS_OPEN = ('synthetic', 'train')"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 141 | contains "SE²(e) = (s²_X/n_X + s²_Y/n_Y)/4"
C15 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 173 | contains "w > Δ = **3.1852250056378315 mm** 即追加同删表的 20261008 一对"
C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 184 | contains "已到 F3，首对任一臂不可用或任一比较未过门"
C17 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 12 | contains "用同一个入口修订，同样记录初始权重"
C18 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 224 | contains "解封前完成已界定的暴露 dev 部分"
```
